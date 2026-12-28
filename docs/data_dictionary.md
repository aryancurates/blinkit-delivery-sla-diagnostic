
# Data Dictionary – Blinkit Delivery SLA Diagnostic

**Source table:** orders_raw.csv

| Table | Column | Meaning | Unit or Allowed Values | Owning Team | Data-Quality Risk |
|---|---|---|---|---|---|
| orders_raw | order_id | Unique identifier assigned to each order. | Integer order identifier. | Order Management | 60 exact duplicate rows were identified and removed. Duplicate records can inflate order counts and distort performance calculations. |
| orders_raw | store_id | Identifier of the dark store serving the order. | Integer identifiers from 1 to 12. | Store Operations | Store-level order volumes may be unevenly distributed, so comparisons should account for differences in order volume. |
| orders_raw | cluster | Geographical cluster to which a dark store belongs. | Andheri, Powai, Thane, Koramangala, Whitefield and HSR Layout after standardisation. | Regional Operations | There were 17 distinct raw spellings. Inconsistent case, spaces and spelling can split one cluster into multiple groups. |
| orders_raw | city | City in which the order was placed. | Mumbai or Bengaluru. | Regional Operations | A city-wide average may hide differences between individual clusters and time periods. |
| orders_raw | category | Product category associated with the order. | Dairy & Bread, Fruits & Vegetables, Snacks & Beverages, Personal Care and Household. | Category Management | There were 10 distinct raw spellings. Inconsistent category names can lead to incorrect category-level aggregation. |
| orders_raw | order_ts | Date and time at which the order was placed. | Timestamp in YYYY-MM-DD HH:MM:SS format. | Order Management | Incorrect or inconsistent timestamps can place orders in the wrong date or time band, affecting hourly analysis. |
| orders_raw | items | Number of items included in an order. | Positive integer item count. | Inventory Operations | Larger baskets can require more picking time, so order-size differences can affect delivery-time comparisons. |
| orders_raw | distance_km | Distance between the dark store and the customer. | Kilometres (km). | Last-mile Operations | 42 impossible values above 10 km were identified. These may result from incorrect distance-unit entry and were replaced using the valid median of 1.8000 km. |
| orders_raw | riders_per_open_order | Number of riders available per open order when an order was placed. | Ratio of riders to open orders. | Rider Operations | This ratio changes with demand and may move with evening-peak conditions. Treating it as an independent operational lever can be misleading. |
| orders_raw | delivery_min | Total time between order placement and delivery. | Minutes. | Delivery Operations | 266 blank delivery times were identified and dropped. Another 23 impossible values above 90 minutes were identified and replaced using the valid median of 9.0000 minutes. |

## Data Quality Notes

- Exact duplicate rows were removed while retaining the first occurrence.
- Cluster and category spellings were standardised before aggregation.
- Impossible delivery times and distances were replaced using medians calculated from valid observations before replacement.
- Orders with missing delivery times were excluded because their actual delivery duration could not be established.
