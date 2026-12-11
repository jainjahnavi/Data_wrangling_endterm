import numpy as np

fares = np.array([250, 400, 320, 600, 280, 350, 220, 300, 450])
km = np.array([10, 18.5, 14, 25, 12, 15, 9, 11, 19])

# I) Fare per km (rounded to 2 decimals) and maximum value
fare_per_km = np.round(fares / km, 2)
max_fare_per_km = np.max(fare_per_km)

# II) Positions (0-based indices) of top 3 rides, best first
top_3_positions = np.argsort(fare_per_km)[::-1][:3]

print("Fare per km:", fare_per_km)
print("Maximum value:", max_fare_per_km)
print("Top 3 positions:", top_3_positions)


"""
output:
Fare per km: [25.   21.62 22.86 24.   23.33 23.33 24.44 27.27 23.68]
Maximum value: 27.27
Top 3 positions: [7 0 6] """