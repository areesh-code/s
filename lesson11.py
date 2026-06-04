import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('gapminder(2007).csv')


data.head()

data.isnull().any()

data.info()

sns.set_style('white')
sns.countplot(x=data['continent'])
plt.show()
sns.set_style('whitegrid')
sns.countplot(x=data['continent'])
plt.show()
sns.set_style('darkgrid')
sns.countplot(x=data['continent'])
plt.show()
sns.set_style('ticks')
sns.countplot(x=data['continent'])
plt.show()
sns.set_style('white')
sns.countplot(x=data['continent'])
sns.despine()
plt.show()
sns.set_style('whitegrid')
sns.countplot(x=data['continent'], palette='winter')
plt.show()
sns.set_style('whitegrid')
sns.set_context("paper")
sns.countplot(x=data['continent'], color='Purple')
plt.xticks(rotation=45)
plt.show()
sns.set_style('whitegrid')
sns.set_context("talk")
sns.countplot(x=data['continent'], color='Purple')
plt.xticks(rotation=45)
plt.show()