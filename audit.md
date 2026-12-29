# Checks on the partial results

## Scope

All time and space variables are nondimensional. The sine series defines the motion in the energy space. A unit step at time zero has modal displacement $b_n(1-\cos n^2t)/n^4$ and zero initial velocity. The derivative has amplitude $|b_n|/n^2$, which is square summable. A step precisely at the terminal time contributes no displacement or velocity at that time and still changes the required static displacement. Including endpoint masses in the moment condition gives exactly this behavior.

* A rational fraction of the span is a real exception. At the midpoint only odd modes couple, and equal jumps separated by $\pi$ cancel them all. The argument excluding jumps uses every square frequency.
* A finite set of modes also admits optimal impulses. The compactness argument in Section 4 shows why regularity cannot be inferred by inspecting any one of these finite optimizers.
* Singular loading means that the **measure** of force increments is singular. The force itself remains continuous. A positive absolutely continuous part can coexist with a singular part. An argument excluding bounded densities alone would leave this mixed case untouched.

## Square frequencies

The atom argument averages only observed moments. The two limits must be taken first along each fixed dilation, then along factorials. Rational differences have the final phase one and irrational differences give zero. A check with two endpoint masses explains why cancellation of just the first frequency would give a different answer.

In the measure lemma, projecting away the multiples of a prime congruent to three modulo four separates the two signs. The one-sided projections are absolutely continuous. The only singular part left must be fixed by every prime average, so every nonconstant coefficient of that part vanishes. The zero-set argument needs a separate step. Absence of singular mass alone would allow a density vanishing on a large set.

For that step, when $p\ge7$ is congruent to three modulo four, at most four choices of the nonzero factor $x-y$ are forbidden. The difference $x^2-y^2$ therefore reaches every residue with both $x,y$ units, including when the target is zero. By contrast the sum misses residues with valuation one. As a small check, at modulus 49 there are 22 square residues including zero. Differences with a square unit cover all 49 classes and sums miss at least six. The divergent reciprocal sum ensures the product sieve works for arbitrarily small positive measure. The cyclotomic rank argument uses only a finite matrix with algebraic entries. It never applies an automorphism to arbitrary Fourier coefficients of the original function.

## The endpoints

The time lower bound exceeds $6\pi/5$, so the five-point reconstruction works on a fixed strictly smaller interval inside the optimal arc. A nonnegative test function equal to one there proves that the signed limit is nonzero, despite every polynomial having zero integral over the circle. The difference count in the fourth moment argument excludes the zero difference, whose contribution is exactly the square of the coefficient energy.

One-sided smoothing is crucial. An average to the right can have a negative contribution only in the final strip, so the lower bound from a positive absolutely continuous component must be offset there. Reflection forces a separate estimate at the initial strip. The constants may depend on the measure and on the exponent. No estimate with exactly exponent $1/4$ is asserted.

## Finite inequalities and the infinite tail

Linear programming supplied tentative cosine weights for a lower separator and a uniform component plus symmetric masses for an upper construction. The grid search was exploratory. We rounded the data to integers and checked the resulting inequalities independently. The search programs and their solver tolerances are unnecessary to verify the bounds.

* With 60 nonzero candidate frequencies, a 16384-interval grid using balls gives values above 9000 and a second derivative interpolation loss below 2000. A 32768-interval calculation using integer rotations gives a lower bound above 8739 after its error allowance.
* The first 200 moments of the preliminary positive measure have absolute sum about $1.43\cdot10^{-11}$ by ball arithmetic. The integer calculation shows it is below $1.5\cdot10^{-11}$. Fourier multiplication by the smoothing kernel does not increase these sums.
* The fourteen uniform factors give a remaining absolute sum below $2\cdot10^{-7}$ even with the elementary large-argument bound for the sinc function. Direct splitting above and below column $j$ gives $H_{2j}/j-3/(4j^2)$. The column $j=1$ and the other columns are bounded separately. The inverse has norm below 50 on absolutely summable sequences.
* The correction uses twice each cosine coefficient, while the uniform component has density equal to its mass divided by twice the half-width. The inequality in Section 5 includes this factor of two. An early redundant check in the first program omitted this factor. It was corrected and the stronger comparison passed. The corrected measure need not have mass one until the final normalization.
* The main verifier rejects a sign reversal, the zero polynomial, a missing term, a negligible uniform mass, collapse of all symmetric locations onto zero, an out-of-range index and an omitted pair. The independent check uses the same certificate with a separate implementation. Both reproduce the recorded results.

## What is still missing

The comparison law obtained from independent base-25 choices is singular, but the upper bound is strictly shorter. The upper certificate gives an ordinary density at a feasible duration, with no proof that the duration is optimal. The endpoint concentration theorem does not preclude a density with integrable singularities at both ends or a mixed measure. The finite test in Section 6 allows both. Its compactness proof uses upper times converging to the optimum and does not need the upper times to decrease.

## Prior work checked

We searched for monotone and positive input shaping, residual vibration, distributed parameter systems, moment constraints on a beam and arithmetic Fourier uniqueness. The sources in Section 7 concern vibration mitigation, transport using Fourier cancellation, optimization of finite sampled filters and the analytic measure theorem. The nearby Physics Commons problem PC-90982 asks about repeated derivative conditions at two frequencies, a different spectrum and limiting question. The search did not locate a result settling the present regularity question and cannot establish priority.
