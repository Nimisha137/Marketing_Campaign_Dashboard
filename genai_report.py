import pandas as pd
import requests

API_KEY = "Write api key here"

df = pd.read_csv("small_campaign_data.csv")

df["Acquisition_Cost"] = df["Acquisition_Cost"].str.replace("$", "", regex=False)
df["Acquisition_Cost"] = df["Acquisition_Cost"].str.replace(",", "", regex=False)
df["Acquisition_Cost"] = df["Acquisition_Cost"].astype(float)

channel_roi = df.groupby("Channel_Used")["ROI"].mean().to_string()
campaign_conversion = df.groupby("Campaign_Type")["Conversion_Rate"].mean().to_string()

prompt = f"""
You are a marketing data analyst. Based on this data, write a short, plain-English 
summary (4-5 sentences) highlighting the best performing channel, the best performing 
campaign type, and one suggestion for improvement.

Average ROI by Channel:
{channel_roi}

Average Conversion Rate by Campaign Type:
{campaign_conversion}
"""

url = "https://api.groq.com/openai/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
payload = {
    "model": "llama-3.1-8b-instant",
    "messages": [{"role": "user", "content": prompt}]
}

response = requests.post(url, headers=headers, json=payload)
result = response.json()

print("=== AI-Generated Marketing Insight Report ===")
print(result["choices"][0]["message"]["content"])