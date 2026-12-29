# Fast monotone loading of a beam

[17-page note](proof.pdf) · [Text](proof.md) · [Checks and scope](audit.md) · [Selected technical records](development.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposer contributions.

We ask whether every shortest monotone increase of a point force that leaves a simply supported beam exactly at its new equilibrium has derivative zero almost everywhere. The force acts at a fixed irrational fraction of the span.

Sections 1–3 establish that jumps are impossible and that any ordinary rate component at the optimum would require concentration at both endpoints. Sections 4–5 enclose the shortest time. Section 6 gives an equivalent question in terms of a sequence of finite optimization problems. Section 7 places the problem in context.

## Checking the time bounds

Use the [integer certificate](certificate.json) in this directory. The first program uses python-flint 0.9.0. The second uses only the standard library. We tested with Python 3.12.3.

~~~sh
python -B verify.py
python -B integer.py
~~~

- [verify.py](verify.py) checks strict positivity of the separating polynomial and the estimates needed for the upper construction. It also tests seven faulty inputs. See [verified.txt](verified.txt).
- [integer.py](integer.py) independently checks the numerical inequalities using Taylor bounds with rational coefficients and integer multiplication with an explicit error budget. It doubles the number of lower grid intervals. See [integer.txt](integer.txt).

The certificate key lower holds the cosine coefficients starting with $n=1$. The key uniform gives the integer mass of the uniform component and pairs lists the index and total integer mass of each symmetric pair, as defined in Section 5. Divide masses by their sum.

The actual all-frequency correction uses the analytic estimates in Section 5. The programs do not decide singularity of a minimizing measure.

To typeset the note with Pandoc and TeX Live use the included [layout](layout.tex).

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~
