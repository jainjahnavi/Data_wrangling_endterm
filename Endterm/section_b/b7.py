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

# Step from previous question: Remove exact duplicates & convert timestamp
sensor = sensor.drop_duplicates()
sensor['ts'] = pd.to_datetime(sensor['ts'])

# 1. Treat any temp > 100 as a faulty reading (set to NaN)
sensor.loc[sensor['temp'] > 100, 'temp'] = np.nan

# 2. Fill missing temp with the mean temp of the same device
sensor['temp'] = sensor['temp'].fillna(
    sensor.groupby('device_id')['temp'].transform('mean')
)

# Check device d2 in true time order
d2_temps = sensor[sensor['device_id'] == 'd2'].sort_values('ts')[['ts', 'temp']]
print("Device d2 temps in time order:\n", d2_temps)

# Check d1 at 9:00
d1_9am = sensor[(sensor['device_id'] == 'd1') & (sensor['ts'] == '2026-11-01 09:00:00')]['temp']
print("\nFilled value of d1 at 9:00:", round(d1_9am.values[0], 2))

"""
OUTPUT: 
Device d2 temps in time order:
                     ts   temp
1  2026-11-01 08:00:00  24.00
4  2026-11-01 09:00:00  24.50
7  2026-11-01 10:00:00  24.25
10 2026-11-01 11:00:00  24.25

Filled value of d1 at 9:00: 23.33"""
