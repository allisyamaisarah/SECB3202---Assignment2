# Interpretation - Expression Analysis Toolkit

Run the pipeline on YOUR data first (python src/a2_expression.py data results) and answer from YOUR numbers.
Write in your own words. Short, precise answers (3 to 6 sentences each) are better than long ones.
This file is marked by the lecturer. Group ID: <G08>

## 1. What the cleaning did

Our cleaning log showed: `{'rows_in': 41, 'rows_out': 39, 'duplicates_removed': 1, 'invalid_removed': 1, 'missing_filled': 3}`. So 1 duplicate sample row was dropped, 1 invalid row was removed, and 3 missing values were filled in with the gene median.

The step that affects the results the most is filling missing values with the median (Rule 5). Because it uses the overall median across all samples instead of looking at control and treated separately, the filled values get pulled toward the middle of the dataset. This can shrink the gap between the two groups and change the variance a little bit.

## 2. The cleaned expression table
From `results/group_summary.csv`, `gene_D` has the biggest difference between conditions. Its treated mean is 7.98 and its control mean is 3.8421, so the difference is 4.1379 units.
In `results/group_summary_batch.csv`, the batch sizes are quite balanced (B1 has 12, B2 has 15, and B3 has 12). However, `gene_D` has a slightly higher mean in B1 (6.7083) compared to B2 (5.4467) and B3 (5.8667), and the std is high (around 2.0424 to 2.5329) because both conditions are mixed together. Next, we should check how many control and treated samples are in each batch to make sure there is no batch effect.

## 3. The counts pipeline

Using our parameters (`min_cpm = 15000`, `min_samples = 6`, `pseudocount = 2.0`, `top_n = 3`), 18 out of 20 genes passed the CPM filter. We filter low-count genes first because very small counts are noisy and can give unreliable ratios after taking `log2`.

From `results/ranking_counts.csv`, our top 3 genes are:
1. `gene_15`: `log2_fold_change = 1.4482`, `t_stat = 53.8049`
2. `gene_03`: `log2_fold_change = -0.3593`, `t_stat = -15.6440`
3. `gene_04`: `log2_fold_change = -0.2719`, `t_stat = -13.3385`

A gene with the biggest fold change doesn't always have the biggest `|t_stat|`. Fold change only compares the group means, while Welch's t-stat also divides by the standard error, so genes with more spread inside a group get a smaller `t_stat`.

## 4. A large fold change with few samples

Even though `gene_15` has a big `log2_fold_change` (1.4482), it does not prove a real biological effect because there are only a few samples.

- (a) A mean from only 4 samples per group is not very stable, since one outlier or noisy reading can easily shift it.
- (b) The `t_stat` helps by taking the spread and sample size into account, so we can see if the gap between groups is bigger than the noise inside each group.
- (c) We don't have p-values or multiple-testing correction here because computing them needs extra libraries that aren't used in this assignment. This matters because without them, we can't tell how likely a result happened just by chance.
- (d) Next, we would collect more samples and run proper p-value and FDR correction.

## 5. Two tables, two answers

The cleaned expression table has 19 control and 20 treated samples, while the counts table only has 4 control and 4 treated samples. Because a larger sample size reduces standard error and makes the variance more reliable, we should trust the rankings from the cleaned expression table (`gene_D`, `gene_B`, `gene_C`) more than the counts table (`gene_15`, `gene_03`, `gene_04`). The counts ranking should just be used as an early check rather than a strong conclusion.

## 6. Limits of this work

1. Synthetic and small data: The data is synthetic teaching data, and the counts matrix only has 4 samples per group and 20 genes, which is too small to represent a real experiment.
2. Simple methods: CPM doesn't adjust for RNA composition bias, median imputation ignores condition groups, and we didn't calculate p-values or multiple-testing correction.
3. What a reviewer should NOT conclude: They should not claim any real biological function, disease link, or clinical effect from these results (for example, saying `gene_15` or `gene_D` actually causes something).
