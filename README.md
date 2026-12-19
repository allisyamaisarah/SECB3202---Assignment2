# Expression Analysis Toolkit (SECB3203 Assignment 2)

## Group

- Group ID: G08
- ALLISYA MAISARAH BINTI SURAIZAL (A24CS0044)
- ALISYA HUMAYRAA BINTI MOHD KHAIRANI (A24CS0043)
- WONG ZI NING (A24CS0313)
- AINURRULNAJWA BINTI SAHLAN (A24CS0223)

## What this project does

The Expression Analysis Toolkit processes synthetic gene expression and count
datasets through data cleaning, validation, normalisation and statistical
ranking. The ExpressionDataset class provides a validated and immutable
representation of sample-by-gene expression data. The toolkit supports metadata
integration, grouped descriptive statistics, CPM filtering, log2 transformation
and z-score standardisation. The pipeline exports six CSV files for analysis
and interpretation.

## Set up

Python 3.13 is recommended. This project was developed and tested using
Python 3.13.17.

Windows PowerShell:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS/Linux with Python 3.13:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

Run the following command from the project root:

```bash
python src/a2_expression.py data results
```

The pipeline generates the following files in the `results/` directory:

| Output file | Description |
|---|---|
| `cleaned_expression.csv` | Cleaned and validated expression dataset |
| `group_summary.csv` | Gene expression mean, sample standard deviation and count by condition |
| `group_summary_batch.csv` | Gene expression statistics grouped by experimental batch |
| `ranking_expression.csv` | Top-ranked genes from the cleaned expression dataset |
| `ranking_counts.csv` | Top-ranked genes after CPM filtering, normalisation and log2 transformation |
| `counts_zscore.csv` | Gene-wise z-score standardised expression values |

## Test and lint

Run the complete test suite:

```bash
python -m pytest
```

Check source code quality:

```bash
ruff check src
```

Check the group-developed unit tests:

```bash
ruff check tests/test_a2_expression.py
```

Final verification results:

- 14 tests passed, including 5 visible tests and 9 group-developed tests.
- Source code and group-developed tests passed Ruff checks.
- The end-to-end pipeline generated all six required CSV files.

## Our parameters

The group-specific parameters are stored in `data/params.json`.

| Parameter | Value | Description |
|---|---:|---|
| `min_cpm` | 15000 | Minimum CPM expression threshold |
| `min_samples` | 6 | Minimum number of samples meeting the CPM threshold |
| `pseudocount` | 2.0 | Value added before log2 transformation |
| `top_n` | 3 | Number of top-ranked genes exported |

These parameters are loaded by `main()` and passed to the relevant methods
instead of being hard-coded into the implementations.

## Design

ExpressionDataset preserves data immutability by copying input tables and
returning copies through its public table and matrix interfaces. Normalisation
and filtering methods return new ExpressionDataset instances rather than
modifying existing datasets.

Pandas is used for data cleaning, validation, metadata merging, grouped
statistics and CSV exports. NumPy is used for matrix transformations,
normalisation and Welch t-statistic calculations.

## Results and interpretation

The cleaning process retained 39 of 41 samples after removing one duplicate
and one invalid row, with three missing values filled. CPM filtering retained
18 of the 20 genes in the count dataset.

In the synthetic count dataset, gene_15 ranked first after CPM normalisation
and log2 transformation, with a log2-scale mean difference of 1.4482 and
a Welch t-statistic of 53.8049.

Further analysis is available in
[docs/interpretation.md](docs/interpretation.md).

## Limitations

- All datasets are synthetic teaching data and do not represent real
  biological or clinical experiments.
- Gene ranking uses the Welch t-statistic without calculating p-values
  or applying multiple-testing corrections.
- Batch-level summaries provide descriptive insights but do not perform
  statistical batch-effect correction.
- Median imputation may reduce variability and influence downstream
  statistical results.

## Who did what

| Member | Main contributions | Commits |
|---|---|---:|
| ALLISYA MAISARAH BINTI SURAIZAL | Data cleaning, core ExpressionDataset class, validation and unit tests | 5 |
| ALISYA HUMAYRAA BINTI MOHD KHAIRANI | Count matrix conversion, CPM, log2, z-score normalisation, gene filtering and testing | 8 |
| WONG ZI NING | Metadata merging, group summaries, CSV exports, unit tests, integration debugging and end-to-end verification | 11 |
| AINURRULNAJWA BINTI SAHLAN | Statistical gene ranking, results interpretation and ranking unit tests | 5 |

## AI use

AI tools were used to assist with code implementation, debugging, unit test
generation and code review. Suggested changes were reviewed and verified
through pytest, Ruff and end-to-end pipeline execution.

Refer to [AI_USE_LOG.md](AI_USE_LOG.md) for the detailed record of AI assistance,
verification and member declarations.
