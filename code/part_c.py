
import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd

from helpers import fmt, ols_report
from part_a import build_clean_data


if __name__ == "__main__":

    os.makedirs("outputs", exist_ok=True)

    # STEP 1: Rebuild cleaned dataset
    df, part_a_results = build_clean_data()

    # STEP 2: Define all five predictors
    full_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg",
        "riders_per_open_order"
    ]

    # STEP 3: Check predictor correlations
    corr_matrix = df[full_predictors].corr()

    corr_riders_evening_peak = corr_matrix.loc[
        "riders_per_open_order", "evening_peak"
    ]

    corr_items_distance = corr_matrix.loc[
        "items", "distance_km"
    ]

    # STEP 4: Fit full regression model
    full_table, full_model_r2, full_n = ols_report(
        df[full_predictors],
        df["delivery_min"]
    )

    full_model_coef_evening_peak = full_table.loc[
        "evening_peak", "coef"
    ]

    full_model_coef_riders = full_table.loc[
        "riders_per_open_order", "coef"
    ]

    # STEP 5: Fit final regression model
    final_predictors = [
        "items",
        "distance_km",
        "evening_peak",
        "fruits_veg"
    ]

    model_table, model_r2, model_n = ols_report(
        df[final_predictors],
        df["delivery_min"]
    )

    # STEP 6: Save final regression CSV
    regression_csv = model_table.reset_index()

    regression_csv = regression_csv.rename(
        columns={"index": "term"}
    )

    regression_csv.to_csv(
        "outputs/part_c_regression.csv",
        columns=["term", "coef", "std_err", "t", "p_value"],
        index=False,
        float_format="%.4f"
    )

    # STEP 7: Extract final model coefficients
    coef_intercept = model_table.loc["intercept", "coef"]
    p_intercept = model_table.loc["intercept", "p_value"]

    coef_items = model_table.loc["items", "coef"]
    p_items = model_table.loc["items", "p_value"]

    coef_distance_km = model_table.loc["distance_km", "coef"]
    p_distance_km = model_table.loc["distance_km", "p_value"]

    coef_evening_peak = model_table.loc["evening_peak", "coef"]
    p_evening_peak = model_table.loc["evening_peak", "p_value"]

    coef_fruits_veg = model_table.loc["fruits_veg", "coef"]
    p_fruits_veg = model_table.loc["fruits_veg", "p_value"]

    # STEP 8: Calculate estimated minutes saved
    fixes = {
        "evening_peak_capacity":
            coef_evening_peak * part_a_results["evening_peak_orders"],

        "fruits_veg_picking":
            coef_fruits_veg * part_a_results["fruits_veg_orders"],

        "shorter_radius_0_5km":
            coef_distance_km * 0.5 * model_n
    }

    # Rank fixes by estimated minutes saved, largest first
    ranked_fixes = sorted(
        fixes.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # STEP 9: Calculate predicted delivery time for each order
    def predict_delivery(row):

        prediction = (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

        return prediction

    df["prediction"] = df.apply(
        predict_delivery,
        axis=1
    )

    # STEP 10: Calculate residuals
    df["residual"] = (
        df["delivery_min"] - df["prediction"]
    )

    # Average residual by cluster
    residual_table = (
        df.groupby("cluster")["residual"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    residual_table.to_csv(
        "outputs/part_c_residual_by_cluster.csv",
        index=False,
        float_format="%.4f"
    )

    # STEP 11: Identify clusters with residual above +0.5
    flagged_clusters = sorted(
        residual_table.loc[
            residual_table["residual"] > 0.5,
            "cluster"
        ].tolist()
    )

    clusters_flagged = (
        "; ".join(flagged_clusters)
        if flagged_clusters else "none"
    )

    top_residual_cluster = residual_table.iloc[0]["cluster"]

    top_residual_cluster_mean = residual_table.iloc[0]["residual"]

    # STEP 12: Prepare all required results
    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,

        "full_model_r2": full_model_r2,
        "full_model_coef_evening_peak": full_model_coef_evening_peak,
        "full_model_coef_riders": full_model_coef_riders,

        "model_n": model_n,
        "model_r2": model_r2,

        "coef_intercept": coef_intercept,
        "p_intercept": p_intercept,

        "coef_items": coef_items,
        "p_items": p_items,

        "coef_distance_km": coef_distance_km,
        "p_distance_km": p_distance_km,

        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": p_evening_peak,

        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": p_fruits_veg,

        "fix_rank_1": ranked_fixes[0][0],
        "fix_rank_1_minutes_saved": ranked_fixes[0][1],

        "fix_rank_2": ranked_fixes[1][0],
        "fix_rank_2_minutes_saved": ranked_fixes[1][1],

        "fix_rank_3": ranked_fixes[2][0],
        "fix_rank_3_minutes_saved": ranked_fixes[2][1],

        "clusters_flagged_residual_gt_0_5": clusters_flagged,

        "top_residual_cluster": top_residual_cluster,
        "top_residual_cluster_mean": top_residual_cluster_mean
    }

    # STEP 13: Save results
    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")

    # STEP 14: Display output
    print("PART C REGRESSION COMPLETED")
    print("--------------------------------")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")

    print("--------------------------------")
    print("Regression and residual CSVs saved successfully!")
