import math

CONFIDENCE_FACTORS = {
    0.90: 2.31,
    0.95: 3.00,
    0.99: 4.61
}


def calculate_sample_size(
    population_value,
    tolerable_misstatement,
    confidence_level
):
    if population_value <= 0:
        raise ValueError("Population value must be positive.")

    if tolerable_misstatement <= 0:
        raise ValueError("Tolerable misstatement must be positive.")

    if confidence_level not in CONFIDENCE_FACTORS:
        raise ValueError("Confidence level must be 90%, 95%, or 99%.")

    confidence_factor = CONFIDENCE_FACTORS[confidence_level]

    sample_size = math.ceil(
        (population_value * confidence_factor)
        / tolerable_misstatement
    )

    return sample_size
def display_sample_size(
    population_value,
    tolerable_misstatement,
    confidence_level
):
    sample_size = calculate_sample_size(
        population_value,
        tolerable_misstatement,
        confidence_level
    )

    print("\n========== SAMPLE SIZE CALCULATION ==========")
    print(f"Population value: AED {population_value:,.2f}")
    print(f"Tolerable misstatement: AED {tolerable_misstatement:,.2f}")
    print(f"Confidence level: {confidence_level:.0%}")
    print(f"Required sample size: {sample_size}")
    print("=============================================")

    return sample_size


if __name__ == "__main__":
    population_value = 4_126_137.75
    tolerable_misstatement = 100_000
    confidence_level = 0.95

    display_sample_size(
        population_value,
        tolerable_misstatement,
        confidence_level
    )