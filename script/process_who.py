from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT_DIR / "data" / "raw" / "WHO"
PROCESSED_DIR = ROOT_DIR / "data" / "processed" / "WHO"

FILES = {
    "daily": "WHO-COVID-19-global-daily-data.csv",
    "weekly": "WHO-COVID-19-global-data.csv",
    "latest": "WHO-COVID-19-global-table-data.csv",
}


def load_data():
    datasets = {}

    for name, filename in FILES.items():
        datasets[name] = pd.read_csv(RAW_DIR / filename)

    return datasets


def inspect_data(datasets):
    for name, df in datasets.items():
        print(f"\n{'=' * 60}")
        print(name.upper())
        print(f"{'=' * 60}")

        print("\nShape:")
        print(df.shape)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData Types:")
        print(df.dtypes)

        print("\nMissing Values:")
        print(df.isna().sum())

        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        print("\nSample Data:")
        print(df.head())


def main():
    datasets = load_data()
    inspect_data(datasets)


if __name__ == "__main__":
    main()