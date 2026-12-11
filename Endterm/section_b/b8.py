import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Setup and clean the data (from previous steps)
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

sensor = sensor.drop_duplicates()
sensor['zone'] = sensor['zone'].str.strip().str.title()
sensor['ts'] = pd.to_datetime(sensor['ts'])
sensor.loc[sensor['temp'] > 100, 'temp'] = np.nan
sensor['temp'] = sensor['temp'].fillna(sensor.groupby('device_id')['temp'].transform('mean'))

# 2. Create ONE figure with 1 row and 2 columns
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Left plot: Line plot of temp over ts with one line per device (markers on)
sns.lineplot(
    data=sensor,
    x='ts',
    y='temp',
    hue='device_id',
    marker='o',
    ax=axes[0]
)
axes[0].set_title('Temperature Over Time by Device')
axes[0].tick_params(axis='x', rotation=30)

# Right plot: Box plot of humidity by zone
sns.boxplot(
    data=sensor,
    x='zone',
    y='humidity',
    ax=axes[1]
)
axes[1].set_title('Humidity Distribution by Zone')

# Adjust spacing automatically
plt.tight_layout()
plt.show()
