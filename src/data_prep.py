"""
Data loading, cleaning, and feature engineering for the Netflix Content
Intelligence project.

Kept separate from the notebook on purpose: a notebook that imports clean,
tested functions from a `src/` package reads as an engineered project rather
than a top-to-bottom tutorial copy, and it means the same logic can be reused
by a dashboard, a test suite, or a CLI later.
"""

from pathlib import Path
import re
import pandas as pd
import numpy as np

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "netflix_titles.csv"


def load_raw(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the raw netflix_titles.csv file."""
    return pd.read_csv(path)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the raw dataframe.

    Steps:
      - parse date_added into a real datetime + year/month columns
      - split duration into a numeric value + unit (min vs seasons)
      - extract the primary (first-listed) country and primary genre
      - fill light categorical NaNs so groupbys don't silently drop rows
    """
    df = df.copy()

    # --- dates -------------------------------------------------------
    df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
    df["year_added"] = df["date_added"].dt.year
    df["month_added"] = df["date_added"].dt.month
    df["month_name_added"] = df["date_added"].dt.month_name()

    # --- duration ------------------------------------------------------
    def parse_duration(row):
        val = row["duration"]
        if pd.isna(val):
            return pd.Series([np.nan, np.nan])
        match = re.match(r"(\d+)\s*(\w+)", str(val))
        if not match:
            return pd.Series([np.nan, np.nan])
        num, unit = match.groups()
        return pd.Series([int(num), "min" if "min" in unit.lower() else "season"])

    df[["duration_value", "duration_unit"]] = df.apply(parse_duration, axis=1)

    # --- country / genre primary values --------------------------------
    df["country"] = df["country"].fillna("Unknown")
    df["primary_country"] = df["country"].apply(
        lambda x: str(x).split(",")[0].strip() if pd.notna(x) else "Unknown"
    )

    df["listed_in"] = df["listed_in"].fillna("Unknown")
    df["primary_genre"] = df["listed_in"].apply(
        lambda x: str(x).split(",")[0].strip() if pd.notna(x) else "Unknown"
    )

    df["director"] = df["director"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")

    return df


def explode_countries(df: pd.DataFrame) -> pd.DataFrame:
    """One row per (title, country) pair -- needed for country-level stats
    since a title can be a co-production across multiple countries."""
    tmp = df.copy()
    tmp["country"] = tmp["country"].str.split(",")
    tmp = tmp.explode("country")
    tmp["country"] = tmp["country"].str.strip()
    return tmp[tmp["country"].ne("") & tmp["country"].ne("Unknown")]


def explode_genres(df: pd.DataFrame) -> pd.DataFrame:
    """One row per (title, genre) pair."""
    tmp = df.copy()
    tmp["genre"] = tmp["listed_in"].str.split(",")
    tmp = tmp.explode("genre")
    tmp["genre"] = tmp["genre"].str.strip()
    return tmp[tmp["genre"].ne("") & tmp["genre"].ne("Unknown")]


def explode_directors(df: pd.DataFrame) -> pd.DataFrame:
    """One row per (title, director) pair."""
    tmp = df.copy()
    tmp["director_single"] = tmp["director"].str.split(",")
    tmp = tmp.explode("director_single")
    tmp["director_single"] = tmp["director_single"].str.strip()
    return tmp[tmp["director_single"].ne("") & tmp["director_single"].ne("Unknown")]


def load_clean() -> pd.DataFrame:
    """Convenience one-liner used at the top of the notebook."""
    return clean(load_raw())
