# Can the fastest loading of a beam have an ordinary rate component?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST)

A simply supported beam starts at rest. At one point we increase a force monotonically from zero to one, then hold it fixed. How must the force be applied to reach the new static configuration without residual vibration in the shortest possible time?

A loading program is a probability measure $\mu$ giving the force increments in time. The physical model in Section 1 gives the constraints
$$
 \int_0^T e^{i n^2 t}\,d\mu(t)=0,\qquad n=1,2,\ldots . \tag{1}
$$
Let $T_*$ be the least feasible $T$.

## Open question

**Is every measure attaining $T_*$ singular with respect to time?** Equivalently, does every fastest force history have derivative zero almost everywhere? A negative answer requires a minimizer with an absolutely continuous part of positive mass. It can also have a singular part.

## Partial results

We prove existence and the bounds
$$
 3.908 < T_* \le 3.9135 .
$$
No feasible measure has atoms. At the minimum, if an absolutely continuous part is present, **each** endpoint interval of length $s$ must carry at least $c_\epsilon s^{1/4+\epsilon}$ mass for every fixed $\epsilon>0$ and all sufficiently small $s$. In particular no minimizer can be given by a rate in $L^p$ for any $p>4/3$.

The proof uses a uniqueness property of functions with Fourier frequencies among the positive and negative perfect squares. We give a proof using roots of unity and the difference between representing an integer by a sum of two squares and by a difference.

\newpage

# 1. From the beam to positive measures

On $0<x<\pi$ take unit mass per length, unit bending stiffness, no damping and the equation
$$
 u_{tt}+u_{xxxx}=F(t)\delta_{x_0},\qquad
 u=u_{xx}=0\quad\text{at both ends}.
$$
Fix $x_0/\pi$ irrational between zero and one. The force $F$ is zero before time zero, equals one from time $T$ on, and is right-continuous and nondecreasing. Thus $F(t)=\mu([0,t])$ for $t\ge0$, allowing endpoint jumps. Assume zero displacement and velocity before loading. Require exact static displacement and zero velocity at $T$.

For the normalized sine modes $\phi_n(x)=\sqrt{2/\pi}\sin(nx)$, write $b_n=\phi_n(x_0)\ne0$. The displacement and velocity coefficients for $t\ge0$ are
$$
 \begin{aligned}
 u_n(t)&=\frac{b_n}{n^4}\int_{[0,t]}(1-\cos(n^2(t-s)))\,d\mu(s),\\
 u_n'(t)&=\frac{b_n}{n^2}\int_{[0,t]}\sin(n^2(t-s))\,d\mu(s).
 \end{aligned}
$$
These are superpositions of unit step responses. They solve the modal equations with initial rest, also for singular measures, by integration of the forced oscillator formula. The series for bending and kinetic energy converge uniformly in time by comparison with $\sum n^{-4}$. The final static coefficients are $b_n/n^4$. Thus the two final conditions per mode are precisely (1), since the phase $n^2T$ merely rotates the pair.

In particular the problem imposes infinitely many distinct frequencies, each just once. It does not require robustness with respect to perturbations of the frequencies. A rational loading position could remove entire classes of modes.

\newpage

## Existence and the exclusion of jumps

The uniform measure on $[0,2\pi]$ is feasible. The condition $n=1$ excludes $T<\pi$ by the open semicircle test. Compactness of probability measures and continuity of each moment give attainment of $T_*$ by taking a decreasing sequence of feasible durations. The limit is supported on $[0,T_*]$. Every minimizer has both endpoints in its support, by translation and minimality.

There can be no atom, even for a longer feasible history. Fix a possible atom at $t_0$. For each positive integer $d$ average (1) over $n=d,2d,\ldots,Nd$, inserting the phase for translation by $-t_0$. Thus
$$
 \int\frac1N\sum_{j=1}^N e^{i j^2 d^2(t-t_0)}\,d\mu(t)=0.
$$
For $(t-t_0)/(2\pi)$ irrational the average tends to zero. Indeed average the summands over $H$ fixed consecutive shifts of the index, with endpoint error at most $2H/N$. Apply Cauchy–Schwarz to the remaining average over $j$. In the mean square, each off-diagonal product averages to zero by a geometric sum and the diagonal contributes $1/H$. Let $H$ tend to infinity. For a rational difference modulo the period the summands are periodic, so the limit exists as well. This limit equals one when the denominator divides $d$.

Pass first to $N\to\infty$, then take $d=k!$ with $k\to\infty$. Bounded convergence gives
$$
 \mu\{t:(t-t_0)/(2\pi)\in\mathbb Q\}=0.
$$
In particular $\mu(\{t_0\})=0$. Hence even a singular fastest loading must be continuous as a force history.

A smooth nonnegative loading rate is available at any $T>T_*$. Convolve a minimizing measure with a smooth probability density supported strictly between $0$ and $T-T_*$. This preserves every zero in (1).

\newpage

# 2. A uniqueness property of square frequencies

Use the circle $\mathbb R/(2\pi\mathbb Z)$ with normalized Lebesgue measure and Fourier coefficients defined using $e^{-int}$. Write
$$
 \Lambda=\{n^2,-n^2:n=1,2,\ldots\}.
$$

**Lemma.** A nonzero finite signed or complex measure with Fourier coefficients zero off $\Lambda$ has an integrable density that is nonzero almost everywhere.

We use two classical facts. By the F. and M. Riesz theorem a finite complex measure with all negative frequencies absent is absolutely continuous. A nonzero integrable function with the same spectrum restriction cannot vanish on a set of positive measure. For this latter fact take its analytic Poisson extension, dividing out any zero at the origin. As the radius tends to one the circle integrals of its absolute value stay bounded. Jensen's formula bounds the means of its log modulus from below. The positive parts of these logs have bounded integrals, so the negative parts do also. Almost everywhere radial convergence and Fatou's lemma exclude a boundary zero set of positive measure.

## Absolute continuity

Let $\nu$ satisfy the hypotheses. For a prime $p\equiv3\pmod4$, project onto frequencies whose residue is a nonzero square modulo $p$. This is a finite linear combination of translates through multiples of $2\pi/p$, by the finite Fourier transform. Since $-1$ is a nonsquare modulo $p$, only positive frequencies remain. By the theorem above the projection is absolutely continuous. So is the projection onto negatives of those residues, by reflection. Subtracting both leaves just the projection onto multiples of $p$.

The last projection is the average of all $p$ translates. Taking singular parts, the singular part of $\nu$ equals its own such average. This holds for arbitrarily large $p\equiv3\pmod4$. It therefore has no nonzero Fourier frequencies and is a constant multiple of Lebesgue measure, forcing the singular part to vanish.

\newpage

## A finite rank argument

Suppose the density $f$ vanishes on a set $E$ of positive normalized measure $\eta$. By reflection if needed, fix $l=n_0^2$ with $\widehat f(l)\ne0$.

Let $q$ be the product of the squares of distinct primes $p\ge7$, all $3\bmod 4$ and avoiding the divisors of $n_0$. Denote by $A$ the set of square residues modulo $q$, including zero, and by $A^\times$ its units. Choose the primes so that
$$
 |A+A|<\eta q,\qquad A-A^\times=\mathbb Z/q\mathbb Z . \tag{2}
$$
For the first property, a sum of two squares divisible by any such $p$ is divisible by $p^2$. Thus
$$
 |A+A|/q\le\prod_{p^2\mid q}(1-1/p+1/p^2),
$$
which can be made arbitrarily small. For completeness, as $\sigma\downarrow1$ the Euler product of $\zeta(\sigma)$ has divergent logarithm, whereas the product for the nonprincipal character modulo four has bounded logarithm. Its series tends by alternating remainders to $1-1/3+1/5-\cdots=\pi/4$. Subtracting logarithms, the terms from prime powers of degree at least two stay bounded and the linear terms give divergence of the sum of reciprocals of primes congruent to three modulo four.

For the second property, over $\mathbb F_p$ every $k$ is a difference of two nonzero squares. Write $(x-y)(x+y)=k$ by choosing $x-y\ne0$, excluding at most four choices to keep $x,y$ nonzero. Lift the identity to any prescribed residue above $k$ modulo $p^2$ by adjusting $x$ by a multiple of $p$, using $2x\ne0\bmod p$. Apply the Chinese remainder theorem. This proves (2).

\newpage

For some $I\subset\{0,\ldots,q-1\}$ with $|I|\ge\eta q$ the set of $t$ such that $t+2\pi j/q\in E$ for all $j\in I$ has positive measure. Indeed the mean number of such indices at a point is $\eta q$, and there are only finitely many index sets.

Let $\zeta_q=e^{2\pi i/q}$ and write $C_r=(\zeta_q^{jr})_{j\in I}$ for each residue $r$. We claim
$$
 C_l\notin\operatorname{span}_{\mathbb C}\{C_r:r\in -A\}. \tag{3}
$$
If the inclusion held, it would hold over the cyclotomic field by equality of ranks, since every matrix entry is in that field. For each $u\in A^\times$ apply the cyclotomic automorphism
$$
 \zeta_q\longmapsto\zeta_q^{-u/l}
$$
with division in the residue ring. This is legitimate since $l$ is a unit. The exponent $u/l$ is a square unit, so multiplication by it permutes $A$. We would obtain
$$
 C_{-u}\in\operatorname{span}_{\mathbb C}\{C_r:r\in A\}
 \qquad (u\in A^\times).
$$
Multiply the rows by the entries of $C_v$, for any $v\in A$. This puts every $C_{v-u}$ in the span of columns indexed by $A+A$. By (2) those columns would span the full row dimension $|I|$ of the restricted Fourier matrix, contrary to $|A+A|<|I|$.

Now take a linear functional on these columns vanishing on all $C_r$, $r\in-A$, and nonzero on $C_l$. Apply it to the vector of translates $(f(t+2\pi j/q))_{j\in I}$. The result has no negative frequencies, has nonzero coefficient at $l$, and vanishes on a set of positive measure. This contradicts the analytic boundary fact above and proves the lemma.

\newpage

# 3. Consequences at the minimum time

First we construct a **single** real integrable function $D$, with frequencies in $\Lambda$, that is strictly positive almost everywhere in $(0,T_*)$. It is allowed to change sign on the rest of the circle. The bounds of Sections 4–5 imply
$$
 6\pi/5<T_*<2\pi .
$$

For $T<T_*$ some finite initial set of moments already makes (1) impossible on $[0,T]$. Otherwise compactness and a diagonal limit give feasibility. For this finite set the convex hull of the vector of cosine and sine values as time ranges over $[0,T]$ does not contain the origin. Strict separation gives a real polynomial $P_T$ with frequencies in $\Lambda$, positive on $[0,T]$. Normalize it to have $L^1$ norm one with respect to normalized circle measure.

## Preventing loss of the entire limit

Fix a compact interval $I\subset(0,T_*)$ of length greater than $6\pi/5$. For $T$ close enough to $T_*$ the polynomial is positive throughout $I$. The five samples
$$
 (P_T(t+2\pi j/5))_{0\le j\le4}
$$
are values of a function of $j$ spanned by $1,e^{2\pi i j/5},e^{-2\pi i j/5}$ since all the frequencies reduce to $0,\pm1$ modulo five. Any three distinct samples determine all the values with a uniform bound on the reconstruction coefficients. Indeed after multiplication by $e^{2\pi i j/5}$ this is quadratic interpolation on five fixed nodes.

At least three of the five sample points are in $I$ for every $t$. Thus the sum of absolute values over all five is bounded by a fixed multiple of the sum of values at points in $I$. Integration gives $\int_I P_T\,dt/(2\pi)\ge c>0$.

\newpage

As $T\uparrow T_*$ extract a weak limit as signed measures along a subsequence. It is nonnegative in the open arc $(0,T_*)$, by testing with nonnegative continuous functions compactly supported there. It is nonzero by testing with one such function equal to one on $I$. All frequencies outside $\Lambda$ still vanish. Section 2 therefore gives an integrable density $D$ that is strictly positive almost everywhere in that arc.

For any feasible $\mu$ supported on $[0,T_*]$ and every smooth kernel $K$ on the circle we have
$$
 \int (D*K)(x)\,d\mu(x)=0 . \tag{4}
$$
This follows by absolutely convergent Fourier expansion and (1). We use normalized measure in convolutions. One cannot infer directly that the integral of $D$ against $\mu$ vanishes, since the latter need not have a bounded density.

## A smoothing estimate

Fix a nonnegative smooth kernel supported in $(0,1)$ of ordinary integral one. By dilation take its normalized circle versions $K_s$ of support in $(0,s)$ and integral one for normalized measure. Either these or their reflections satisfy, for every $\epsilon>0$,
$$
 \|D*K_s\|_\infty\le C_\epsilon s^{-1/4-\epsilon}\|D\|_1
 \quad(0<s<1). \tag{5}
$$

To prove this, consider a polynomial $Q=\sum_{k\in\Lambda, |k|\le M} c_k e^{ikt}$. Its squared $L^2$ norm is $\sum |c_k|^2$. For any nonzero $d$, the number of pairs $k,l$ with $k-l=d$ among these indices is $O_\beta(M^\beta)$ for each $\beta>0$. Equal signs give a difference of squares, bounded by the number of divisor pairs up to a fixed factor. Opposite signs give representations of $|d|$ as a sum of two squares.

\newpage

For the latter bound, each $x+iy$ of norm $|d|$ divides $|d|$ in the Gaussian integers. Unique factorization gives at most $4\prod_{p^a\parallel |d|}(2a+1)^2$ divisors since a rational prime has at most two Gaussian prime factors counted with multiplicities. The same bound suffices for ordinary divisors. It is $O_\beta(|d|^\beta)$ for every $\beta>0$ by bounding $(2a+1)^2$ by $p^{\beta a}$ for all sufficiently large primes and using finite constants at the smaller ones.

Apply Cauchy–Schwarz to the Fourier coefficients of $|Q|^2$ at each $d\ne0$, treating $d=0$ exactly. Plancherel then gives
$$
 \|Q\|_4^4\le C_\beta M^\beta \|Q\|_2^4 .
$$
Interpolating $\|Q\|_2\le\|Q\|_1^{1/3}\|Q\|_4^{2/3}$ and using at most $2\sqrt M$ frequencies yields
$$
 \|Q\|_\infty\le C_\epsilon M^{1/4+\epsilon}\|Q\|_1 .
$$
In particular the partial sum $D_M$ of $D$ through absolute frequency $M$ has sup norm at most $C_\epsilon M^{1/4+\epsilon}\|D\|_1$. Here the logarithmic $L^1$ norm of the Dirichlet kernel is absorbed by first taking a smaller exponent. This kernel bound follows by integrating $\min(2M+1,1/|\sin(t/2)|)$.

To obtain (5), use a one-sided frequency sum for each sign separately with the same proof. The one-sided Dirichlet kernel has the same logarithmic bound. The Fourier multiplier of $K_s$ on the positive indices is $m(sk)$, where $m$ is a fixed rapidly decreasing function with rapidly decreasing derivative. Summation by parts bounds the sup norm of this part by
$$
 C_\epsilon\|D\|_1\sum_{k\ge1}k^{1/4+\epsilon}
          \int_{sk}^{s(k+1)}|m'(u)|\,du .
$$

\newpage

This is at most $C'_\epsilon\|D\|_1 s^{-1/4-\epsilon}$, and the negative indices obey the same bound. This proves (5).

## Necessary concentration at both ends

Suppose a minimizing $\mu$ has a nonzero absolutely continuous part. On a fixed compact interval inside $(0,T_*)$ this part has positive mass. Smooth $D$ by a reflected $K_s$, so that the resulting $D_s(x)$ averages values of $D$ to the right of $x$. It is nonnegative on $[0,T_*-s]$ and converges to $D$ at Lebesgue points. Strict positivity almost everywhere and Fatou's lemma on the fixed inner interval, applied to the absolutely continuous part alone, give
$$
 \liminf_{s\downarrow0}\int_{[0,T_*-s]}D_s(x)\,d\mu(x)>0 .
$$
Combining (4) and (5) therefore forces
$$
 \mu([T_*-s,T_*])\ge c_\epsilon s^{1/4+\epsilon}
$$
for every fixed $\epsilon>0$ and all sufficiently small $s$. Smoothing to the left gives the same conclusion at the initial endpoint. In particular the presence of ordinary loading over any positive-measure set forces rapid accumulation at **both** endpoints, even if that set lies far from the endpoints.

If a minimizing measure has no singular part and its density lies in $L^p$ for $p>4/3$, Hölder's inequality bounds its endpoint masses by $C s^{1-1/p}$. Taking $\epsilon<1-1/p-1/4$ gives a contradiction. More generally, just one estimate $\mu([0,s])=O(s^\alpha)$ or $\mu([T_*-s,T_*])=O(s^\alpha)$ with $\alpha>1/4$ implies pure singularity of a minimizer.

The argument leaves open the possibility of an absolutely continuous part together with heavier endpoint concentration. In particular a nonzero singular part would not by itself answer the question.


\newpage

# 4. Time bounds and a finite separator

For orientation let $T_N$ impose only the first $N$ equations of (1). Then
$$
 T_N<T_*\le T_N+\pi\sum_{n>N}n^{-2}.
$$
For the upper bound convolve a finite optimum with the law of a sum of independent variables, the $n$th equally likely to be $0$ or $\pi/n^2$ for each $n>N$. The sum converges and the corresponding factor kills the $n$th moment. For strictness, a nonzero separating polynomial for the first $N$ moments is nonnegative on the limiting finite interval at $T_N$. Obtain it by taking durations approaching $T_N$ from below and normalizing the coefficient vector to length one. It has only finitely many zeros there, so every finite optimizer is supported on a finite set. Section 1 excludes this for the full problem.

## A comparison construction for all frequencies

There is a simple singular solution of duration $5\pi/4$. Let $Y$ have symmetric support on $\{\pm\pi/5,\pm3\pi/5\}$, choosing total mass on the inner two points equal to
$$
 p=\frac{-\cos(3\pi/5)}{\cos(\pi/5)-\cos(3\pi/5)} .
$$
Then $\mathbb E e^{i n^2Y}=0$ whenever $5\nmid n$. Indeed $n^2\equiv\pm1\bmod 5$ and adding a multiple of five to the frequency only induces a common sign on the cosines. Take independent copies $Y_j$, $j\ge0$. In $\sum_{j\ge0}25^{-j}Y_j$, a mode with $n=5^j m$, $5\nmid m$, is cancelled by the $j$th term. The support has diameter at most $2(3\pi/5)\cdot25/24=5\pi/4$ and can be translated to start at zero. Its Lebesgue measure vanishes by covering it, after $k$ choices, with $4^k$ intervals of lengths at most $(5\pi/4)25^{-k}$. Section 5 shows this duration can be beaten.

\newpage

## Lower certificate

Set $a=977/500$ and let $c_n$ be the 60 signed integers in the lower array of the accompanying certificate. The polynomial
$$
 Q(t)=\sum_{n=1}^{60} c_n\cos(n^2t)
$$
is strictly positive on $[-a,a]$. The first verifier checks
$$
 Q(ja/M)>9000\quad(0\le j\le M=16384),\qquad
 B=\sum n^4|c_n|=860598005683.
$$
Since $|Q''|\le B$, the uniform error of linear interpolation between adjacent nodes is at most
$$
 \frac{a^2 B}{8M^2}<2000.
$$
Indeed subtract the secant and compare the resulting function with the two parabolas of second derivative $\pm B$ vanishing at both ends. Evenness covers the negative half. The second verifier uses exact integer enclosures and twice the number of grid intervals.

Any feasible program of duration at most $2a$ could be translated into this symmetric interval. Its integral against $Q$ would vanish by (1), contradicting strict positivity. Since $T_*$ is attained, this proves $T_*>2a=3.908$.

## What a finite solution leaves out

For example, existence of a positive measure with 200 prescribed zero moments has no immediate implication for the other infinitely many equations. The tail bound at the start of this section can cost almost $\pi/200$ in duration. A more accurate extension will start with a small positive density spread over a long interval, so we can correct the remaining moments by a signed perturbation while retaining nonnegativity. This also lets us work with a finite initial moment error controlled in absolute sum.

\newpage

# 5. An upper certificate for all modes

For a symmetric measure write $m_n=\int\cos(n^2t)\,d\mu(t)$, $n\ge1$. We work in centered time, translating at the end.

## A correction on a fixed interval

Set $u=97/50$ and let $\sigma_u$ be uniform probability on $[-u,u]$. Given a real sequence $m\in\ell^1$, we can produce a signed measure
$$
 d\nu(t)=2\sum_{j\ge1} z_j\cos(j^2t)\,d\sigma_u(t),
 \qquad \sum_{j\ge1}|z_j|\le 50\|m\|_1 ,
$$
having cosine moments $m_n$. To see this, multiplication of cosines gives the matrix
$$
 A_{nj}=\operatorname{sinc}(u(n^2-j^2))
          +\operatorname{sinc}(u(n^2+j^2)),
$$
where $\operatorname{sinc}x=\sin(x)/x$ with value one at zero. Each column sum of absolute values of $A-I$ is at most
$$
 \frac1u\left(
 \sum_{n\ne j}\frac1{|n^2-j^2|}+\sum_{n\ge1}\frac1{n^2+j^2}
 \right).
$$
The first sum equals $H_{2j}/j-3/(4j^2)$ with $H_m=\sum_{k=1}^m1/k$. In fact partial fractions give $H_{2j}/(2j)$ above $j$ and $(H_{2j}-3/(2j))/(2j)$ below. For $j\ge2$ this sum is at most $25/24$ by decreasing averages and the second sum is at most $\pi/(2j)$ by comparison with an integral. For $j=1$ the first sum is $3/4$ and the second is bounded by $1/2+1/5+1/10+1/3$ by direct summation up to three and integration of $x^{-2}$ afterwards.

\newpage

These bounds give $\|A-I\|_{\ell^1\to\ell^1}<0.98$. Thus $z=A^{-1}m$ exists with the stated estimate by the Neumann series. Absolute uniform convergence justifies the cosine moment calculation. There is no need to prescribe the integral of the correction since the final measure can be normalized.

## The finite data

Take
$$
 h=3911/2000,\qquad w=1/800,\qquad N=200,\qquad M=16384.
$$
The certificate gives a positive integer $U$ and pairs $(j_i,m_i)$ with $0\le j_i\le M$ and positive integer masses. Put $Z=U+\sum_i m_i$ and start from
$$
 \mu_0=\frac1Z\left(U\sigma_h+
      \sum_i \frac{m_i}2(\delta_{h j_i/M}+\delta_{-h j_i/M})\right).
$$
The finite checks give
$$
 U/Z>1/500,\qquad
 \sum_{n=1}^{N}\left|\int\cos(n^2 t)\,d\mu_0(t)\right|<10^{-8}.
 \tag{6}
$$
All coordinates before the trigonometric evaluations are rational. Both verifiers use the same integers and different evaluation methods.

## Smoothing and exact cancellation

Convolve $\mu_0$ with fourteen copies of the uniform law on $[-w/14,w/14]$, calling the resulting law $\mu_1$. It is symmetric and supported on $[-h-w,h+w]$. Its first $N$ moments have no larger absolute sum. Beyond $N$ the absolute sum is bounded by
$$
 \sum_{n>N}\left(\frac{14}{w n^2}\right)^{14}
 \le\frac{N}{27}\left(\frac{14}{wN^2}\right)^{14}
 <\frac{1}{5000000}
$$
by the Fourier multiplier of each uniform factor and the integral test.

\newpage

Let $m$ be the cosine moments of $\mu_1$. Subtract the correction $\nu$ constructed above, giving zero moments at every required frequency. On $[-u,u]$ the smoothed uniform component of $\mu_1$ retains its full density $U/(2hZ)$ since $u+w<h$. The correction has absolute density at most $50\|m\|_1/u$, and
$$
 50(10^{-8}+1/5000000) < \frac{u}{1000 h} < \frac{uU}{2hZ}.
$$
Thus the remainder is nonnegative with strictly positive mass. Outside the correction interval the measure is unchanged. Normalize and translate to obtain a feasible program of duration $2(h+w)=3.9135$.

## Two checks of the finite inequalities

The first method uses balls at 128-bit precision, with strict comparisons for the grid values and for (6). A second method uses integer arithmetic after enclosing elementary rotations, as follows.

Let $D_0=2^{128}$. For a rational angle $0\le x\le5$ take the Taylor polynomial of degree 96 for $\exp(ix)$. Its complex error is at most $5^{97}/97!<1/D_0$ by the integral remainder on the real segment. Truncating both components to multiples of $1/D_0$ therefore gives a rotation factor with error below $4/D_0$. Iterate multiplication by this factor starting at one, rounding both components down on each step. If the current error is at most one, the next error is bounded by the current error plus $10/D_0$ by the triangle inequality. This gives the error bound $10j/D_0$ after $j\le32768$ steps by induction.

Use $x=n^2a/32768$ for the lower grid and $x=n^2h/M$ for the upper data. Both are at most five in the respective frequency ranges. In (6) the uniform contribution uses the final imaginary component divided by $n^2h>1$. Adding the absolute error bounds with the prescribed weights suffices for both calculations. The second method gives $Q>8739$ on the full interval and an upper bound $1.5\cdot10^{-11}$ in (6).


\newpage

# 6. A finite test in the limit

One can test the open question without assuming that $T_*$ is known exactly. Take
$$
 U_N=T_N+\pi/N .
$$
By Section 4 these upper bounds tend to $T_*$. Each $T_N$ itself is a finite-dimensional minimum since the first $N$ complex moments require at most $2N+1$ support points by convexity.

On $[0,U_N]$ write $\Phi(t)$ for the vector of the first $N$ cosine and sine pairs at square frequencies. Let $b_N$ be the largest mass of $\nu$ in
$$
 \mu=\nu+\xi,\quad 0\le\nu\le dt,\quad \xi\ge0,\qquad
 \mu([0,U_N])=1,\quad \int\Phi\,d\mu=0.
$$
The domination uses ordinary time measure. These maxima exist by compactness.

Then $b_N$ converges. Its limit equals the largest mass of a submeasure dominated by $dt$ in **any** optimal loading for the full problem. Indeed each such submeasure is admitted at every finite stage. Conversely take a subsequence tending to the upper limit and pass to weak limits of both parts on a fixed bounded interval. The limits retain positivity, domination, the required support and every moment condition. This proves the equality and convergence.

A measure with density component $f\,dt$ of positive mass contains the nonzero submeasure $\min(f,1)\,dt$. Consequently the answer is affirmative exactly when $b_N\to0$.

## Formula using finitely many coefficients

For a real constant $c$ and a real vector $y$ put $Q=c+y\cdot\Phi$. Then
$$
 b_N=\inf_{Q\ge0\ \text{on }[0,U_N]}
       \left(c+\int_0^{U_N}(1-Q(t))_+\,dt\right). \tag{7}
$$
Each upper bound follows by integrating $Q$ against $\mu$ and using the domination of $\nu$.

\newpage

For equality, consider all vectors
$$
 \left(\int 1\,d(\nu+\xi),\int\Phi\,d(\nu+\xi),\int1\,d\nu\right)
$$
with only the domination and positivity restrictions. This is a closed convex set since a converging sequence bounds the two masses and hence has weakly convergent subsequences. Strictly separate $(1,0,b_N+\epsilon)$ from it, with the functional larger at this point. Its last coefficient is positive by comparison with $(1,0,b_N)$. Normalize it to one, writing the other coefficients as $(-c,-y)$. Finiteness of the supremum over $\xi$ forces $Q\ge0$. The supremum over $\nu$ is $\int(1-Q)_+\,dt$. This gives a bound in (7) below $b_N+\epsilon$ and proves equality.

Thus a sequence of polynomials satisfying (7) with cost tending to zero would certify pure singularity. The endpoint estimate from Section 3 does not yet produce these polynomials. A uniformly positive lower bound for $b_N$ along any subsequence would imply a counterexample.

# 7. Context and references

* A. Heining and O. Sawodny, [Input shaping prefilter for vibration mitigation of distributed parameter system](https://doi.org/10.1016/j.mechatronics.2023.102992), Mechatronics (2023). The study develops a filter and measures vibration reduction in a beam setup.
* D. Guéry-Odelin and J. G. Muga, [Transport in a harmonic trap](https://arxiv.org/abs/1410.4957v2), Phys. Rev. A (2014). Fourier zeros appear in the design of excitation-free transport for several frequencies.
* M. Goubej and T. Vyhlídal, [On the Time and Energy Optimality Trade-offs in Zero Vibration Input Shaping Design Problems](https://arxiv.org/abs/2612.30932v1) (2026). The discrete filter length is an optimization parameter.
* O. F. Brevig, [Two footnotes to the F. & M. Riesz theorem](https://arxiv.org/abs/2407.06843v2), Theorem 1, gives the one-sided measure result used in Section 2.

We ask about the regularity of an exact minimum-time measure for the entire infinite spectrum of a simply supported beam.

