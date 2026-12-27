from pathlib import Path
import requests

BASE_URL = (
    "https://srhdpeuwpubsa.blob.core.windows.net/whdh/COVID/"
)

FILES = [
    "WHO-COVID-19-global-daily-data.csv",
    "WHO-COVID-19-global-data.csv",
    "WHO-COVID-19-global-table-data.csv",
]

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data" / "raw" / "WHO"


def download_data():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for filename in FILES:
        url = BASE_URL + filename

        print(f"Downloading {filename}...")

        response = requests.get(url, timeout=120)
        response.raise_for_status()

        file_path = DATA_DIR / filename
        file_path.write_bytes(response.content)

        print(f"Downloaded: {filename}")


if __name__ == "__main__":
    download_data()