import csv
import random
from datetime import date, timedelta
from pathlib import Path


# PROJECT CONFIGURATION

from config import RANDOM_SEED

POPULATION_SIZE = 3000

START_DATE = date(2025, 1, 1)
END_DATE = date(2025, 12, 31)

NUMBER_OF_OUTLIERS = 12


# ACCOUNT CATEGORIES

ACCOUNT_CATEGORIES = [
    "Operating Expenses",
    "Revenue",
    "Inventory",
    "Accounts Payable",
    "Accounts Receivable",
    "Property Plant and Equipment",
    "Professional Fees"
]

CATEGORY_WEIGHTS = [
    25, 20, 15, 12, 12, 8, 8
]


# GENERATE TRANSACTION AMOUNTS

def generate_transaction_amount(rng):

    amount = rng.lognormvariate(6.2, 1.0)

    amount = max(amount, 25)

    return round(amount, 2)


# GENERATE TRANSACTION DATES

def generate_transaction_date(rng):

    number_of_days = (END_DATE - START_DATE).days

    random_days = rng.randint(0, number_of_days)

    return START_DATE + timedelta(days=random_days)


# GENERATE TRANSACTION POPULATION

def generate_population():

    if NUMBER_OF_OUTLIERS > POPULATION_SIZE:
        raise ValueError("Number of outliers cannot exceed population size.")

    rng = random.Random(RANDOM_SEED)

    transactions = []

    for i in range(1, POPULATION_SIZE + 1):

        transaction = {
            "transaction_id": f"TXN{i:06d}",

            "transaction_date": generate_transaction_date(rng),

            "amount": generate_transaction_amount(rng),

            "account_category": rng.choices(
                ACCOUNT_CATEGORIES,
                weights=CATEGORY_WEIGHTS,
                k=1
            )[0]
        }

        transactions.append(transaction)

    # INSERT LARGE OUTLIER TRANSACTIONS

    outlier_indices = rng.sample(
        range(POPULATION_SIZE),
        NUMBER_OF_OUTLIERS
    )

    for index in outlier_indices:

        transactions[index]["amount"] = round(
            rng.uniform(50_000, 250_000),
            2
        )

    return transactions


# EXPORT POPULATION TO CSV

def export_population(transactions):

    OUTPUT_DIR = Path(__file__).resolve().parent / "data"

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "synthetic_population.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "transaction_id",
            "transaction_date",
            "amount",
            "account_category"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for transaction in transactions:

            writer.writerow({
                "transaction_id": transaction["transaction_id"],
                "transaction_date": transaction["transaction_date"].isoformat(),
                "amount": f'{transaction["amount"]:.2f}',
                "account_category": transaction["account_category"]
            })

    print(f"Population exported successfully: {output_file}")


# DISPLAY POPULATION SUMMARY

def display_summary(transactions):

    total_value = sum(
        transaction["amount"]
        for transaction in transactions
    )

    amounts = [
        transaction["amount"]
        for transaction in transactions
    ]

    average_transaction = total_value / len(transactions)

    largest_transaction = max(amounts)

    print("\n========== POPULATION SUMMARY ==========")

    print(f"Number of transactions: {len(transactions):,}")

    print(f"Total population value: AED {total_value:,.2f}")

    print(f"Average transaction: AED {average_transaction:,.2f}")

    print(f"Largest transaction: AED {largest_transaction:,.2f}")

    print("=========================================")


# MAIN EXECUTION

if __name__ == "__main__":

    population = generate_population()

    export_population(population)

    display_summary(population)