import pandas as pd

# 1. Load the dataset
#some comment
input_file = 'E:\data_pursing\market_data_5min_202604090653.csv'
output_file = 'E:\\data_pursing\\XAU_5m_no_weekends1.csv'

df = pd.read_csv(input_file)

# 2. Convert 'timestamp' to datetime objects
df['timestamp'] = pd.to_datetime(df['timestamp'])

# 3. Filter out weekends
# Monday=0, Tuesday=1, Wednesday=2, Thursday=3, Friday=4, Saturday=5, Sunday=6
# We keep only days where the value is less than 5
df_cleaned = df[df['timestamp'].dt.dayofweek < 5].copy()

# 4. Save to a new CSV file
# index=False ensures we don't add an extra column of numbers to your data
df_cleaned.to_csv(output_file, index=False)

# --- Summary ---
print("Processing Complete!")
print(f"Original row count: {len(df)}")
print(f"Rows after removing weekends: {len(df_cleaned)}")
print(f"New file saved at: {output_file}")