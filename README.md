# Hospital readmissions among patients with diabetes

[Open the interactive dashboard](https://diabetes-readmission-dashboard.onrender.com/) · [Read the analysis notebook](notebooks/EDA.ipynb) · [View the Streamlit code](app.py)

**Which patients had the highest readmission rate, and which group accounted for the most readmissions?** I explored both questions using 101,766 hospital encounters recorded across 130 U.S. hospitals between 1999 and 2008. This project was part of the TripleTen Data Science bootcamp.

## What the data shows

Of the **69,973 patients** in the final analysis, **6,277 (8.97%)** returned in under 30 days. The rate rose with the number of inpatient stays recorded in the previous year.

![Readmission rates for zero, one, two, three and four or more prior inpatient stays were 8.12%, 12.89%, 18.52%, 23.76% and 29.33%, respectively.](https://raw.githubusercontent.com/meyer-andre/meyer-andre/2bf852fa8cc7243b5ca1fadf7e0966e8e5a4cfb9/assets/readmission-rates.png)

- **Highest rate.** Among 433 patients with four or more prior inpatient stays, 127 returned in under 30 days (29.33%).
- **Largest number of cases.** Among 61,782 patients with no prior inpatient stay, 5,015 returned (8.12%). That group accounted for **79.9% of all readmissions** in the analysis.

The difference comes down to group size. The group with the lowest rate contained nearly nine out of ten patients. Looking at rates alone would hide where most readmissions occurred.

## Explore the results

The [notebook](notebooks/EDA.ipynb) compares prior inpatient stays, age, length of stay, emergency visits and outpatient visits. The [Streamlit dashboard](https://diabetes-readmission-dashboard.onrender.com/) focuses on two interactive Plotly charts. The notebook and dashboard are in Portuguese.

| Select in the dashboard | What to look for |
| --- | --- |
| **Histograma do tempo de internação** | The number of patients at each length of stay, from 1 to 14 days. The most frequent stay was 3 days. |
| **Dispersão: visitas à emergência x taxa de reinternação** | Readmission rates by emergency visits in the prior year. Point size represents the number of patients. The group with three or more visits had 70 readmissions among 429 patients (16.32%). |

## How I defined the cohort

1. I kept the first row for each `patient_nbr` in file order. This gave each patient one observation and reduced 101,766 encounters to 71,518 patients.
2. I excluded 1,545 records with discharge codes `11, 13, 14, 19, 20, 21` for death or hospice care.
3. Within each group, I divided the count of records labeled `readmitted == "<30"` by the total number of patients in that group.

The first recorded stay may be one of many in a patient's lifetime. These are unadjusted comparisons in a historical sample. They cannot establish why someone returned or predict an individual patient's outcome.

## Run locally

Use Python and pip. I tested the analysis with Python 3.14 and pandas 3.1.

```bash
git clone https://github.com/meyer-andre/diabetes-readmission-dashboard.git
cd diabetes-readmission-dashboard
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open [localhost:10000](http://localhost:10000) and select either checkbox. The repository includes [the CSV](diabetes_hospitals.csv) and the [Streamlit port configuration](.streamlit/config.toml).

To run the notebook, use the same virtual environment from the repository root. Launch Jupyter from `notebooks/` so the relative path to the CSV resolves correctly.

```bash
python -m pip install jupyterlab nbformat numpy
cd notebooks
python -m jupyterlab EDA.ipynb
```

## Data source

Clore, J., Cios, K., DeShazo, J., & Strack, B. (2014). [Diabetes 130-US Hospitals for Years 1999–2008](https://doi.org/10.24432/C5230J). UCI Machine Learning Repository. The dataset is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cohort selection and grouping above are specific to this analysis.
