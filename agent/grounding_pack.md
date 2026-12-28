
# Grounding Pack – Blinkit Delivery SLA Diagnostic

## 1. Grounding Data

All facts below come from the project's synthetic dataset and committed analytical outputs.

| No. | Verified Fact | Value | Source File |
|---|---|---|---|
| 1 | Raw order records | 9,060 | outputs/part_a_results.txt |
| 2 | Clean orders available for analysis | 8,734 | outputs/part_a_results.txt |
| 3 | Overall on-time delivery rate | 77.9025% | outputs/part_a_results.txt |
| 4 | Strict on-time delivery rate | 65.0905% | outputs/part_a_results.txt |
| 5 | Mean delivery time | 8.7362 minutes | outputs/part_a_results.txt |
| 6 | Median delivery time | 9.0000 minutes | outputs/part_a_results.txt |
| 7 | Blank delivery records | 266 | outputs/part_a_results.txt |
| 8 | Andheri Evening on-time rate | 8.2627% | outputs/part_b_results.txt |
| 9 | Koramangala Evening on-time rate | 30.5785% | outputs/part_b_results.txt |
| 10 | Whitefield Lunch on-time rate | 51.4986% | outputs/part_b_results.txt |
| 11 | Lowest-performing time band | Evening: 54.2256% | outputs/part_b_results.txt |
| 12 | Lowest-performing category | Fruits & Vegetables: 62.8239% | outputs/part_b_results.txt |
| 13 | Lowest-performing cluster | Andheri: 64.9351% | outputs/part_b_results.txt |
| 14 | Bottleneck orders mean delivery time | 12.0907 minutes | outputs/part_b_results.txt |
| 15 | Other orders mean delivery time | 8.1374 minutes | outputs/part_b_results.txt |
| 16 | First Welch test decision | Reject H0; p = 0.0000 as printed to 4 decimals | outputs/part_b_results.txt |
| 17 | Second Welch test decision | Fail to reject H0; p = 0.2697 | outputs/part_b_results.txt |
| 18 | Correlation: riders per open order and evening peak | -0.9607 | outputs/part_c_results.txt |
| 19 | Full model R-squared | 0.6792 | outputs/part_c_results.txt |
| 20 | Final model R-squared | 0.6790 | outputs/part_c_results.txt |
| 21 | Final evening-peak coefficient | 2.5454 minutes | outputs/part_c_results.txt |
| 22 | Final fruits-and-vegetables coefficient | 1.5656 minutes | outputs/part_c_results.txt |
| 23 | Highest estimated fix saving | 9,028.5037 minutes: shorter delivery radius | outputs/part_c_results.txt |
| 24 | Second estimated fix saving | 7,017.7456 minutes: evening rider capacity | outputs/part_c_results.txt |
| 25 | Third estimated fix saving | 2,960.5123 minutes: fruits-and-vegetables picking | outputs/part_c_results.txt |
| 26 | Only flagged cluster | Andheri | outputs/part_c_results.txt |
| 27 | Andheri mean residual | +0.9345 minutes | outputs/part_c_results.txt |

P-values printed as 0.0000 are rounded values and must not be interpreted as literally zero.

## 2. Decision Guidelines

1. Rank bottlenecks using the lowest on-time delivery percentage first, and consider only cells with at least 150 orders.
2. Use the 10-minute SLA definition of delivery_min <= 10. Do not silently replace it with delivery_min < 10.
3. Treat p-values below 0.05 as statistically significant under the specified test. Failure to reject a null hypothesis is not proof that two groups are equal.
4. Do not interpret correlation as causation or describe regression estimates as experimentally proven effects.
5. Consider operational severity, feasibility, customer coverage and guardrails when prioritising fixes, rather than relying on minutes saved alone.
6. Treat estimated minutes saved as model-based estimates across the four-week dataset, not guaranteed future savings.
7. Investigate clusters with mean residuals above +0.5 minutes because the model may be missing cluster-specific factors.
8. Every numerical recommendation must be traceable to a named project output file.

## 3. Guardrails

- Privacy: Never request, process or expose personally identifiable customer, rider or employee information. Remove or anonymise such information before using an AI assistant.
- Data integrity: Never invent or alter project figures. Report missing evidence rather than guessing.
- Business context: The dataset is synthetic and must never be presented as Blinkit's actual operating data.
- Causality: Do not claim that an identified factor causes delivery delays without suitable experimental evidence.
- Human oversight: The assistant can recommend and explain but cannot independently implement operational changes.
