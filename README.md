# Week 1 Assessment: HR Analysis
Status: ready for review

## Setup
    python -m venv .venv
    source .venv/Scripts/activate
    pip install -r requirements.txt
    cp .env.example .env
    python src/task1.py
    python src/task2.py

Then open notebooks/analysis.ipynb and click Run All.

## Findings (2 missing salaries median-filled)
1. There are 8 employees: IT 3, HR 2, Sales 2, Finance 1.
2. Finance has the highest average salary (90,000, one employee).
3. Sales has the lowest average salary (41,000).
4. IT is the largest team, averaging about 63,667.
5. Marketing has a budget but no employees.
