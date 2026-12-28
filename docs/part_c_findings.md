
# Part C – Regression Analysis and Operational Recommendations

## 1. Three Recommended Operational Fixes

The final regression model identifies three potential operational improvements. Their estimated savings across the four-week period are:

| Fix | Estimated Minutes Saved | Model-Based Ranking |
|---|---:|---:|
| Reduce average delivery radius by 0.5 km | 9028.5037 | 1 |
| Add evening rider capacity | 7017.7456 | 2 |
| Improve fruits and vegetables picking | 2960.5123 | 3 |

For implementation, I recommend the following priority order:

**Priority 1 – Add evening rider capacity.**

Although this fix ranks second in estimated minutes saved, it should be tested first because it directly addresses the two most severe bottlenecks: Andheri Evening, with an on-time rate of 8.2627%, and Koramangala Evening, with 30.5785%. Increasing rider capacity during evening peak periods could reduce waiting and delivery delays. Andheri should receive particular attention.

**Priority 2 – Reduce delivery radius by 0.5 km.**

This fix has the highest estimated saving of 9028.5037 minutes across the four weeks. It could reduce travel time across orders. However, management should consider customer coverage, service availability and the operational consequences of changing delivery boundaries before implementing it widely.

**Priority 3 – Improve fruits and vegetables picking.**

This fix has an estimated saving of 2960.5123 minutes. It addresses the weakest-performing category, Fruits & Vegetables, which has an on-time rate of 62.8239%. Standardised picking processes and better preparation arrangements could help reduce preparation delays.

The recommended implementation order differs from the pure model-based ranking because operational severity, feasibility and customer coverage matter alongside estimated minutes saved.

These figures are model-based estimates and should not be interpreted as guaranteed or independently proven savings.

## 2. Full Model Versus Final Model

The full regression model included five predictors and achieved an R-squared of 0.6792. The correlation between riders per open order and evening peak was -0.9607, indicating very strong multicollinearity.

The full model produced a positive coefficient of 0.2662 for riders per open order. This is potentially misleading because greater rider availability would generally be expected to reduce delivery delays. The two highly correlated predictors make it difficult to distinguish their individual effects reliably.

After removing riders_per_open_order, the final model achieved an R-squared of 0.6790, almost identical to the full model. Dropping the rider ratio is reasonable because it follows demand rather than being a direct operational lever and overlaps strongly with the evening peak indicator.

The final model uses items, distance, evening_peak and fruits_veg. Their coefficients are 0.3472, 2.0674, 2.5454 and 1.5656 respectively. Their reported p-values are all 0.0000 to four decimal places.

## 3. What the Model Misses

Andheri is the only cluster flagged for a mean residual above +0.5 minutes. Its mean residual is +0.9345 minutes.

This means that actual delivery times in Andheri are approximately 0.93 minutes higher than predicted by the final model, on average. The model does not fully explain the delays in this cluster.

Possible missing factors include local rider shortages, store-level queue pressure, traffic or operational capacity. These are hypotheses, not established causes. Further investigation is required.

## 4. A/B Experiment to Test the First Fix

The first recommended fix is additional evening rider capacity.

I would conduct a randomised A/B experiment across eligible store-evening operating shifts in the affected clusters.

- **Randomisation:** Randomly assign comparable store-evening shifts to control or test groups, preferably balancing weekdays and expected demand.
- **Control group:** Stores operating with their existing evening rider capacity.
- **Test group:** Stores receiving additional rider capacity during evening peak periods.
- **Primary metric:** Percentage of orders delivered within 10 minutes or less.
- **Null hypothesis (H0):** The on-time delivery rate in the test group is less than or equal to the control group.
- **Alternative hypothesis (H1):** The on-time delivery rate in the test group is greater than the control group.
- **Significance level:** Alpha = 0.05.

After the experiment, compare the on-time delivery rates between the groups and assess whether the improvement is statistically significant.

A key caveat is that the regression identifies associations rather than proving causation. Traffic, demand fluctuations, weather and store-level conditions may also influence delivery performance. Randomisation and careful monitoring of possible rider spillovers will help make the experiment more reliable.
