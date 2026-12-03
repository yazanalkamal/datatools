import pandas as pd

def profile(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "type": df.dtypes,
        "null_%": (df.isna().mean() * 100).round(1),
        "distinct": df.nunique(),
        "min": df.min(numeric_only=True),
        "max": df.max(numeric_only=True),
        "mean": df.mean(numeric_only=True),
        "std": df.std(numeric_only=True),
        "median": df.median(numeric_only=True),
        "mode": df.mode(numeric_only=True).iloc[0] if not df.mode(numeric_only=True).empty else None,
        "count": df.count(),
        "example": df.iloc[0],
    })