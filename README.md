# Planar exponential first-passage percolation · 二维无向首达渗流

**Problem 20.** Give each undirected nearest-neighbor edge of the square lattice an independent exponential passage time of mean one. Is the variance of the minimum passage time from the origin to (n,0) of order n^(2/3)? The conjecture remains open. This English working paper proves a reduction to the boundary exit probabilities of two independent reverse growth processes.

[English paper (PDF)](paper/planar-fpp-variance.pdf) · [LaTeX source](paper/planar-fpp-variance.tex) · [Proof guide / 证明说明](notes/proof-guide.md)

## Results

- The variance equals the expected time integral of the probability that two geodesics from the same infected set toward the target choose the same boundary edge in independent future environments.
- Conditional on the vertex infection order, the expected residual variance has order log n. At the conjectured scale the growth order determines the passage time up to a vanishing mean-square error after normalization.
- With occupation weighting of the current cluster, the KPZ conjecture is equivalent to an exit-edge collision probability of order n^(-1/3). The required estimate is open.
- A two-target identity gives the covariance as an integrated overlap of exit distributions. Transverse averaging over o(n^(1/3)) neighboring distances preserves the two-sided variance question.
- Restriction to a sufficiently large linear-size square changes the variance by an exponentially small error up to a polynomial factor. Six exact finite-grid examples and three exact covariances verify the identities.

## 第 20 题

在正方晶格的每条无向近邻边上独立放置均值为 1 的指数通行时间。令 Tₙ 为从原点到 (n,0) 的最短通行时间。英文工作论文给出方差分解、等待时间项的对数上下界和两目标协方差公式。得到 Var(Tₙ) = Θ(n^(2/3)) 仍需证明第 5 节中的边界碰撞概率估计。

## Reproduction · 复算

From the repository or archive root, run the exact checks with Python 3.9+, and build the article with a standard LaTeX distribution.

```sh
python3 verification/check_finite.py | diff - verification/expected.txt
latexmk -pdf -outdir=build paper/planar-fpp-variance.tex
```

The PDF is included. The verification script uses only Python's standard library. 复算脚本使用有理数精确运算，核验结果见 [expected.txt](verification/expected.txt)。

## Sources

Pemantle and Peres give the logarithmic lower bound and the conditional-clock construction. Damron, Hanson and Sosoe give the general sublinear variance upper bound. Aldous gives the underlying hitting-time martingale identity. [Pemantle–Peres](https://arxiv.org/abs/math/0404050) · [Damron–Hanson–Sosoe](https://arxiv.org/abs/1306.1197) · [Aldous](https://arxiv.org/abs/1604.06418).
