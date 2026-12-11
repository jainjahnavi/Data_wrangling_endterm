import numpy as np

p = np.array([[0, 0], [3, 4], [6, 8]])

# Subtract every point from every other point
diff = p[:, None, :] - p[None, :, :]

# Euclidean distance: sqrt((x1 - x2)^2 + (y1 - y2)^2)
dist_matrix = np.sqrt(np.sum(diff ** 2, axis=-1))

print("Shape of diff:", diff.shape)
print("Distance Matrix:\n", dist_matrix)

"""
2. Shape of p[:, None, :] - p[None, :, :]
Shape: (3, 3, 2)
• p[:, None, :] changes the shape from (3, 2) to (3, 1, 2) (3 rows, 1 column, 2 coordinates).
• p[None, :, :] changes the shape from (3, 2) to (1, 3, 2) (1 row, 3 columns, 2 coordinates).
   
the matrix: 
[[0,5,10], [5, 0, 5],[10, 5, 0]]
      """