import csv
from pathlib import Path


def load_population():
    file_path = (
        Path(__file__).resolve().parent
        / "data"
        / "synthetic_population.csv"
    )

    transactions = []

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            transactions.append(row)

    return transactions