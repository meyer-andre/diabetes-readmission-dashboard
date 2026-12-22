# Diabetes Patient Readmission Dashboard

Interactive Streamlit dashboard on hospital readmission of patients with
diabetes, developed during the TripleTen Data Science bootcamp (Sprint 5).

## The project

The dataset contains 101,766 hospital encounters of patients with diabetes
across 130 hospitals in the United States, from 1999 to 2008 (UCI Diabetes
dataset). The central question of the analysis is: which factors are
associated with patient readmission within 30 days of discharge?

The exploratory analysis is in `notebooks/EDA.ipynb`. There, the data is
cleaned (`?` values converted to null, first encounter per patient, deaths
and hospice discharges excluded) and factors are compared by their 30-day
readmission rate. The main finding: the number of previous inpatient stays
is the factor that separates risk the most, from 8.12% among patients with
no previous stay to 29.33% among those with 4 or more. Length of stay and
previous emergency visits have an intermediate effect; age and outpatient
visits barely separate risk.

## The application

`app.py` is the interactive showcase of the analysis. It loads
`diabetes_hospitals.csv`, applies the same cohort as the notebook (unique
patients, excluding deaths and hospice) and offers two charts, toggled by
checkboxes:

- **Length of stay histogram**: distribution of days spent in hospital,
  with the patient count on each bar.
- **Emergency visits vs. readmission rate scatter plot**: 30-day
  readmission rate by number of emergency visits in the previous year,
  with each point sized by the number of patients.

## Technologies

- Python
- pandas
- Plotly Express
- Streamlit

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Live application

Render URL:

https://diabetes-readmission-dashboard.onrender.com
