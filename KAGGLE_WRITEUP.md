# Beyond the Quantum Threat

## From Shor’s period finding to noisy lattices

**Track 4 · Post-Quantum Cryptography**

- **Team name** Quantum Reapers
- **Team members** Harshika S, Sandhiya Priyadharshini.G, Divya Dharshini, Karsha
- **Institution** VIT Chennai

A sufficiently capable fault-tolerant quantum computer could use Shor’s algorithm to solve the factoring and discrete-logarithm problems that underpin RSA and elliptic-curve cryptography. Our interactive tutorial lets learners investigate why period finding helps with factoring and how small errors change a different mathematical problem used in post-quantum cryptography.

### Reveal the period

Learners choose a small modulus, base, register size, and modular exponentiation outcome. The simulator prepares the resulting exponent-register state and applies the inverse quantum Fourier transform. An interference microscope draws each contribution head to tail in the complex plane. With N = 15, base 2, and 512 register outcomes, the contributions align at y = 128 and cancel at y = 129. Outcome 128 gives a phase of 1/4, and the verified order 4 yields factors 3 and 5. In a prediction challenge, learners discover why y = 0 is equally likely yet inconclusive.

### Explore lattice geometry and noisy equations

In the 2D and rotatable 3D lattice views, learners change the basis and coefficient window and identify every tied shortest nonzero vector in that window. With a nearly parallel basis, subtracting two long basis vectors produces a short lattice vector.

In the Learning With Errors lab, a heatmap scores every two-coordinate candidate secret by its centered modular residuals. With the default four equations, one candidate fits exactly at zero noise. Increasing the error scale to 2 leaves no exact fit. Learners can add public equations and reveal the true secret to see where it ranks.

### Connect the ideas to ML-KEM

ML-KEM, standardized by NIST in FIPS 203 and derived from CRYSTALS-Kyber, establishes shared keys using mathematics related to Module Learning With Errors. The interactive app and self-contained notebook reproduce the examples. The state simulation, bounded vector search, and two-coordinate noise lab illustrate the mathematics at teaching scale.

- [IBM Quantum Learning on Shor’s algorithm](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/shor-algorithm)
- [Regev’s Learning With Errors paper](https://courant.nyu.edu/~regev/papers/qcrypto.pdf)
- [NIST FIPS 203 on ML-KEM](https://doi.org/10.6028/NIST.FIPS.203)
