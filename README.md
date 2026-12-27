# Audit Sampling Tool

## Project Overview

This project is a Python-based audit sampling tool developed using synthetic accounting transaction data.

It demonstrates how different sampling approaches can be applied to a financial transaction population, including:

- Monetary Unit Sampling (MUS)
- Simple Random Sampling
- Illustrative sample size planning
- Sampling results comparison

The project is designed for educational and portfolio purposes. It does not use real company data or replace professional auditor judgment.

## Methodology

### 1. Sample Size Planning

The tool calculates an illustrative sample size using a simplified zero-expected-error Poisson reliability-factor model:

$$
n = \left\lceil \frac{\text{Population Value} \times \text{Reliability Factor}}{\text{Tolerable Misstatement}} \right\rceil
$$

The result is rounded up to the next whole number.

The model uses the following approximate reliability factors:

| Confidence Level | Reliability Factor |
|---|---:|
| 90% | 2.31 |
| 95% | 3.00 |
| 99% | 4.61 |

These are simplified planning assumptions, not factors prescribed by ISA 530. The model does not incorporate expected misstatement.

The calculation is an illustrative planning approximation and should not be treated as a complete audit sample-size determination.

### 2. Monetary Unit Sampling (MUS)

MUS selects monetary units systematically from the population using:

**Sampling Interval = Population Value / Sample Size**

The process uses:

- A random starting point.
- Cumulative transaction values.
- Systematic monetary selection points.
- Flagging of transactions whose values equal or exceed the sampling interval as potential certainty items.

Larger transactions have a higher probability of selection. A transaction may be selected more than once, so the number of unique transactions can be lower than the number of monetary selections.

The current implementation is an educational demonstration of systematic MUS, not a complete professional MUS design.

### 3. Simple Random Sampling

Simple Random Sampling selects individual transactions without replacement.

Each transaction has an equal chance of selection, regardless of its monetary value.

## Project Structure

```text
Audit_Sampling_Tool/
│
├── data/
│   ├── synthetic_population.csv
│   ├── mus_sample.csv
│   └── random_sample.csv
│
├── config.py
├── population_loader.py
├── generate_population.py
├── sample_size.py
├── mus_sampling.py
├── random_sampling.py
├── main.py
└── README.md
```

## Technologies Used

- Python 3
- CSV data handling
- Random sampling
- Mathematical calculations
- VS Code
- Fixed random seed for reproducible population generation and sample selection

The project uses Python's standard library and requires no external packages.

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the integrated terminal.
4. Generate the synthetic transaction population:

   ```bash
   python generate_population.py
   ```

5. Run the complete sampling tool:

   ```bash
   python main.py
   ```

The program calculates the sample size, performs both sampling methods, exports the results and displays a comparison.

## Sample Results

The following results were generated using the synthetic population:

| Metric | MUS | Random Sampling |
|---|---:|---:|
| Monetary selections / sample size | 124 | 124 |
| Unique transactions | 84 | 124 |
| Certainty items | 12 | 0 |
| Selected gross value | AED 1,851,759.09 | AED 108,345.44 |
| Gross value coverage | 44.88% | 2.63% |

These results demonstrate the difference between monetary-unit selection and transaction-level random selection.

Gross value coverage is descriptive and does not represent audit assurance, detection effectiveness or evidence sufficiency.

## Limitations

- The transaction population is synthetic.
- The sample-size calculation uses simplified illustrative reliability factors.
- The calculation is not a universal audit sampling formula.
- The MUS implementation is simplified and does not fully separate certainty items from the residual population.
- The tool does not evaluate misstatements discovered during audit testing.
- The tool does not project errors or determine a final audit conclusion.
- Professional auditor judgment remains necessary.

## Audit Standard Reference

This project demonstrates value-weighted selection, a sample selection method addressed directly in ISA 530's own appendix on stratification and value-weighted selection — meaning MUS is not an ad hoc technique but one the standard itself organizes under.

ISA 530 does not prescribe one universal sample-size formula. Instead, it requires the auditor to determine a sample size sufficient to reduce sampling risk to an acceptably low level, leaving the specific method to professional judgment, supported by explanatory guidance on factors influencing sample size rather than a mandated calculation.

The simplified planning calculation and sampling implementation in this project should not be interpreted as methods mandated by the standard or as a substitute for professional audit methodology.