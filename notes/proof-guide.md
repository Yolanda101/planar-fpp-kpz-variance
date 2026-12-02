# Proof guide · 证明复核说明

## Dependencies

| Result in the article | Inputs | What to check |
| --- | --- | --- |
| Lemma 1, first-edge law | A finite boundary, independent exterior and boundary weights, rate-one exponential survival | An exterior vertex may have two or more boundary edges. Keep each as its own label. A disconnected exterior distance is infinite. |
| Theorem 2, variance identity | Lemma 1, the exponential race, martingale orthogonality | The two reverse processes use fresh, independent weights and share their forward cluster. The uniform next infection and the edge minimizing the whole route have different distributions. |
| Theorem 3, clock estimates | A self-avoiding path count, the lattice edge isoperimetric inequality, Cauchy–Schwarz | Stop at the random target rank for the upper bound. For the lower bound, the first n additions always exist before or at absorption. |
| Proposition 4, sufficient conditions | Theorem 2 and linear mean passage time | Sample a cluster under occupation weighting. For the upper bound the small-tail estimate on the effective number of edges has to hold uniformly. |
| Theorem 5, covariance | The same forward growth, two target-specific martingales | A target's exit weights become zero once it is reached. Overlap integrates up to the first hit, and the squared difference of exit weights continues until the last hit. |
| Proposition 6, finite boxes | Exponential radius tail, straight-path fourth moment | The finite box and full lattice share the same weights. The constants apply to boxes of radius at least a sufficiently large multiple of n. |

## A check on the two-sided assertion

Let G be the order in which vertices are reached and let H = E[T | G]. Conditional holding times give the exact decomposition into E Var(T | G) and Var(H). The proof in Section 4 bounds the first quantity above and below by positive multiples of log n. Hence a logarithmic waiting-time estimate gives no positive power for Var(H).

For a cluster A, let p be the edge distribution of a fresh reverse growth hitting A, and let b be its boundary size. Under the occupation law, the ratio of the meeting probability of two draws from p to that of two uniform boundary draws is exactly Var(T)/V_clock after taking expectations in both numerator and denominator. Thus the conjectured enhancement of this ratio is of order n^(2/3)/log n. Neither knowledge of b nor a measurement of a typical geometric width establishes this assertion.

One concrete lower-bound route is to prove that, on a set of clusters of occupation probability bounded away from zero, a set of at most L n^(1/3) boundary edges carries at least a fixed mass a > 0. Cauchy–Schwarz then gives a collision probability at least a²/(L n^(1/3)) on those clusters. For the complementary upper-bound route, Section 5 states a sufficient estimate on the lower tail of the inverse collision probability. Its exponent above one ensures that rare clusters with a concentrated exit distribution have a summable contribution.

## Reproducing the exact calculations

Run from the top level with Python 3.9 or later.

```sh
python3 verification/check_finite.py | diff - verification/expected.txt
```

The verifier uses the standard library and exact fractions. It obtains the first two passage-time moments from forward growth, and it obtains exit probabilities by growing from each target until the first edge that meets the forbidden forward cluster. It compares the probabilities against mean-time decrements for every reachable pre-hit state of each single-target graph. For two targets it also computes the raw product moment independently of the overlap recursion.

Vertices on a W × H rectangle are indexed by x + W y, starting at (0,0). Boundaries are free. The six one-target cases include the same 3 × 3 graph with an axial and a diagonal target. The three two-target cases compare exact covariances. The 2 × 2 graph with adjacent endpoints is checked against the analytic values in Section 7.

## 中文阅读指引

第 2 节给出边界边通向目标的最短路径概率。第 3 节将这个概率转化为方差恒等式。第 4 节证明，给定生长顺序后，剩余条件方差的期望只有对数量级。第 5 节指出缺少的几何估计，即按生长停留时间抽取一个感染簇时，两次独立反向生长经同一条边首次接触该簇的概率应为 n 的负三分之一次方量级。

第 6 节给出两目标首达时间的协方差恒等式，并证明相距 d 的两个目标对应的首达时间之差的方差至多为 d(d+1)。第 7 节证明线性尺度大盒子对全晶格方差的逼近误差可指数控制。复算命令没有输出且退出码为 0，即表示所有精确分数与存档一致。无限晶格上的三分之二方差指数仍然开放。
