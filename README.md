# Beyond the Quantum Threat

**Quantum Reapers · VIT Chennai · Problem Statement 4 · Post-Quantum Cryptography**

A visual lab for learners new to quantum computing. Follow a pattern from modular powers to inverse-QFT measurement peaks, rotate a 3D lattice to look for short vectors, and experiment with noisy equations as an introduction to the mathematics behind ML-KEM.

## Run locally

Use Python 3.10 or newer. From the project directory, create an environment and install the dependencies.

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows you can also run `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe -m streamlit run app.py` directly if PowerShell blocks activation.

## Follow the lab

1. **Shor and the inverse QFT.** Start with 15 and base 2. Predict which Fourier outcomes will have equal probabilities, then inspect outcomes 128 and 129 in the interference microscope. See how the arrows sum in the complex plane. Compare what you can infer from outcomes 128 and 0.
2. **Lattice geometry.** Choose the nearly parallel basis and switch between 2D and 3D. Compare the basis arrows with the shortest vectors highlighted within the coefficient window.
3. **Learning With Errors.** Keep the seed at 23 and raise the error scale from zero. Compare exact fits and the residual score landscape. Add equations and reveal the secret to check its score.

The inverse QFT runs on a small simulated state conditioned on the modular exponentiation output. The example uses known small composites and checks a candidate period by modular exponentiation. The lattice search is bounded, and the LWE score enumerates only the toy candidate space. Real ML-KEM parameters require independent cryptanalysis.

## Kaggle submission files

- [kaggle_notebook.ipynb](kaggle_notebook.ipynb) is self-contained. Import it into Kaggle and run all cells. Static figures cover all three experiments. The optional final cell adds widgets.
- [KAGGLE_WRITEUP.md](KAGGLE_WRITEUP.md) is the Track 4 writeup and includes the team roster.
- [cover.png](cover.png) is the media gallery cover.
- [VIDEO_SCRIPT.md](VIDEO_SCRIPT.md) is a 2:45 recording plan. The optional Manim scene provides supporting visuals. Install Manim separately and run `manim -qh manim_explainer.py PQCExplainer`.
- In the Kaggle submission, select Track 4, attach the public notebook and cover, attach a public YouTube video of at most three minutes, and include the public app or repository URL. Check the links while signed out and submit the writeup.

## References

- [IBM Quantum Learning on Shor’s algorithm](https://quantum.cloud.ibm.com/learning/en/courses/fundamentals-of-quantum-algorithms/phase-estimation-and-factoring/shor-algorithm)
- [Oded Regev’s Learning With Errors paper](https://courant.nyu.edu/~regev/papers/qcrypto.pdf)
- [NIST FIPS 203 on ML-KEM](https://doi.org/10.6028/NIST.FIPS.203)
