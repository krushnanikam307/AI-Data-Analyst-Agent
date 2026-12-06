import pandas as pd

def load_dataset(file):
    name = getattr(file, "name", "").lower()
    if name.endswith(".csv"):
        return pd.read_csv(file)
    if name.endswith((".xlsx", ".xls")):
        return pd.read_excel(file)
    raise ValueError("Unsupported file type. Please upload CSV or Excel.")

def get_overview(df):
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
    }

def get_column_summary(df):
    summary = pd.DataFrame({
        "Column": df.columns,
        "Data type": [str(df[c].dtype) for c in df.columns],
        "Missing values": [int(df[c].isna().sum()) for c in df.columns],
        "Unique values": [int(df[c].nunique(dropna=True)) for c in df.columns],
    })
    return summary

def answer_data_question(df, question):
    """Simple local analysis fallback; does not execute arbitrary user code."""
    q = question.lower()
    numeric = list(df.select_dtypes(include="number").columns)

    if any(word in q for word in ["missing", "null", "empty"]):
        missing = df.isna().sum()
        missing = missing[missing > 0]
        return "Missing values by column:\n" + (missing.to_string() if len(missing) else "No missing values found.")

    if "duplicate" in q:
        return f"The dataset contains {int(df.duplicated().sum())} duplicate rows."

    if any(word in q for word in ["average", "mean"]):
        if numeric:
            return "Average values:\n" + df[numeric].mean(numeric_only=True).round(2).to_string()
        return "There are no numeric columns to calculate an average."

    if any(word in q for word in ["maximum", "highest", "largest", "max"]):
        if numeric:
            return "Maximum values:\n" + df[numeric].max(numeric_only=True).to_string()
        return "There are no numeric columns."

    if any(word in q for word in ["minimum", "lowest", "smallest", "min"]):
        if numeric:
            return "Minimum values:\n" + df[numeric].min(numeric_only=True).to_string()
        return "There are no numeric columns."

    if any(word in q for word in ["total", "sum"]):
        if numeric:
            return "Column totals:\n" + df[numeric].sum(numeric_only=True).round(2).to_string()
        return "There are no numeric columns to total."

    if any(word in q for word in ["describe", "summary", "overview", "dataset"]):
        return (
            f"Rows: {len(df)}\nColumns: {len(df.columns)}\n"
            f"Missing cells: {int(df.isna().sum().sum())}\n"
            f"Duplicate rows: {int(df.duplicated().sum())}\n\n"
            f"Numeric summary:\n{df.describe().round(2).to_string() if numeric else 'No numeric columns.'}"
        )

    return (
        "I can currently calculate totals, averages, minimums, maximums, missing values, "
        "duplicates, and dataset summaries. For more flexible questions, configure Gemini AI "
        "by following README.md."
    )
