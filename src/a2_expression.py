"""Assignment 2 - expression analysis toolkit (synthetic teaching data only).

Clean a dirty expression table, wrap it in a validated ExpressionDataset, merge metadata,
summarise groups, normalise counts with NumPy and rank genes by log2 fold change and a
Welch t-statistic (NumPy only). Nothing here is a real experiment.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

GENE_PREFIX = "gene_"
CONDITIONS = ("control", "treated")
SCALES = ("raw", "cpm", "log2", "zscore")
SIGNED_SCALES = ("log2", "zscore")
CPM_FACTOR = 1_000_000
CLI_ARGUMENTS = 2


def gene_columns(df: pd.DataFrame) -> list[str]:
    """Names of the gene columns (they start with GENE_PREFIX), in table order."""
    return [str(col) for col in df.columns if str(col).startswith(GENE_PREFIX)]


def clean_expression(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """Return (cleaned copy, log). The input is never modified.
    Rules, in this order:
      1. sample ids: strip and upper-case; condition labels: strip and lower-case.
      2. gene columns are converted to numbers (text such as 'NA' becomes missing).
      3. a repeated sample id keeps the row with the fewest missing gene values
         (the first such row on a tie).
      4. rows with a negative gene value or a condition other than control or treated are dropped.
      5. remaining missing gene values are filled with that gene's median.
    Rows stay in file order. The log has the keys rows_in, rows_out, duplicates_removed,
    invalid_removed and missing_filled (all ints).
    """

    df = raw.copy()
    rows_in = len(df)
    genes = gene_columns(df)
    "Rule 1"
    df["sample"] = df["sample"].fillna("").astype(str).str.strip().str.upper()
    df["condition"] = df["condition"].fillna("").astype(str).str.strip().str.lower()
    "rule 2"
    for g in genes:
        df[g] = pd.to_numeric(df[g], errors="coerce")
    "rule 3"
    before_dedup = len(df)
    nan_counts = df[genes].isna().sum(axis=1)
    df = (
        df.loc[nan_counts.sort_values(kind="stable").index]
        .drop_duplicates(subset=["sample"], keep="first")
        .sort_index()
    )
    duplicates_removed = before_dedup - len(df)
    "Rule 4 "
    cond_invalid_condition = ~df["condition"].isin(CONDITIONS)

    cond_empty_id = df["sample"].fillna("").astype(str).str.strip() == ""
    cond_invalid_condition = ~df["condition"].isin(CONDITIONS)
    cond_negative_gene = (df[genes] < 0).any(axis=1)

    invalid_mask = cond_empty_id | cond_invalid_condition | cond_negative_gene
    invalid_removed = int(invalid_mask.sum())

    df = df[~invalid_mask].copy()

    "Rule 5"
    missing_filled = int(df[genes].isna().sum().sum())
    df[genes] = df[genes].fillna(df[genes].median())
    df = df.reset_index(drop=True)

    log = {
        "rows_in": int(rows_in),
        "rows_out": int(len(df)),
        "duplicates_removed": int(duplicates_removed),
        "invalid_removed": int(invalid_removed),
        "missing_filled": int(missing_filled),
    }
    return df, log


class ExpressionDataset:
    """A validated samples x genes expression table. Instances are never changed after creation.

    The table has the columns sample, condition and at least one gene column. The constructor
    raises ValueError unless: both required columns exist, there is at least one sample and one
    gene column, sample ids are unique and not missing, every condition is control or treated,
    every gene column is numeric with no missing values, scale is one of SCALES, and gene values
    are not negative unless the scale is log2 or zscore. It raises TypeError if table is not a
    DataFrame. The table passed in is copied, never modified.
    """

    def __init__(self, table: pd.DataFrame, *, scale: str = "raw", cleaning_log: dict | None = None):
        if not isinstance(table, pd.DataFrame):
            raise TypeError("parameter must be a pd.DataFrame object. ")

        required_cols = {"sample", "condition"}
        if not required_cols.issubset(table.columns):
            missing = required_cols - set(table.columns)
            raise ValueError(f"Missing required columns: {sorted(missing)}")
        gene_cols = [col for col in table.columns if col not in required_cols]
        if len(table) < 1 or len(gene_cols) < 1:
            raise ValueError("Table must have at least 1 sample and 1 gene column.")

        if table["sample"].isna().any() or not table["sample"].is_unique:
            raise ValueError("Column 'sample' must have no NaN values and be unique.")

        if table["condition"].isna().any() or not set(table["condition"]).issubset(CONDITIONS):
            raise ValueError("Invalid values in 'condition' column.")

        if scale not in SCALES:
            raise ValueError(f"Invalid scale: '{scale}'.")

        gene_data = table[gene_cols]
        for col in gene_cols:
            if not pd.api.types.is_numeric_dtype(gene_data[col]):
                raise ValueError(f"Gene column '{col}' must be numeric.")

        if gene_data.isna().any().any():
            raise ValueError("Gene columns cannot contain missing (NaN) values.")

        if scale not in SIGNED_SCALES and (gene_data < 0).any().any():
            raise ValueError(f"Negative values are not allowed for scale '{scale}'.")
        self._table = table.copy(deep=True)
        self._scale = scale
        self._log = dict(cleaning_log) if cleaning_log is not None else {}

    @classmethod
    def from_raw(cls, raw: pd.DataFrame) -> "ExpressionDataset":
        """Clean a raw table with clean_expression and keep the cleaning log."""
        cleaned, log = clean_expression(raw)
        return cls(cleaned, scale="raw", cleaning_log=log)

    @property
    def table(self) -> pd.DataFrame:
        """A copy of the table, so callers cannot change the dataset by accident."""
        return self._table.copy(deep=True)

    @property
    def samples(self) -> list[str]:
        return [str(s) for s in self.table["sample"].tolist()]

    @property
    def genes(self) -> list[str]:
        return [str(c) for c in self.table.columns if c not in ("sample", "condition")]

    @property
    def scale(self) -> str:
        return self._scale

    @property
    def cleaning_log(self) -> dict:
        return dict(self._log)

    def __len__(self) -> int:
        return len(self._table)

    def __repr__(self) -> str:
        return f"ExpressionDataset(samples={len(self)}, genes={len(self.genes)}, scale='{self._scale}')"

    def matrix(self) -> np.ndarray:
        """Float array with one row per gene and one column per sample (a copy)."""
        return self._table[self.genes].to_numpy(dtype=float).T.copy()

    def _rebuild(self, values: np.ndarray, scale: str) -> "ExpressionDataset":
        table = self.table
        table[self.genes] = values.T
        return ExpressionDataset(table, scale=scale, cleaning_log=self._log)

    def cpm(self) -> "ExpressionDataset":  # humayraa
        """Counts per million, per sample. Needs scale 'raw'; ValueError if a sample total is 0."""
        if self.scale != "raw":
            raise ValueError("CPM conversion needs scale 'raw'")

        counts = self.matrix()
        totals = counts.sum(axis=0)
        if np.any(totals == 0):
            raise ValueError("a sample total is 0")

        cpm_values = counts / totals[np.newaxis, :] * CPM_FACTOR
        return self._rebuild(cpm_values, "cpm")

    def log2(self, pseudocount: float = 1.0) -> "ExpressionDataset":  # humayraa
        """log2(value + pseudocount). Needs scale 'raw' or 'cpm'; pseudocount must be > 0."""
        x = self.matrix()
        if self.scale not in ("raw", "cpm"):
            raise ValueError("log2 conversion needs scale 'raw' or 'cpm'")

        if pseudocount <= 0:
            raise ValueError("pseudocount must be positive")

        log2_values = np.log2(x + pseudocount)
        return self._rebuild(log2_values, "log2")

    def zscore(self) -> "ExpressionDataset":
        """Standardise each gene across samples (population std, ddof=0).

        A gene with zero variance becomes all 0.0. ValueError if already scale 'zscore'.
        """
        if self.scale == "zscore":
            raise ValueError("Dataset is already on zscore scale")

        x = self.matrix()
        mean = x.mean(axis=1, keepdims=True)
        std = x.std(axis=1, ddof=0, keepdims=True)
        std = np.where(std == 0, 1.0, std)

        zscore_values = (x - mean) / std
        return self._rebuild(zscore_values, "zscore")

    def filter_genes(self, min_cpm: float, min_samples: int) -> "ExpressionDataset":  # humayraa
        """
        Keep genes with CPM >= min_cpm in at least min_samples samples (raw counts needed).

        The kept genes keep their original column order and their original (raw) values.

        Raises:
            ValueError: if min_samples is below 1 or above the number of samples, or no gene passes.
        """
        if self.scale != "raw":
            raise ValueError("CPM filtering needs scale 'raw'")

        n_samples = len(self)
        if min_samples < 1 or min_samples > n_samples:
            raise ValueError("min_samples must be between 1 and the number of samples")

        counts = self.matrix()
        totals = counts.sum(axis=0)
        if np.any(totals == 0):
            raise ValueError("a sample total is 0")

        cpm = counts / totals[np.newaxis, :] * CPM_FACTOR
        kept_mask = (cpm >= min_cpm).sum(axis=1) >= min_samples
        kept_genes = [gene for gene, kept in zip(self.genes, kept_mask, strict=True) if kept]

        if not kept_genes:
            raise ValueError("no gene passes the CPM filter")

        table = self.table
        filtered = table[["sample", "condition", *kept_genes]].copy()
        return ExpressionDataset(filtered, scale="raw", cleaning_log=self._log)

    def with_metadata(self, metadata: pd.DataFrame) -> pd.DataFrame:
        """Merge sample metadata onto the table (one row per sample on both sides).

        Extra metadata rows are ignored.

        Raises:
            ValueError: if metadata has no 'sample' column, repeats a sample id, or lacks a
                sample of the dataset.
        """
        if "sample" not in metadata.columns:
            raise ValueError("Metadata must contain a sample column")

        if metadata["sample"].duplicated().any():
            raise ValueError("Metadata contains duplicate sample IDs")

        if not self.table["sample"].isin(metadata["sample"]).all():
            raise ValueError("Metadata is missing required samples")

        return self.table.merge(
            metadata,
            on="sample",
            how="left",
            validate="one_to_one",
        )

    def group_summary(self, by: str = "condition", metadata: pd.DataFrame | None = None) -> pd.DataFrame:
        """Mean, sample standard deviation (ddof=1) and count of every gene per group.

        One row per group (sorted), first column `by`, then <gene>_mean, <gene>_std, <gene>_count.
        If `by` is not a column of the table, metadata is merged first.

        Raises:
            ValueError: if `by` cannot be found.
        """
        table = self.table

        if by not in table.columns:
            if metadata is None:
                raise ValueError(f"Grouping column '{by}' not found")

            table = self.with_metadata(metadata)

        if by not in table.columns:
            raise ValueError(f"Grouping column '{by}' not found")

        summary = table.groupby(by, sort=True)[self.genes].agg(["mean", "std", "count"])

        summary.columns = [f"{gene}_{stat}" for gene, stat in summary.columns]

        return summary.reset_index()

    def rank_genes(self, top_n: int | None = None) -> pd.DataFrame:
        """Rank genes by |Welch t| (treated versus control), largest first, ties by gene name.

        Columns: rank (from 1), gene, mean_treated, mean_control, log2_fold_change, t_stat.
        t = (mean_t - mean_c) / sqrt(var_t / n_t + var_c / n_c) with var using ddof=1; t is 0.0
        when the denominator is 0. log2_fold_change is mean_t - mean_c when scale is 'log2',
        otherwise log2(mean_t / mean_c).

        Raises:
            ValueError: if scale is 'zscore', a group has fewer than 2 samples, top_n < 1,
                or a group mean is not positive when a ratio is needed.
        """
        if self.scale == "zscore":
            raise ValueError("Cannot rank genes on 'zscore' scale.")
        if top_n is not None and top_n < 1:
            raise ValueError("top_n must be at least 1.")

        conditions = self._table["condition"].to_numpy()
        treated_mask = conditions == "treated"
        control_mask = conditions == "control"

        n_t = int(treated_mask.sum())
        n_c = int(control_mask.sum())
        if n_t < 2 or n_c < 2:
            raise ValueError("Both 'treated' and 'control' groups require at least 2 samples.")

        mat = self.matrix()  # shape: (n_genes, n_samples)
        treated_vals = mat[:, treated_mask]
        control_vals = mat[:, control_mask]

        mean_t = treated_vals.mean(axis=1)
        mean_c = control_vals.mean(axis=1)
        var_t = treated_vals.var(axis=1, ddof=1)
        var_c = control_vals.var(axis=1, ddof=1)

        if self.scale == "log2":
            log2_fc = mean_t - mean_c
        else:
            if np.any(mean_t <= 0) or np.any(mean_c <= 0):
                raise ValueError("Group means must be positive when computing log2 fold-change ratio.")
            log2_fc = np.log2(mean_t / mean_c)

        denom = np.sqrt(var_t / n_t + var_c / n_c)
        t_stat = np.zeros_like(mean_t, dtype=float)
        nonzero = denom > 0
        t_stat[nonzero] = (mean_t[nonzero] - mean_c[nonzero]) / denom[nonzero]

        ranking = pd.DataFrame(
            {
                "gene": self.genes,
                "mean_treated": mean_t,
                "mean_control": mean_c,
                "log2_fold_change": log2_fc,
                "t_stat": t_stat,
                "_abs_t": np.abs(t_stat),
            }
        )
        ranking = ranking.sort_values(
            by=["_abs_t", "gene"], ascending=[False, True], kind="mergesort"
        ).reset_index(drop=True)
        ranking = ranking.drop(columns=["_abs_t"])
        ranking.insert(0, "rank", np.arange(1, len(ranking) + 1))

        if top_n is not None:
            ranking = ranking.iloc[:top_n].reset_index(drop=True)

        return ranking

    def to_csv(self, path) -> Path:
        """Write the table to a CSV file (no index column); parent folders are created."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.table.to_csv(path, index=False)
        return path


def counts_to_dataset(counts: pd.DataFrame) -> ExpressionDataset:
    """Turn a genes x samples count table (first column 'gene') into a raw ExpressionDataset.

    The first half of the sample columns are 'control', the second half 'treated'.

    Raises:
        ValueError: if the 'gene' column is missing or a gene name does not start with GENE_PREFIX.
    """
    if "gene" not in counts.columns:
        raise ValueError("Counts table must have a 'gene' column.")

    gene_names = counts["gene"].astype(str)
    if not gene_names.str.startswith(GENE_PREFIX).all():
        raise ValueError(f"All gene names must start with '{GENE_PREFIX}'.")

    sample_cols = counts.columns[1:]
    n_samples = len(sample_cols)
    if n_samples < 2:
        raise ValueError("Counts table must have at least 2 sample columns.")

    half = n_samples // 2
    conditions = ["control"] * half + ["treated"] * (n_samples - half)

    table = pd.DataFrame(
        {
            "sample": sample_cols,
            "condition": conditions,
        }
    )
    for gene, values in zip(gene_names, counts.iloc[:, 1:].values, strict=True):
        table[gene] = values

    return ExpressionDataset(table, scale="raw")


def export_ranking(ranking: pd.DataFrame, path, decimals: int = 4) -> Path:
    """Write a ranking table to CSV: numbers rounded to `decimals`, no index, parents created."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    ranking.round(decimals).to_csv(path, index=False)
    return path


def load_params(path) -> dict:
    """Read the group parameters (data/params.json) into a dict."""
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str] | None = None) -> int:
    """Command line: python src/a2_expression.py DATA_DIR OUT_DIR."""
    args = sys.argv[1:] if argv is None else argv
    if len(args) != CLI_ARGUMENTS:
        print("usage: python src/a2_expression.py data results")
        return 2
    data, out = Path(args[0]), Path(args[1])
    params = load_params(data / "params.json")

    dataset = ExpressionDataset.from_raw(pd.read_csv(data / "expression_raw.csv"))
    dataset.to_csv(out / "cleaned_expression.csv")
    metadata = pd.read_csv(data / "sample_metadata.csv")
    summary = dataset.group_summary("condition")
    summary.round(4).to_csv(out / "group_summary.csv", index=False)
    by_batch = dataset.group_summary("batch", metadata)
    by_batch.round(4).to_csv(out / "group_summary_batch.csv", index=False)
    export_ranking(dataset.rank_genes(params["top_n"]), out / "ranking_expression.csv")

    counts = counts_to_dataset(pd.read_csv(data / "counts_matrix.csv"))
    kept = counts.filter_genes(params["min_cpm"], params["min_samples"])
    logged = kept.cpm().log2(params["pseudocount"])
    export_ranking(logged.rank_genes(params["top_n"]), out / "ranking_counts.csv")
    logged.zscore().to_csv(out / "counts_zscore.csv")

    print("cleaning log:", dataset.cleaning_log)
    print(f"genes kept after the CPM filter: {len(kept.genes)} of {len(counts.genes)}")
    print(dataset)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
