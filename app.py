from math import gcd

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from pqc_lab import (
    LATTICE_BASES, SHOR_CASES, candidate_scores, conditioned_qft,
    factor_from_order, lattice_points, lwe_samples, modular_powers, recover_order,
)

st.set_page_config(page_title="Beyond the Quantum Threat", page_icon="🔑", layout="wide")
st.caption("QUANTUM-LEARN-A-THON / TRACK 4")
st.title("Beyond the Quantum Threat")
st.write("Find a hidden period, explore a lattice in 3D, and see what changes when public equations contain errors.")

shor, lattice, lwe = st.tabs(["Shor & inverse QFT", "2D / 3D lattice", "Learning With Errors"])

with shor:
    st.header("How a period becomes a measurement")
    st.write("An order is the number of steps before modular powers repeat. Shor uses quantum interference to learn that order.")
    left, middle, right = st.columns(3)
    modulus, base = left.selectbox(
        "Example", SHOR_CASES, format_func=lambda case: f"N = {case[0]}, a = {case[1]}"
    )
    bits = middle.slider("Exponent register qubits", 5, 11, 9,
                         help="A register of t qubits has Q = 2ᵗ possible outcomes.")
    values = modular_powers(modulus, base, bits)
    residue = right.selectbox("Condition on output residue", sorted(set(values.tolist())),
                              key=f"residue_{modulus}_{base}_{bits}")
    before, after = conditioned_qft(values, residue)
    order = next(k for k in range(1, modulus) if pow(base, k, modulus) == 1)
    plot_left, plot_right = st.columns(2)
    k = np.arange(min(3 * order, len(values)))
    sequence = go.Figure(go.Scatter(x=k, y=values[k], mode="lines+markers", name="Modular powers"))
    selected = k[values[k] == residue]
    sequence.add_scatter(x=selected, y=values[selected], mode="markers", name="Selected residue",
                         marker=dict(color="#ef8e37", size=11, symbol="diamond"))
    sequence.update_layout(title="1. Follow the repeating residues", xaxis_title="Exponent k",
                           yaxis_title="aᵏ mod N", height=365)
    plot_left.plotly_chart(sequence)

    stage = st.radio("Simulated measurement", ["Before inverse QFT", "After inverse QFT"],
                     index=1, horizontal=True)
    probabilities = before if stage.startswith("Before") else after
    spectrum = go.Figure(go.Bar(x=np.arange(len(values)), y=probabilities, marker_color="#388cce"))
    spectrum.update_layout(title="2. Inspect the exponent register", xaxis_title="Register outcome",
                           yaxis_title="Probability", height=365)
    plot_right.plotly_chart(spectrum)
    st.caption("The selected branch has equal amplitudes at exponents with the same residue. The inverse QFT combines those amplitudes, concentrating probability near multiples of Q/r. The simulator computes the ideal state on a classical computer.")

    ranked = [int(y) for y in np.argsort(-after, kind="stable")[:8] if after[y] > 1e-12]
    default = next((i for i, y in enumerate(ranked) if y and gcd(round(y * order / len(values)), order) == 1), 0)
    outcome = st.selectbox("3. Try a likely inverse-QFT measurement", ranked, index=default,
                           key=f"outcome_{modulus}_{base}_{bits}_{residue}",
                           format_func=lambda y: f"y = {y} · {after[y]:.1%} probability")
    phase, candidate = recover_order(outcome, len(values), modulus, base)
    factors = factor_from_order(modulus, base, candidate)
    stats = st.columns(3)
    stats[0].metric("Simulated phase y/Q", f"{outcome}/{len(values)}")
    stats[1].metric("Continued-fraction estimate", str(phase))
    stats[2].metric("Verified period", str(candidate) if candidate is not None else "Try another outcome")
    if factors:
        st.success(f"The GCD step yields nontrivial factors {' and '.join(map(str, factors))} of {modulus}.")
    elif candidate is None:
        st.info("This denominator did not pass the modular-power check. Try a different outcome or increase the register size.")
    else:
        st.info("This order gives no nontrivial factor in the GCD step. Try a different base.")
    st.caption(f"Simulator check · True order r = {order}. Try y = 0 to see why a likely measurement can still be unhelpful.")
    with st.expander("Interference microscope · build one outcome from its amplitudes"):
        probe = st.slider("Outcome to inspect", 0, len(values) - 1,
                          min(len(values) - 1, round(len(values) / order)),
                          key=f"probe_{modulus}_{base}_{bits}")
        support = np.flatnonzero(before)
        contributions = np.exp(-2j * np.pi * probe * support / len(values))
        contributions /= np.sqrt(len(values) * len(support))
        path = np.r_[0j, np.cumsum(contributions)]
        microscope = go.Figure(go.Scatter(
            x=path.real, y=path.imag, mode="lines+markers", name="Running total",
            marker=dict(size=4), line=dict(color="#388cce"),
        ))
        microscope.add_scatter(x=[path[-1].real], y=[path[-1].imag], mode="markers",
                               name="Final amplitude", marker=dict(color="#ef8e37", size=12, symbol="diamond"))
        microscope.update_layout(height=365, xaxis_title="Real part", yaxis_title="Imaginary part",
                                 yaxis=dict(scaleanchor="x", scaleratio=1))
        st.plotly_chart(microscope)
        st.write(f"**P(y = {probe}) = {after[probe]:.4%}** · the squared length of the final amplitude.")
        st.caption("Each segment adds one exponent’s contribution. With the default example, compare 128 with 129. At 128 the segments line up, while at 129 they wind around and cancel.")

with lattice:
    st.header("Find the shortest nonzero lattice vector")
    st.write("Each point is an integer combination of the basis arrows. Its distance from the origin is the vector’s length.")
    controls = st.columns(3)
    dimension = controls[0].radio("Dimension", [2, 3], format_func=lambda d: f"{d}D", horizontal=True)
    name = controls[1].selectbox("Basis", LATTICE_BASES)
    window = controls[2].slider("Coefficient window ±", 1, 6, 3)
    basis, coefficients, points, shortest = lattice_points(name, dimension, window)
    figure = go.Figure()
    scatter = go.Scatter if dimension == 2 else go.Scatter3d
    axes = ("x", "y", "z")[:dimension]
    figure.add_trace(scatter(
        **dict(zip(axes, points.T)), mode="markers", name="Lattice points",
        customdata=coefficients,
        hovertemplate="Coefficients %{customdata}<extra></extra>",
        marker=dict(size=5 if dimension == 2 else 3, color="#6595ad", opacity=0.55),
    ))
    origin = np.zeros(dimension)
    for index, vector in enumerate(basis):
        figure.add_trace(scatter(
            **dict(zip(axes, zip(origin, vector))), mode="lines+markers", name=f"Basis b{index + 1}",
            line=dict(width=4, color=("#378ad0", "#966bd2", "#22936f")[index]),
        ))
    for index, vector in enumerate(shortest):
        figure.add_trace(scatter(
            **dict(zip(axes, zip(origin, vector))), mode="lines+markers", name="Shortest in window",
            legendgroup="shortest", showlegend=index == 0, line=dict(width=6, color="#e67c29"),
        ))
    figure.update_layout(height=520, legend=dict(orientation="h"), uirevision=f"{dimension}-{name}",
                         margin=dict(l=20, r=20, t=20, b=20))
    if dimension == 2:
        figure.update_xaxes(title="x")
        figure.update_yaxes(title="y", scaleanchor="x", scaleratio=1)
    else:
        figure.update_layout(scene=dict(aspectmode="data"))
    st.plotly_chart(figure)
    st.write(f"**Length {np.linalg.norm(shortest[0]):.2f}** · {len(shortest)} tied shortest vectors among {len(points) - 1} nonzero points.")
    st.caption("Try the nearly parallel basis. Subtracting two long basis arrows can give a much shorter vector. Drag the 3D view to rotate it. This search covers the displayed coefficient window.")

with lwe:
    st.header("When public equations contain small errors")
    st.latex(r"b = As + e \pmod q")
    st.write("A and b are public. The lab scores candidate secret vectors by how closely they reproduce b, accounting for wraparound modulo q.")
    first, second, third, fourth = st.columns(4)
    modulus = first.select_slider("Modulus q", [7, 11, 17, 23], value=17, key="lwe_modulus")
    samples = second.slider("Public equations", 2, 24, 4)
    noise = third.slider("Error scale σ", 0.0, 3.0, 0.0, 0.1)
    seed = fourth.number_input("Seed", 0, 9999, 23)
    matrix, secret, errors, clean, observed = lwe_samples(samples, modulus, int(seed), noise)
    scores = candidate_scores(matrix, observed, modulus)
    reveal = st.checkbox("Reveal the simulated secret and clean values")
    match = st.columns(3)
    match[0].metric("Exact fits", int(np.count_nonzero(scores == 0)))
    match[1].metric("Best score", int(scores.min()))
    match[2].metric("Candidates tied for best", int(np.count_nonzero(scores == scores.min())))
    chart, table = st.columns(2)
    heatmap = go.Figure(go.Heatmap(
        z=scores.T, x=list(range(modulus)), y=list(range(modulus)), colorscale="Viridis_r",
        colorbar=dict(title="Residual² sum"),
        hovertemplate="s₁=%{x}, s₂=%{y}<br>Score %{z}<extra></extra>",
    ))
    if reveal:
        heatmap.add_scatter(x=[secret[0]], y=[secret[1]], mode="markers", name="True secret",
                            marker=dict(symbol="x", color="#e86035", size=15))
    heatmap.update_layout(title="Every possible toy secret", height=400)
    heatmap.update_xaxes(title="Candidate s₁", dtick=2)
    heatmap.update_yaxes(title="Candidate s₂", dtick=2, scaleanchor="x", scaleratio=1)
    chart.plotly_chart(heatmap)
    rows = [{"A₁": int(row[0]), "A₂": int(row[1]), "Public b": int(b)}
            for row, b in zip(matrix, observed)]
    if reveal:
        for row, c, e in zip(rows, clean, errors):
            row.update({"Clean": int(c), "Error": int(e)})
        table.write(f"Simulated secret **({secret[0]}, {secret[1]})** · score **{scores[tuple(secret)]}**")
    table.dataframe(rows, hide_index=True)
    table.caption("Keep the seed fixed and raise σ. Then add more public equations and see how the ranking changes.")
    st.info("SVP asks for a short lattice vector. LWE asks for a secret behind noisy modular equations. ML-KEM, standardized in FIPS 203 and derived from CRYSTALS-Kyber, uses the related Module-LWE problem for key establishment. This two-coordinate search is a teaching example; real parameters require separate cryptanalysis.")

with st.expander("Prediction challenge"):
    prediction = st.radio("With the default Shor example, which two outcomes have the same probability?",
                          ["128 and 129", "0 and 128"], index=None)
    if prediction == "0 and 128":
        st.success("Both have 25% probability. Try each in the Shor tab and compare the orders they give.")
    elif prediction:
        st.info("Try 128 and 129 in the interference microscope. Compare the endpoints of the two paths.")
