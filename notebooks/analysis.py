#!/usr/bin/env python
# coding: utf-8

# # Week 1 HR Analysis
# ## Setup

# In[13]:


from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path.cwd() if (Path.cwd() / "data").exists() else Path.cwd().parent
DATA, REPORTS = ROOT / "data", ROOT / "reports"
REPORTS.mkdir(exist_ok=True)


# ## NumPy: student marks

# In[14]:


marks = np.array([[78, 85, 69], [90, 88, 92], [56, 64, 70], [82, 75, 80]])
print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1).round(2))
print("Subject averages:", marks.mean(axis=0))
graced = np.minimum(marks + 5, 100)  # broadcasting, limited to 100
print("With grace marks:\n", graced)
weights = np.array([0.4, 0.3, 0.3])
print("Weighted scores:", np.dot(graced, weights).round(2))


# ## Pandas: explore the data
# 

# In[15]:


emp = pd.read_csv(DATA / "employees.csv")
emp.info()
print(emp.describe())
print(emp.loc[emp["city"] == "Chennai", ["name", "salary"]])
print(emp.iloc[:3, :3])
print(emp[(emp["department"] == "IT") & (emp["salary"] > 65000)])


# ## Cleaning
# Duplicates are removed first so they do not skew the median.

# In[16]:


dirty = pd.read_csv(DATA / "employees_dirty.csv")
print("Missing:", dirty["salary"].isna().sum(), "| Duplicates:", dirty.duplicated().sum())
clean = dirty.drop_duplicates().copy()
clean["salary"] = clean["salary"].fillna(clean["salary"].median()).astype(int)
clean[["department", "city"]] = clean[["department", "city"]].astype("category")
print(clean)
print(clean.dtypes)


# ## Group and merge

# In[17]:


summary = (clean.groupby("department", observed=True)
           .agg(headcount=("id", "count"), avg_salary=("salary", "mean"),
                max_salary=("salary", "max"))
           .reset_index())
print(summary)
dept = pd.read_csv(DATA / "departments.csv")
for how in ["inner", "left", "outer"]:
    print(f"\n{how} join")
    print(pd.merge(clean, dept, on="department", how=how))
outer = pd.merge(clean, dept, on="department", how="outer")
print("Departments with no employees:", outer.loc[outer["id"].isna(), "department"].tolist())


# ## Timing

# In[18]:


get_ipython().run_line_magic('timeit', 'clean.groupby("department", observed=True)["salary"].mean()')


# In[19]:


def save(title, xlabel, ylabel, filename):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.legend()
    plt.tight_layout()
    plt.savefig(REPORTS / filename, dpi=150)
    plt.show()
    plt.close()


# In[20]:


plt.bar(summary["department"].astype(str), summary["avg_salary"], label="Average salary")
save("Average salary by department", "Department", "Salary", "bar.png")


# In[21]:


plt.hist(clean["salary"], bins=5, edgecolor="black", label="Employees")
save("Salary distribution", "Salary", "Employees", "histogram.png")


# In[22]:


plt.scatter(clean["id"], clean["salary"], label="Employee")
save("Salary vs employee ID", "Employee ID", "Salary", "scatter.png")


# In[23]:


ordered = clean["salary"].sort_values().reset_index(drop=True)
plt.plot(range(1, len(ordered) + 1), ordered, marker="o", label="Salary")
save("Salaries from lowest to highest", "Rank", "Salary", "line.png")


# ## Charts: insights
# - *Bar:* Finance has the highest average (90,000, one person), Sales the lowest (41,000).
# - *Histogram:* Most salaries are from 48,000 to 60,000 (5 of 8).
# - *Scatter:* Salary does not rise steadily with employee ID.
# - *Line:* The largest jump is from 30,000 to 48,000.
