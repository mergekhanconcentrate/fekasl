# FinSight Econometric Analysis

*Generated 2026-12-20T20:37:00+00:00*

## Executive summary
The analytical panel contains **79 company-year rows** from **5 companies** across **18 panel calendar years (2009–2026)**. Macro data are present in **12 years**, with all five macro variables available together in **11 years**.
The analysis combines company fixed effects, year-clustered inference, single-factor and joint macro specifications, one-year-lagged macro sensitivity, and an alternative operating-margin outcome.

## Data coverage and quality
| Diagnostic | Value |
| --- | --- |
| Panel rows | 79 |
| Companies | 5 |
| Panel calendar years | 18 |
| Years with any observed macro variable | 12 |
| Years with all five macro variables | 11 |
| Current calendar year | 2026 (partial; excluded from regression fits) |
| Duplicate company/fiscal-year rows | 0 |
| Years with conflicting macro values across firms | 0 |
| Rows with revenue growth | 73 |
| Rows with operating margin | 79 |

### Coverage by company
| Company | Rows | Fiscal-year span | Panel calendar-year span |
| --- | --- | --- | --- |
| Alphabet Inc. | 11 | 2015–2025 | 2015–2025 |
| Amazon.com, Inc. | 17 | 2009–2025 | 2009–2025 |
| Apple Inc. | 18 | 2009–2026 | 2009–2026 |
| Microsoft Corporation | 17 | 2010–2026 | 2010–2026 |
| NVIDIA Corporation | 16 | 2010–2026 | 2011–2026 |

### Variable summary
| Variable | N | Mean | Std. dev. | Median | Min | Max |
| --- | --- | --- | --- | --- | --- | --- |
| Revenue growth (pp) | 73 | 21.508 | 23.380 | 15.090 | -8.827 | 125.855 |
| Operating margin (pp) | 79 | 24.699 | 14.229 | 27.178 | 0.200 | 62.418 |
| Federal funds rate (pp) | 58 | 2.091 | 1.851 | 1.683 | 0.080 | 5.143 |
| 10-year Treasury yield (pp) | 58 | 2.746 | 1.146 | 2.329 | 0.889 | 4.588 |
| Unemployment rate (pp) | 58 | 4.622 | 1.226 | 4.264 | 3.625 | 8.100 |
| Inflation, year over year (pp) | 53 | 3.143 | 1.900 | 2.634 | 1.253 | 7.991 |
| Real GDP growth, year over year (pp) | 53 | 2.446 | 1.869 | 2.458 | -2.081 | 6.268 |
| Log total assets | 79 | 25.574 | 1.374 | 26.055 | 22.226 | 27.430 |

### Missing values
| Variable | Missing | Missing (%) |
| --- | --- | --- |
| Revenue growth (pp) | 6 | 7.6 |
| Operating margin (pp) | 0 | 0.0 |
| Federal funds rate (pp) | 21 | 26.6 |
| 10-year Treasury yield (pp) | 21 | 26.6 |
| Unemployment rate (pp) | 21 | 26.6 |
| Inflation, year over year (pp) | 26 | 32.9 |
| Real GDP growth, year over year (pp) | 26 | 32.9 |
| Log total assets | 0 | 0.0 |

## Empirical design
- **Outcomes:** revenue growth and operating margin, both reported in percentage points.
- **Macro predictors:** federal funds rate, 10-year Treasury yield, unemployment, inflation, and real GDP growth.
- **Scale control:** natural logarithm of positive total assets.
- **Firm effects:** `C(company_name)` absorbs persistent differences between companies.
- **Timing:** macro year is the calendar year containing `period_end`; the lagged model uses the previous calendar year's macro values.
- **Partial-year handling:** the available 2026 panel rows are shown in coverage and descriptive statistics, but excluded from regression fits, VIF, and standard-error sensitivity analysis because the calendar year is still in progress.
- **Inference:** standard errors are clustered by macro year with a finite-sample correction when at least 10 years are available; otherwise HC3 standard errors are used.
- **Time effects:** full year fixed effects are not included because macro predictors are shared by firms in each year and would be absorbed by those effects.

The principal growth specification is `revenue_growth_pp ~ log_assets + macro factors + C(company_name)`. Individual macro models include one macro factor at a time to reduce multicollinearity; the joint model estimates their conditional associations together.

## Regression results
| Specification | Term / test | Estimate / F | Std. error | 95% CI | p-value | N | Years | R² | Inference |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Revenue growth: firm-effects baseline | log assets | 3.612 | 4.848 | [-6.721, 13.945] | 0.468 | 70 | 16 | 0.149 | Year-clustered SE (G=16) |
| Revenue growth: Federal funds rate (pp) individually | fed funds rate pp | -2.725 | 1.784 | [-6.699, 1.250] | 0.158 | 53 | 11 | 0.397 | Year-clustered SE (G=11) |
| Revenue growth: 10-year Treasury yield (pp) individually | treasury 10y yield pp | -1.420 | 3.133 | [-8.401, 5.561] | 0.660 | 53 | 11 | 0.372 | Year-clustered SE (G=11) |
| Revenue growth: Unemployment rate (pp) individually | unemployment rate pp | -0.023 | 2.321 | [-5.196, 5.149] | 0.992 | 53 | 11 | 0.369 | Year-clustered SE (G=11) |
| Revenue growth: Inflation, year over year (pp) individually | inflation yoy pp | -0.488 | 0.954 | [-2.647, 1.670] | 0.621 | 50 | 10 | 0.395 | Year-clustered SE (G=10) |
| Revenue growth: Real GDP growth, year over year (pp) individually | real gdp growth yoy pp | 2.020 | 0.617 | [0.623, 3.416] | 0.010 | 50 | 10 | 0.417 | Year-clustered SE (G=10) |
| Revenue growth: all current macro factors | Joint Wald test: macro terms = 0 | F=20.596 | — | — | <0.001 | 50 | 10 | 0.487 | Year-clustered SE (G=10) |
| Revenue growth: one-year-lagged macro factors | Joint Wald test: macro terms = 0 | F=1.518 | — | — | 0.210 | 45 | 9 | 0.529 | HC3 SE (G=9; too few years to cluster) |
| Operating margin: firm-effects baseline | log assets | 4.860 | 1.629 | [1.406, 8.313] | 0.009 | 76 | 17 | 0.748 | Year-clustered SE (G=17) |
| Operating margin: all current macro factors | Joint Wald test: macro terms = 0 | F=23.074 | — | — | <0.001 | 50 | 10 | 0.820 | Year-clustered SE (G=10) |

Macro-term estimates are percentage-point changes in the outcome associated with a one-percentage-point change in that macro variable, conditional on the included controls. Baseline `log_assets` estimates are outcome percentage points per one-unit increase in log assets. Joint rows test whether all listed macro coefficients are zero.

## Diagnostics and sensitivity

### Multicollinearity
| Predictor | VIF |
| --- | --- |
| Federal funds rate (pp) | 8.682 |
| 10-year Treasury yield (pp) | 11.661 |
| Unemployment rate (pp) | 3.253 |
| Inflation, year over year (pp) | 1.364 |
| Real GDP growth, year over year (pp) | 1.793 |
| Log total assets | 1.147 |

Calculated on 50 complete revenue-growth observations. VIF values above 5 merit attention; values above 10 indicate substantial collinearity. The separate one-factor models help show associations that the joint model may estimate imprecisely.

### Standard-error sensitivity
| Macro factor | Estimate | Year-clustered SE | Clustered p | HC3 SE | HC3 p |
| --- | --- | --- | --- | --- | --- |
| Federal funds rate (pp) | -9.129 | 3.295 | 0.022 | 5.669 | 0.107 |
| 10-year Treasury yield (pp) | 10.773 | 6.088 | 0.111 | 8.292 | 0.194 |
| Unemployment rate (pp) | 0.171 | 2.803 | 0.953 | 3.833 | 0.964 |
| Inflation, year over year (pp) | -2.844 | 1.217 | 0.044 | 2.301 | 0.217 |
| Real GDP growth, year over year (pp) | 2.318 | 0.670 | 0.007 | 1.786 | 0.194 |

This compares inference for the same joint model and sample. The coefficient estimates are unchanged; the reported uncertainty can differ because HC3 does not account for shared shocks among firms in the same macro year.

Federal funds rate (pp) changes 5% significance across the two variance estimators; treat this coefficient as inference-sensitive. Inflation, year over year (pp) changes 5% significance across the two variance estimators; treat this coefficient as inference-sensitive. Real GDP growth, year over year (pp) changes 5% significance across the two variance estimators; treat this coefficient as inference-sensitive. Joint test that all macro coefficients are zero: year-clustered F=20.596, p<0.001; HC3 F=1.266, p=0.298. The joint macro test changes 5% significance across variance estimators; the overall association is inference-sensitive.

## Interpretation and limitations
- These are observational associations, not causal effects or investment recommendations.
- Macro variables vary by year, not independently by company. Repeated company rows therefore do not create additional independent macro shocks.
- The number of macro-year clusters is small; even corrected cluster-robust p-values and confidence intervals should be treated cautiously.
- Only five large US companies are represented, so results may not generalize to other firms or periods; clustering by company or two-way clustering would rely on too few company clusters.
- Fiscal-year-end alignment to calendar-year macro averages is approximate; the one-year lag is a sensitivity check, not a causal identification strategy.
- The joint model may be imprecise when macro predictors move together; use the VIF table and single-factor specifications alongside it.
- The five single-factor macro specifications are exploratory comparisons; their p-values are not adjusted for multiple testing.
- Complete-case regression samples can differ across specifications because source values are missing.
