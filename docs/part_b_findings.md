
# Part B – Delivery Bottleneck Analysis and Statistical Testing

## 1. Three Worst-Performing Combinations

The analysis identified three major delivery bottlenecks.

1. **Andheri – Evening:** Only 8.2627% of orders were delivered within 10 minutes, with a mean delivery time of 13.6377 minutes.
2. **Koramangala – Evening:** The on-time delivery rate was 30.5785%, with a mean delivery time of 11.8079 minutes.
3. **Whitefield – Lunch:** The on-time delivery rate was 51.4986%, with a mean delivery time of 10.4741 minutes.

The fourth-lowest cell was Powai – Evening, with an on-time rate of 70.1717%. It performed 18.6731 percentage points better than the third bottleneck (70.1717 − 51.4986). This indicates a substantial descriptive gap between the third and fourth positions.

## 2. Lowest-Performing Band, Category and Cluster

The Evening band had the lowest on-time delivery rate at 54.2256%.

Fruits & Vegetables was the weakest product category, with an on-time rate of 62.8239%. Andheri was the lowest-performing cluster overall, at 64.9351%.

A cluster-level average alone would hide important differences across time periods. For example, Andheri's overall on-time rate was 64.9351%, but its Evening on-time rate was only 8.2627%. Combining all hours into one average hides the severity of this specific bottleneck.

## 3. SLA Boundary Note

The standard on-time rate, calculated using delivery_min <= 10, was 77.9025%. The stricter rate, calculated using delivery_min < 10, was 65.0905%.

The difference is 12.8120 percentage points (77.9025 − 65.0905). This demonstrates why the definition of the 10-minute promise must be stated explicitly. An order taking exactly 10 minutes qualifies under <= 10 but not under < 10.

## 4. Statistical Test 1 – Bottleneck Orders Versus Other Orders

**Null hypothesis (H0):** The mean delivery time of orders outside the three bottleneck cells is greater than or equal to the mean delivery time of orders in the bottleneck cells.

**Alternative hypothesis (H1):** The mean delivery time of orders outside the three bottleneck cells is lower than the mean delivery time of bottleneck orders.

**Significance level:** Alpha = 0.05.

The mean delivery time of other orders was 8.1374 minutes, compared with 12.0907 minutes for bottleneck orders. The one-tailed p-value was 0.0000 as printed to four decimal places.

Since the p-value is below 0.05, we reject H0. There is strong statistical evidence that bottleneck orders take longer on average.

A Type I error would mean concluding that the bottleneck orders take longer when this difference does not genuinely exist. Management could incorrectly divert riders and operational resources towards these cells.

The p-value may overstate the evidence because the three bottleneck cells were selected specifically because they had the lowest on-time rates. This post-selection makes the comparison less like a fair, pre-planned statistical test.

## 5. Statistical Test 2 – Thane Versus Powai

**Null hypothesis (H0):** The mean delivery time in Thane is greater than or equal to the mean delivery time in Powai.

**Alternative hypothesis (H1):** The mean delivery time in Thane is lower than the mean delivery time in Powai.

**Significance level:** Alpha = 0.05.

Thane had a mean delivery time of 8.2602 minutes, while Powai had a mean of 8.3104 minutes. The one-tailed p-value was 0.2697.

Since 0.2697 is greater than 0.05, we fail to reject H0. There is insufficient statistical evidence to conclude that Thane is faster than Powai.

Failing to reject H0 does not prove that both clusters have equal delivery times. The test may simply lack sufficient evidence to distinguish their performance.

A Type II error would mean failing to identify a genuine advantage in Thane's delivery performance when Thane actually is faster than Powai.

## 6. Correlation, Causation and Lurking Variables

The cell-level analysis shows where the delivery promise breaks, but it does not establish why it breaks. A pattern between a cluster, time band and delivery performance is an association, not proof of causation.

A possible lurking variable is rider availability relative to order demand. Changes in this variable could influence both delivery performance and the observed differences between time periods and clusters.
