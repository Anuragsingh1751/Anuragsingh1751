def profile_dataframe(df):
    """Return a deterministic, JSON-serializable profile of a pandas DataFrame."""
    missing_by_column = []
    column_details = []

    for column in df.columns:
        missing_count = int(df[column].isna().sum())
        missing_by_column.append({
            "column": str(column),
            "missing_count": missing_count,
            "missing_percent": round((missing_count / max(len(df), 1)) * 100, 2),
        })
        column_details.append({
            "column": str(column),
            "data_type": str(df[column].dtype),
            "non_null_count": int(df[column].notna().sum()),
            "unique_values": int(df[column].nunique(dropna=True)),
        })

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum()),
        "missing_by_column": missing_by_column,
        "column_details": column_details,
    }
