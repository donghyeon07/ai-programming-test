from pathlib import Path

import pandas as pd

from analysis import 정제, 반별평균


DATA_DIR = Path(__file__).parent
SCORES_DF = pd.read_csv(DATA_DIR / "scores_2026.csv", encoding="utf-8")
MINI_DF = pd.read_csv(DATA_DIR / "mini.csv", encoding="utf-8")

CLEAN_SCORES_DF = 정제(SCORES_DF)
CLEAN_MINI_DF = 정제(MINI_DF)


def test_scores_2026_has_100_clean_rows():
    assert len(CLEAN_SCORES_DF) == 100


def test_cleaned_classes_are_1반_and_2반():
    assert set(CLEAN_SCORES_DF["반"]) == {"1반", "2반"}


def test_grouped_score_sum_matches_total():
    grouped_score_sum = CLEAN_SCORES_DF.groupby("반")["점수"].sum().sum()
    assert grouped_score_sum == CLEAN_SCORES_DF["점수"].sum()


def test_mini_first_class_average_is_80():
    assert 반별평균(CLEAN_MINI_DF)["1반"] == 80.0
