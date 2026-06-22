import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.set_printoptions(precision=6, suppress=True, linewidth=200)

# ----------------------------
# Read x,y data
# ----------------------------
df = pd.read_csv("x_y.csv", sep=r"\s+")
x = df["x"].to_numpy(dtype=float)
y = df["y"].to_numpy(dtype=float)

# ----------------------------
# Convert to polar coordinates
# theta measured from +y axis
# ----------------------------
theta = np.arctan2(x, y)
r = np.sqrt(x**2 + y**2)

# Sort by theta
idx = np.argsort(theta)
x = x[idx]
y = y[idx]
theta = theta[idx]
r = r[idx]
theta_deg = np.degrees(theta)

# ----------------------------
# Build cosine-only design matrix
# ----------------------------
m = 10
Phi = np.column_stack(
    [np.ones_like(theta)] +
    [np.cos(k * theta) for k in range(1, m + 1)]
)

# ----------------------------
# Normal equations
# ----------------------------
A = Phi.T @ Phi
b = Phi.T @ r
a = np.linalg.solve(A, b)
r_fit = Phi @ a

# ----------------------------
# Print matrices
# ----------------------------
print("\nDESIGN MATRIX Phi")
print(Phi)

print("\nNORMAL MATRIX A = Phi^T Phi")
print(A)

print("\nRHS VECTOR b = Phi^T r")
print(b.reshape(-1, 1))

print("\nCOEFFICIENT VECTOR a")
print(a.reshape(-1, 1))

# ----------------------------
# Error
# ----------------------------
rmse = np.sqrt(np.mean((r - r_fit) ** 2))
sse = np.sum((r - r_fit) ** 2)
print("\nRMSE =", rmse)
print("SSE =", sse)
