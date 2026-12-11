import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Create DataFrames from the spreadsheet
drivers_df = pd.DataFrame({
    'driver_id': [1, 2, 3, 4, 5, 6, 7],
    'name': ['Arjun', 'Bela', 'Chirag', 'Dimple', 'Eshan', 'Farah', 'Gopal'],
    'city': ['Jaipur', 'Delhi', 'Jaipur', 'Mumbai', 'Delhi', 'Mumbai', 'Pune'],
    'referred_by': [np.nan, 1, 1, 2, 2, np.nan, 3],
    'rating': [4.8, 4.5, 4.2, 4.0, 3.9, 4.6, 4.0],
})

rides_df = pd.DataFrame({
    'ride_id': [301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312],
    'driver_id': [1, 2, 1, 3, 4, 2, 5, 1, 4, 3, 7, 5],
    'rider': [
        'R1',
        'R2',
        'R3',
        'R1',
        'R4',
        'R5',
        'R2',
        'R4',
        'R3',
        'R5',
        'R1',
        'R4',
    ],
    'fare': [250, 400, 180, 320, 600, 150, 280, 350, 500, 220, 300, 450],
    'distance_km': [10, 18.5, 6, 14, 25, 5, 12, 15, 20, 9, 11, 19],
    'ride_date': [
        '01-11-2026',
        '01-11-2026',
        '02-11-2026',
        '03-11-2026',
        '03-11-2026',
        '04-11-2026',
        '05-11-2026',
        '06-11-2026',
        '07-11-2026',
        '08-11-2026',
        '09-11-2026',
        '10-11-2026',
    ],
    'status': [
        'Completed',
        'Completed',
        'Cancelled',
        'Completed',
        'Completed',
        np.nan,
        'Completed',
        'Completed',
        'Cancelled',
        'Completed',
        'Completed',
        'Completed',
    ],
})

# 2. Merge, clean null status, and convert ride_date to datetime
df = rides_df.merge(
    drivers_df[['driver_id', 'name', 'city']], on='driver_id', how='left'
).assign(
    status=lambda x: x['status'].fillna('unknown '),
    ride_date=lambda x: pd.to_datetime(x['ride_date'], format='%d-%m-%Y'),
)

# Filter only completed rides for plots 1 & 4
completed = df[df['status'] == 'Completed']

# a) Create a 2x2 figure
fig, axes = plt.subplots(2, 2, figsize=(12, 9))

# Plot 1: Bar plot of total completed fare by city
city_fare = completed.groupby('city')['fare'].sum().sort_values(ascending=False)
city_fare.plot(kind='bar', ax=axes[0, 0], color='skyblue', edgecolor='black')
axes[0, 0].set_title('Total Completed Fare by City')
axes[0, 0].set_xlabel('City')
axes[0, 0].set_ylabel('Total Fare')
axes[0, 0].tick_params(axis='x', rotation=0)

# Plot 2: Histogram of fare (all rides)
axes[0, 1].hist(df['fare'], bins=6, color='lightgreen', edgecolor='black')
axes[0, 1].set_title('Histogram of Fare (All Rides)')
axes[0, 1].set_xlabel('Fare')
axes[0, 1].set_ylabel('Frequency')

# Plot 3: Scatter plot of distance vs fare coloured by status
for status, group in df.groupby('status'):
    axes[1, 0].scatter(group['distance_km'], group['fare'], label=status, s=70)
axes[1, 0].set_title('Distance vs Fare by Status')
axes[1, 0].set_xlabel('Distance (km)')
axes[1, 0].set_ylabel('Fare')
axes[1, 0].legend(title='Status')

# Plot 4: Line chart of total completed fare per day
daily_fare = completed.groupby('ride_date')['fare'].sum()
axes[1, 1].plot(
    daily_fare.index, daily_fare.values, marker='o', color='coral', linewidth=2
)
axes[1, 1].set_title('Total Completed Fare per Day')
axes[1, 1].set_xlabel('Date')
axes[1, 1].set_ylabel('Total Fare')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()