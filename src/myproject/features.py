from __future__ import annotations

import pandas as pd


def make_features(df: pd.DataFrame) -> pd.DataFrame:
    """Return input dataframe unchanged."""
    return df