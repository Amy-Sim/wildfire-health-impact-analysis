import pandas as pd
from glob import glob

# This script concatenates BC's number of ER visits in two different ways: total number and by age

# 1. load data
total_files = sorted(glob("data_intermediate/bc_er_????_????_total.csv") + ["data_intermediate/bc_er_2024_total.csv"])
byage_files = sorted(glob("data_intermediate/bc_er_????_????_byAge.csv") + ["data_intermediate/bc_er_2024_byAge.csv"])

# 2. Read each file as dataframe and store as lists
df_list = [pd.read_csv(file) for file in total_files]
df_byage_list = [pd.read_csv(file) for file in byage_files]

# 3. concatenate
df_all = pd.concat(df_list, ignore_index=True)
df_byage_all = pd.concat(df_byage_list, ignore_index=True)

# 4. save as csv
df_all.to_csv("data_processed/bc_er_total_all.csv", index=False)
df_byage_all.to_csv("data_processed/bc_er_byAge_all.csv", index=False)
