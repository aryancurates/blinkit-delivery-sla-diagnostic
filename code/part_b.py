
import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd

from helpers import fmt, welch_test
from part_a import build_clean_data


def make_group_table(df, key):

    orders = df.groupby(key)["on_time"].count()
    on_time_pct = df.groupby(key)["on_time"].mean() * 100
    mean_delivery_min = df.groupby(key)["delivery_min"].mean()

    table = pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min
    })

    table = table.reset_index()
    table = table.sort_values("on_time_pct", ascending=True)

    return table


if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    # Rebuild cleaned dataset
    df, part_a_results = build_clean_data()

    # Create cluster and time-band combination
    df["cell"] = df["cluster"] + " | " + df["band"]

    # Generate four analysis tables
    cell_table = make_group_table(df, "cell")

    cell_table = cell_table[
        cell_table["orders"] >= 150
    ].copy()

    band_table = make_group_table(df, "band")
    category_table = make_group_table(df, "category")
    cluster_table = make_group_table(df, "cluster")

    # Save CSV files
    cell_table.to_csv(
        "outputs/part_b_cell_table.csv",
        index=False,
        float_format="%.4f"
    )

    band_table.to_csv(
        "outputs/part_b_band_table.csv",
        index=False,
        float_format="%.4f"
    )

    category_table.to_csv(
        "outputs/part_b_category_table.csv",
        index=False,
        float_format="%.4f"
    )

    cluster_table.to_csv(
        "outputs/part_b_cluster_table.csv",
        index=False,
        float_format="%.4f"
    )

    # Identify three worst-performing cells
    bottleneck_1 = cell_table.iloc[0]["cell"]
    bottleneck_2 = cell_table.iloc[1]["cell"]
    bottleneck_3 = cell_table.iloc[2]["cell"]

    bottleneck_1_pct = cell_table.iloc[0]["on_time_pct"]
    bottleneck_2_pct = cell_table.iloc[1]["on_time_pct"]
    bottleneck_3_pct = cell_table.iloc[2]["on_time_pct"]

    fourth_cell = cell_table.iloc[3]["cell"]
    fourth_pct = cell_table.iloc[3]["on_time_pct"]

    # Lowest-performing band, category and cluster
    lowest_band = band_table.iloc[0]["band"]
    lowest_band_pct = band_table.iloc[0]["on_time_pct"]

    lowest_category = category_table.iloc[0]["category"]
    lowest_category_pct = category_table.iloc[0]["on_time_pct"]

    lowest_cluster = cluster_table.iloc[0]["cluster"]
    lowest_cluster_pct = cluster_table.iloc[0]["on_time_pct"]

    # Count orders in bottleneck cells
    bottleneck_cells = [
        bottleneck_1,
        bottleneck_2,
        bottleneck_3
    ]

    bottleneck_orders = int(
        df["cell"].isin(bottleneck_cells).sum()
    )

    # Welch Test 1: Other orders versus bottleneck orders
    a1 = df.loc[
        ~df["cell"].isin(bottleneck_cells),
        "delivery_min"
    ]

    b1 = df.loc[
        df["cell"].isin(bottleneck_cells),
        "delivery_min"
    ]

    test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p = (
        welch_test(a1, b1)
    )

    test1_reject_h0 = test1_p < 0.05

    # Welch Test 2: Thane versus Powai
    a2 = df.loc[
        df["cluster"] == "Thane",
        "delivery_min"
    ]

    b2 = df.loc[
        df["cluster"] == "Powai",
        "delivery_min"
    ]

    test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p = (
        welch_test(a2, b2)
    )

    test2_reject_h0 = test2_p < 0.05

    # Required results
    results = {
        "cells_with_150_or_more": len(cell_table),
        "bottleneck_1": bottleneck_1,
        "bottleneck_1_on_time_pct": bottleneck_1_pct,
        "bottleneck_2": bottleneck_2,
        "bottleneck_2_on_time_pct": bottleneck_2_pct,
        "bottleneck_3": bottleneck_3,
        "bottleneck_3_on_time_pct": bottleneck_3_pct,
        "fourth_lowest_cell": fourth_cell,
        "fourth_lowest_on_time_pct": fourth_pct,
        "lowest_band": lowest_band,
        "lowest_band_on_time_pct": lowest_band_pct,
        "lowest_category": lowest_category,
        "lowest_category_on_time_pct": lowest_category_pct,
        "lowest_cluster": lowest_cluster,
        "lowest_cluster_on_time_pct": lowest_cluster_pct,
        "bottleneck_orders": bottleneck_orders,
        "test1_mean_a": test1_mean_a,
        "test1_mean_b": test1_mean_b,
        "test1_t": test1_t,
        "test1_df": test1_df,
        "test1_p_one_tail": test1_p,
        "test1_reject_h0": test1_reject_h0,
        "test2_mean_a": test2_mean_a,
        "test2_mean_b": test2_mean_b,
        "test2_t": test2_t,
        "test2_df": test2_df,
        "test2_p_one_tail": test2_p,
        "test2_reject_h0": test2_reject_h0
    }

    # Save results
    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    print("PART B ANALYSIS COMPLETED")
    print("--------------------------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("--------------------------------")
    print("All four CSV tables saved successfully!")
