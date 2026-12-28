
import sys
sys.path.insert(0, ".")

import os
import pandas as pd

from helpers import (
    load_csv,
    drop_exact_duplicates,
    count_distinct,
    fmt
)


def standardise_cluster(value):
    value = value.strip().lower()

    mapping = {
        "andheri": "Andheri",
        "andheri w": "Andheri",
        "powai": "Powai",
        "thane": "Thane",
        "koramangala": "Koramangala",
        "kormangala": "Koramangala",
        "whitefield": "Whitefield",
        "white field": "Whitefield",
        "hsr": "HSR Layout",
        "hsr layout": "HSR Layout"
    }

    return mapping[value]


def standardise_category(value):
    value = value.strip().lower()
    value = value.replace(" and ", " & ")
    return value.title()


def get_band(hour):
    if 6 <= hour <= 10:
        return "Morning"
    elif 11 <= hour <= 14:
        return "Lunch"
    elif 15 <= hour <= 18:
        return "Afternoon"
    elif 19 <= hour <= 22:
        return "Evening"
    else:
        raise ValueError(f"Unexpected order hour: {hour}")


def build_clean_data():

    # 1. Load raw dataset
    raw_df = load_csv("data/orders_raw.csv")
    raw_rows = len(raw_df)

    # 2. Remove exact duplicates
    df = drop_exact_duplicates(raw_df)
    rows_after_dedupe = len(df)

    # 3. Count defects before replacement
    blank_delivery_min = int(df["delivery_min"].isna().sum())

    impossible_delivery = int(
        (df["delivery_min"] > 90).sum()
    )

    impossible_distance = int(
        (df["distance_km"] > 10).sum()
    )

    distinct_cluster_spellings_before = count_distinct(df["cluster"])
    distinct_category_spellings_before = count_distinct(df["category"])

    # 4. Standardise cluster and category
    df["cluster"] = df["cluster"].map(standardise_cluster)
    df["category"] = df["category"].map(standardise_category)

    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 5. Calculate valid medians BEFORE replacement
    median_valid_delivery = df.loc[
        df["delivery_min"] <= 90, "delivery_min"
    ].median()

    median_valid_distance = df.loc[
        df["distance_km"] <= 10, "distance_km"
    ].median()

    # 6. Replace impossible values
    df.loc[
        df["delivery_min"] > 90, "delivery_min"
    ] = median_valid_delivery

    df.loc[
        df["distance_km"] > 10, "distance_km"
    ] = median_valid_distance

    # 7. Drop blank delivery times
    df = df.dropna(subset=["delivery_min"]).copy()

    rows_clean = len(df)

    # 8. Create derived columns
    df["order_date"] = pd.to_datetime(
        df["order_ts"]
    ).dt.normalize()

    df["order_hour"] = df["order_ts"].map(
        lambda ts: int(ts[11:13])
    )

    df["band"] = df["order_hour"].map(get_band)

    df["on_time"] = (
        df["delivery_min"] <= 10
    ).astype(int)

    df["on_time_strict"] = (
        df["delivery_min"] < 10
    ).astype(int)

    df["fruits_veg"] = (
        df["category"] == "Fruits & Vegetables"
    ).astype(int)

    df["evening_peak"] = (
        df["band"] == "Evening"
    ).astype(int)

    # 9. Calculate required results
    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": raw_rows - rows_after_dedupe,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": count_distinct(df["order_date"]),
        "orders_mumbai": int((df["city"] == "Mumbai").sum()),
        "orders_bengaluru": int((df["city"] == "Bengaluru").sum()),
        "on_time_pct": df["on_time"].mean() * 100,
        "on_time_pct_strict": df["on_time_strict"].mean() * 100,
        "mean_delivery_min": df["delivery_min"].mean(),
        "median_delivery_min": df["delivery_min"].median(),
        "fruits_veg_orders": int(df["fruits_veg"].sum()),
        "evening_peak_orders": int(df["evening_peak"].sum())
    }

    return df, results


if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    df, results = build_clean_data()

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("PART A DATA CLEANING COMPLETED")
    print("--------------------------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("--------------------------------")
    print("Clean dataset rows:", len(df))
    print("Part A results saved successfully!")
