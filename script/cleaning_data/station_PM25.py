import pandas as pd
import os

# This script concatenate PM 2.5 data of three air quality monitoring stations located in BC 

# load data of each station
burnaby = pd.read_csv("data_processed/burnaby_south_all_measured.csv", parse_dates=['Date/Time'])
surrey  = pd.read_csv("data_processed/surrey_all_measured.csv", parse_dates=['Date/Time'])
airport = pd.read_csv("data_processed/van_airport_all_measured.csv", parse_dates=['Date/Time'])

# function to calculate the average of daily PM 2.5
def daily_avg(df, name):
    return df.resample('D', on='Date/Time')['PM25'].mean().reset_index().rename(columns={'PM25': name})

# calculate average of each station
burnaby_pm = daily_avg(burnaby, 'burnaby')
surrey_pm  = daily_avg(surrey,  'surrey')
airport_pm = daily_avg(airport, 'airport')

# merge data and get mean of three stations
merged = burnaby_pm.merge(surrey_pm, on='Date/Time').merge(airport_pm, on='Date/Time')
merged['pm25_avg'] = merged[['burnaby', 'surrey', 'airport']].mean(axis=1)

# save
output_path = "data_processed/pm25_avg_by_date.csv"
os.makedirs("data_processed", exist_ok=True)
merged.rename(columns={'Date/Time': 'date'}).to_csv(output_path, index=False)

print(f"Saved: {output_path}")
