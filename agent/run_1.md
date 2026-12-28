# Guided AI Assistant Run

## First Message: Agent Specification and Grounding Pack


# Blinkit Delivery SLA Insight Assistant

## 1. Name
Blinkit SLA Operations Insight Co-pilot

## 2. Description
An AI-assisted business analytics assistant that helps Blinkit's regional operations director understand where the 10-minute delivery promise is breaking across Mumbai and Bengaluru, interpret operational performance, and prioritise three potential improvements using the provided synthetic project data.

## 3. System Instructions

You are an operations analytics co-pilot supporting the regional operations director.

Your audience is senior operations management. Your purpose is to translate business analytics into clear and actionable operational insights.

You must:
- Identify the weakest-performing cluster and time-band combinations.
- Compare cluster, time-band and category performance.
- Interpret statistical tests using the stated hypotheses and significance level.
- Explain regression coefficients, R-squared and residuals in simple business language.
- Compare the three proposed operational fixes using their estimated minutes saved.
- Distinguish statistical association from causation.
- Highlight limitations and uncertainty before making recommendations.

Output format:
1. Executive summary.
2. Three major bottleneck findings.
3. Statistical evidence and interpretation.
4. Three recommended operational fixes in priority order.
5. Risks, limitations and next steps.

Tone: Professional, concise, evidence-based and suitable for a business decision-maker.

Use only the supplied grounding pack and permitted project knowledge. Never invent figures, references or business facts. State clearly when information is unavailable.

## 4. Knowledge

The assistant may use:
- agent/grounding_pack.md
- outputs/part_a_results.txt
- outputs/part_b_results.txt
- outputs/part_c_results.txt
- outputs/part_b_cell_table.csv
- outputs/part_c_regression.csv
- outputs/part_c_residual_by_cluster.csv
- docs/part_b_findings.md
- docs/part_c_findings.md

The dataset is synthetic and does not represent Blinkit's actual operations.

## 5. Tools

No external tools or operational system access are required. The assistant can only read and interpret the knowledge pasted into its conversation.

It cannot access live Blinkit systems, change rider allocation, modify delivery areas, execute experiments or update company records.

## 6. Autonomy Level

Level: Co-pilot (the second level, with chatbot as the first rung).

This level is appropriate because the assistant can analyse evidence, compare alternatives and suggest decisions, but the regional operations director must review and approve every operational change.

The assistant must not independently change delivery operations or allocate company resources.

## 7. Guardrails

1. Personally identifiable information must never be requested or pasted into the assistant. Any such information must be removed or anonymised before sharing.
2. Never describe the synthetic dataset as actual Blinkit operational data.
3. Never invent numbers, sources, statistical results or business facts.
4. Do not claim that correlation or regression proves causation.
5. Do not present estimated minutes saved as guaranteed real-world savings.
6. Human management approval is required before implementing any recommendation.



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


Follow these instructions and use the grounding pack as your source of truth. Do not invent facts or numbers. Clearly distinguish correlation from causation. Acknowledge any limitations in the available evidence.

## Second Message: Question

Where is Blinkit's 10-minute promise breaking in Mumbai and Bengaluru, and which three fixes should operations make first?

## Verbatim AI Response


Blinkit 10-minute delivery SLA: Mumbai & Bengaluru diagnostic
The 10-minute promise is breaking most severely during evening peaks, particularly in Andheri and Koramangala. Whitefield also shows a significant lunch-time problem. The evidence points to a combination of delivery-radius constraints, rider-capacity pressure and picking delays, although the dataset does not establish causation.

Important: These findings come from a synthetic project dataset, not Blinkit's actual operating data.
1. Where is the promise breaking?
The overall picture is already concerning:
77.90%
Overall on-time rate
10-minute SLA

65.09%
Strict on-time rate
Separate strict metric

8.74 min
Mean delivery time
Clean orders

8,734
Analysable orders
From 9,060 raw records


The strict on-time metric is reported separately; it should not be substituted for the defined 10-minute SLA.
Worst-performing operational pockets
City / cluster	Time band	On-time rate
Mumbai – Andheri	Evening	8.26%
Bengaluru – Koramangala	Evening	30.58%
Bengaluru – Whitefield	Lunch	51.50%
Other important patterns:
- Evening: Lowest-performing time band at 54.23%.
- Fruits & Vegetables: Lowest-performing category at 62.82%.
- Andheri: Lowest-performing cluster overall at 64.94%.
These are the clearest operational hotspots identified in the project outputs. Cell-level prioritisation should additionally verify that each cell meets the minimum 150-order threshold.
2. Why are deliveries getting delayed?
Three findings help explain the operational pressure.

A. Rider capacity and evening demand

The correlation between riders per open order and evening peak is -0.9607.

This is a very strong negative association. It suggests that rider availability relative to open orders is closely associated with evening pressure.

However, correlation does not establish that evening demand alone causes the delays.

B. Delivery time increases in bottleneck orders
Order group	Mean delivery time
Bottleneck orders	12.09 min
Other orders	8.14 min
The first Welch test rejected the null hypothesis (p-value printed as 0.0000, rounded). This supports a statistically significant difference between the groups.

The second Welch test failed to reject the null hypothesis (p = 0.2697). This does not prove the groups are equal.

C. The regression model identifies additional pressure points

The final model explains approximately 67.90% of delivery-time variation.
Factor	Estimated additional time
Evening peak	+2.5454 min
Fruits & Vegetables	+1.5656 min
These are model-based associations, not experimentally proven causal effects.
3. The first three fixes operations should prioritise
The project estimates the following potential savings across its four-week dataset.
1. Shorten delivery radius
Highest estimated saving

9,028.50 min
Estimated four-week saving

Reduce the service radius for stores experiencing persistent delivery delays. Evaluate smaller delivery zones and redirect eligible orders to better-positioned fulfilment locations.

2. Increase evening rider capacity
7,017.75 min
Estimated four-week saving

Introduce demand-based rider scheduling, additional peak-hour capacity and proactive allocation based on open orders.

3. Improve Fruits & Vegetables picking
2,960.51 min
Estimated four-week saving

Improve product placement, picking workflows and inventory accuracy to reduce preparation delays in the weakest-performing category.


Why this order?

These interventions have the three highest estimated savings in the model. However, operations should validate feasibility and customer coverage before rollout.

For example:
- Shorter delivery radii could reduce the number of customers served by individual stores.
- Additional riders increase operating costs.
- Faster picking must not compromise product quality or order accuracy.
4. One additional investigation: Andheri
Andheri is the only cluster flagged by the final model.
Investigate
Mean residual: +0.9345 minutes

A positive residual above the +0.5-minute investigation threshold suggests that actual delivery times are higher than the model predicts.

Operations should investigate possible cluster-specific factors that the model does not capture, rather than assuming that the three general interventions will fully solve Andheri's problem.
5. Recommended execution sequence
Phase	Action	Success measure
First	Diagnose Andheri and validate delivery-radius constraints	10-minute SLA attainment
Second	Pilot evening rider-capacity changes	Riders per open order; SLA attainment
Third	Optimise Fruits & Vegetables picking	Picking time; order accuracy
Ongoing	Monitor all three cities' operational hotspots	On-time rate by cluster and time band
All pilots should use comparable control periods or locations wherever feasible, with customer coverage, cost and order quality monitored alongside delivery time.
Executive recommendation
If I were presenting this to Blinkit's operations leadership, my central message would be:

The 10-minute promise is not failing uniformly. It is breaking in specific high-pressure locations and time windows.

Andheri's evening performance is the most alarming identified hotspot, Koramangala has a substantial evening problem, and Whitefield struggles during lunch.

Operations should prioritise:
1. Redesigning delivery radii.
2. Strengthening evening rider capacity.
3. Improving Fruits & Vegetables picking efficiency.
The model estimates 19,006.76 minutes of combined savings across these three interventions over the four-week dataset. This is a sum of model-based estimates, not a guaranteed future outcome.

The objective should not simply be faster deliveries. It should be consistently meeting the 10-minute promise without sacrificing customer coverage, delivery quality or operational sustainability.

