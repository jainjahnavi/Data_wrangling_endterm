import numpy as np
import pandas as pd

# Raw DataFrame
sensor = pd.DataFrame({
    'device_id': ['d1','d2','d1','d3','d2','d1','d3','d2','d3','d1','d2','d3','d1'],
    'ts': ['2026-11-01 8:00', '2026-11-01 8:00', '2026-11-01 9:00', '2026-11-01 9:00', 
           '2026-11-01 9:00', '2026-11-01 10:00', '2026-11-01 10:00', '2026-11-01 10:00',
           '2026-11-01 11:00', '2026-11-01 11:00', '2026-11-01 11:00', '2026-11-01 8:00', 
           '2026-11-01 8:00'],
    'temp': [22.5, 24.0, np.nan, 30.5, 24.5, 23.5, 31.0, 999.0, 32.0, 24.0, np.nan, 29.5, 22.5],
    'humidity': [45, 50, 47, 60, np.nan, 46, 62, 52, 65, 48, 53, 58, 45],
    'zone': ['north', 'South', 'North', 'EAST', 'south', 'north', 'east', 'SOUTH', 
             'East', 'North', 'south', 'east', 'north']
})

# One clean pipeline using .pipe() and .assign()
clean_df = (
    sensor.drop_duplicates()
    .assign(
        # a) Clean zone text, convert ts to datetime, and extract hour
        zone=lambda df: df['zone'].str.strip().str.lower(),
        ts=lambda df: pd.to_datetime(df['ts']),
        hour=lambda df: df['ts'].dt.hour,
        # b) Replace temp > 100 with NaN
        temp=lambda df: df['temp'].where(df['temp'] <= 100, np.nan),
    )
    .assign(
        # b) Fill missing temp with device mean, and humidity with zone median
        temp=lambda df: df['temp'].fillna(
            df.groupby('device_id')['temp'].transform('mean')
        ),
        humidity=lambda df: df['humidity'].fillna(
            df.groupby('zone')['humidity'].transform('median')
        ),
    )
    .assign(
        # e) Add 'hot' column (True if temp > zone's average temp)
        hot=lambda df: df['temp'] > df.groupby('zone')['temp'].transform('mean')
    )
)

# c) Pivot table: rows=hour, columns=device_id, values=mean temp (2 decimals)
pivot_temp = clean_df.pivot_table(
    index='hour', columns='device_id', values='temp', aggfunc='mean'
).round(2)

# d) Device summary
device_summary = (
    clean_df.groupby('device_id')
    .agg(
        readings=('temp', 'count'),
        avg_temp=('temp', 'mean'),
        max_temp=('temp', 'max'),
        avg_humidity=('humidity', 'mean'),
    )
    .round(2)
)

print('--- PIVOT TABLE ---')
print(pivot_temp)
print('\n--- DEVICE SUMMARY ---')
print(device_summary)
print('\n--- HOT READINGS COUNT ---')
print('Total hot readings:', clean_df['hot'].sum())