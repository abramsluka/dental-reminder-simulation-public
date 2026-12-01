"""Generate synthetic dental patients; the default is a five-person preview.

The paper reports marginal statistics, not a joint distribution. Attributes are
therefore sampled independently, apart from the age limit on patient tenure.
The normal age and exponential tenure distributions are assumptions, not
distributions reported by the study. The seed makes a run reproducible.
"""

import argparse
import csv
import random
import sys


ARM_SIZES = {
    "no_reminder": 192,
    "neutral": 217,
    "pos_f": 196,
    "pos_m": 202,
    "neg_f": 207,
    "neg_m": 213,
}
TOTAL = sum(ARM_SIZES.values())
DEFAULT_SEED = 6699
# Calibrated before rounding and truncation so the accepted integer ages have
# mean 38 and SD 13.6 in expectation, rather than shifting after truncation.
AGE_NORMAL_MEAN = 34.59152429083292
AGE_NORMAL_SD = 16.310786073933848


def generate_personas(count=5, seed=DEFAULT_SEED):
    """Return up to 1,227 personas with a random, proportionate arm assignment.

    A full run has the exact planned arm sizes. A smaller preview samples from
    those assignments without replacement; it will not match every percentage.
    """
    if not 1 <= count <= TOTAL:
        raise ValueError(f"count must be between 1 and {TOTAL}")
    rng = random.Random(seed)
    allocation = [arm for arm, size in ARM_SIZES.items() for _ in range(size)]
    arms = rng.sample(allocation, count)
    personas = []
    for index, arm in enumerate(arms, start=1):
        # Rejection keeps ages inside the observed range without piling up at
        # either boundary. The underlying normal is calibrated for truncation.
        while True:
            age = round(rng.gauss(AGE_NORMAL_MEAN, AGE_NORMAL_SD))
            if 15 <= age <= 92:
                break
        # The paper specifies a mean for tenure, not its distribution. Avoid
        # an impossible duration longer than the person's age.
        while True:
            tenure = rng.expovariate(1 / 3.6)
            if tenure <= age:
                break
        personas.append({
            "persona_id": f"P{index:04d}",
            "arm": arm,
            "age": age,
            "female": rng.random() < 0.588,
            "private_insurance": rng.random() < 0.186,
            "at_risk_4_month_interval": rng.random() < 0.172,
            "regular_attender": rng.random() < 0.457,
            "painful_treatment_past_year": rng.random() < 0.218,
            "years_as_patient": round(tenure, 1),
        })
    return personas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=5, help="number to generate (default: 5)")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()
    try:
        personas = generate_personas(args.count, args.seed)
    except ValueError as error:
        parser.error(str(error))
    writer = csv.DictWriter(sys.stdout, fieldnames=personas[0].keys())
    writer.writeheader()
    writer.writerows(personas)


if __name__ == "__main__":
    main()
