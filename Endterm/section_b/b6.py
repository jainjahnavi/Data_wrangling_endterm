import pandas as pd
import numpy as np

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

# I) Count and remove exact duplicates
dup_count = sensor.duplicated().sum()
sensor = sensor.drop_duplicates()
print("Duplicate rows:", dup_count)
print("New shape:", sensor.shape)

# ii) Clean zone and show value_counts
sensor['zone'] = sensor['zone'].str.strip().str.title()
print("\nZone value_counts:\n", sensor['zone'].value_counts())

# iii) Count missing temp values after removing duplicates
missing_temp = sensor['temp'].isna().sum()
print("\nMissing temp values:", missing_temp)
