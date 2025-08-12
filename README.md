# **Linking Wildfire Intensity to PM2.5 Spikes and ER Visits in BC**
## Statistical Analysis and Predictive Modeling


### Project Overview
This project investigates the relationship between wildfire activity, PM2.5 air quality anomalies, and emergency room (ER) visits in British Columbia (BC).

**This study provides statistical and machine learning evidence that nearby, high-intensity wildfires are a primary driver of acute PM2.5 spikes in Metro Vancouver, and that these air quality anomalies are closely linked to increases in ER visits - particularly among older adults.**

This project integrates satellite wildfire detections (NASA FIRMS), ground-based PM2.5 measurements from Metro Vancouver air quality stations, and emergency department (ER) visit statistics for British Columbia to:
1. Identify and characterize PM2.5 anomaly events using z-score thresholds.
2. Test three hypotheses linking wildfire activity to PM2.5 anomalies:
    - Temporal proximity (same-day vs delayed effects)
    - Spatial proximity (distance from wildfires to monitoring stations)
    - Fire intensity (maximum FRP values)
3. Explore predictive modeling of ER visit patterns using wildfire metrics and PM2.5 anomalies.

The analysis quantifies the temporal, spatial, and intensity-based relationships between wildfire activity and air quality spikes, and evaluates how these factors influence healthcare demand.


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
1.  **Hypothesis 1: Temporal Link Between Wildfires and PM2.5 Anomalies**
    - **Method:** For each PM2.5 anomaly day (z-score > 2), calculated the minimum days to the nearest wildfire detection (NASA FIRMS). Compared to an equal-sized control group of random non-anomaly days using a two-sample t-test.
    - **Result:** Mean and median lags for anomaly days were both 0.0 days, showing anomalies almost always coincided with wildfire detections. Control days had much larger gaps. t = -5.48, p < 0.00001: strong evidence anomalies occur significantly sooner relative to fires than random days.
    - **Conclusion:** Immediate temporal link — PM2.5 spikes are direct same-day consequences of wildfire events.

2.  **Hypothesis 2: Spatial Link Between Wildfires and PM2.5 Anomalies**
    - **Method:** For each anomaly day, computed the minimum distance to the nearest wildfire within the preceding 7 days using the   Haversine formula. Compared to random non-anomaly days via t-test.
    - **Result:** Anomalies were linked to wildfires typically within ~9 km; control days often >15 km. t = −3.72, p = 0.0005.
    - **Conclusion:** PM2.5 anomalies are significantly more likely when wildfires are geographically close to monitoring stations.

3.  **Hypothesis 3: Wildfire Intensity (FRP) and PM2.5 Anomalies**
    - **Method:** For each anomaly day, recorded the maximum FRP in the preceding 7 days and compared to random non-anomaly days via t-test.
    - **Result:** Anomaly days showed much higher FRP (often 1500–2000 MW; some >2000 MW) vs controls (<500 MW). p < 0.00001.
    - **Conclusion:** High-intensity wildfires are far more likely to produce detectable PM2.5 spikes.

4.  **Machine Learning – Predicting ER Visits**
    - **Method:** Random Forest Regressor trained to predict monthly ER visits (total + age groups) from wildfire metrics (max FRP, sum FRP, 7-day fire count) and PM2.5 anomaly counts. Age-specific and total models evaluated using R², RMSE, and trend comparison.
    - **Results:** 
        - Best fit: Ages 65+ (R² = 0.89): ER visits closely follow wildfire/PM2.5 patterns
        - Lowest fit: Ages 0 to 4 (R² = 0.42)
        - Total ER Visits: R² = 0.81, RMSE = 2900; seasonal trends captured, extreme peaks underestimated
        - Most important predictors: FRP-based features; PM2.5 anomalies more informative than raw PM2.5 averages.
    - **Conclusion:** Wildfire metrics explain a substantial share of ER visit variability, especially in older adults; underestimation of extremes likely due to limited anomaly samples and lack of meteorological variables.

### Tech Stack
1. Python: pandas, numpy, matplotlib, seaborn
2. SciPy: Statistical tests (t-test, ANOVA)
3. scikit-learn: Random Forest and evaluation metrics
4. Jupyter Notebook for analysis and visualization

### Future Improvements
- Balance dataset using anomaly-focused models
- Incorporate wind and weather data for causal insights
- Possibly build a real-time wildfire smoke early warning system