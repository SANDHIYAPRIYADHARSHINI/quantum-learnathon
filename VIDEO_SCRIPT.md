# Beyond the Quantum Threat

**Track 4** Post-Quantum Cryptography

The submission package includes a narrated 2:25 MP4 with figures generated from the lab. This 2:45 recording plan can be used for a live app walkthrough.

### 0:00–0:18 | The problem

Show the cover and open the Shor tab.

“RSA relies on the difficulty of factoring large integers. Elliptic-curve cryptography relies on a discrete-logarithm problem. A sufficiently capable quantum computer could use Shor’s algorithm against both. Let’s see where that power comes from, then explore the mathematics behind a post-quantum alternative.”

### 0:18–0:58 | Find the period

Keep N = 15, a = 2, and nine exponent qubits. Select output residue 1 and toggle the measurement view from before to after the inverse QFT. Choose outcome 128, then outcome 0.

“The powers of two modulo fifteen repeat every four steps. Selecting residue one leaves equally spaced exponent amplitudes. The inverse quantum Fourier transform combines those amplitudes and concentrates the measurement probability at four peaks. Here, outcome 128 out of 512 gives one quarter. Four passes the order check, and the GCD step finds three and five. Outcome zero is just as likely, but gives no useful order. The lab simulates this state on a classical computer.”

### 0:58–1:32 | Find a short vector

Choose the nearly parallel basis, point to the shortest vectors, then switch to 3D and rotate the grid.

“A lattice is built by taking integer combinations of basis vectors. Here, two long arrows point in almost the same direction. Their difference is a short lattice vector. The shortest vector problem asks for the shortest nonzero vector in the entire lattice. In this lab, the highlighted answer comes from all points in the selected coefficient window.”

### 1:32–2:20 | Add errors

Open Learning With Errors. Keep seed 23 and four equations. Raise the error scale from zero to 2.0 and reveal the secret. Move the sample count and show the heatmap update.

“Learning With Errors starts with a hidden vector and public equations. Each reported answer can be nudged by a small error before wrapping around the modulus. Every square is one candidate secret. Its score measures the total squared modular mismatch. At zero noise, look for exact matches. As I raise the noise, the exact relation can disappear. More equations change the evidence, and revealing the true secret lets us check where it ranks. Here we can score every candidate because the example has only two coordinates.”

### 2:20–2:45 | Connect to ML-KEM

Show the ML-KEM note, then close with the cover and reference names.

“ML-KEM is the NIST key-encapsulation standard derived from CRYSTALS-Kyber. Its security is related to Module Learning With Errors at carefully chosen parameters. The lab lets us see two different mathematical structures firsthand. Repetition offers a signal to Shor’s algorithm. Noisy modular equations present a different recovery problem.”

Use the app recording as the primary footage. The optional Manim scene supplies clean animated inserts. Add captions and use the three-minute limit for the final YouTube export.
