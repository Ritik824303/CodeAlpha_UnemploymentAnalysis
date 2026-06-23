import pandas as pd

df = pd.read_csv("Unemployment in India.csv")

print("Dataset Loaded Successfully")

print("\nRows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Info:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())
print("\nRows Before Cleaning:", len(df))

df = df.dropna()

print("Rows After Cleaning:", len(df))
print("\nStatistics:")
print(df.describe())
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))

df[" Estimated Unemployment Rate (%)"].hist(bins=20)

plt.title("Distribution of Unemployment Rate")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Frequency")

plt.show()
state_unemployment = df.groupby("Region")[" Estimated Unemployment Rate (%)"].mean()

top10 = state_unemployment.sort_values(ascending=False).head(10)

plt.figure(figsize=(10,5))
top10.plot(kind="bar")

plt.title("Top 10 States by Average Unemployment Rate")
plt.xlabel("State")
plt.ylabel("Average Unemployment Rate (%)")

plt.show()
area_analysis = df.groupby("Area")[" Estimated Unemployment Rate (%)"].mean()

plt.figure(figsize=(6,4))
area_analysis.plot(kind="bar")

plt.title("Rural vs Urban Unemployment Rate")
plt.xlabel("Area")
plt.ylabel("Average Unemployment Rate (%)")

plt.show()
df[" Date"] = pd.to_datetime(df[" Date"])

covid_data = df[df[" Date"] >= "2020-03-01"]

plt.figure(figsize=(12,5))

plt.plot(
    covid_data[" Date"],
    covid_data[" Estimated Unemployment Rate (%)"]
)

plt.title("Unemployment Rate During COVID-19")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")

plt.show()