import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------
# Read x,y data
# ----------------------------
df = pd.read_csv("x_y.csv", sep=r"\s+")
x = df["x"].to_numpy(dtype=float)
y = df["y"].to_numpy(dtype=float)

# ----------------------------
# Polar coordinates
# theta measured from +y axis
# ----------------------------
theta = np.arctan2(x, y)
r = np.sqrt(x**2 + y**2)

# Sort by theta for smooth plotting
idx = np.argsort(theta)
theta = theta[idx]
r = r[idx]
theta_deg = np.degrees(theta)

# ----------------------------
# Save (r, theta) to another file
# ----------------------------
polar_df = pd.DataFrame({
    "theta_radians": theta,
    "theta_degrees": theta_deg,
    "r": r
})
polar_df.to_csv("r_theta_output.csv", index=False)

# ----------------------------
# Cosine-only model
# r(theta) = a0 + a1 cos(theta) + ... + am cos(m theta)
# ----------------------------
m = 10
Phi = np.column_stack(
    [np.ones_like(theta)] +
    [np.cos(k * theta) for k in range(1, m + 1)]
)

# ----------------------------
# Normal equations
# A a = b
# where A = Phi^T Phi and b = Phi^T r
# ----------------------------
A = Phi.T @ Phi
b = Phi.T @ r
a = np.linalg.solve(A, b)

# Fitted values at original theta points
r_fit = Phi @ a

# ----------------------------
# Print coefficients
# ----------------------------
print("\nCoefficients:")
print(f"a0 = {a[0]:.12f}")
for i, val in enumerate(a[1:], start=1):
    print(f"a{i} = {val:.12f}")

# ----------------------------
# Error
# ----------------------------
rmse = np.sqrt(np.mean((r - r_fit) ** 2))
sse = np.sum((r - r_fit) ** 2)
print("\nRMSE =", rmse)
print("SSE =", sse)

# ----------------------------
# Smooth fitted curve using coefficients
# ----------------------------
theta_smooth = np.linspace(theta.min(), theta.max(), 1000)
Phi_smooth = np.column_stack(
    [np.ones_like(theta_smooth)] +
    [np.cos(k * theta_smooth) for k in range(1, m + 1)]
)
r_smooth = Phi_smooth @ a
theta_smooth_deg = np.degrees(theta_smooth)

# ----------------------------
# r vs theta plot
# ----------------------------
plt.figure(figsize=(10, 6))
plt.plot(theta_deg, r, 'o', markersize=4, label='Original data')
plt.plot(theta_smooth_deg, r_smooth, '-', linewidth=2,
         label='Fitted curve from coefficients')
plt.xlabel("theta (degrees, measured from +y axis)")
plt.ylabel("r")
plt.title("r vs theta using fitted coefficients")
plt.legend()
plt.grid(True)
plt.show()

# ----------------------------
# Reconstructed curve in x-y plane
# Since theta is measured from +y axis:
# x = r sin(theta), y = r cos(theta)
# ----------------------------
x_fit = r_smooth * np.sin(theta_smooth)
y_fit = r_smooth * np.cos(theta_smooth)

plt.figure(figsize=(8, 8))
plt.plot(x[idx], y[idx], 'o', markersize=4, label='Original data')
plt.plot(x_fit, y_fit, '-', linewidth=2,
         label='Reconstructed curve from coefficients')
plt.xlabel("x")
plt.ylabel("y")
plt.title("Full reconstructed curve using fitted coefficients")
plt.axis('equal')
plt.legend()
plt.grid(True)
plt.show()
