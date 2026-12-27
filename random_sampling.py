import csv
import random
from pathlib import Path


from config import RANDOM_SEED
from population_loader import load_population


# PERFORM RANDOM SAMPLING

def perform_random_sampling(transactions, sample_size):

    if sample_size <= 0:
        raise ValueError("Sample size must be positive.")

    if sample_size > len(transactions):
        raise ValueError("Sample size cannot exceed population size.")

    rng = random.Random(RANDOM_SEED)

    selected_transactions = rng.sample(
        transactions,
        sample_size
    )

    return selected_transactions


# EXPORT RANDOM SAMPLE TO CSV

def export_random_sample(selected_transactions):

    output_folder = Path(__file__).resolve().parent / "data"

    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "random_sample.csv"

    fieldnames = [
        "transaction_id",
        "transaction_date",
        "amount",
        "account_category"
    ]

    with open(output_file, mode="w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(selected_transactions)

    print(f"\nRandom sample exported to: {output_file}")


# DISPLAY RANDOM SAMPLING SUMMARY

def display_random_summary(transactions, selected_transactions):

    total_population_value = sum(
        transaction["amount"] for transaction in transactions
    )

    selected_value = sum(
        transaction["amount"] for transaction in selected_transactions
    )

    print("\n========== RANDOM SAMPLING SUMMARY ==========")

    print(f"Population transactions: {len(transactions):,}")

    print(f"Population value: AED {total_population_value:,.2f}")

    print(f"Transactions selected: {len(selected_transactions):,}")

    print(f"Selected transaction value: AED {selected_value:,.2f}")

    print(f"Gross value coverage: {selected_value / total_population_value:.2%}")

    print("=============================================")


# MAIN EXECUTION

if __name__ == "__main__":

    transactions = load_population()

    selected_transactions = perform_random_sampling(
        transactions,
        sample_size=124
    )

    export_random_sample(selected_transactions)

    display_random_summary(transactions, selected_transactions)