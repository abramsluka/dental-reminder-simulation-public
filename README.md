# Can LLM personas reproduce "Nudges at the Dentist"?

This repo tests whether LLM personas, given the same reminder postcards that real dental patients received, reproduce what those patients did.

The benchmark is a published field experiment by Altmann and Traxler, *Nudges at the Dentist* (European Economic Review 72, 2014, with a working paper version as IZA DP 6699). I read the paper during a literature review and I am using its published numbers as the ground truth. The experiment and its findings belong to the authors.

In the original study, 8.9% of patients who got no reminder booked a check-up within 30 days, against 23.0% of patients who got a neutral reminder card and 19.3% across all reminder cards pooled. No card with a persuasive message did better than the neutral one.

## Status

Work in progress. The pass and fail criteria were written down in `PLAN.md` section 4 before any simulation was run, and any later change to them will be logged here.

## Layout

- `data/` holds the real results from the paper and the simulated personas.
- `sim/` holds the persona generator, the prompts, and the code that calls the models.
- `analysis/` holds the scoring against the pre-registered criteria and the chart.

## Source

The paper is not stored in this repo. Download it from https://docs.iza.org/dp6699.pdf into `data/source/`.

## Changes to the pre-registered criteria

None so far.
