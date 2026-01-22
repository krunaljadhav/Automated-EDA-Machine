# ===============================
# IMPORTANT: Use non-GUI backend
# ===============================
import matplotlib
matplotlib.use("Agg")

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os


def run_eda(filepath):
    # ===============================
    # READ DATA
    # ===============================
    df = pd.read_csv(filepath)

    results = {}

    # ===============================
    # BASIC INFO
    # ===============================
    results["shape"] = df.shape
    results["columns"] = list(df.columns)
    results["dtypes"] = df.dtypes.astype(str).to_dict()
    results["missing"] = df.isnull().sum().to_dict()
    results["describe"] = df.describe(include="all").to_html()

    # ===============================
    # COLUMN TYPES COUNT (FIXES JINJA ERROR)
    # ===============================
    results["column_types"] = {
        "numerical": int(df.select_dtypes(include=["int64", "float64"]).shape[1]),
        "categorical": int(df.select_dtypes(include=["object", "category"]).shape[1]),
        "datetime": int(df.select_dtypes(include=["datetime64"]).shape[1]),
        "boolean": int(df.select_dtypes(include=["bool"]).shape[1]),
    }

    # ===============================
    # MISSING VALUE STATS
    # ===============================
    total_cells = df.shape[0] * df.shape[1]
    total_missing = int(df.isnull().sum().sum())

    results["total_missing"] = total_missing
    results["missing_pct"] = round((total_missing / total_cells) * 100, 2) if total_cells > 0 else 0

    # ===============================
    # COLUMN DETAILS (FOR TABLE)
    # ===============================
    column_details = {}
    for col in df.columns:
        missing = int(df[col].isnull().sum())
        missing_pct = round((missing / len(df)) * 100, 2) if len(df) > 0 else 0

        if pd.api.types.is_numeric_dtype(df[col]):
            col_type = "numerical"
        elif pd.api.types.is_datetime64_any_dtype(df[col]):
            col_type = "datetime"
        elif pd.api.types.is_bool_dtype(df[col]):
            col_type = "boolean"
        else:
            col_type = "categorical"

        column_details[col] = {
            "type": col_type,
            "unique": int(df[col].nunique(dropna=True)),
            "missing": missing,
            "missing_pct": missing_pct
        }

    results["column_details"] = column_details

    # ===============================
    # PREPARE PLOTS
    # ===============================
    plot_dir = "static/plots"
    os.makedirs(plot_dir, exist_ok=True)

    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns

    plots = []

    # ===============================
    # HISTOGRAMS
    # ===============================
    for col in numeric_cols:
        plt.figure(figsize=(6, 4))
        sns.histplot(df[col].dropna(), kde=True)
        plt.title(f"Histogram - {col}")
        plt.tight_layout()

        path = f"{plot_dir}/{col}_hist.png"
        plt.savefig(path)
        plt.close("all")

        plots.append({"path": path, "type": "histogram"})

    # ===============================
    # BOXPLOTS
    # ===============================
    for col in numeric_cols:
        plt.figure(figsize=(6, 4))
        sns.boxplot(x=df[col].dropna())
        plt.title(f"Boxplot - {col}")
        plt.tight_layout()

        path = f"{plot_dir}/{col}_box.png"
        plt.savefig(path)
        plt.close("all")

        plots.append({"path": path, "type": "boxplot"})

    # ===============================
    # COUNTPLOTS (TOP 10 + FUTURE SAFE)
    # ===============================
    for col in categorical_cols:
        top_values = df[col].value_counts().head(10)

        plt.figure(figsize=(6, 4))
        sns.barplot(
            x=top_values.values,
            y=top_values.index,
            hue=top_values.index,
            palette="Blues_r",
            legend=False
        )
        plt.title(f"Top 10 Categories - {col}")
        plt.xlabel("Count")
        plt.ylabel(col)
        plt.tight_layout()

        path = f"{plot_dir}/{col}_count.png"
        plt.savefig(path)
        plt.close("all")

        plots.append({"path": path, "type": "countplot"})

    # ===============================
    # CORRELATION HEATMAP
    # ===============================
    if len(numeric_cols) > 1:
        plt.figure(figsize=(10, 6))
        sns.heatmap(
            df[numeric_cols].corr(),
            annot=True,
            cmap="coolwarm",
            fmt=".2f"
        )
        plt.title("Correlation Heatmap")
        plt.tight_layout()

        path = f"{plot_dir}/correlation.png"
        plt.savefig(path)
        plt.close("all")

        plots.append({"path": path, "type": "correlation"})

    results["plots"] = plots

    return results
