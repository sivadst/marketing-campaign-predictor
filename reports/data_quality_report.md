# Data quality audit

Counts include missing observations unless stated.

## Files

```
          rows  columns_before_brand  duplicate_rows  repeated_known_ID
Brand                                                                  
Nykaa    55555                    16               0                  0
Purplle  55555                    16               0                  0
Tira     55555                    16               0                  0
```

Known IDs repeated globally: 0. Missing IDs remain anonymous.

## Missing fields and original types

```
Brand             Nykaa  Purplle  Tira  total  percent     type  distinct
Campaign_ID           0     2684  2733   5417    3.250      str    161248
Campaign_Type      2859     2790  2709   8358    5.015      str         5
Target_Audience    2761     2747  2664   8172    4.903      str         5
Duration           2890     2768  2665   8323    4.994  float64        26
Channel_Used       2805     2744  2733   8282    4.969      str       156
Impressions        2780     2721  2723   8224    4.934  float64     74523
Clicks             2782     2712  2730   8224    4.934  float64     13722
Leads              2779     2654  2657   8090    4.854  float64      7233
Conversions        2666     2674  2660   8000    4.800  float64      4885
Revenue            2812     2763  2729   8304    4.982  float64    118725
Acquisition_Cost   2813     2698  2650   8161    4.897  float64     69093
ROI                2825     2731  2742   8298    4.979  float64      3206
Language           2768     2745  2786   8299    4.979      str         4
Engagement_Score   2749     2602  2730   8081    4.849  float64      2748
Customer_Segment   2788     2676  2711   8175    4.905      str         5
Date               2758     2651  2690   8099    4.859      str       359
Brand                 0        0     0      0    0.000      str         3
```

**Brand** Nykaa, Purplle, Tira. Edge spaces 0 (includes spaces after commas). Case variants 0.

**Campaign_Type** Email, Influencer, Paid Ads, SEO, Social Media. Edge spaces 0 (includes spaces after commas). Case variants 0.

**Target_Audience** College Students, Premium Shoppers, Tier 2 City Customers, Working Women, Youth. Edge spaces 0 (includes spaces after commas). Case variants 0.

**Language** Bengali, English, Hindi, Tamil. Edge spaces 0 (includes spaces after commas). Case variants 0.

**Customer_Segment** College Students, Premium Shoppers, Tier 2 City Customers, Working Women, Youth. Edge spaces 0 (includes spaces after commas). Case variants 0.

**Channel_Used** Email, Facebook, Google, Instagram, WhatsApp, YouTube. Edge spaces 158505 (includes spaces after commas). Case variants 0.

## Numeric profile (50% is median)

```
                     count        mean         std       min        25%         50%        75%         max  IQR_outliers  zeros  negative  infinite
Duration          158342.0      17.489       7.502      5.00      11.00      17.000      24.00       30.00             0      0         0         0
Impressions       158441.0   55068.759   25961.688  10001.00   32599.00   55113.000   77582.00   100000.00             0      0         0         0
Clicks            158441.0    4684.974    3177.356    202.00    2110.00    3908.000    6695.00    14944.00           905      0         0         0
Leads             158575.0    1872.167    1430.273     48.00     779.00    1476.000    2600.00     8876.00          5005      0         0         0
Conversions       158665.0    1028.498     857.688     17.00     401.00     775.000    1403.00     6686.00          6828      0         0         0
Revenue           158361.0  513826.709  487593.338   3895.00  177580.00  358872.000  685640.00  4579910.00          8874      0         0         0
Acquisition_Cost  158504.0     376.831     536.702      8.18     106.76     208.725     428.56    15473.16         13832      0         0         0
ROI               158367.0       2.696       4.485     -0.99       0.05       1.240       3.58       79.30         11768    408     37483         0
Engagement_Score  158584.0      13.765       6.328      2.56       8.38      13.590      18.79       30.99             0      0         0         0
```

## Pairwise Pearson correlation

```
                  Duration  Impressions  Clicks  Leads  Conversions  Revenue  Acquisition_Cost    ROI  Engagement_Score
Duration             1.000       -0.004  -0.001 -0.001       -0.001   -0.000            -0.001 -0.002             0.002
Impressions         -0.004        1.000   0.695  0.619        0.567    0.498            -0.435  0.387             0.002
Clicks              -0.001        0.695   1.000  0.889        0.817    0.716            -0.479  0.557             0.626
Leads               -0.001        0.619   0.889  1.000        0.918    0.806            -0.471  0.631             0.665
Conversions         -0.001        0.567   0.817  0.918        1.000    0.879            -0.463  0.686             0.643
Revenue             -0.000        0.498   0.716  0.806        0.879    1.000            -0.406  0.781             0.564
Acquisition_Cost    -0.001       -0.435  -0.479 -0.471       -0.463   -0.406             1.000 -0.371            -0.425
ROI                 -0.002        0.387   0.557  0.631        0.686    0.781            -0.371  1.000             0.442
Engagement_Score     0.002        0.002   0.626  0.665        0.643    0.564            -0.425  0.442             1.000
```

## Brand means

```
              Revenue  Conversions  Acquisition_Cost  Validated_ROI  Profit_Flag
Brand                                                                           
Nykaa    515670.42863   1033.35724         377.58721        2.72366      0.76173
Purplle  513567.97979   1027.35432         377.98698        2.67345      0.75806
Tira     512244.44772   1024.78333         374.92087        2.67640      0.76267
```

Rows from import 166,665 to exact deduplication 166,665 to type conversion and encoding 166,665. Dates DD-MM-YYYY span 2024-07-01 to 2025-06-24. Invalid dates 0.

## New missing values after validity checks

```
Duration            0
Impressions         0
Clicks              0
Leads               0
Conversions         0
Acquisition_Cost    0
Engagement_Score    0
Revenue             0
ROI                 0
```

Clicks above Impressions where both observed: 0.

Leads above Clicks where both observed: 0.

Conversions above Leads where both observed: 0.

Keep extreme values because high volume is plausible. Negative ROI is a loss. Preserve nulls for available-case summaries and use only development data to learn replacements for predictors. No target filling.

## Cost convention

**Total** paired n=143,158, fraction MAE 6445.426784, within 0.005 0.00%, percent-scale MAE 644809.5855. Positive 150,590 of 150,601.

**Per lead** paired n=136,199, fraction MAE 1.525816, within 0.005 0.00%, percent-scale MAE 160.7012. Positive 79,221 of 143,289.

**Per conversion** paired n=136,312, fraction MAE 0.002532, within 0.005 98.53%, percent-scale MAE 287.2658. Positive 109,083 of 143,376.

GUVI describes run cost broadly. Per-conversion cost fits the recorded fractional ROI to near two-decimal precision. Rounded unit costs can amplify errors for small denominators. Original ROI stays intact. Sign differences on paired rows 174. Break-even is class 0. Missing revenue, conversions or cost prevents validation even when recorded ROI exists.

## Revenue per conversion (diagnostic only)

```
count    150748.000000
mean        499.606403
std         173.617105
min         200.000000
25%         349.000000
50%         499.000000
75%         650.000000
max         800.000000
```

## Eligible labels

```
Profit_Flag
1       109083
0        34293
<NA>     23289
```

Revenue, per-conversion revenue, ROI, surplus, labels and ID cannot enter X. Similar brand means invite a pooled model with brand as a category. This is scenario estimation after funnel activity.