import pandas as pd
import os

# This program loads two wildfire satellite data of Canada and US, and 
# apply regional filter for the west coast area nearby province of British Columbia. 
# The program combines two data sets into one file for further analysis. 

def filter_region(df, lat_min, lat_max, lon_min, lon_max):
    return df[
        (df['latitude'] >= lat_min) & (df['latitude'] <= lat_max) &
        (df['longitude'] >= lon_min) & (df['longitude'] <= lon_max)
    ]

def load_and_filter_fire_data(canada_path, usa_path):
    # Load both datasets
    df_canada = pd.read_csv(canada_path)
    df_usa = pd.read_csv(usa_path)

    # Apply region filters
    bc = filter_region(df_canada, 48, 60, -140, -113)
    alberta = filter_region(df_canada, 48, 60, -120, -110)
    yukon = filter_region(df_canada, 59, 70, -141, -123)

    washington = filter_region(df_usa, 45, 49, -125, -117)
    oregon = filter_region(df_usa, 42, 46, -125, -116)
    idaho = filter_region(df_usa, 42, 49, -117, -111)

    # Combine all
    combined = pd.concat([bc, alberta, yukon, washington, oregon, idaho], ignore_index=True)

    return combined

def main():
    canada_file = 'data_original/fire/fire_archive_SV-C2_641012.csv'
    usa_file = 'data_original/fire/fire_archive_SV-C2_642596.csv'
    output_file = 'data_processed/combined_fire_data.csv'
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    combined_df = load_and_filter_fire_data(canada_file, usa_file)
    combined_df.to_csv(output_file, index=False)

    print(f"Combined fire data saved: {output_file}")
    print(f"Total rows: {len(combined_df)}")

if __name__ == '__main__':
    main()


