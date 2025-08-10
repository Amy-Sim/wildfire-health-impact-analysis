# **Linking Wildfire Intensity to PM2.5 Spikes and ER Visits in BC**
## Statistical Analysis and Predictive Modeling


### Project Overview
This project investigates the relationship between wildfire activity, PM2.5 air quality anomalies, and emergency room (ER) visits in British Columbia (BC).

I combined satellite fire data, ground-based PM2.5 measurements, and ER visit statistics to:
- Detect and analyze PM2.5 anomaly events
- Test hypotheses on wildfire impact and ER visit patterns
- Build a predictive model for anomaly detection


### Datasets
1. NASA Earth Data – Wildfire Activity
    - Source: VIIRS I-Band 375 m Active Fire Data
    - https://www.earthdata.nasa.gov/data/instruments/viirs/viirs-i-band-375-m-active-fire-data
    - Coverage: Historical active fire detections from 2020 to 2025
    - Region: Canada and the United States
    - Key Features:
        - Geographic coordinates (latitude & longitude) of fire detections
        - Date and time of acquisition
        - Fire Radiative Power (FRP)
        - Confidence levels and satellite metadata

2. Environment Canada – Air Quality Data
    - Source: BC Air Data Archive
    - https://www2.gov.bc.ca/gov/content/environment/air-land-water/air/air-quality/current-air-quality-data/bc-air-data-archive
    - Stations: 3 sites in Metro Vancouver, British Columbia:
        - Burnaby South
        - Surrey East
        - Vancouver International Airport
    - Metadata: Station locations and details stored in data_original/stations/station_info.csv
    - Time Frame: Daily measurements from 2020 to 2025
    - Key Features:
        - PM2.5 concentration
        - Other standard air quality parameters (e.g. NO₂, O₃, SO₂) depending on station instrumentation
        - Timestamped measurements aggregated to daily averages for analysis

3. Canadian ER Visits – Health Outcomes
    - Source: Canadian Institute for Health Information (CIHI)
    - https://www.cihi.ca/en/access-data-and-reports/data-tables
    - Search Keyword: “Emergency Department”
    - Data Type: Monthly ER visit counts, 2020–2025
    - Geography: British Columbia (B.C.) with Canadian-wide availability
    -  Key Features:
        - Total ER visits
        - Breakdown by age group and sex
    - Aggregated monthly totals for time-series health impact analysis


### Project Structure
```bash
airquality/                  # Not all data files are included
│
├── data_original/           # Raw ER and satellite data
├── data_processed/          # Cleaned & aggregated datasets
├── data_intermediate/       # .csv outputs for by-age and total ER visits
|
├── output/                  # Figures and maps generated 
│
├── script/
│   ├── cleaning_data/       # Data extraction and preprocessing scripts
│   ├── data_visual/         # Visualization notebooks and interactive fire maps
│   └── hypothesis_ML/       # Hypothesis tests & ML modeling notebooks
│
└── README.md                # Project documentation

# Some files with *_sample.csv and fire_map_*_sample.html are reduced size sample files
```

### Key Analyses
1.  Hypothesis 1: Temporal Link Between Wildfires and PM2.5 Anomalies
    Test to see if: PM2.5 anomalies are more likely to occur within a short time period after wildfire detections
    Result: Anomalies often occur on the same day as wildfire detections
    Significance: statistically significant (p < 0.001)   

2.  Hypothesis 2: Spatial Proximity and PM2.5 Anomalies
    Test to see if: PM2.5 anomalies are more likely to occur when wildfires are closer to the monitoring stations
    Result: Anomalies correlate with nearby fires (~7–8 km)
    Significance: statistically significant (p ≈ 0.001)

3.  Hypothesis 3: Wildfire Intensity (FRP) and Anomalies
    Test to see if: PM2.5 anomalies are more likely to occur when stronger wildfires (high FRP) are present within the preceding 7 days
    Result: High FRP precedes PM2.5 spikes
    Significance: statistically significant (p < 0.00001)

4.  Machine Learning – Predicting PM2.5 Anomaly Days
    Objective: Predict the occurrence of PM2.5 anomaly days using recent wildfire and ER visit trends
    Model: Random Forest Classifier
    Features:
        - Wildfire metrics: 7-day maximum FRP, 7-day sum FRP, fire day count in the past week
        - Health metrics: Average ER visits in previous 7 days, ER visits on the same day
    Data Preparation:
        - Dataset labeled as anomaly (1) or normal (0) based on PM2.5 z-score thresholds
        - Train/test split by time to avoid leakage from future events into training
        - Applied one-hot encoding for categorical variables and numeric passthrough for continuous features via ColumnTransformer
    Performance:
        - Overall Accuracy: 0.99
        - Issue: Recall for anomalies = 0.0 due to severe class imbalance (very few anomaly days)

### Tech Stack
1. Python: pandas, numpy, matplotlib, seaborn
2. SciPy: Statistical tests (t-test, ANOVA)
3. scikit-learn: Random Forest and evaluation metrics
4. Jupyter Notebook for analysis and visualization

### Future Improvements
- Balance dataset using anomaly-focused models
- Incorporate wind and weather data for causal insights
- Possibly build a real-time wildfire smoke early warning system