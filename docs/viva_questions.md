# Viva practice

## Top 20 for the live interview

1. **What is the main decision?** Estimate revenue and flag campaigns likely to miss acquisition spend.

2. **Can you predict before launch?** Only a hypothetical scenario. The models require funnel activity and have no pre-launch validation.

3. **How did you verify ROI?** I compared total, per-lead and per-conversion cost against recorded ROI. Per-conversion fractional error averaged 0.002532.

4. **Why exclude ROI from classification?** The sign of validated ROI defines the answer.

5. **Why exclude revenue from classification?** Revenue plus spend would reconstruct the label.

6. **How did you handle missing targets?** I kept them for other summaries and excluded them from the corresponding supervised task.

7. **What if almost all campaigns look profitable?** Check cost units first. Total-cost arithmetic left only 11 non-positive cases. The supported formula yields 34,293.

8. **Why is accuracy insufficient?** An always-profitable rule gets about 76% while missing every non-profit.

9. **Why choose these algorithms?** Linear methods give simple references, trees find thresholds and forests average trees to reduce variance.

10. **Why did the forest win?** It had the highest mean development score. It can use leads when conversions are missing. Its profit advantage over one tree was small.

11. **How did you prevent leakage?** I used an explicit input list, one holdout, fold-fitted transforms and no outcome-derived predictors.

12. **What happens to an unknown category?** OneHotEncoder ignores it. The form limits choices to known values and rejects unknown channels.

13. **How does the app use the model?** It loads trusted pipelines once, builds channel flags in training order and calls predict on one row.

14. **Why is revenue R² below 0.95?** Conversion value varies between 200 and 800 units and independent basket information is absent.

15. **What data limitations matter?** Missing IDs, incomplete outcomes, rounded costs, a partial month and unknown product mix.

16. **What would you improve?** Collect order history and discounts, validate later months and measure errors within brands.

17. **What were the final results?** Revenue R² was 0.7665 and profit accuracy was 90.89%. Both targets remain unmet.

18. **How should a disagreement be read?** The classifier estimates the likely class. Derived ROI uses expected revenue, which can be pulled up by large outcomes.

19. **Which mistakes concern you?** The forest called 1,793 non-profitable cases profitable. Review thin margins manually.

20. **How do you avoid channel double counting?** Divide each campaign’s revenue equally among listed channels for totals and keep unknowns outside those totals.

## Additional practice

21. **Why use Python functions?** One definition can serve training, the notebook, tests and inference.

22. **What is a Pandas DataFrame?** A labeled table with one column per field.

23. **How are files combined?** Read each CSV, add Brand from its filename and concatenate rows.

24. **What does NumPy provide?** Finite-number checks and numerical operations such as square roots.

25. **Why parse dates explicitly?** Day and month can be swapped. The source format is DD-MM-YYYY.

26. **Why preserve missing IDs?** Different anonymous rows can be separate campaigns.

27. **Were there duplicates?** No full repeats and no repeated observed IDs across all three files.

28. **Why use a median?** Extreme numeric values affect it less than the mean.

29. **Why add missing indicators?** Absence can have meaning even after a median fills the input.

30. **How are missing categories handled?** A fixed Unknown category covers missing text. Channels have a separate missing flag.

31. **What is multi-label encoding?** Each present channel sets its own flag, so several flags can equal one.

32. **How does one-hot encoding differ?** Each ordinary categorical field usually activates just one of its possible values.

33. **What is break-even?** Revenue equals spend. ROI is zero and the label is 0.

34. **What if spend is zero?** ROI is undefined. Training has no validated label and the form requires positive cost and conversions.

35. **What is a fractional ROI of 1.2?** A surplus equal to 120% of spend. Revenue is 2.2 times spend.

36. **Why add inverse cost?** The expected return bends with reciprocal cost. The transform needs only known unit cost.

37. **Why omit campaign IDs?** They are identifiers and would encourage memorization.

38. **What did EDA show about revenue?** Mean revenue is 513,827 and median revenue is 358,872. The right tail lifts the mean.

39. **What is correlation?** A measure of linear association. It cannot prove that changing one variable causes the other to change.

40. **Why Matplotlib?** It controls axes, labels and saved figures in the notebook.

41. **Why Seaborn?** Its heatmap makes the correlation matrix readable.

42. **Why Plotly?** Hover and interactive comparisons help explain results during a demo.

43. **What does linear regression minimize?** The sum of squared prediction errors.

44. **What does logistic regression estimate?** A class probability from a linear score passed through a sigmoid.

45. **What does logistic C control?** Smaller C applies stronger regularization.

46. **How does a decision tree work?** It splits records using feature thresholds and predicts from the resulting leaf.

47. **Why limit tree depth?** Small leaves can fit noise. Shallower trees can generalize better.

48. **What is a random forest?** A set of trees trained with random row and feature choices. Their predictions are combined.

49. **Why split data?** Unseen rows measure generalization after model selection.

50. **Why stratify?** It keeps class proportions similar in development and test sets.

51. **Why seed 42?** It makes the random split repeatable. The number has no special statistical advantage.

52. **How does three-fold validation work?** Train on two parts and score on the third, rotating until each part has been held out once.

53. **What is GridSearchCV?** It evaluates each specified parameter combination across the same folds.

54. **What is overfitting?** Training scores exceed unseen performance because the model learns sample-specific details.

55. **What is underfitting?** A model misses useful patterns even on training rows.

56. **What does the confusion matrix show?** Rows are actual classes and columns are predicted classes, ordered non-profit then profit.

57. **What is accuracy?** Correct predictions divided by all predictions.

58. **What is precision?** Of predicted profits, the fraction actually profitable.

59. **What is recall?** Of actual profits, the fraction the classifier found.

60. **What is F1?** The harmonic mean of precision and recall.

61. **What is balanced accuracy?** The average recall across classes. Here it is 85.05%.

62. **What is minority recall?** The fraction of class 0 correctly found, 5,065 divided by 6,858.

63. **What is MAE?** The average absolute miss in revenue units.

64. **What is MSE?** The average squared error, which weights large misses heavily.

65. **What is RMSE?** The square root of MSE, returning the score to revenue units.

66. **What is R²?** One minus squared residuals divided by total squared deviation from the sample mean.

67. **Why use Streamlit caching?** It avoids rereading the full CSV and reloading estimators on each interaction.

68. **How do you deploy safely?** Pin versions, restrict data access, load trusted models and test the running app.

69. **What belongs in GitHub?** Code, tests, documentation and approved artifacts. Keep unauthorized rows and secrets out.

70. **How do tests verify training?** Reload the saved models, rebuild the deterministic test split and compare predictions and metrics to metadata.

71. **Why also fit direct ROI?** GUVI mentions ROI regression. The benchmark compares methods while the dashboard uses revenue-based ROI for consistent arithmetic.

72. **Why avoid summing all revenue minus all spend?** Different fields are missing in different rows. Surplus needs matched observations.
