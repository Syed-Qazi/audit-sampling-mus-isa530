from mus_sampling import (
    load_population,
    perform_mus_sampling,
    export_mus_sample
)

from random_sampling import (
    perform_random_sampling,
    export_random_sample
)
from sample_size import calculate_sample_size


TOLERABLE_MISSTATEMENT = 100_000
CONFIDENCE_LEVEL = 0.95


def main():
    transactions = load_population()

    population_value = sum(
        transaction["amount"] for transaction in transactions
    )
    sample_size = calculate_sample_size(
    population_value,
    TOLERABLE_MISSTATEMENT,
    CONFIDENCE_LEVEL
)

    print(f"\nCalculated sample size: {sample_size}")
    mus_sample = perform_mus_sampling(
        transactions,
        sample_size
    )

    random_sample = perform_random_sampling(
        transactions,
        sample_size
    )

    export_mus_sample(mus_sample)
    export_random_sample(random_sample)

    mus_selected_value = sum(
        transaction["amount"] for transaction in mus_sample
    )

    random_selected_value = sum(
        transaction["amount"] for transaction in random_sample
    )
    mus_coverage = (mus_selected_value / population_value) * 100

    random_coverage = (
        random_selected_value / population_value
    ) * 100
    print("\n========== SAMPLING COMPARISON ==========")
    print(f"Population transactions: {len(transactions):,}")
    print(f"Population value: AED {population_value:,.2f}")
    print(f"Calculated sample size: {sample_size}")

    print("\nMUS SAMPLING")
    print(f"Unique transactions: {len(mus_sample)}")
    print(f"Selected value: AED {mus_selected_value:,.2f}")
    print(f"Gross value coverage: {mus_coverage:.2f}%")

    print("\nRANDOM SAMPLING")
    print(f"Unique transactions: {len(random_sample)}")
    print(f"Selected value: AED {random_selected_value:,.2f}")
    print(f"Gross value coverage: {random_coverage:.2f}%")

    print("========================================")
if __name__ == "__main__":
    main()  