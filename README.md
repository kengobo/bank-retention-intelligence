# Bank Retention Intelligence

An end-to-end retail banking analytics project investigating customer
disengagement, predicting inactivity risk, estimating customer value
and evaluating retention strategies.

**Project status:** In development

## 1. Business Problem

Retail banks face the challenge of identifying customers who are gradually
disengaging from their services. Customers may reduce transaction activity,
move funds to competing institutions, or stop using their accounts without
formally closing them.

This behaviour makes customer attrition difficult to identify using
traditional account closure indicators alone.

At the same time, retention campaigns consume financial and operational
resources. Targeting customers purely on their likelihood of becoming
inactive may result in inefficient spending, particularly when customers
have different economic values and different responses to interventions.

This project investigates how historical banking data can support a more
targeted, measurable and economically informed customer retention strategy.

## 2. Business Objective

Develop an analytical framework that enables a retail bank to identify
early signs of customer disengagement, estimate the economic value at risk,
predict future inactivity and prioritise retention interventions.

The framework will also demonstrate how controlled experiments can be
used to evaluate the effectiveness of retention campaigns using simulated
campaign data.

## 3. Business Decisions Supported

The analysis is designed to support five key management decisions.

| Business decision | Analytical contribution |
|---|---|
| Which customers should be monitored? | Identify accounts showing early signs of declining activity. |
| Which customer segments require attention? | Compare engagement and inactivity patterns across segments. |
| Where is customer value most at risk? | Estimate potential economic exposure using documented value assumptions. |
| Which customers should be prioritised for retention? | Combine predicted inactivity risk, estimated value and intervention costs. |
| Which retention strategies should be expanded? | Demonstrate how experimental evidence can inform campaign investment. |

## 4. Intended Stakeholders

- Head of Retail Banking
- Customer Retention and CRM Teams
- Marketing and Campaign Management Teams
- Finance and Business Planning Teams
- Customer Analytics and Data Science Teams

## 5. Analytical Questions

The project investigates the following questions.

### Customer Behaviour and Retention

1. How does customer activity change over the account lifecycle?
2. How do retention rates vary across account opening cohorts?
3. Which transaction patterns precede prolonged account inactivity?

### Customer Segmentation and Value

4. Which customer segments exhibit the highest inactivity rates?
5. How is estimated customer value distributed across segments?
6. How much estimated customer value is exposed to inactivity risk?

### Predictive Analytics

7. Can historical transaction behaviour predict future account inactivity?
8. Which behavioural and account characteristics contribute most to predicted risk?
9. How effectively can predictive models identify at-risk accounts compared
   with simple business rules?

### Retention Strategy and Experimentation

10. How should the bank prioritise customers under a limited retention budget?
11. Does a simulated retention intervention improve customer activity?
12. Under what assumptions would a retention campaign generate a positive
    return on investment?

### Financial Inclusion: Malawi

13. What patterns of financial access and usage are evident in Malawi's
    Global Findex data?
14. What implications do these patterns have for designing locally relevant
    customer engagement strategies?

## 6. Research Hypotheses

The following hypotheses guide the analytical investigation.
Thresholds are provisional and will be evaluated through
sensitivity analysis.

### H1 — Declining Transaction Frequency

Accounts experiencing a reduction of at least 50% in transaction
frequency over the most recent 90 days, compared with the preceding
90 days, are more likely to become inactive during the subsequent
90 days than accounts with stable or increasing transaction frequency.

### H2 — Declining Account Balances

Accounts experiencing a reduction of at least 80% in average daily
balance over the most recent 90 days, compared with the preceding
90 days, are more likely to become inactive during the subsequent
90 days than accounts with stable or increasing average daily balances.

### H3 — Banking Product Holdings

Accounts with at least one additional banking product linked to
them at the observation date are less likely to become inactive
during the subsequent 90 days than accounts without additional
banking products.

### H4 — Customer Value Concentration

Accounts in the highest estimated value quintile (top 20%) account
for more than 20% of the total estimated annual financial exposure
associated with subsequent 90-day inactivity.

### H5 — Retention Campaign Effectiveness

Customers randomly assigned to receive a retention intervention
are less likely to become inactive during the subsequent 90 days
than customers assigned to the control group.

This hypothesis will be evaluated using simulated campaign data
to demonstrate experimental design and treatment effect estimation.

## 7. Data Sources

### Berka Financial Dataset (PKDD 1999)

The primary dataset contains anonymised banking records from the
Czech Republic, covering customer accounts, financial transactions,
loans, payment orders, cards and regional demographics.

The relational structure supports longitudinal analysis of account
activity, customer segmentation and predictive modelling.

| Table | Description |
|---|---|
| account | Bank account information |
| client | Customer demographic information |
| disp | Customer-to-account relationships |
| trans | Financial transaction history |
| order | Standing payment orders |
| loan | Loan information |
| card | Card information |
| district | Regional socioeconomic indicators |

[Dataset source](https://relational.fel.cvut.cz/dataset/Financial)

### World Bank Global Findex – Malawi

The Malawi module will examine financial access, account ownership
and financial service usage to provide local market context.

This analysis will be conducted independently of the Czech banking data.

[World Bank Global Findex](https://www.worldbank.org/en/publication/globalfindex)

### Simulated Retention Campaign Data

Synthetic campaign data will be generated to demonstrate randomised
experimentation, treatment effect estimation and campaign profitability
analysis.

## 8. Technical Architecture

The planned architecture integrates relational data processing,
analytics engineering, statistical analysis, machine learning
and business intelligence.

```mermaid
flowchart TD
    A[Berka Banking Data] --> B[DuckDB]
    B --> C[dbt Staging Models]
    C --> D[Intermediate Models]
    D --> E[Analytical Data Marts]
    E --> F[Python Analytics and ML]
    E --> G[Power BI]
    F --> G
    H[Simulated Campaign Data] --> I[A/B Testing]
    I --> J[Business Recommendations]
    G --> J
    K[Malawi Global Findex] --> L[Financial Inclusion Analysis]
    L --> J
```

## 9. Technology Stack

| Technology | Application |
|---|---|
| SQL | Data transformation, feature engineering and analytical queries |
| DuckDB | Analytical database |
| dbt Core | Data modelling, testing and documentation |
| Python | Statistical analysis and machine learning |
| pandas | Data manipulation and exploration |
| scikit-learn | Predictive modelling and evaluation |
| LightGBM | Gradient boosting classification |
| SHAP | Model interpretation |
| Power BI | Interactive dashboards and reporting |
| Git and GitHub | Version control and collaboration |
| GitHub Actions | Automated testing and continuous integration |

## 10. Planned Analytical Methodology

1. Data ingestion, profiling and quality assessment.
2. Relational data modelling and automated testing using dbt.
3. Definition of account inactivity and retention metrics.
4. Exploratory data analysis and cohort retention analysis.
5. Customer segmentation using Recency, Frequency and Monetary
   (RFM) analysis.
6. Customer value estimation and financial exposure analysis.
7. Feature engineering and predictive modelling.
8. Out-of-time validation and comparison against baseline models.
9. Model interpretation using SHAP.
10. Simulated A/B testing and campaign profitability assessment.
11. Dashboard development and business recommendations.

## 11. Repository Structure

| Directory | Description |
|---|---|
| data/raw/ | Original datasets stored locally |
| models/ | dbt project and SQL transformations |
| notebooks/ | Exploratory analysis, experimentation and modelling |
| dashboard/ | Power BI reports and screenshots |
| reports/ | Executive summaries and presentations |
| docs/ | Metric definitions, methodology and technical documentation |

## 12. Key Findings

Analysis is currently in progress.

| Area | Finding |
|---|---|
| Account inactivity | Pending |
| Customer segmentation | Pending |
| Financial exposure | Pending |
| Predictive model performance | Pending |
| Simulated campaign effectiveness | Pending |
| Malawi financial inclusion | Pending |

## 13. Business Recommendations

Recommendations will be developed following the analytical and
experimental assessments.

## 14. Limitations and Assumptions

- Account inactivity will serve as a proxy for customer attrition.
- The historical dataset does not directly identify confirmed customer exits.
- Customer value estimates will depend on documented financial assumptions.
- Simulated campaign results cannot establish real-world intervention effectiveness.
- Findings from historical Czech banking data may have limited
  applicability to contemporary African banking markets.

## 15. Reproducibility

Environment setup, data preparation instructions and execution
steps will be documented as the project progresses.

Raw datasets and local database files are excluded from version control.

## 16. Author

**Kennedy Sululu**

MSc Data Science Candidate | BSc Statistics

[GitHub Profile](https://github.com/kengobo)

