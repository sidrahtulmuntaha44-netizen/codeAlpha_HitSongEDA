# Exploratory Data Analysis on decades of hit songs.
#
# Questions this script tries to answer before touching any charts:
#   1. What does the dataset actually look like - types, missing values, ranges?
#   2. Have songs gotten faster (tempo) or slower over the decades?
#   3. Has the average "mood" (valence) of hit songs trended up or down?
#   4. Are today's hits more danceable than older ones?
#   5. Has average song length changed, and does that line up with the
#      streaming era starting around 2010?
#   6. Is there a real, statistically meaningful difference between the
#      earliest and latest decades, or is it just noise?
#
# Usage: python eda.py

import pandas as pd
import numpy as np
from scipy import stats

DATA_PATH = "hit_songs_dataset.csv"


def structure_check(df):
    print("=" * 70)
    print("1. STRUCTURE CHECK")
    print("=" * 70)
    print(f"Rows: {len(df)}   Columns: {len(df.columns)}")
    print()
    print(df.dtypes)
    print()
    print("Missing values per column:")
    print(df.isnull().sum())
    print()
    print("Songs per decade:")
    print(df.groupby("decade")["song_id"].count())
    print()


def decade_trends(df):
    print("=" * 70)
    print("2. DECADE-LEVEL TRENDS")
    print("=" * 70)
    trend = df.groupby("decade")[
        ["tempo_bpm", "energy", "valence", "danceability", "duration_sec", "acousticness"]
    ].mean().round(3)
    print(trend)
    print()
    return trend


def hypothesis_tests(df):
    print("=" * 70)
    print("3. HYPOTHESIS TESTS: 1960s vs 2020s")
    print("=" * 70)

    old = df[df["decade"] == 1960]
    new = df[df["decade"] == 2020]

    for col in ["tempo_bpm", "valence", "danceability", "duration_sec"]:
        t_stat, p_val = stats.ttest_ind(old[col], new[col], equal_var=False)
        direction = "higher in 2020s" if new[col].mean() > old[col].mean() else "higher in 1960s"
        sig = "statistically significant (p < 0.05)" if p_val < 0.05 else "not statistically significant"
        print(f"{col:16s} 1960s mean = {old[col].mean():7.2f}   2020s mean = {new[col].mean():7.2f}   "
              f"{direction:16s}   p = {p_val:.4f}  -> {sig}")
    print()


def genre_breakdown(df):
    print("=" * 70)
    print("4. GENRE MIX BY DECADE")
    print("=" * 70)
    mix = pd.crosstab(df["decade"], df["genre"], normalize="index").round(3) * 100
    print(mix.round(1))
    print()
    return mix


def correlations(df):
    print("=" * 70)
    print("5. CORRELATIONS BETWEEN AUDIO FEATURES")
    print("=" * 70)
    numeric_cols = ["tempo_bpm", "energy", "valence", "danceability", "acousticness", "duration_sec"]
    corr = df[numeric_cols].corr().round(2)
    print(corr)
    print()
    return corr


def outliers(df):
    print("=" * 70)
    print("6. POTENTIAL OUTLIERS / DATA ISSUES")
    print("=" * 70)
    for col in ["tempo_bpm", "duration_sec"]:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        flagged = df[(df[col] < low) | (df[col] > high)]
        print(f"{col}: {len(flagged)} rows outside [{low:.1f}, {high:.1f}]")
    print()


if __name__ == "__main__":
    df = pd.read_csv(DATA_PATH)
    structure_check(df)
    decade_trends(df)
    hypothesis_tests(df)
    genre_breakdown(df)
    correlations(df)
    outliers(df)
