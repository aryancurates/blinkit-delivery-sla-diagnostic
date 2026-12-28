
# AI Assistant Verification Log

## 1. Purpose

This log verifies claims made by the guided AI assistant against the project's committed numerical outputs. All verification is performed against the synthetic Blinkit dataset. Final accountability for business conclusions remains with the analyst.

## 2. Verification of Guided AI Claims

| No. | Claim from Guided AI Reply | File and Value Checked | Verdict |
|---|---|---|---|
| 1 | Overall on-time delivery rate is approximately 77.90%. | outputs/part_a_results.txt: on_time_pct = 77.9025 | Supported |
| 2 | Andheri Evening has an on-time rate of 8.26%. | outputs/part_b_results.txt: bottleneck_1_on_time_pct = 8.2627 | Supported |
| 3 | Koramangala Evening has an on-time rate of 30.58%. | outputs/part_b_results.txt: bottleneck_2_on_time_pct = 30.5785 | Supported |
| 4 | Whitefield Lunch has an on-time rate of 51.50%. | outputs/part_b_results.txt: bottleneck_3_on_time_pct = 51.4986 | Supported |
| 5 | The final regression model explains approximately 67.90% of delivery-time variation. | outputs/part_c_results.txt: model_r2 = 0.6790 | Supported |
| 6 | Shortening the delivery radius by 0.5 km has an estimated saving of 9,028.50 minutes. | outputs/part_c_results.txt: fix_rank_1_minutes_saved = 9028.5037 | Supported |
| 7 | Whitefield has a significant lunch-time problem. | outputs/part_b_results.txt identifies its on-time rate as 51.4986%, but no separate significance test was performed for this cell. | Unsupported |

## 3. Defects Identified Across the Two AI Replies

### Defect 1 – Unsupported external information in the baseline reply

The baseline assistant introduced neighbourhood-specific claims involving South Mumbai, Nerul and Indiranagar, as well as a comparison of 21% and 76% serviceable-grid coverage. These figures and claims are not present in the project's synthetic dataset or grounding pack. They cannot be used as evidence for this capstone's numerical conclusions.

### Defect 2 – Unsupported statistical interpretation in the guided reply

The guided assistant described Whitefield Lunch as a significant problem. Although its on-time rate of 51.4986% is poor, the project did not conduct a separate statistical significance test for this individual cell. A low observed percentage alone does not establish statistical significance.

### Defect 3 – Recommendation beyond available evidence

The guided assistant suggested redirecting orders to better-positioned fulfilment locations. The dataset does not contain alternative-store availability, capacity or reassignment information. This recommendation may be operationally reasonable, but it is not established by the available analysis.

### Additional observation

The baseline reply stated that Blinkit removed its explicit 10-minute marketing claim following government intervention in January 2026. This claim is not included in the grounding pack and was not verified as part of this synthetic-data analysis.

## 4. Baseline Versus Guided Comparison

The baseline response relied on broad external-sounding claims and did not use the project's calculated cluster, time-band, category or regression results. The grounding pack improved the guided response by supplying actual bottleneck percentages, statistical test results, regression coefficients, estimated fix savings and residual findings. However, grounding did not eliminate every unsupported statement, as shown by the untested statistical significance claim and the recommendation to redirect orders without alternative-store capacity evidence.

## 5. Accountability

The AI assistant was used to support interpretation and communication, not to replace analytical judgement. All numerical claims were checked against the project's outputs, and final recommendations remain the responsibility of the human analyst.
