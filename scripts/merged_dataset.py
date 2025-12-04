import pandas as pd

# --- Load datasets ---
groundwater_df = pd.read_csv("../data/cleaned_groundwater_chennai.csv", parse_dates=["Date"])
reservoir_df = pd.read_csv("../data/cleaned_reservoir_chennai.csv", parse_dates=["Date"])
industrial_df = pd.read_csv("../data/industrial_water_cleaned.csv")
climate_df = pd.read_csv("../data/chennai_climate_cleaned.csv")

# --- Process CLIMATE data (wide to long) ---
climate_long = climate_df.melt(
    id_vars=["PARAMETER", "YEAR", "ANN"],
    value_vars=["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"],
    var_name="Month",
    value_name="Value"
)

# Convert Month abbreviations to numbers
month_map = {'JAN':1, 'FEB':2, 'MAR':3, 'APR':4, 'MAY':5, 'JUN':6,
             'JUL':7, 'AUG':8, 'SEP':9, 'OCT':10, 'NOV':11, 'DEC':12}
climate_long['Month'] = climate_long['Month'].map(month_map)

# Create a proper date column
climate_long['Date'] = pd.to_datetime(dict(year=climate_long['YEAR'], month=climate_long['Month'], day=1))

# Pivot so each PARAMETER becomes a column
climate_pivot = climate_long.pivot(index="Date", columns="PARAMETER", values="Value").reset_index()

# --- Process INDUSTRIAL data ---
# Assume it's monthly and in same date range as groundwater
start_date = groundwater_df['Date'].min()
date_range = pd.date_range(start=start_date, periods=len(industrial_df)//len(industrial_df['Zone'].unique()), freq='MS')

# Group by month (averaging across zones)
industrial_df['RowNum'] = range(len(industrial_df))
industrial_df['MonthIndex'] = industrial_df['RowNum'] // len(industrial_df['Zone'].unique())
industrial_df['Date'] = industrial_df['MonthIndex'].map(lambda x: date_range[x])
industrial_monthly = industrial_df.groupby('Date').agg({
    'WaterSupplied_LPD': 'mean',
    'Area_Covered_Percent': 'mean'
}).reset_index()

# --- Resample other datasets to monthly ---
groundwater_monthly = groundwater_df.set_index("Date").resample("MS").mean(numeric_only=True).reset_index()

reservoir_monthly = reservoir_df.set_index("Date").resample("MS").mean(numeric_only=True).reset_index()


# --- Merge all on 'Date' ---
merged_df = climate_pivot.merge(groundwater_monthly, on="Date", how="outer")
merged_df = merged_df.merge(reservoir_monthly, on="Date", how="outer")
merged_df = merged_df.merge(industrial_monthly, on="Date", how="outer")

# --- Fill missing values ---
merged_df.fillna(merged_df.mean(numeric_only=True), inplace=True)

merged_df.ffill(inplace=True)


# --- Save final output ---
merged_df.to_csv("../data/final_merged_chennai.csv", index=False)

# --- Show structure ---
print(merged_df.head())
