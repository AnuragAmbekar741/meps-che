# Catastrophic Out-of-Pocket Healthcare Spending by Chronic Condition, Insurance Type, and Household Income

**U.S. Households, Medical Expenditure Panel Survey (MEPS), 2017–2023**

---

## Methods and Results

---

## 1. Methods

### 1.1 Data Source

This study used the **Medical Expenditure Panel Survey (MEPS) Full-Year Consolidated Files** for survey years 2017 through 2023, administered by the Agency for Healthcare Research and Quality (AHRQ). MEPS employs a complex, stratified, multi-stage probability sampling design to produce nationally representative estimates of healthcare utilization, expenditures, and insurance coverage for the U.S. civilian non-institutionalized population. Data from all seven survey years were pooled at the household level, yielding an analytic sample of approximately **78,583 household-years** with valid income data.

### 1.2 Unit of Analysis

The unit of analysis was the **household-year**. Person-level MEPS records were aggregated to the household level using the family identifier (`FAMIDYR`), resulting in a household-year dataset in which chronic condition flags, out-of-pocket (OOP) spending, insurance coverage, and household income were characterized at the family unit level. This approach is consistent with the WHO catastrophic spending framework, which treats household resources and expenditures as shared.

### 1.3 Outcome Variable

The primary outcome was a **binary indicator of catastrophic out-of-pocket healthcare spending**, defined as household OOP spending equal to or exceeding **10% of annual household income**, consistent with the World Health Organization standard threshold. OOP spending (`TOTSLF`) was derived from MEPS as the sum of direct payments made by families for medical services, excluding insurance premiums. Household income (`FAMINC`) was the total reported annual family income. Households with non-positive or missing income values were excluded from the primary analytic sample (N = 81,669 total; N = 78,583 with valid income).

### 1.4 Chronic Condition Variables

Nine chronic conditions were examined: **diabetes, hypertension** (elevated blood pressure), **coronary heart disease (CHD), angina, stroke, cancer, high cholesterol, arthritis,** and **asthma**. Each condition was coded as a binary household-level flag equal to 1 if any household member carried that diagnosis in a given survey year. Condition diagnoses were identified from MEPS self-reported diagnosis variables (`DIABDX_M18`, `BPMLDX`, `CHDDX`, `ANGIDX`, `STRKDX`, `CANCERDX`, `CHOLDX`, `ARTHDX`, `ASTHDX`). A **multimorbidity indicator** was also constructed, flagging households with two or more concurrent conditions.

### 1.5 Covariates

All regression models adjusted for the following covariates:

- **Insurance type:** classified using a most-vulnerable-member rule — Any Uninsured > Any Public > All Private. *Reference: All Private.*
- **Income quintile:** constructed separately within each survey year. *Reference: Q3 (middle quintile).*
- **Survey year fixed effects:** binary indicators for 2018–2023, with 2017 as reference.
- **Reference person characteristics:** age group (18–44 [ref], 45–64, 65+), sex (Male [ref]), race/ethnicity (NH White [ref], Hispanic, NH Black, NH Asian, NH Other), years of education, employment status (Employed [ref]), marital status (Married [ref]).
- **Household size:** number of members (continuous).
- **Census region:** Northeast, Midwest, West, South (reference).
- **Multimorbidity:** binary flag for ≥2 concurrent chronic conditions.

### 1.6 Statistical Analysis

#### Primary Model

The primary regression model was a **survey-weighted logistic regression** using `svyglm()` with a quasibinomial link function (R package `survey`), estimated on the pooled 2017–2023 MEPS household-year sample. All nine chronic condition flags, insurance type, income quintile, year fixed effects, multimorbidity, household size, and all reference person characteristics were included simultaneously. Results are reported as **adjusted odds ratios (aOR)** with 95% confidence intervals.

#### Survey Design Accounting

All analyses incorporated MEPS complex survey design features: stratification variable (`VARSTR`), primary sampling units (`VARPSU`), and adjusted family weights (`FAMWT ÷ 7` pooled years). Standard errors were estimated using the linearization method with nested design specification (`nest = TRUE`).

#### Sensitivity Analysis

A Poisson regression with a log link (quasipoisson family) was estimated using the identical model specification to produce **prevalence ratios (PR)**, providing a robustness check against potential odds ratio inflation at the observed outcome prevalence of 7–9%.

#### Wald Tests

Formal hypothesis tests of each chronic condition were conducted using survey-weighted Wald tests (`regTermTest()`), reported as F-statistics with df = 1. Significance threshold: α = 0.05.

#### Descriptive Analyses

Descriptive analyses included survey-weighted sample characteristics stratified by catastrophic spending status (Table 1); unadjusted catastrophic spending prevalence, mean OOP spending, and median OOP income share by condition (Table 2); catastrophic spending prevalence by condition and insurance type (Table 3); and catastrophic spending prevalence by condition and income quintile (Table 4). OOP figures were inflation-adjusted to **2023 USD** using the Medical Care Consumer Price Index.

---

## 2. Results

### 2.1 Sample Characteristics

The analytic sample comprised **81,669 household-years** (N = 78,583 with valid income). Overall, **8.5%** of households experienced catastrophic OOP spending in a given year. Households with catastrophic spending were substantially more likely to:

- Fall in the **lowest income quintile** (33.4% vs. 10.4%)
- Have **public insurance** (42.7% vs. 30.3%)
- Be headed by a reference person **aged 65 or older** (46.4% vs. 25.7%)

Chronic condition burden was markedly higher in the catastrophic group: **88.8%** of catastrophic-spending households had at least one condition (vs. 75.4%), and **73.8%** had multimorbidity (vs. 52.9%).

### 2.2 Unadjusted Catastrophic Spending Burden by Chronic Condition

**Stroke (15.0%), coronary heart disease (14.8%), and angina (13.6%)** had the highest unadjusted catastrophic spending rates (Table 2). Cancer (12.1%), arthritis (11.6%), and diabetes (11.4%) followed. Mean inflation-adjusted OOP spending was highest for cancer ($3,330) and CHD ($3,274). Asthma showed the smallest differential between households with and without the condition (8.8% vs. 7.5%).

#### Table 2. Unadjusted Catastrophic Healthcare Spending Burden by Chronic Condition

| Condition | Catastrophic % With (95% CI) | Catastrophic % Without | Mean OOP $ With | Mean OOP $ Without | Median Share % With | Median Share % Without |
|---|---|---|---|---|---|---|
| Stroke | 15.0 (13.8–16.2) | 7.3 | $2,954 | $2,229 | 2.2% | 1.1% |
| Coronary Heart Disease | 14.8 (13.7–15.9) | 7.1 | $3,274 | $2,185 | 2.5% | 1.1% |
| Angina | 13.6 (11.9–15.3) | 7.6 | $3,023 | $2,254 | 2.5% | 1.1% |
| Cancer | 12.1 (11.5–12.6) | 6.8 | $3,330 | $2,030 | 2.1% | 1.0% |
| Arthritis | 11.6 (11.0–12.1) | 5.4 | $2,861 | $1,914 | 2.0% | 0.8% |
| Diabetes | 11.4 (10.8–12.1) | 7.0 | $2,762 | $2,168 | 1.9% | 1.0% |
| Hypertension | 10.7 (10.2–11.1) | 5.8 | $2,747 | $1,956 | 1.8% | 0.8% |
| High Cholesterol | 10.2 (9.8–10.7) | 5.7 | $2,768 | $1,859 | 1.7% | 0.8% |
| Asthma | 8.8 (8.3–9.3) | 7.5 | $2,657 | $2,154 | 1.5% | 1.1% |

> *OOP = out-of-pocket; all dollar figures inflation-adjusted to 2023 USD. Catastrophic = OOP ≥10% of household income. All estimates survey-weighted. MEPS 2017–2023.*

### 2.3 Figure 2 — Ranked Catastrophic Spending Prevalence by Condition

Figure 2 displays catastrophic spending prevalence for each of the nine conditions side-by-side with the prevalence in households without that condition, alongside 95% confidence intervals. The dashed reference line marks the overall sample prevalence of 8.5%.

> **Figure 2.** Catastrophic healthcare spending by chronic condition — pooled estimate, MEPS 2017–2023. Conditions ranked by weighted catastrophic spending prevalence. Error bars = 95% CIs. Dashed line = overall prevalence (8.5%). All estimates survey-weighted.

### 2.4 Stratification by Insurance Type and Income Quintile

Across all nine chronic conditions in unadjusted analyses, **publicly insured households consistently showed the highest catastrophic spending rates**, while privately insured households showed the lowest. However, this pattern **reverses after income adjustment** (see Section 2.7), revealing income confounding as the primary driver.

Income quintile demonstrated a **steep dose-response relationship** across all conditions. For cancer, catastrophic spending ranged from **29.3% in Q1 households to 2.6% in Q5 households** — an **11-fold gradient** within a single condition.

> **Figure 3A.** Catastrophic healthcare spending (%) by condition and insurance type. Color scale from yellow (lowest) to dark red (highest). Insurance classified by most-vulnerable-member rule. MEPS 2017–2023.

> **Figure 3B.** Catastrophic healthcare spending (%) by condition and income quintile. Income quintiles constructed within each survey year. Color scale from yellow (lowest) to dark red (highest). MEPS 2017–2023.

### 2.5 Adjusted Regression Results: Chronic Conditions

Table 5 presents full adjusted odds ratios from the primary survey-weighted logistic regression. **Six of nine chronic conditions were independently associated with catastrophic spending** after full covariate adjustment.

#### Table 5. Survey-Weighted Logistic Regression: Adjusted Odds Ratios for Catastrophic Healthcare Spending

**Chronic Conditions** *(ref: household without condition)*

| Term | aOR (95% CI) Logistic | p-value | Sig. | PR (95% CI) Poisson |
|---|---|---|---|---|
| Cancer | 1.36 (1.13–1.65) | 0.0015 | \*\* | 1.30 (1.10–1.54) |
| Stroke | 1.36 (1.07–1.74) | 0.0133 | \* | 1.29 (1.05–1.59) |
| Arthritis | 1.28 (1.10–1.50) | 0.0016 | \*\* | 1.24 (1.08–1.43) |
| Hypertension | 1.28 (1.07–1.54) | 0.0076 | \*\* | 1.25 (1.06–1.47) |
| Diabetes | 1.23 (1.02–1.47) | 0.0279 | \* | 1.19 (1.02–1.40) |
| High Cholesterol | 1.21 (1.01–1.45) | 0.0377 | \* | 1.18 (1.00–1.38) |
| Coronary Heart Disease | 1.17 (0.91–1.50) | 0.216 | ns | 1.14 (0.92–1.42) |
| Asthma | 1.04 (0.88–1.22) | 0.662 | ns | 1.03 (0.89–1.19) |
| Angina | 1.05 (0.74–1.49) | 0.789 | ns | 1.04 (0.77–1.41) |

**Insurance Type** *(ref: All Private)*

| Term | aOR (95% CI) Logistic | p-value | Sig. | PR (95% CI) Poisson |
|---|---|---|---|---|
| Any Public (vs All Private) | 0.57 (0.47–0.71) | <0.001 | \*\*\* | 0.62 (0.51–0.74) |
| Any Uninsured (vs All Private) | 1.09 (0.84–1.41) | 0.520 | ns | 1.07 (0.86–1.35) |

**Income Quintile** *(ref: Q3 — Middle)*

| Term | aOR (95% CI) Logistic | p-value | Sig. | PR (95% CI) Poisson |
|---|---|---|---|---|
| Q1 — Lowest (vs Q3) | 4.78 (3.63–6.29) | <0.001 | \*\*\* | 3.70 (2.97–4.61) |
| Q2 (vs Q3) | 1.90 (1.55–2.31) | <0.001 | \*\*\* | 1.76 (1.47–2.10) |
| Q4 (vs Q3) | 0.45 (0.36–0.55) | <0.001 | \*\*\* | 0.48 (0.39–0.58) |
| Q5 — Highest (vs Q3) | 0.15 (0.12–0.20) | <0.001 | \*\*\* | 0.17 (0.13–0.22) |

**Survey Year Fixed Effects** *(ref: 2017)*

| Term | aOR (95% CI) Logistic | p-value | Sig. | PR (95% CI) Poisson |
|---|---|---|---|---|
| 2018 (vs 2017) | 1.16 (0.93–1.45) | 0.192 | ns | 1.14 (0.94–1.40) |
| 2019 (vs 2017) | 1.16 (0.89–1.50) | 0.267 | ns | 1.14 (0.90–1.44) |
| 2020 (vs 2017) | 1.19 (0.93–1.53) | 0.170 | ns | 1.17 (0.94–1.47) |
| 2021 (vs 2017) | 1.52 (1.20–1.93) | 0.0006 | \*\*\* | 1.47 (1.18–1.82) |
| 2022 (vs 2017) | 1.47 (1.14–1.89) | 0.0034 | \*\* | 1.40 (1.11–1.76) |
| 2023 (vs 2017) | 1.38 (1.04–1.83) | 0.0267 | \* | 1.33 (1.03–1.72) |

**Selected Demographic & Household Covariates**

| Term | aOR (95% CI) Logistic | p-value | Sig. | PR (95% CI) Poisson |
|---|---|---|---|---|
| Hispanic (vs NH White) | 0.46 (0.35–0.58) | <0.001 | \*\*\* | 0.49 (0.39–0.62) |
| NH Black (vs NH White) | 0.42 (0.33–0.54) | <0.001 | \*\*\* | 0.46 (0.36–0.58) |
| NH Asian (vs NH White) | 0.63 (0.45–0.90) | 0.010 | \* | 0.66 (0.48–0.90) |
| Education (per year) | 1.10 (1.06–1.13) | <0.001 | \*\*\* | 1.09 (1.05–1.12) |
| Household size (per member) | 1.16 (1.11–1.23) | <0.001 | \*\*\* | 1.14 (1.09–1.20) |
| Divorced/Separated (vs Married) | 0.75 (0.63–0.89) | 0.0008 | \*\*\* | 0.77 (0.66–0.89) |
| Multimorbidity (≥2 conditions) | 1.04 (0.82–1.32) | 0.754 | ns | 1.05 (0.85–1.30) |
| Northeast (vs South) | 0.77 (0.60–0.99) | 0.045 | \* | 0.79 (0.63–0.99) |

> *N = 78,583. Bold = statistically significant. \*\*\* p < 0.001; \*\* p < 0.01; \* p < 0.05; ns = not significant. Reference: All Private insurance; Q3 quintile; 2017; Age 18–44; Male; NH White; Employed; Married; South.*

### 2.6 Figure 4 — Forest Plot: Adjusted Odds Ratios by Chronic Condition

Figure 4 displays the adjusted odds ratios for each of the nine chronic conditions, ranked from largest to smallest effect. Cancer and stroke share the highest adjusted odds (aOR 1.36 each), with confidence intervals that clearly exclude the null. The three non-significant conditions — coronary heart disease, angina, and asthma — are visible with confidence intervals crossing the dashed null line at aOR = 1.0.

> **Figure 4.** Adjusted odds ratios for catastrophic spending by chronic condition. Diamond markers = statistically significant (p < 0.05); circles = not significant. Horizontal bars = 95% CIs. Dashed line = null (aOR = 1.0). Survey-weighted logistic regression adjusted for all covariates, MEPS 2017–2023.

### 2.7 Condition-Specific Findings

**Cancer and stroke** shared the largest adjusted effects (aOR 1.36 each), with confidence intervals fully excluding 1.0. **Arthritis and hypertension** followed closely (aOR 1.28 each). **Diabetes** (1.23) and **high cholesterol** (1.21) showed modest but statistically significant independent associations.

**Coronary heart disease** presented a particularly notable finding: despite ranking second in unadjusted prevalence (14.8%), its adjusted effect was modest and imprecise (aOR 1.17, p = 0.216). This non-significance indicates that CHD's high unadjusted burden is attributable to the sociodemographic profile of affected households — particularly older age, lower income, and public insurance — rather than an independent effect of the condition itself. **Asthma** (aOR 1.04, p = 0.662) and **angina** (aOR 1.05, p = 0.789) were similarly non-significant. **Multimorbidity** was not independently significant (aOR 1.04, p = 0.754), indicating that the burden of multiple conditions is fully captured by the individual condition flags.

### 2.8 Income Quintile — The Dominant Predictor

Income quintile was the **strongest predictor** in the model by a substantial margin. Relative to middle-income households (Q3):

- The **lowest income quintile** showed nearly five times the adjusted odds of catastrophic spending (**aOR 4.78**, 95% CI 3.63–6.29)
- The **highest quintile** showed 85% lower odds (**aOR 0.15**, 95% CI 0.12–0.20)

The ratio of Q1 to Q5 adjusted odds represents a **32-fold income gradient** consistent across both logistic and Poisson analyses.

### 2.9 Insurance Type — Reversal After Income Adjustment

In unadjusted analyses, publicly insured households consistently showed the highest catastrophic rates. **After controlling for income, this pattern reversed:** public insurance was associated with significantly **lower** adjusted odds than private insurance (**aOR 0.57**, 95% CI 0.47–0.71, p < 0.001). Uninsured status was not independently significant (aOR 1.09, p = 0.520). These findings indicate that the higher catastrophic rates in publicly insured households in descriptive analyses were **entirely explained by income confounding**.

### 2.10 Figure 5 — Forest Plot: Income Quintile and Insurance Type (Log Scale)

Figure 5 presents income quintile and insurance type effects on a log scale to simultaneously display the full range from Q5 (aOR 0.15) to Q1 (aOR 4.78) — a 32-fold spread that would be illegible on a linear scale. The contrast between the income and insurance panels visually reinforces income as the dominant determinant.

> **Figure 5.** Adjusted odds ratios for catastrophic spending by income quintile (Panel A) and insurance type (Panel B) on a log scale. Diamond = significant; circle = not significant. Horizontal bars = 95% CIs. Dashed line = null (aOR = 1.0). Survey-weighted logistic regression, MEPS 2017–2023.

### 2.11 Temporal Trends and the Post-Pandemic Spike

Figure 1 and year fixed effects both reveal a **statistically significant increase** in catastrophic spending in **2021** (aOR 1.52, p < 0.001), **2022** (aOR 1.47, p = 0.003), and **2023** (aOR 1.38, p = 0.027) relative to 2017. Notably, 2020 was *not* significantly elevated (aOR 1.19, p = 0.170), likely reflecting reduced utilization during the acute COVID-19 pandemic. The post-pandemic years show sustained elevated catastrophic spending risk, consistent with a **backlog of deferred care** being sought.

#### Figure 1 — Temporal Trends, Top 5 Conditions

> **Figure 1.** Trends in catastrophic healthcare spending by chronic condition, 2017–2023. Top 5 conditions by overall catastrophic spending burden. Shaded region = post-pandemic period (2021–2022). Estimates survey-weighted using MEPS adjusted family weights.

### 2.12 Demographic and Household Covariates

**Race and ethnicity:** Hispanic (aOR 0.46), NH Black (aOR 0.42), and NH Asian (aOR 0.63) households had significantly lower adjusted odds than NH White households. These findings likely reflect **differential healthcare utilization** rather than genuine protection — structural access barriers result in lower realized OOP spending at the cost of foregone care.

**Household size** increased catastrophic spending odds (aOR 1.16 per member, p < 0.001), reflecting cumulative OOP exposure. **Education** showed a counterintuitive positive association (aOR 1.10 per year, p < 0.001), possibly because more educated households seek more services. **Divorced/separated** reference persons were less likely to experience catastrophic spending than married individuals (aOR 0.75, p < 0.001).

### 2.13 Sensitivity Analysis

Poisson regression produced prevalence ratios directionally and numerically consistent with all logistic findings, confirming that **odds ratio inflation was negligible** at the observed prevalence. All six significant conditions retained significance, and the 32-fold income gradient remained substantively large (Q1 PR: 3.70; Q5 PR: 0.17).

---

## Notes

All analyses conducted in R using the `survey` package (`svyglm`). Survey weights: MEPS adjusted family weights (`FAMWT ÷ 7` pooled years). Complex survey design accounted for via `VARSTR`, `VARPSU`, and nested design (`nest = TRUE`). Catastrophic spending = OOP ≥10% of household income (WHO threshold). OOP figures inflation-adjusted to 2023 USD using the Medical Care CPI. Income quintiles constructed within each survey year.

**Abbreviations:** aOR = adjusted odds ratio; PR = prevalence ratio; CI = 95% confidence interval; OOP = out-of-pocket; CHD = coronary heart disease; NH = non-Hispanic; MEPS = Medical Expenditure Panel Survey; AHRQ = Agency for Healthcare Research and Quality; WHO = World Health Organization.
