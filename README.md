# Marketing Campaign Performance Dashboard

## About this project
I built this project to analyze marketing campaign performance across different channels and campaign types. The goal was to find which channels give the best ROI, which campaign types convert best, and to generate quick, readable insights using a Generative AI API.

## Tools Used
- Python (Pandas) for cleaning and analyzing the data
- Power BI for building the dashboard
- Groq API (Llama model) for generating plain-English insight summaries

## What I found
- YouTube gives the highest average ROI among all channels
- Influencer campaigns have the highest conversion rate
- Email and Facebook also perform well on ROI
- The AI-generated summary highlighted scaling YouTube and influencer partnerships as a key opportunity

## Files
- `marketing_analysis.py` - Python code for data cleaning and analysis
- `genai_report.py` - Script that generates an AI-written insight summary from the analysis
- `small_campaign_data.csv` - dataset used
- `Marketing_Campaign_Dashboard.pbix` - Power BI dashboard file
- `dashboard_screenshot.png` - screenshot of the dashboard

## How to run this
1. Install dependencies: `pip install pandas requests`
2. Run `marketing_analysis.py` to see the data analysis
3. Add your own Groq API key in `genai_report.py`, then run it to generate an AI insight summary
4. Open the `.pbix` file in Power BI Desktop to see the dashboard

## Note
This was my second data analytics project, built as a fresher to practice end-to-end analysis — from raw data to dashboard to AI-generated insights.
