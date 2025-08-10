import pandas as pd
import os
import glob

# This program combines 60 data files obtained from each air quality station 
# (Vancouver airport, Surrey, Burnaby stations). The output files are saved in 
# data_processed folder

def clean_and_merge_all_columns(folder_path, output_file):
    all_files = sorted(glob.glob(os.path.join(folder_path, '*.csv')))
    merged = []

    for file in all_files:
        try:
            # skip 1 row (header); ignore unit row
            df = pd.read_csv(file, skiprows=1)

            # Check for date and time
            if not all(col in df.columns for col in ['Date', 'Time']):
                print(f"Skipping {file} — 'Date' or 'Time' is missing")
                continue

            # 24:00 AM → 00:00
            df['Time'] = df['Time'].astype(str).str.replace('24:00 AM', '00:00', regex=False)

            # generate DateTime
            df['Date/Time'] = pd.to_datetime(
                df['Date'].astype(str).str.strip() + ' ' + df['Time'].astype(str).str.strip(),
                format='%m/%d/%Y %H:%M',
                errors='coerce'
            )

            df = df.dropna(subset=['Date/Time'])

            merged.append(df)

        except Exception as e:
            print(f"Error: processing {file}: {e}")
            continue

    if merged:
        combined_df = pd.concat(merged, ignore_index=True)
        combined_df.to_csv(output_file, index=False)
        print(f"Saved: {output_file} — Total rows: {len(combined_df)}")
    else:
        print(f"No valid data found for {output_file}")


def main():
    stations = {
        'burnaby_south': 'burnaby_south_all_measured.csv',
        'surrey': 'surrey_all_measured.csv',
        'vancouver_airport': 'van_airport_all_measured.csv'
    }

    root = 'data_original/stations'
    output_dir = 'data_processed'
    os.makedirs(output_dir, exist_ok=True)

    for station_name, output_filename in stations.items():
        folder = os.path.join(root, station_name)
        output_path = os.path.join(output_dir, output_filename)
        clean_and_merge_all_columns(folder, output_path)


if __name__ == '__main__':
    main()
