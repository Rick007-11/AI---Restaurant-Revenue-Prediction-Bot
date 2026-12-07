import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from scipy import stats
from scipy.stats import norm, poisson, shapiro, ttest_1samp, ttest_ind

data=pd.read_csv("customer_sales.csv")
df=pd.DataFrame(data)

# Check skewness and kurtosis
skewness = df['MonthlySpend'].skew()
kurtosis = df['MonthlySpend'].kurt()