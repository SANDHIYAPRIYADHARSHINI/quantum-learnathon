import streamlit as st
import numpy as np
import plotly.graph_objects as go
from math import gcd

st.set_page_config(page_title="Beyond the Quantum Threat", page_icon="⌁", layout="wide")
st.title("Beyond the Quantum Threat")
st.caption("A small interactive lab: period finding on one side, noisy lattice problems on the other.")

st.markdown("""
This is an educational model, not a cryptographic attack or a benchmark of real quantum hardware.
The Shor panel computes a small modular-power sequence and shows its Fourier spectrum.
The LWE panel creates toy samples of the form **b = A·s + e (mod q)**. The hidden vector is
known to the simulator so we can compare clean and noisy observations.
""")

left, right = st.columns(2)
with left:
    st.subheader("1 · Period finding")
    N = st.slider("Composite modulus N", 5, 35, 15, step=1)
    a = st.slider("Base a (coprime to N)", 2, 20, 2, step=1)
    if gcd(a, N) != 1:
        st.warning(f"gcd({a}, {N}) ≠ 1. Choose a base coprime to N to demonstrate order finding.")
    else:
        vals, seen = [], {}
        x, k = 1, 0
        while x not in seen and k < 200:
            seen[x] = k
            vals.append(x)
            x = (x * a) % N
            k += 1
        r = k - seen.get(x, 0)
        xs = np.arange(len(vals))
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=xs, y=vals, mode="lines+markers", name="aᵏ mod N"))
        fig.update_layout(title=f"Modular powers (observed period r = {r})",
                          xaxis_title="Exponent k", yaxis_title="aᵏ mod N",
                          template="plotly_white", height=320)
        st.plotly_chart(fig, use_container_width=True)
        # Embed one period in a zero-padded array; FFT peaks illustrate frequency structure.
        signal = np.array(vals, dtype=float)
        size = 256
        spectrum = np.abs(np.fft.fft(signal, n=size))
        freqs = np.fft.fftfreq(size)
        mask = freqs >= 0
        fftfig = go.Figure(go.Bar(x=freqs[mask], y=spectrum[mask]))
        fftfig.update_layout(title="Classical FFT of this tiny sampled sequence (illustrative)",
                             xaxis_title="Normalized frequency", yaxis_title="Magnitude",
                             template="plotly_white", height=280)
        st.plotly_chart(fftfig, use_container_width=True)
        st.info("A real Shor implementation uses coherent modular exponentiation and an inverse QFT on a quantum state. This classical FFT plot is only an intuition aid; it is not running Shor's algorithm.")
        if r % 2 == 0:
            candidate1 = gcd(pow(a, r//2, N)-1, N)
            candidate2 = gcd(pow(a, r//2, N)+1, N)
            st.write(f"Classical post-processing candidates: gcd(a^(r/2)−1, N) = {candidate1}; gcd(a^(r/2)+1, N) = {candidate2}.")
        else:
            st.write("The observed order is odd, so this run does not directly produce the usual factor candidates.")

with right:
    st.subheader("2 · A toy LWE instance")
    q = st.slider("Modulus q", 7, 41, 17, step=2)
    dim = st.slider("Secret dimension n", 2, 4, 2)
    m = st.slider("Number of public samples", 8, 40, 18)
    noise = st.slider("Noise scale σ", 0.0, 2.5, 0.7, 0.1)
    seed = st.number_input("Experiment seed", min_value=0, max_value=9999, value=23)
    rng = np.random.default_rng(int(seed))
    A = rng.integers(0, q, size=(m, dim))
    secret = rng.integers(0, q, size=dim)
    e = np.rint(rng.normal(0, noise, size=m)).astype(int)
    b = (A @ secret + e) % q
    recovered_clean = (A @ secret) % q
    st.metric("Hidden secret (shown because this is a simulator)", str(secret.tolist()))
    st.write("Sample equation: `b = A·s + e (mod q)`")
    st.write(f"First sample: A[0] = `{A[0].tolist()}`, b[0] = **{int(b[0])}**, error e[0] = **{int(e[0])}**")
    sample_x = np.arange(min(m, 24))
    lfig = go.Figure()
    lfig.add_trace(go.Scatter(x=sample_x, y=recovered_clean[:len(sample_x)], mode="markers+lines", name="A·s mod q (clean)"))
    lfig.add_trace(go.Scatter(x=sample_x, y=b[:len(sample_x)], mode="markers", name="Observed b (with error)"))
    lfig.update_layout(title="Clean values vs. noisy observations", xaxis_title="Sample index",
                       yaxis_title="Residue modulo q", yaxis=dict(range=[-1, q]),
                       template="plotly_white", height=320)
    st.plotly_chart(lfig, use_container_width=True)
    st.caption("Increasing σ generally spreads the observed residues away from the clean values. This toy plot illustrates noise; it does not measure the security of ML-KEM.")

st.divider()
st.subheader("3 · What does a lattice look like?")
c1, c2 = st.columns(2)
with c1:
    b1x = st.slider("Basis vector b₁ x", 1, 6, 4)
    b1y = st.slider("Basis vector b₁ y", 0, 6, 1)
    b2x = st.slider("Basis vector b₂ x", 0, 6, 1)
    b2y = st.slider("Basis vector b₂ y", 1, 6, 3)
with c2:
    radius = st.slider("Integer coefficient range", 2, 8, 5)
B = np.array([[b1x, b2x], [b1y, b2y]])
if abs(np.linalg.det(B)) < 1e-9:
    st.warning("These basis vectors are linearly dependent. Adjust them to form a 2D lattice.")
else:
    pts = []
    for i in range(-radius, radius+1):
        for j in range(-radius, radius+1):
            p = B @ np.array([i,j])
            pts.append((p[0], p[1], i, j))
    pf = go.Figure()
    pf.add_trace(go.Scatter(x=[p[0] for p in pts], y=[p[1] for p in pts],
                            mode="markers", marker=dict(size=7), name="Lattice points"))
    pf.add_trace(go.Scatter(x=[0,b1x], y=[0,b1y], mode="lines+markers", name="b₁"))
    pf.add_trace(go.Scatter(x=[0,b2x], y=[0,b2y], mode="lines+markers", name="b₂"))
    nonzero = [p for p in pts if not (p[0] == 0 and p[1] == 0)]
    shortest = min(nonzero, key=lambda p: p[0]**2+p[1]**2)
    pf.add_trace(go.Scatter(x=[0,shortest[0]], y=[0,shortest[1]], mode="lines+markers",
                            line=dict(width=4), name="Shortest vector in displayed window"))
    pf.update_layout(title="2D lattice generated by two basis vectors", xaxis_title="x",
                     yaxis_title="y", yaxis=dict(scaleanchor="x", scaleratio=1),
                     template="plotly_white", height=500)
    st.plotly_chart(pf, use_container_width=True)
    st.caption(f"Shortest nonzero vector found in this finite display window: ({shortest[0]}, {shortest[1]}), length {np.sqrt(shortest[0]**2+shortest[1]**2):.2f}. This is a bounded visual search, not a general SVP solver.")

st.markdown("""
### Takeaway
- **Shor:** exploits periodicity in modular arithmetic; the inverse QFT helps reveal the order.
- **LWE / MLWE:** hides a structured linear relation behind small errors. Security depends on parameterized average-case problems and reductions—not on a simple 2D picture.
- **ML-KEM (Kyber):** NIST standardized it as FIPS 203 in 2024. The standardized name is ML-KEM.
""")
st.caption("Project prototype · All generated values are reproducible with the experiment seed.")
