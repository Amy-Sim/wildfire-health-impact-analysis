import pandas as pd

# This program extracts number of ER visits by month for province of B.C. 

def extract_total_visits_only(filename, province="B.C.†"):
    xls = pd.ExcelFile(filename)
    sheet = '2 ED visits, month, age and sex'

    raw_df = pd.read_excel(filename, sheet_name=sheet, header=None)
    header_row_idx = raw_df[raw_df.apply(lambda row: row.astype(str).str.contains("Sex").any(), axis=1)].index[0]

    df = pd.read_excel(filename, sheet_name=sheet, header=header_row_idx)
    province_col = df.columns[0]
    df[province_col] = df[province_col].ffill()
    df['Month'] = df['Month'].ffill()

    df = df[df[province_col] == province]
    df = df[df['Sex'] == 'All']

    total_col = [col for col in df.columns if 'All' in str(col) and 'Age group' in str(col)]
    if not total_col:
        raise ValueError(f"Error: Total column not found in {filename}")

    df = df[['Month', 'Sex'] + total_col]
    df.columns = ['month', 'sex', 'ed_visits']
    return df

def extract_ed_visits(filename, province="B.C.†"):
    xls = pd.ExcelFile(filename)
    sheet = '2 ED visits, month, age and sex'
    raw_df = pd.read_excel(filename, sheet_name=sheet, header=None)
    header_row_idx = raw_df[raw_df.apply(lambda row: row.astype(str).str.contains("Sex").any(), axis=1)].index[0]
    df = pd.read_excel(filename, sheet_name=sheet, header=header_row_idx)

    province_col = df.columns[0]
    df[province_col] = df[province_col].ffill()
    df = df[df[province_col] == province]
    df['Month'] = df['Month'].ffill()
    df = df[df['Sex'] == 'All']

    month_col = 'Month'
    total_col = [col for col in df.columns if 'All' in str(col) and 'Age group' in str(col)]
    age_cols = [col for col in df.columns if 'Age group' in str(col) and 'All' not in str(col)]

    df = df[[month_col] + age_cols + total_col]
    df.columns = ['month', 'age_0_4', 'age_5_19', 'age_20_64', 'age_65_plus', 'ed_visits']
    return df

if __name__ == "__main__":
    file1 = "data_original/er/emergency-department-visits-apr-2021-mar-2022-data-tables-en.xlsx"
    file2 = "data_original/er/emergency-department-visits-apr-2022-mar-2023-data-tables-en.xlsx"
    file3 = "data_original/er/emergency-department-visits-apr-2023-mar-2024-data-tables-en.xlsx"
    file4 = "data_original/er/emergency-department-visits-apr-sep-2024-provisional-data-tables-en.xlsx"

    df1 = extract_ed_visits(file1)
    df2 = extract_ed_visits(file2)
    df3 = extract_ed_visits(file3)
    df4 = extract_ed_visits(file4)

    extract_total_visits_only(file1).to_csv("data_intermediate/bc_er_2021_2022_total.csv", index=False)
    extract_total_visits_only(file2).to_csv("data_intermediate/bc_er_2022_2023_total.csv", index=False)
    extract_total_visits_only(file3).to_csv("data_intermediate/bc_er_2023_2024_total.csv", index=False)
    extract_total_visits_only(file4).to_csv("data_intermediate/bc_er_2024_total.csv", index=False)

    df1.to_csv("data_intermediate/bc_er_2021_2022_byAge.csv", index=False)
    df2.to_csv("data_intermediate/bc_er_2022_2023_byAge.csv", index=False)
    df3.to_csv("data_intermediate/bc_er_2023_2024_byAge.csv", index=False)
    df4.to_csv("data_intermediate/bc_er_2024_byAge.csv", index=False)

    print("df1 columns:", df1.columns.tolist())
    print("df2 columns:", df2.columns.tolist())
    print("df3 columns:", df3.columns.tolist())
    print("df4 columns:", df4.columns.tolist())
