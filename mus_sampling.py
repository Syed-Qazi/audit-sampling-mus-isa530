import csv
import random
from pathlib import Path

from config import RANDOM_SEED
from population_loader import load_population


def perform_mus_sampling(transactions, sample_size):
    total_population_value = sum(
        transaction["amount"] for transaction in transactions
    )

    sampling_interval = total_population_value / sample_size
    rng = random.Random(RANDOM_SEED)

    random_start = rng.uniform(0, sampling_interval)
    selected_transactions = {}
    cumulative_value = 0
    selection_point = random_start

    for transaction in transactions:
        transaction_start = cumulative_value
        transaction_end = cumulative_value + transaction["amount"]

        while selection_point < transaction_end:
            if selection_point >= transaction_start:
                transaction_id = transaction["transaction_id"]

                if transaction_id not in selected_transactions:
                    selected_transactions[transaction_id] = {
                        **transaction,
                        "selection_count": 0,
                        "certainty_item": (
                            transaction["amount"] >= sampling_interval
                        )
                    }

                selected_transactions[transaction_id]["selection_count"] += 1

            selection_point += sampling_interval

        cumulative_value = transaction_end

    return list(selected_transactions.values())
def export_mus_sample(selected_transactions):
    output_folder = Path(__file__).resolve().parent / "data"
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "mus_sample.csv"

    fieldnames = [
        "transaction_id",
        "transaction_date",
        "amount",
        "account_category",
        "selection_count",
        "certainty_item"
    ]

    with open(output_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(selected_transactions)

    print(f"\nMUS sample exported to: {output_file}")
def display_mus_summary(transactions, selected_transactions):
    total_population_value = sum(
        transaction["amount"] for transaction in transactions
    )

    selected_value = sum(
        transaction["amount"] for transaction in selected_transactions
    )

    certainty_count = sum(
        transaction["certainty_item"]
        for transaction in selected_transactions
    )

    print("\n========== MUS SAMPLING SUMMARY ==========")
    print(f"Population transactions: {len(transactions):,}")
    print(f"Population value: AED {total_population_value:,.2f}")
    print(f"Unique transactions selected: {len(selected_transactions):,}")
    print(f"Certainty items selected: {certainty_count:,}")
    print(f"Selected transaction value: AED {selected_value:,.2f}")
    print(f"Population value coverage: {selected_value / total_population_value:.2%}")
    print("==========================================")
if __name__ == "__main__":
    transactions = load_population()

    selected_transactions = perform_mus_sampling(
    transactions,
    sample_size=124
)

    export_mus_sample(selected_transactions)
    display_mus_summary(transactions, selected_transactions)