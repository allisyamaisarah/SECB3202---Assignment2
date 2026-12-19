import pandas as pd
import pytest

from a2_expression import ExpressionDataset, export_ranking, gene_columns, counts_to_dataset, clean_expression


def test_metadata_merge_and_validation():
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2"],
            "condition": ["control", "treated"],
            "gene_A": [2.0, 4.0],
        }
    )
    dataset = ExpressionDataset(table)

    metadata = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3"],
            "batch": ["B1", "B2", "B3"],
        }
    )

    merged = dataset.with_metadata(metadata)

    assert merged["sample"].tolist() == ["S1", "S2"]
    assert merged["batch"].tolist() == ["B1", "B2"]
    assert "batch" not in dataset.table.columns

    with pytest.raises(ValueError):
        dataset.with_metadata(metadata.drop(columns="sample"))

    with pytest.raises(ValueError):
        dataset.with_metadata(pd.concat([metadata, metadata]))

    with pytest.raises(ValueError):
        dataset.with_metadata(metadata.iloc[:1])


def test_group_summary_statistics():
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_A": [2.0, 4.0, 6.0, 8.0],
        }
    )
    dataset = ExpressionDataset(table)

    summary = dataset.group_summary()

    assert summary.columns.tolist() == [
        "condition",
        "gene_A_mean",
        "gene_A_std",
        "gene_A_count",
    ]
    assert summary["condition"].tolist() == ["control", "treated"]
    assert summary["gene_A_mean"].tolist() == [3.0, 7.0]
    assert summary["gene_A_std"].tolist() == pytest.approx([2**0.5, 2**0.5])
    assert summary["gene_A_count"].tolist() == [2, 2]

    metadata = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "batch": ["B1", "B2", "B1", "B2"],
        }
    )

    by_batch = dataset.group_summary("batch", metadata)

    assert by_batch["batch"].tolist() == ["B1", "B2"]
    assert by_batch["gene_A_mean"].tolist() == [4.0, 6.0]

    with pytest.raises(ValueError):
        dataset.group_summary("unknown")


def test_csv_exports(tmp_path):
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2"],
            "condition": ["control", "treated"],
            "gene_A": [1.23456, 4.56789],
        }
    )
    dataset = ExpressionDataset(table)

    # Test dataset export
    csv_path = tmp_path / "results" / "expression.csv"

    assert dataset.to_csv(csv_path) == csv_path
    assert csv_path.exists()

    exported = pd.read_csv(csv_path)
    pd.testing.assert_frame_equal(exported, table)

    # Test ranking export with rounding
    ranking = pd.DataFrame(
        {
            "gene": ["gene_A", "gene_B"],
            "t_stat": [1.23456, -2.34567],
        }
    )

    ranking_path = tmp_path / "rankings" / "ranking.csv"

    assert export_ranking(ranking, ranking_path) == ranking_path
    assert ranking_path.exists()

    exported_ranking = pd.read_csv(ranking_path)

    assert exported_ranking.columns.tolist() == ["gene", "t_stat"]
    assert exported_ranking["t_stat"].tolist() == [1.2346, -2.3457]
    assert ranking["t_stat"].tolist() == [1.23456, -2.34567]


def test_rank_genes_hand_calculation():
    # gene_A: control [2, 4] (mean=3, var=2), treated [6, 10] (mean=8, var=8)
    # log2FC = log2(8/3) = 1.4150, t = (8-3)/sqrt(8/2 + 2/2) = sqrt(5) = 2.2361
    # gene_B: constant 5 -> t = 0.0
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_B": [5.0, 5.0, 5.0, 5.0],
            "gene_A": [2.0, 4.0, 6.0, 10.0],
        }
    )
    dataset = ExpressionDataset(table, scale="raw")

    res = dataset.rank_genes()

    assert res.columns.tolist() == [
        "rank",
        "gene",
        "mean_treated",
        "mean_control",
        "log2_fold_change",
        "t_stat",
    ]
    assert res["rank"].tolist() == [1, 2]
    assert res["gene"].tolist() == ["gene_A", "gene_B"]
    assert res["mean_treated"].tolist() == [8.0, 5.0]
    assert res["mean_control"].tolist() == [3.0, 5.0]
    assert res["log2_fold_change"].tolist() == pytest.approx([1.4150375, 0.0])
    assert res["t_stat"].tolist() == pytest.approx([5**0.5, 0.0])


def test_rank_genes_log2_and_errors():
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_Z": [1.0, 3.0, 3.0, 5.0],
            "gene_A": [1.0, 3.0, 3.0, 5.0],
        }
    )
    ds_log2 = ExpressionDataset(table, scale="log2")

    res = ds_log2.rank_genes(top_n=2)
    assert res["gene"].tolist() == ["gene_A", "gene_Z"]
    assert res["log2_fold_change"].tolist() == [2.0, 2.0]

    with pytest.raises(ValueError):
        ds_log2.rank_genes(top_n=0)

    with pytest.raises(ValueError):
        ExpressionDataset(table, scale="zscore").rank_genes()


def test_clean_expression_and_input_not_modified():
    raw = pd.DataFrame(
        {
            "sample": [" s1 ", "S1", " s2 ", " s3 ", " s4 "],
            "condition": [" Treated ", "treated", "CONTROL", "bad_cond", "control "],
            "gene_A": ["10", "10", "NA", "5", "20"],
            "gene_B": ["NA", "30", "15", "5", "-1"],
        }
    )
    raw_copy = raw.copy(deep=True)

    assert gene_columns(raw) == ["gene_A", "gene_B"]
    cleaned, log = clean_expression(raw)
    pd.testing.assert_frame_equal(raw, raw_copy)

    assert cleaned["sample"].tolist() == ["S1", "S2"]
    assert cleaned["condition"].tolist() == ["treated", "control"]
    assert cleaned["gene_A"].tolist() == [10.0, 10.0]
    assert cleaned["gene_B"].tolist() == [30.0, 15.0]

    assert log == {
        "rows_in": 5,
        "rows_out": 2,
        "duplicates_removed": 1,
        "invalid_removed": 2,
        "missing_filled": 1,
    }


def test_expression_dataset_validation_and_immutability():
    valid = pd.DataFrame(
        {
            "sample": ["S1", "S2"],
            "condition": ["control", "treated"],
            "gene_A": [1.0, 2.0],
        }
    )
    ds = ExpressionDataset(valid, scale="raw")

    # mutating original dataframe
    valid.loc[0, "gene_A"] = 999.0
    t = ds.table
    t.loc[0, "gene_A"] = 888.0
    assert ds.table["gene_A"].tolist() == [1.0, 2.0]

    # non dataframe
    with pytest.raises(TypeError):
        ExpressionDataset([1, 2, 3])

    # missing columns
    with pytest.raises(ValueError):
        ExpressionDataset(valid.drop(columns="condition"))

    # duplicate samples
    dup = pd.concat([valid, valid.iloc[[0]]], ignore_index=True)
    with pytest.raises(ValueError):
        ExpressionDataset(dup)

    # invalid condition
    bad_cond = valid.copy()
    bad_cond.loc[0, "condition"] = "other"
    with pytest.raises(ValueError):
        ExpressionDataset(bad_cond)

    # negative values in raw scale
    neg = valid.copy()
    neg.loc[0, "gene_A"] = -5.0
    with pytest.raises(ValueError):
        ExpressionDataset(neg, scale="raw")

    # allowed on log2 / zscore
    assert ExpressionDataset(neg, scale="log2").scale == "log2"


def test_counts_to_dataset_and_filter_genes():
    counts = pd.DataFrame(
        {
            "gene": ["gene_1", "gene_2"],
            "S01": [10, 0],
            "S02": [20, 0],
            "S03": [30, 0],
            "S04": [40, 0],
        }
    )
    ds = counts_to_dataset(counts)
    assert ds.scale == "raw"
    assert ds.samples == ["S01", "S02", "S03", "S04"]
    assert ds.table["condition"].tolist() == ["control", "control", "treated", "treated"]

    kept = ds.filter_genes(min_cpm=500_000, min_samples=2)
    assert kept.genes == ["gene_1"]
    assert kept.scale == "raw"

    with pytest.raises(ValueError):
        ds.filter_genes(min_cpm=100, min_samples=0)
    with pytest.raises(ValueError):
        ds.filter_genes(min_cpm=100, min_samples=10)


def test_zscore_zero_variance_and_scale():
    table = pd.DataFrame(
        {
            "sample": ["S1", "S2", "S3", "S4"],
            "condition": ["control", "control", "treated", "treated"],
            "gene_A": [1.0, 2.0, 3.0, 4.0],
            "gene_B": [5.0, 5.0, 5.0, 5.0],
        }
    )

    dataset = ExpressionDataset(table)
    scaled = dataset.zscore()

    assert scaled.scale == "zscore"
    assert scaled.table["gene_A"].mean() == pytest.approx(0.0)
    assert scaled.table["gene_A"].std(ddof=0) == pytest.approx(1.0)
    assert scaled.table["gene_B"].tolist() == [0.0, 0.0, 0.0, 0.0]

    pd.testing.assert_frame_equal(dataset.table, table)

    with pytest.raises(ValueError):
        scaled.zscore()
