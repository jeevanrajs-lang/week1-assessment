#!/usr/bin/env python
# coding: utf-8

# Week 1 assessment
# Employee data analysis
# 
# this notebook analyses employee salaries, departments and distribution.

# In[13]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

root = Path.cwd()
if root.name == "notebooks":
     root = root.parent

df = pd.read_csv(root / "data/employees.csv")
df


# Employee salary analysis 

# In[14]:


print("Total employees:", len(df))
print("Average salary:", df["salary"].mean())
print("Highest salary:", df["salary"].max())
print("Lowest salary:", df["salary"].min())


# Department analysis

# In[15]:


summary = df.groupby("department").agg(
headcount=("id", "count"),
average_salary=("salary", "mean"),
maximum_salary=("salary", "max")
)

summary


# Department Headcount chart

# In[16]:


summary["headcount"].plot(
kind="bar",
color="steelblue",
label="Employees"
)

plt.title("Employee Count by Department")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.show()


# Performance testing by %timeit

# In[17]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in range(1000)]')


# - The company has 8 employees.
# - IT has the highest headcount of 3.
# - The average salary is Rs. 58,500.
# - The highest salary is Rs. 90,000.
# - Four employees are located in Chennai.
