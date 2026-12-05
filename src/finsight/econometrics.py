# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations

import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

from .config import ROOT, required_env
from .database import connect

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

MACRO_SOURCES = {
    "fed_funds_rate_pp": ("avg_fed_funds_rate_pct", 1.0, "Federal funds rate (pp)"),
    "treasury_10y_yield_pp": (
        "avg_10y_treasury_yield_pct",
        1.0,
        "10-year Treasury yield (pp)",
    ),
    "unemployment_rate_pp": (
        "avg_unemployment_rate_pct",
        1.0,
        "Unemployment rate (pp)",
    ),
    "inflation_yoy_pp": ("inflation_yoy", 100.0, "Inflation, year over year (pp)"),
    "real_gdp_growth_yoy_pp": (
        "real_gdp_growth_yoy",
        100.0,
        "Real GDP growth, year over year (pp)",
    ),
}
MACRO_FEATURES = tuple(MACRO_SOURCES)
LAGGED_MACRO_FEATURES = tuple(f"{name}_lag1" for name in MACRO_FEATURES)
PROFILE_VARIABLES = {
    "Revenue growth (pp)": "revenue_growth_pp",
    "Operating margin (pp)": "operating_margin_pp",
    **{details[2]: name for name, details in MACRO_SOURCES.items()},
    "Log total assets": "log_assets",
}
MIN_CLUSTER_YEARS = 10


def run() -> Path:
    output_dir = ROOT / "reports"
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "econometrics_summary.md"
    query = """
        SELECT company_name, fiscal_year, period_end, revenue_growth,
               operating_margin, assets_usd, avg_fed_funds_rate_pct,
               avg_10y_treasury_yield_pct, avg_unemployment_rate_pct,
               inflation_yoy, real_gdp_growth_yoy
        FROM analytics.mart_company_macro_panel
        ORDER BY company_name, fiscal_year
    """
    with connect(required_env("DATABASE_URL")) as conn:
        with conn.cursor() as cursor:
            cursor.execute(query)
            records = cursor.fetchall()
            columns = [column.name for column in cursor.description]
        frame = pd.DataFrame(records, columns=columns)

    report = _build_report(frame)
    output_path.write_text(report, encoding="utf-8")
    print(f"Wrote econometrics report to {output_path}")
    return output_path


def _prepare_frame(frame: pd.DataFrame) -> pd.DataFrame:
    prepared = frame.copy()
    numeric_columns = [
        "fiscal_year",
        "revenue_growth",
        "operating_margin",
        "assets_usd",
        *(details[0] for details in MACRO_SOURCES.values()),
    ]
    for column in numeric_columns:
        prepared[column] = pd.to_numeric(prepared[column], errors="coerce")
        prepared[column] = prepared[column].replace([np.inf, -np.inf], np.nan)

    prepared["period_end"] = pd.to_datetime(prepared["period_end"], errors="coerce")
    prepared["macro_year"] = prepared["period_end"].dt.year
    prepared["revenue_growth_pp"] = prepared["revenue_growth"] * 100
    prepared["operating_margin_pp"] = prepared["operating_margin"] * 100
    prepared["log_assets"] = np.nan
    positive_assets = prepared["assets_usd"] > 0
    prepared.loc[positive_assets, "log_assets"] = np.log(
        prepared.loc[positive_assets, "assets_usd"].astype(float)
    )

    for feature, details in MACRO_SOURCES.items():
        source, scale = details[:2]
        prepared[feature] = prepared[source] * scale

    derived_columns = [
        "revenue_growth_pp",
        "operating_margin_pp",
        "log_assets",
        *MACRO_FEATURES,
    ]
    prepared[derived_columns] = prepared[derived_columns].replace(
        [np.inf, -np.inf], np.nan
    )

    macro_history = (
        prepared.loc[prepared["macro_year"].notna(), ["macro_year", *MACRO_FEATURES]]
        .drop_duplicates("macro_year")
        .sort_values("macro_year")
    )
    lagged_history = macro_history.copy()
    lagged_history["macro_year"] = lagged_history["macro_year"] + 1
    lagged_history = lagged_history.rename(
        columns={name: f"{name}_lag1" for name in MACRO_FEATURES}
    )
    prepared = prepared.merge(
        lagged_history[["macro_year", *LAGGED_MACRO_FEATURES]],
        on="macro_year",
        how="left",
        validate="many_to_one",
    )
    return prepared


def _fit_model(
    frame: pd.DataFrame,
    outcome: str,
    predictors: list[str],
    *,
    company_effects: bool = True,
    cluster_by_year: bool = True,
) -> tuple[Any | None, pd.DataFrame, str, str | None]:
    required = [outcome, *predictors, "company_name", "macro_year"]
    sample = frame.dropna(subset=required).copy()
    company_count = sample["company_name"].nunique()
    year_count = sample["macro_year"].nunique()
    if company_count < 2:
        return None, sample, "", "fewer than two companies have complete data"
    if year_count < 2:
        return None, sample, "", "fewer than two aligned macro years are available"

    parameter_count = len(predictors) + (company_count if company_effects else 1)
    minimum_observations = max(15, parameter_count + 4)
    if len(sample) < minimum_observations:
        return (
            None,
            sample,
            "",
            f"{len(sample)} complete rows; at least {minimum_observations} are needed "
            "for this specification",
        )

    formula_terms = [*predictors]
    if company_effects:
        formula_terms.append("C(company_name)")
    formula = f"{outcome} ~ {' + '.join(formula_terms)}"

    try:
        formula_model = smf.ols(formula, data=sample)
        design = formula_model.exog
        if np.linalg.matrix_rank(design) < design.shape[1]:
            return None, sample, "", "model matrix is rank deficient"

        if cluster_by_year and year_count >= MIN_CLUSTER_YEARS:
            model = formula_model.fit(
                cov_type="cluster",
                cov_kwds={
                    "groups": sample["macro_year"].astype(int),
                    "use_correction": True,
                },
                use_t=True,
            )
            inference = f"Year-clustered SE (G={year_count})"
        else:
            model = formula_model.fit(cov_type="HC3")
            inference = f"HC3 SE (G={year_count}; too few years to cluster)"
    except (ValueError, np.linalg.LinAlgError, ZeroDivisionError) as exc:
        return None, sample, "", f"model could not be estimated: {exc}"

    if model.df_resid < 3:
        return None, sample, inference, "fewer than three residual degrees of freedom"
    return model, sample, inference, None


def _format_number(value: Any, digits: int = 3) -> str:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "n/a"
    if not np.isfinite(number):
        return "n/a"
    return f"{number:.{digits}f}"


def _format_p_value(value: Any) -> str:
    try:
        probability = float(value)
    except (TypeError, ValueError):
        return "n/a"
    if not np.isfinite(probability):
        return "n/a"
    if probability < 0.001:
        return "<0.001"
    return f"{probability:.3f}"


def _format_p_value_note(value: Any) -> str:
    formatted = _format_p_value(value)
    return f"p{formatted}" if formatted.startswith("<") else f"p={formatted}"


def _markdown_table(headers: list[str], rows: list[list[str]]) -> str:
    formatted_rows = [
        [str(value).replace("|", "\\|").replace("\n", " ") for value in row]
        for row in rows
    ]
    separator = ["---"] * len(headers)
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(separator) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in formatted_rows)
    return "\n".join(lines)


def _model_specifications() -> list[dict[str, Any]]:
    specs = [
        {
            "label": "Revenue growth: firm-effects baseline",
            "outcome": "revenue_growth_pp",
            "predictors": ["log_assets"],
            "term": "log_assets",
        }
    ]
    for feature in MACRO_FEATURES:
        label = MACRO_SOURCES[feature][2]
        specs.append(
            {
                "label": f"Revenue growth: {label} individually",
                "outcome": "revenue_growth_pp",
                "predictors": ["log_assets", feature],
                "term": feature,
            }
        )
    specs.extend(
        [
            {
                "label": "Revenue growth: all current macro factors",
                "outcome": "revenue_growth_pp",
                "predictors": ["log_assets", *MACRO_FEATURES],
                "joint_terms": list(MACRO_FEATURES),
            },
            {
                "label": "Revenue growth: one-year-lagged macro factors",
                "outcome": "revenue_growth_pp",
                "predictors": ["log_assets", *LAGGED_MACRO_FEATURES],
                "joint_terms": list(LAGGED_MACRO_FEATURES),
            },
            {
                "label": "Operating margin: firm-effects baseline",
                "outcome": "operating_margin_pp",
                "predictors": ["log_assets"],
                "term": "log_assets",
            },
            {
                "label": "Operating margin: all current macro factors",
                "outcome": "operating_margin_pp",
                "predictors": ["log_assets", *MACRO_FEATURES],
                "joint_terms": list(MACRO_FEATURES),
            },
        ]
    )
    return specs


def _run_specification(
    frame: pd.DataFrame,
    spec: dict[str, Any],
    *,
    cluster_by_year: bool = True,
) -> tuple[list[str], Any | None, pd.DataFrame, str]:
    model, sample, inference, reason = _fit_model(
        frame,
        spec["outcome"],
        spec["predictors"],
        cluster_by_year=cluster_by_year,
    )
    if model is None:
        return (
            [
                spec["label"],
                "Not estimated",
                reason or "insufficient data",
                "—",
                "—",
                "—",
                str(len(sample)),
                str(sample["macro_year"].nunique()),
                "—",
                inference or "—",
            ],
            None,
            sample,
            inference,
        )

    if "joint_terms" in spec:
        restrictions = ", ".join(f"{term} = 0" for term in spec["joint_terms"])
        try:
            test = model.f_test(restrictions)
            estimate = f"F={_format_number(test.fvalue)}"
            p_value = _format_p_value(test.pvalue)
        except (ValueError, np.linalg.LinAlgError) as exc:
            estimate = "not calculable"
            p_value = str(exc)
        term_label = "Joint Wald test: macro terms = 0"
        standard_error = "—"
        confidence_interval = "—"
    else:
        term = spec["term"]
        interval = model.conf_int().loc[term]
        term_label = term.replace("_", " ")
        estimate = _format_number(model.params[term])
        standard_error = _format_number(model.bse[term])
        confidence_interval = (
            f"[{_format_number(interval.iloc[0])}, "
            f"{_format_number(interval.iloc[1])}]"
        )
        p_value = _format_p_value(model.pvalues[term])

    row = [
        spec["label"],
        term_label,
        estimate,
        standard_error,
        confidence_interval,
        p_value,
        str(int(model.nobs)),
        str(sample["macro_year"].nunique()),
        _format_number(model.rsquared, 3),
        inference,
    ]
    return row, model, sample, inference


def _summary_statistics(frame: pd.DataFrame) -> list[list[str]]:
    rows = []
    for label, column in PROFILE_VARIABLES.items():
        values = frame[column].dropna()
        if values.empty:
            rows.append([label, "0", "n/a", "n/a", "n/a", "n/a", "n/a"])
            continue
        rows.append(
            [
                label,
                str(len(values)),
                _format_number(values.mean()),
                _format_number(values.std(ddof=1)),
                _format_number(values.median()),
                _format_number(values.min()),
                _format_number(values.max()),
            ]
        )
    return rows


def _coverage_rows(frame: pd.DataFrame) -> list[list[str]]:
    rows = []
    for company, group in frame.dropna(subset=["company_name"]).groupby(
        "company_name", sort=True
    ):
        fiscal_years = group["fiscal_year"].dropna()
        macro_years = group["macro_year"].dropna()
        fiscal_span = (
            f"{int(fiscal_years.min())}–{int(fiscal_years.max())}"
            if not fiscal_years.empty
            else "n/a"
        )
        aligned_span = (
            f"{int(macro_years.min())}–{int(macro_years.max())}"
            if not macro_years.empty
            else "n/a"
        )
        rows.append([str(company), str(len(group)), fiscal_span, aligned_span])
    return rows


def _vif_rows(frame: pd.DataFrame) -> tuple[list[list[str]], str]:
    variables = [*MACRO_FEATURES, "log_assets"]
    sample = frame.dropna(
        subset=["revenue_growth_pp", "macro_year", *variables]
    )
    if len(sample) < max(15, len(variables) + 5):
        return [], "Not calculated: too few complete rows for the joint specification."

    values = sample[variables].to_numpy(dtype=float)
    design = np.column_stack([np.ones(len(values)), values])
    rows = []
    for index, variable in enumerate(variables, start=1):
        if sample[variable].nunique() < 2:
            vif = "not defined (no variation)"
        else:
            try:
                score = variance_inflation_factor(design, index)
                vif = "infinite" if not np.isfinite(score) else _format_number(score)
            except (ValueError, np.linalg.LinAlgError, ZeroDivisionError):
                vif = "not calculable"
        label = (
            MACRO_SOURCES[variable][2]
            if variable in MACRO_SOURCES
            else "Log total assets"
        )
        rows.append([label, vif])
    return rows, f"Calculated on {len(sample)} complete revenue-growth observations."


def _robustness_rows(
    frame: pd.DataFrame, joint_spec: dict[str, Any]
) -> tuple[list[list[str]], list[str]]:
    clustered, clustered_sample, clustered_method, _ = _fit_model(
        frame,
        joint_spec["outcome"],
        joint_spec["predictors"],
    )
    hc3, hc3_sample, _, _ = _fit_model(
        frame,
        joint_spec["outcome"],
        joint_spec["predictors"],
        cluster_by_year=False,
    )
    if (
        clustered is None
        or hc3 is None
        or not clustered_method.startswith("Year-clustered")
        or len(clustered_sample) != len(hc3_sample)
    ):
        return [], []

    rows = []
    sensitivity_notes = []
    significance_changes = False
    for feature in MACRO_FEATURES:
        clustered_p = float(clustered.pvalues[feature])
        hc3_p = float(hc3.pvalues[feature])
        if (clustered_p < 0.05) != (hc3_p < 0.05):
            significance_changes = True
            sensitivity_notes.append(
                f"{MACRO_SOURCES[feature][2]} changes 5% significance across "
                "the two variance estimators; treat this coefficient as "
                "inference-sensitive."
            )
        rows.append(
            [
                MACRO_SOURCES[feature][2],
                _format_number(clustered.params[feature]),
                _format_number(clustered.bse[feature]),
                _format_p_value(clustered_p),
                _format_number(hc3.bse[feature]),
                _format_p_value(hc3_p),
            ]
        )

    restrictions = ", ".join(f"{feature} = 0" for feature in MACRO_FEATURES)
    try:
        clustered_test = clustered.f_test(restrictions)
        hc3_test = hc3.f_test(restrictions)
        clustered_joint_significant = float(clustered_test.pvalue) < 0.05
        hc3_joint_significant = float(hc3_test.pvalue) < 0.05
        sensitivity_notes.append(
            "Joint test that all macro coefficients are zero: "
            f"year-clustered F={_format_number(clustered_test.fvalue)}, "
            f"{_format_p_value_note(clustered_test.pvalue)}; "
            f"HC3 F={_format_number(hc3_test.fvalue)}, "
            f"{_format_p_value_note(hc3_test.pvalue)}."
        )
        if clustered_joint_significant != hc3_joint_significant:
            sensitivity_notes.append(
                "The joint macro test changes 5% significance across variance "
                "estimators; the overall association is inference-sensitive."
            )
        else:
            sensitivity_notes.append(
                "The joint macro test has the same 5% significance conclusion "
                "across variance estimators."
            )
    except (ValueError, np.linalg.LinAlgError) as exc:
        sensitivity_notes.append(
            f"Joint test sensitivity could not be calculated: {exc}"
        )

    if not significance_changes:
        sensitivity_notes.insert(
            0,
            "Individual macro-coefficient significance at the 5% level is "
            "consistent across these variance estimators.",
        )
    return rows, sensitivity_notes


def _build_report(raw_frame: pd.DataFrame) -> str:
    report_generated_at = datetime.now(timezone.utc)
    frame = _prepare_frame(raw_frame)
    firm_count = frame["company_name"].nunique()
    panel_years = sorted(
        int(value) for value in frame["macro_year"].dropna().unique()
    )
    panel_year_span = (
        f"{panel_years[0]}–{panel_years[-1]}"
        if panel_years
        else "not available"
    )
    macro_columns = list(MACRO_FEATURES)
    years_with_any_macro = int(
        frame.loc[
            frame[macro_columns].notna().any(axis=1), "macro_year"
        ].nunique()
    )
    years_with_all_macros = int(
        frame.loc[
            frame[macro_columns].notna().all(axis=1), "macro_year"
        ].nunique()
    )
    current_year = report_generated_at.year
    current_year_present = current_year in panel_years
    analysis_frame = (
        frame.loc[frame["macro_year"] != current_year].copy()
        if current_year_present
        else frame
    )
    duplicate_rows = int(
        frame.duplicated(subset=["company_name", "fiscal_year"]).sum()
    )
    macro_year_conflicts = 0
    if panel_years:
        yearly_variation = frame.groupby("macro_year")[list(MACRO_FEATURES)].nunique(
            dropna=True
        )
        macro_year_conflicts = int(yearly_variation.gt(1).any(axis=1).sum())

    lines = [
        "# FinSight Econometric Analysis",
        "",
        f"*Generated {report_generated_at.isoformat(timespec='seconds')}*",
        "",
        "## Executive summary",
        (
            f"The analytical panel contains **{len(frame)} company-year rows** "
            f"from **{firm_count} companies** across **{len(panel_years)} "
            f"panel calendar years ({panel_year_span})**. Macro data are present "
            f"in **{years_with_any_macro} years**, with all five macro variables "
            f"available together in **{years_with_all_macros} years**."
        ),
        (
            "The analysis combines company fixed effects, year-clustered inference, "
            "single-factor and joint macro specifications, one-year-lagged macro "
            "sensitivity, and an alternative operating-margin outcome."
        ),
        "",
        "## Data coverage and quality",
        _markdown_table(
            ["Diagnostic", "Value"],
            [
                ["Panel rows", str(len(frame))],
                ["Companies", str(firm_count)],
                ["Panel calendar years", str(len(panel_years))],
                ["Years with any observed macro variable", str(years_with_any_macro)],
                ["Years with all five macro variables", str(years_with_all_macros)],
                [
                    "Current calendar year",
                    (
                        f"{current_year} (partial; excluded from regression fits)"
                        if current_year_present
                        else f"{current_year} (not present in panel)"
                    ),
                ],
                ["Duplicate company/fiscal-year rows", str(duplicate_rows)],
                [
                    "Years with conflicting macro values across firms",
                    str(macro_year_conflicts),
                ],
                [
                    "Rows with revenue growth",
                    str(int(frame["revenue_growth_pp"].notna().sum())),
                ],
                [
                    "Rows with operating margin",
                    str(int(frame["operating_margin_pp"].notna().sum())),
                ],
            ],
        ),
        "",
        "### Coverage by company",
        _markdown_table(
            ["Company", "Rows", "Fiscal-year span", "Panel calendar-year span"],
            _coverage_rows(frame),
        ),
        "",
        "### Variable summary",
        _markdown_table(
            ["Variable", "N", "Mean", "Std. dev.", "Median", "Min", "Max"],
            _summary_statistics(frame),
        ),
        "",
        "### Missing values",
        _markdown_table(
            ["Variable", "Missing", "Missing (%)"],
            [
                [
                    label,
                    str(int(frame[column].isna().sum())),
                    _format_number(
                        100 * frame[column].isna().mean() if len(frame) else np.nan,
                        1,
                    ),
                ]
                for label, column in PROFILE_VARIABLES.items()
            ],
        ),
        "",
        "## Empirical design",
        "- **Outcomes:** revenue growth and operating margin, both reported in percentage points.",
        "- **Macro predictors:** federal funds rate, 10-year Treasury yield, unemployment, inflation, and real GDP growth.",
        "- **Scale control:** natural logarithm of positive total assets.",
        "- **Firm effects:** `C(company_name)` absorbs persistent differences between companies.",
        "- **Timing:** macro year is the calendar year containing `period_end`; the lagged model uses the previous calendar year's macro values.",
        (
            f"- **Partial-year handling:** the available {current_year} panel rows "
            "are shown in coverage and descriptive statistics, but excluded from "
            "regression fits, VIF, and standard-error sensitivity analysis because "
            "the calendar year is still in progress."
            if current_year_present
            else "- **Partial-year handling:** no observations from the current calendar year are present in the panel."
        ),
        "- **Inference:** standard errors are clustered by macro year with a finite-sample correction when at least 10 years are available; otherwise HC3 standard errors are used.",
        "- **Time effects:** full year fixed effects are not included because macro predictors are shared by firms in each year and would be absorbed by those effects.",
        "",
        "The principal growth specification is `revenue_growth_pp ~ log_assets + macro factors + C(company_name)`. Individual macro models include one macro factor at a time to reduce multicollinearity; the joint model estimates their conditional associations together.",
        "",
        "## Regression results",
    ]

    specs = _model_specifications()
    model_rows = []
    for spec in specs:
        row, _, _, _ = _run_specification(analysis_frame, spec)
        model_rows.append(row)

    lines.extend(
        [
            _markdown_table(
                [
                    "Specification",
                    "Term / test",
                    "Estimate / F",
                    "Std. error",
                    "95% CI",
                    "p-value",
                    "N",
                    "Years",
                    "R²",
                    "Inference",
                ],
                model_rows,
            ),
            "",
            "Macro-term estimates are percentage-point changes in the outcome associated with a one-percentage-point change in that macro variable, conditional on the included controls. Baseline `log_assets` estimates are outcome percentage points per one-unit increase in log assets. Joint rows test whether all listed macro coefficients are zero.",
            "",
            "## Diagnostics and sensitivity",
            "",
            "### Multicollinearity",
        ]
    )
    vif_rows, vif_note = _vif_rows(analysis_frame)
    if vif_rows:
        lines.extend(
            [
                _markdown_table(["Predictor", "VIF"], vif_rows),
                "",
                f"{vif_note} VIF values above 5 merit attention; values above 10 indicate substantial collinearity. The separate one-factor models help show associations that the joint model may estimate imprecisely.",
            ]
        )
    else:
        lines.append(vif_note)

    joint_growth_spec = next(
        spec
        for spec in specs
        if spec["label"] == "Revenue growth: all current macro factors"
    )
    robustness, sensitivity_notes = _robustness_rows(
        analysis_frame, joint_growth_spec
    )
    lines.extend(["", "### Standard-error sensitivity"])
    if robustness:
        lines.extend(
            [
                _markdown_table(
                    [
                        "Macro factor",
                        "Estimate",
                        "Year-clustered SE",
                        "Clustered p",
                        "HC3 SE",
                        "HC3 p",
                    ],
                    robustness,
                ),
                "",
                "This compares inference for the same joint model and sample. The coefficient estimates are unchanged; the reported uncertainty can differ because HC3 does not account for shared shocks among firms in the same macro year.",
                "",
                " ".join(sensitivity_notes),
            ]
        )
    else:
        lines.append(
            "Not calculated because too few macro years or complete observations were available."
        )

    lines.extend(
        [
            "",
            "## Interpretation and limitations",
            "- These are observational associations, not causal effects or investment recommendations.",
            "- Macro variables vary by year, not independently by company. Repeated company rows therefore do not create additional independent macro shocks.",
            "- The number of macro-year clusters is small; even corrected cluster-robust p-values and confidence intervals should be treated cautiously.",
            "- Only five large US companies are represented, so results may not generalize to other firms or periods; clustering by company or two-way clustering would rely on too few company clusters.",
            "- Fiscal-year-end alignment to calendar-year macro averages is approximate; the one-year lag is a sensitivity check, not a causal identification strategy.",
            "- The joint model may be imprecise when macro predictors move together; use the VIF table and single-factor specifications alongside it.",
            "- The five single-factor macro specifications are exploratory comparisons; their p-values are not adjusted for multiple testing.",
            "- Complete-case regression samples can differ across specifications because source values are missing.",
            "",
        ]
    )
    return "\n".join(lines)


if __name__ == "__main__":
    run()
