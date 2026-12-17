import pandas as pd
import pytest

from a2_expression import ExpressionDataset, export_ranking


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
