# Beyond the Quantum Threat — Track 4: Post-Quantum Cryptography

## Project overview
An educational comparison of:
1. Shor's period-finding route to factoring (small classical demonstration plus an explanation of the quantum step).
2. Lattice geometry and the Learning With Errors (LWE) intuition.
3. The relationship between Module-LWE and NIST's ML-KEM (formerly CRYSTALS-Kyber).

The package contains:
- `kaggle_notebook.ipynb`: narrative notebook with reproducible experiments and widgets.
- `app.py`: Streamlit interactive companion sandbox.
- `manim_explainer.py`: editable 3–5 minute Manim storyboard source.
- `VIDEO_SCRIPT.md`: narration, timing, and recording plan.

## Run the interactive sandbox
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Kaggle use
Upload `kaggle_notebook.ipynb` as a new Kaggle notebook. Internet is not required for the core experiments. Enable internet only if you want to install missing packages. Run all cells from top to bottom. The widget cell is optional; static plots are also generated.

## Video
The Manim source is a starting point for rendering. Install Manim Community Edition separately, then run:
```bash
manim -pqh manim_explainer.py PQCExplainer
```
The script uses Manim's standard API. If your Manim version differs, check the API names for `Axes`, `Dot`, `Line`, and `Text`.

## Scientific scope and limitations
- The app's FFT is a classical FFT of a short, classically generated modular-power sequence. It is **not** a quantum simulation of Shor's algorithm.
- The 2D shortest-vector display searches only a finite coefficient window. It is an illustration, not a scalable SVP solver.
- The LWE simulator exposes its secret so learners can inspect the generated data. It does not claim to break LWE.
- ML-KEM's security is based on Module-LWE assumptions and concrete parameter choices. A 2D drawing cannot establish cryptographic security.
- A sufficiently capable fault-tolerant quantum computer would threaten widely deployed RSA and ECC through Shor's algorithm; this is not a claim that today's quantum devices can break production RSA keys.

## Suggested Kaggle submission title
**Beyond the Quantum Threat: An Interactive Visual Study of Shor's Algorithm and Lattice-Based Cryptography**

## Suggested tags
`post-quantum-cryptography`, `quantum-computing`, `cryptography`, `lattice`, `visualization`, `qiskit`

## References
- NIST, FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard (ML-KEM), 2024.
- IBM Quantum Learning, Shor's algorithm / order finding / phase estimation.
- Oded Regev, “On lattices, learning with errors, random linear codes, and cryptography,” JACM, 2009.

## Before submitting
Replace the author line with your own details, run every notebook cell, capture screenshots from your own app session, and add a short paragraph describing one observation you personally noticed. Do not claim to have run on quantum hardware unless you actually did.
