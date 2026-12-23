# Twelve-minute script and live cues

## 0:00–0:20 · Campaign Intelligence

I am going to start with a simple question. If one campaign brings twice as many conversions as another, should we automatically increase its budget? We need to know what those conversions earned and how much they cost.

## 0:20–1:00 · When does a campaign cover its cost?

I want to answer two related questions. How much revenue should we expect for the activity we see? And how likely is it that a campaign covers acquisition spend? I use regression for the amount and classification for the decision. Because my scenario includes clicks and conversions, I would use it during a review or for a what-if exercise. A pre-launch forecast would require different inputs.

## 1:00–2:00 · Three brands share one campaign schema

I read each original file with Pandas. The three files have the same columns, so I add the brand from the filename before combining them. Each row describes a campaign. The funnel starts with impressions and moves through clicks and leads to conversions. We also have language, audience, customer segment and a list of marketing channels. The dates cover July 2024 through part of June 2025. I use neutral monetary units because the project description gives no currency. [Show the notebook inspection and point to the three counts.] Equal row counts make comparison convenient, but the number of known outcomes differs by brand.

## 2:00–3:00 · Missing outcomes stay unknown

I found no exact duplicate rows and no repeated known campaign IDs. Some IDs were missing, so I kept those records separate. I converted dates day first and checked that conversions did not exceed leads. I kept high revenues because genuine large campaigns are relevant. I also kept every row for descriptive analysis. [Show the missing-value plot.] For supervised learning I only use a row when I can verify its outcome. A missing predictor can receive a training-fold median. Giving a missing target a median would teach the model a made-up answer. The two outcome counts differ because calculating profit needs both cost and conversions.

## 3:00–4:00 · Recorded ROI supports a per-conversion cost

The file calls the field acquisition cost. If I use that number as the entire spend, only eleven campaigns fail to earn a positive return. So I compared different formulas against the supplied ROI. Multiplying acquisition cost by conversions fits the recorded values very closely on 136,312 paired observations. [Point to the audit.] I preserve the original return and calculate a new fractional value. Positive values are profitable. Zero joins losses in class zero. An unknown denominator stays unknown. I also split channel lists into separate yes or no flags, so an Email and YouTube campaign can belong to both.

## 4:00–6:00 · High acquisition costs merit review

Let me show three findings. First, average revenue is close across brands. Nykaa averages about 515,670 units and Tira averages about 512,244. That gap alone is a weak reason to move a large budget. [Open the brand table and compare the medians.] Second, revenue has a long right tail. A typical campaign at the median earns 358,872 units, substantially less than the average. I would include both numbers in a review. Third, the share of profitable campaigns falls sharply in the highest unit-cost quarter. [Trace both bars.] About one in five of those campaigns recovered the inferred spend, compared with more than nine in ten below the boundary. Cost is built into the return formula. This is a screening rule and we still need a controlled test to learn what changing a bid would do. Email leads on associated average revenue. When campaigns have several channels, I split revenue equally for totals so it is counted once. [Show the channel table and the unallocated amount.] I would test one change at a time within similar audiences, then compare typical ROI and loss frequency.

## 6:00–7:00 · Model selection uses development data

I reserve one fifth of the rows before fitting. I keep the class mix similar and use the same row split across tasks. Within development I rotate three validation folds. Each pipeline learns replacements and encodings from its training fold. I exclude revenue, ROI, labels and campaign IDs. I compare a simple average or majority baseline with linear or logistic regression, a decision tree and a random forest. I tune tree depth and logistic regularization with a small grid. The forest wins the main tasks on mean validation performance. Linear regression wins the separate ROI benchmark. Only after each selection do I evaluate the winner on the reserved data.

## 7:00–8:00 · Both results fall short of the GUVI targets

The revenue forest has an average absolute error of about 157,623 units. Revenue per conversion ranges from 200 to 800 and we lack the product basket. For profit, always predicting profit would already give about 76 percent accuracy. Our forest reaches 90.89 percent on the test set. [Point to the results.] It finds 5,065 out of 6,858 non-profitable campaigns. It misses the other 1,793. That is the risk I would discuss with an analyst before using this model. Neither main score reaches 0.95. The supplementary direct ROI model scores 0.8195 R squared.

## 8:00–11:00 · Live demonstration

8:00–8:40. [Open Executive overview.] These totals use observed records and different denominators. I would never subtract them blindly. June is partial, which explains why I want to check coverage before interpreting the drop. [Show the brand table.]

8:40–9:20. [Choose Campaign analytics, Nykaa and Email.] This filter includes campaigns that also used other channels. Here are the high and low revenue campaigns. Compare their spend and ROI before calling the highest revenue the best return. [Clear the filters.]

9:20–10:20. [Open Performance predictor, load the example and predict.] The inputs are development medians and category choices. They describe a scenario. This result compares estimated revenue against spend. I can change unit cost to 700, keeping the same funnel, then predict again. Watch the estimated surplus and the classifier separately. The forest predicts a class independently, so disagreement is possible. [Reset.]

10:20–11:00. [Open Model performance.] The table comes from the evaluation file. The confusion matrix shows the missed losses. [Open Business insights.] I would start by reviewing expensive bids and comparing similar campaigns before testing any changes.

## 11:00–12:00 · Use the estimates to prioritize reviews

The main lesson was to verify the financial definition before training. A small change in cost interpretation made the difference between nearly every campaign looking profitable and a meaningful loss class. We now have a repeatable workflow from raw CSVs to an interactive scenario. The numbers help an analyst decide where to investigate. They cannot establish that a channel caused a purchase. They also fall short of the project targets. My next step would be to collect basket values, discounts and complete spend records, then evaluate on a later period. I would test planned inputs separately for pre-launch forecasting. Thank you. I am ready for questions.