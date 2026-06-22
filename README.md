# AI/ML and Allen-Cahn Equation — Exploratory Project

## Overview

This project began with the aim of applying machine learning to the **Allen–Cahn equation** in computational metallurgy. The original goal was to build a surrogate model predicting phase-field evolution:

```
φ(x, y, t₀) → φ(x, y, t₁)
```

The full surrogate was not completed. Instead, the project produced a rigorous mathematical case study in **least-squares curve fitting in polar coordinates**, alongside a conceptual investigation into algorithms, machine learning, and artificial intelligence.

---

## Key Result

The fitted cosine model:

```
r(θ) ≈ 5 − 1.5·cos(3θ) + 0.8·cos(5θ)
```

achieved near-exact reconstruction of the original curve:

- **RMSE ≈ 3.64 × 10⁻¹¹**
- **SSE ≈ 1.32 × 10⁻¹⁹**

---

## Files

| File | Description |
|------|-------------|
| `polar_regression.py` | Main script: polar transform, design matrix, normal equations, plots |
| `diagnostic_matrices.py` | Prints Φ, A = ΦᵀΦ, b = Φᵀr, and coefficient vector |
| `verify.gnuplot` | Gnuplot script to verify the fitted curve in polar form |
| `x_y.csv` | Input data (Cartesian coordinates) — provide your own |
| `r_theta_output.csv` | Auto-generated polar output from `polar_regression.py` |
| `requirements.txt` | Python dependencies |

---

## How to Run

```bash
pip install -r requirements.txt
python polar_regression.py
```

For matrix diagnostics:
```bash
python diagnostic_matrices.py
```

For gnuplot verification (requires gnuplot installed):
```bash
gnuplot verify.gnuplot
```

---

## Method Summary

1. Cartesian `(x, y)` data → polar `(r, θ)`, with θ measured from the **+y axis**
2. Cosine-only harmonic basis up to order m = 10
3. Design matrix Φ constructed: columns are `[1, cos θ, cos 2θ, ..., cos 10θ]`
4. Normal equations solved: `a = (ΦᵀΦ)⁻¹ Φᵀr`
5. Error computed: RMSE and SSE

---

## Central Finding

> A fitted model may reproduce a shape without explaining the mechanism that produced it.

For the future Allen–Cahn surrogate, a model should be judged not only by training error but also by:
- Generalisation to unseen initial conditions
- Preservation of free-energy decrease: `dF/dt ≤ 0`
- Physical consistency of interface motion

---

## Future Directions

- **Physics-Informed Neural Networks (PINNs):** include the PDE residual in the loss
- **Fourier Neural Operators:** learn the operator `φ₀(x,y) → φ(x,y,t)` directly
- **Hybrid models:** conventional finite-difference solver + ML accelerator

---

## References

- Allen & Cahn (1979). *Acta Metallurgica*, 27(6), 1085–1095.
- Raissi, Perdikaris & Karniadakis (2019). *Journal of Computational Physics*, 378, 686–707.
- Li et al. (2021). Fourier Neural Operator. ICLR.
- Bishop (2006). *Pattern Recognition and Machine Learning*. Springer.
