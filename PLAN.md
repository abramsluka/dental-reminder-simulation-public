# Can LLM personas reproduce "Nudges at the Dentist"?

**Question.** When LLM personas get the same postcards real patients got, do they reproduce what happened, or do they do the reasonable-sounding thing and book more when the card explains why check-ups matter?

## 1. The original study (real numbers)

**Paper:** Altmann & Traxler, *Nudges at the Dentist*, European Economic Review 72 (2014). Working paper version is IZA DP 6699 (2012). I read it during the LABEL literature review.

**Setting:** one dental practice in Bonn, Germany, Apr 2010 to Mar 2011. There were 1,227 check-up instances (817 patients). Each patient due for a check-up was randomly assigned a postcard, mailed on a Friday.

**Outcome:** called to book a check-up within 30 days.

**Postcard wording (Table A.1):**

- **Neutral.** Cover reads "time for dental prevention" over a calendar marked "Dentist." The back reads "Please make an appointment for your next check-up."
- **Positive (F/M).** Cover reads "...keep your nice smile tomorrow" with a smiling face. The back adds that investing time in prevention today "decreases your risk of a painful dental disease" and you "may avoid considerable costs," followed by the same request.
- **Negative (F/M).** Cover reads "...don't lose your nice smile tomorrow" with a person in pain. The back says that not investing time "increases your risk" and you "may incur considerable costs," followed by the same request.

| Arm | No reminder | Neutral | PosF | PosM | NegF | NegM | All reminders |
|---|---|---|---|---|---|---|---|
| N | 192 | 217 | 196 | 202 | 207 | 213 | 1,035 |
| Booked in 30 days | **8.9%** | **23.0%** | ~22% | **16.3%** | <23% | <23% | **19.3%** |

The ~22% and <23% values are readable from the paper's Figure 2 only. Extract the exact bars before coding.

The framed-arm sizes above are inferred from Figure 2 and the paper's other reported results. Table 1 prints PosF 202, PosM 196, NegF 213, and NegM 207; the discrepancy is documented in `data/real_results.csv`. The simulation will use the inferred sizes.

**Subgroup backfire (Table 3):**

- **Patients with a painful treatment in the past year (21.8% of the sample).** The neutral card adds +26.4 pp. Framed cards add only about +1 to +3 pp, except PosM at about +12 pp.
- **Irregular attenders.** Both male-image framed cards fall to about +1 to +2 pp against neutral's +12.6 pp.

**Correction to the premise:** "persuasive reminders cut bookings nearly in half" isn't in the paper. 8.9% is the *no-reminder* rate. The real finding has two parts:

- The neutral card is never beaten by any framed card.
- Framing erases the reminder's effect for specific subgroups.

That's a sharper test anyway, because the reasonable-sounding prediction is that persuasion helps.

## 2. Personas

- **How many:** 1,227, matching the real arm sizes above.
- **Attributes,** drawn from the paper's Table 1 so the sample mirrors the real clinic:
  - Age: mean 38, SD 13.6, range 15 to 92
  - Female: 58.8%
  - Private insurance: 18.6%
  - At-risk (4-month interval): 17.2%
  - Regular attender: 45.7%
  - Painful treatment in the past year: 21.8%
  - Years as a patient: about 3.6
- **Leave out "attitude toward reminders."** It isn't in the data, and writing "dislikes being lectured" into a persona plants the answer.

## 3. Simulation

- **Prompt:** each persona sees one postcard, or no postcard for the control arm. Images are described in text. The persona answers a forced choice: *"In the next 30 days, do you call to book a check-up? Yes or No."*
- **Models:** one OpenAI model as the main run and one Claude model as a check. Record pinned versions and temperature in the repo.
- **Paraphrases:** run 3 versions of the framing prompt to measure how much wording alone moves the result.

## 4. What counts as "reproduced" (decided before running)

Compare *effects relative to each run's own control*, because LLM yes-rates will be inflated in absolute terms.

| Test | Real result | Pass if the simulation shows |
|---|---|---|
| R1 Reminder works | Neutral 23.0% vs. control 8.9% (2.6×) | Neutral/control ratio between 1.5× and 4× |
| R2 Neutral is never beaten | Neutral highest, framed 16.3% to ~22% | Neutral first, or within 2 pp of the top arm |
| R3 Backfire for pain patients | Neutral +26.4 pp, framed about +1 to +12 pp | Every framed effect is less than half of neutral's |

- **Reproduced** = R1, R2, and R3 all pass.
- **Did the reasonable thing** = any framed arm beats neutral by more than 3 pp overall.

## 5. What could go wrong

- **The model has read the paper (public since 2012).** Ask the model about it directly, then rerun with the clinic, country, and wording disguised and compare.
- **Personas all answer alike.** Report the share of personas whose answer changes with the arm.
- **Prompt wording drives the result.** Report the spread across the 3 paraphrases.
- **The pain subgroup is small (~45 per arm).** Draw several answers per persona and report confidence intervals.
- **Context gaps.** The postcards were images and the patients were German in 2010, so the text-only, present-day version is an approximation. State that in the writeup.

## 6. Deliverable

- A GitHub repo containing:
  - `data/` with the real numbers and personas
  - `sim/`
  - `analysis/`
  - a README
- A one-page writeup with one chart: real vs. simulated booking effect per arm, with 95% CIs, plus the pain subgroup as a second panel.
