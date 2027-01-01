# DPLH — reproducible synthetic stress test

Originator: Daniel Wanderley Pragana. Technical simulation assisted by AI.
Date: 2027-01-01.

This is a synthetic forward-model and inverse-model stress test, not biological data or independent empirical validation. The true delay is fixed at 20 ms. Each population has 1,000 independent neurons recruited with the exponential probabilities in the mathematical note; first population τ=20 ms, second τ varied at 15, 20, 30 ms. 2,000 seeded trials per setting. Saturated counts (all 1,000 recruited in either group) are flagged invalid, not imputed. Reported means and RMSE are conditional on valid estimates. The estimator is signed, so negative estimates are not clipped. Run with Node: `node dplh-synthetic-test.js`.

Generalized inverse for separately calibrated time constants:
Δ = −τ_P ln(1−f_P) + τ_D ln(1−f_D).
The shared-τ inverse is the special case τ_P=τ_D. Unequal known rates can be corrected, but unknown rates confound delay and population state. Near saturation, finite-population noise and missing estimates can cause severe bias even with calibrated rates.

| τ_D ms | Sampling ms | Shared-τ mean ms | Shared-τ RMSE ms | Calibrated mean ms | Calibrated RMSE ms | Invalid % |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 25 | 20.05 | 1.07 | 20.05 | 1.07 | 0.00 |
| 20 | 40 | 19.97 | 1.8 | 19.97 | 1.8 | 0.00 |
| 20 | 60 | 20.14 | 3.2 | 20.14 | 3.2 | 0.00 |
| 20 | 100 | 21.4 | 10.35 | 21.4 | 10.35 | 0.15 |
| 20 | 140 | 10.29 | 17.25 | 10.29 | 17.25 | 44.80 |
| 15 | 25 | 18.37 | 1.93 | 20.04 | 1 | 0.00 |
| 15 | 40 | 13.31 | 6.97 | 20.01 | 1.81 | 0.00 |
| 15 | 60 | 6.63 | 13.83 | 20.02 | 3.2 | 0.00 |
| 15 | 100 | -7.18 | 30.4 | 20.03 | 11.75 | 0.95 |
| 15 | 140 | -4.92 | 26.83 | 29.1 | 13.04 | 82.25 |
| 30 | 25 | 21.69 | 1.99 | 20.02 | 1.1 | 0.00 |
| 30 | 40 | 26.65 | 6.87 | 19.98 | 1.85 | 0.00 |
| 30 | 60 | 33.6 | 13.92 | 20.24 | 3.17 | 0.00 |
| 30 | 100 | 48.45 | 29.85 | 21.7 | 9.58 | 0.25 |
| 30 | 140 | 51.71 | 33.14 | 11.56 | 13.81 | 40.55 |

Geometric sensitivity: θ_R=90°+W/4, θ_L=270°−W/4.
W=100° gives 115°/245°; W=120° gives 120°/240°; W=140° gives 125°/235°; W=180° gives 135°/225°; W=200° gives 140°/220°. This is conditional on the complementary-arc minimax objective, not measured auditory acuity or gain.

Interpretation: early recruitment sampling and calibration of each population's time course are critical. A forward/inverse simulation shows numerical recoverability under assumptions, not proof that the neural system uses the code. Unknown temporal constants, overlapping/correlated populations and non-exponential recruitment remain to be tested in empirical data.
