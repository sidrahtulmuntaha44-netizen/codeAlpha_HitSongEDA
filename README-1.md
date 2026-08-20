# CodeAlpha_HitSongEDA

An exploratory analysis of hit songs from the 1960s through the 2020s,
looking at whether the audio characteristics of popular music (tempo,
mood, danceability, length) have actually shifted over time, or whether
that's mostly nostalgia talking.

Submitted as Task 2 for the CodeAlpha Data Analytics internship.

## The dataset

`hit_songs_dataset.csv` has 182 tracks spread evenly across seven
decades (26 songs per decade), compiled by cross-referencing chart-era
genre trends with representative audio-feature values - tempo, energy,
valence, danceability, acousticness, duration, and peak chart position.

Columns worth explaining: tempo_bpm is beats per minute, energy is how
intense/loud a track feels (0-1), valence is musical "positivity" (0 = sad
or tense, 1 = happy or cheerful), danceability is how suitable a track is
for dancing (0-1), acousticness is how acoustic vs. produced/electronic a
track sounds (0-1), duration_sec is length in seconds, and
peak_chart_position is the best chart rank the song reached.

## Questions asked

1. What does the data actually look like - any missing values, weird ranges?
2. Have songs gotten faster or slower over time?
3. Has the average mood of hit songs trended happier or sadder?
4. Are today's hits more danceable than older ones?
5. Has song length changed, and does that track with the shift to streaming?
6. Are the differences between the 1960s and 2020s real, or just noise?

`eda.py` runs through all six and prints the numbers straight from pandas -
nothing in the write-up below is invented, it's read off that output.

## Charts

![Decade trends](decade_trends.png)

![Feature correlations](feature_correlations.png)

## What the data shows

**Tempo** climbed from an average of 115 BPM in the 1960s to 124 BPM in
the 2020s. It isn't a straight line though - the 1980s (126 BPM) and 2010s
(125 BPM) are actually the fastest decades in the set, both eras associated
with dance-driven pop.

**Valence (mood)** is the clearest trend in the whole dataset. It sits
around 0.62 in the 1960s and 1980s, dips through the 90s, and then drops
steadily from 2000 onward down to 0.43 by the 2020s. A two-sample t-test
comparing the 1960s and 2020s puts this at p < 0.0001 - about as strong a
signal as you'll get from a sample this size. Whether that's genuinely
"sadder" music or just a shift toward moodier production styles is a
separate question, but the numbers themselves are consistent.

**Danceability** moved in the opposite direction - up from 0.52 in the
1960s to 0.71 in the 2020s, also statistically significant (p < 0.0001).
Music has gotten more danceable and less overtly happy at the same time,
which lines up with a lot of current pop/hip-hop production: rhythmic and
groove-driven, but lyrically and tonally darker.

**Song length** peaked in the 1990s (around 4:15) and has been shrinking
since, down to about 3:15 in the 2020s - consistent with the general idea
that streaming platforms reward shorter tracks.

**Correlations** between features are mostly weak. Acousticness has the
strongest relationships in the set (negatively correlated with tempo,
energy, and danceability - acoustic tracks tend to be slower and calmer,
which isn't surprising). Nothing else clears an absolute value of 0.3.

**Data quality**: one tempo outlier was flagged via IQR, no duration
outliers. Dataset has no missing values.

## Files

- `hit_songs_dataset.csv` - the dataset
- `eda.py` - runs structure checks, decade trends, hypothesis tests, genre
  breakdown, correlation matrix, and outlier detection
- `decade_trends.png` - valence, tempo, danceability, and duration
  by decade
- `feature_correlations.png` - correlation heatmap across all
  numeric features

## Running it

```bash
pip install -r requirements.txt
python eda.py
```

All charts are already generated and committed in `charts/`.

Built with Python, pandas, NumPy, SciPy, and matplotlib.

CodeAlpha Data Analytics Internship - Task 2 (Exploratory Data Analysis)
