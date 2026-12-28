
# Chart Specifications – Blinkit Delivery SLA Diagnostic

## Chart 1: Delivery Bottlenecks by Cluster and Time Band

**Question answered:** Which cluster and time-band combinations have the weakest 10-minute delivery performance?

**Chart type:** Horizontal bar chart.

**Justification:** This is a comparison chart because it compares on-time delivery percentages across different cluster and time-band combinations.

**Axes:**
- X-axis: On-time delivery rate (%).
- Y-axis: Cluster and time-band combination.

**Zero baseline:** The horizontal axis must begin at zero and should extend to 100%. This prevents differences in performance from being visually exaggerated. Truncating the axis could create a lie factor above 1, making relatively small differences appear much larger.

**Colour:** Use a colour-blind-friendly palette. Hue distinguishes clusters, while darker saturation represents lower on-time performance. Avoid rainbow colours.

**Table of values:**

| Cell | Orders | On-time percentage | Mean delivery minutes |
|---|---:|---:|---:|
| Andheri – Evening | 472 | 8.2627% | 13.6377 |
| Koramangala – Evening | 484 | 30.5785% | 11.8079 |
| Whitefield – Lunch | 367 | 51.4986% | 10.4741 |
| Powai – Evening | 466 | 70.1717% | 9.4871 |

Source: outputs/part_b_cell_table.csv

## Chart 2: Estimated Savings from Operational Fixes

**Question answered:** Which proposed operational improvements have the highest estimated delivery-time savings?

**Chart type:** Horizontal bar chart.

**Justification:** This is a comparison chart because it compares the estimated minutes saved by three proposed interventions.

**Axes:**
- X-axis: Estimated minutes saved across four weeks (minutes).
- Y-axis: Operational improvement.

**Zero baseline:** The X-axis must start at zero. A zero baseline ensures that the difference between estimated savings is not exaggerated. A truncated baseline could create a lie factor above 1.

**Colour:** Use a colour-blind-friendly palette. Hue distinguishes network, rider-capacity and picking interventions. Saturation indicates the magnitude of estimated savings. Avoid rainbow colours.

**Table of values:**

| Operational Fix | Estimated Minutes Saved |
|---|---:|
| Shorter delivery radius by 0.5 km | 9028.5037 |
| Additional evening rider capacity | 7017.7456 |
| Improved fruits and vegetables picking | 2960.5123 |

Source: outputs/part_c_results.txt

These values are model-based estimates, not guaranteed actual savings.

## Chart 3: Mean Regression Residual by Cluster

**Question answered:** Which clusters have actual delivery times higher or lower than predicted by the final regression model?

**Chart type:** Dot plot with a horizontal zero reference line.

**Justification:** This is a relationship and comparison chart showing how the model's prediction errors differ across clusters.

**Axes:**
- X-axis: Cluster.
- Y-axis: Mean residual (minutes).

**Zero baseline:** A zero reference line is essential. Positive residuals mean actual delivery time is higher than predicted, while negative residuals mean actual delivery time is lower than predicted. The scale must include zero and should not be cropped around the investigation threshold.

**Colour:** Use a colour-blind-friendly diverging palette. Hue distinguishes positive and negative residuals, while saturation indicates the absolute size of the residual. Avoid rainbow colours.

**Table of values:**

| Cluster | Mean Residual (Minutes) |
|---|---:|
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

Source: outputs/part_c_residual_by_cluster.csv

Andheri is the only cluster exceeding the +0.5-minute investigation threshold.

## Dashboard Layout and Interaction

The three charts should appear in a tiled dashboard layout. Chart 1 should act as the primary selection chart, allowing the reader to filter residual analysis by cluster and time band where applicable. A cluster filter should also be available in the dashboard. Chart 2 should remain a portfolio-level comparison because the supplied fix estimates are calculated across the entire four-week dataset, not separately by cluster.

The dashboard should present bottleneck severity first, estimated operational improvements second and model limitations third. This arrangement helps management understand the problem, compare potential actions and recognise what the regression model cannot explain.
