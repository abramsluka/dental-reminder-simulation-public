# Project log

This log records the steps and decisions behind the project, along with details I may want to discuss when sharing the finished work.

## 2026-11-11: Setting up the benchmark

I chose Altmann and Traxler's dental reminder study as the benchmark and wrote the reproduction criteria before running the simulation. The key comparison is whether simulated patients respond to the neutral and framed reminders in the same pattern as the real patients.

I collected the published booking rates and measured three rates from Figure 2, since those values were not printed directly in the paper. The CSV marks those rates as estimates and records their sources.

## 2026-11-13: Choosing the group sizes

The group sizes printed in Table 1 conflict with several other results in the paper. I chose to use the sizes implied by those other results for the simulation, while keeping both sets in the CSV so the discrepancy is visible.

## 2026-11-16: Building the persona generator

I built a seeded generator and previewed five synthetic patients before making the full sample. Each patient receives one randomly assigned study arm and characteristics based on the proportions in the plan. A complete run uses the inferred arm sizes.

The paper does not give the full joint distribution of patient characteristics, so the generator samples them independently. It also assumes a bounded normal distribution for age and an exponential distribution for years as a patient. These assumptions are approximations. The age distribution is calibrated so its mean and standard deviation match the reported values in expectation after rounding and truncation, though an individual sample will differ.
