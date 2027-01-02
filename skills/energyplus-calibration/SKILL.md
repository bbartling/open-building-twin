---
name: energyplus-calibration
description: Calibrate an EnergyPlus building model to utility bills under ASHRAE Guideline 14 with SciPy, choose its heat balance settings, and compare control sequences on the calibrated model. Use for IDF tuning, NMBE and CV(RMSE), infiltration or load fitting, CTF vs CondFD or convection choices, and before/after studies of setpoint resets or trim and respond.
---

# Calibrate an EnergyPlus model, then study its controls

Work in this order. Each step needs the one before.

1. **Evidence.** Meter boundary, units, read dates, actual weather for those dates, schedules, installed equipment. Ask for what is missing. Never invent it.
2. **Physics.** Choose the heat balance settings from the building and freeze them: [heat-balance.md](references/heat-balance.md).
3. **Plan.** Name the holdout bills first. Then choose what to fit.
4. **Fit** on the other bills only.
5. **Score** fit and holdout separately, for each fuel.
6. **Study the controls** on the frozen model: [sequence-study.md](references/sequence-study.md).

## What bills can decide

Twelve monthly bills decide at most two numbers: usually one constant load (lighting or plugs, not both) and one that follows the weather (infiltration). Move each parameter up and down first. If two parameters change the bills alike, lock one. With measured bills and typical weather, lock infiltration too.

Keep schedules, time step and solver out of the optimizer. Compare those as separate cases.

## The fit

- Scale every parameter to 0–1 and give it bounds with a source. Use `scipy.optimize.minimize` with bounded `Nelder-Mead`: EnergyPlus has no gradients and its answer is slightly rough.
- Cache every run, set an evaluation budget, and start from at least three points. Different answers with the same score mean that the bills do not decide the number.
- Minimize the squared error of each fuel, divided by its mean bill. Add a small pull toward the starting values when you have a reason for them.
- Check `success` in the result. `false` means that the budget ran out. Double the budget: if the parameters stay where they are, say so and use them. If they move, there is no fit yet.
- A result on a bound is a finding, not an answer. Report it.
- A run with a Severe or Fatal error has no score. Stop, do not give it a bad number.

Ready-made code in [Open Building Twin](https://github.com/bbartling/open-building-twin):

| File | Use it for |
| --- | --- |
| `energyplus-twin/examples/calibration/calibration_fit.py` | `read_bills` and `fit(bills, simulate, {"ach": (0.4, 0.1, 1.5)}, prior_weight=0.01)`. You write `simulate`, for any building |
| `energyplus-twin/examples/calibration/house_monthly.py` | A complete `simulate` for one IDF, to copy from |
| `demystifying-modelica-boptest-cdl/labs/tutorial00/calibrate_scipy.py` | The small lesson: grid against SciPy |
| `energyplus-twin/CALIBRATION.md` | Odd bills, two fuels, worked examples, and the same steps through an API |

## The score

Error is measured minus simulated, *n* bills, *p* fitted parameters (0 for the holdout):

- NMBE = 100 · Σ(error) / ((n − p) · mean bill)
- CV(RMSE) = 100 · √(Σ(error²) / (n − p)) / mean bill

Guideline 14: monthly ±5 % and 15 %, hourly ±10 % and 30 %. Each fuel passes by itself. State the edition and the *p* that you used.

## Say it plainly in the report

- A good score shows that the energy is right, not that each value is true. In one test the model passed while its leakage was wrong, because the burner efficiency was.
- Bills that were used to fit prove nothing about the fit. Without a holdout, write *not validated*.
- Name synthetic bills, typical weather and assumed schedules as such.

## Private buildings

IDF, weather, floor plan, bills and results of a client stay out of Git, tests, logs, screenshots and outside services. Reproduce a problem with a made-up building.
