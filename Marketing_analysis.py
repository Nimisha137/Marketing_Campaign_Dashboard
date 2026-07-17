import pandas as pd

df = pd.read_csv("small_campaign_data.csv")

df["Acquisition_Cost"] = df["Acquisition_Cost"].str.replace("$", "", regex=False)
df["Acquisition_Cost"] = df["Acquisition_Cost"].str.replace(",", "", regex=False)
df["Acquisition_Cost"] = df["Acquisition_Cost"].astype(float)

print(df.head())
print(df.info())
print(df.describe())
print(df.groupby("Channel_Used")["ROI"].mean())
print(df.groupby("Campaign_Type")["Conversion_Rate"].mean())