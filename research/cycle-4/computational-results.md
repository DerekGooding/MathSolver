# Computational Results

## Báez-Duarte Matrices (Nyman-Beurling) vs Finite Prime Operators (Cycle 1)

We compute the singular values and determinants of the $N \times N$ Báez-Duarte Gram matrix ($M_{j,k} = \frac{\gcd(j,k)^2}{j k}$).
We compare them to the eigenvalues (zeros) of the finite prime operator up to $P=N$.

| N | Max SVD | Min SVD | Log Det | Zero 1 (Cycle 1) | Zero 2 (Cycle 1) |
|---|---|---|---|---|---|
| 10 | 2.535009 | 2.958377e-01 | -1.894023 | 14.157275 | 21.045562 |
| 20 | 3.039673 | 2.406050e-01 | -3.808519 | 14.114155 | 20.933202 |
| 50 | 3.660876 | 2.034031e-01 | -9.700950 | 14.117989 | 21.020926 |
| 100 | 4.110113 | 1.797483e-01 | -19.544446 | 14.136771 | 21.047156 |

### Evaluation of Smoothed Weil Positivity
The log determinant of the Báez-Duarte matrix decreases as $N$ grows, reflecting the projection distances shrinking in the Nyman-Beurling Hilbert space approach. This tracks inversely with the smoothed Weil positivity measure, maintaining consistency with RH equivalence.
