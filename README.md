# Quant Finance Masterclass

A reproducible, narrated quantitative-finance course built with **Manim Community Edition, eSpeak NG and FFmpeg**. No paid video-generation service, GPU or API key is required.

## What the course covers

The curriculum is organised as 13 chapters:

1. Probability, distributions, financial returns and Monte Carlo error.
2. Brownian motion, stochastic differential equations and Itô's lemma.
3. Geometric Brownian motion and the Black–Scholes replication argument.
4. Constant-elasticity-of-variance (CEV) dynamics.
5. Heston stochastic volatility and parameter interpretation.
6. Characteristic functions, Fourier inversion and FFT option pricing.
7. Merton jump diffusion and the Bates model.
8. Calibration, numerical schemes and model comparison.
9. Predictive log scores, PIT diagnostics, KS tests, Diebold–Mariano tests and Model Confidence Sets.
10. NIFTY option data, implied-volatility surfaces and quote hygiene.
11. Dupire local volatility and numerical stability.
12. Market microstructure, Hawkes processes, order-flow imbalance, Kyle and Hasbrouck.
13. Wasserstein regime detection, purged validation, financial ML, Hunter–Guard and reproducible research.

The research-focused chapters distinguish risk-neutral pricing from physical forecasting, in-sample fit from predictive evidence, and model architecture from implementation details. The Hunter–Guard section explicitly treats random-feature injection as a negative-control experiment rather than assuming it is equivalent to ridge/Tikhonov regularisation. It also calls out the need to reconcile reported thresholds with the actual implementation.

## Run locally

### System dependencies

Install:

- FFmpeg
- eSpeak NG
- Manim's native dependencies and a LaTeX installation (for a full Manim setup)

On Ubuntu/Debian:

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg espeak-ng libcairo2-dev libpango1.0-dev pkg-config \
  build-essential python3-dev texlive-latex-base texlive-latex-extra \
  texlive-fonts-recommended dvisvgm ghostscript fonts-dejavu-core
```

### Python environment

Python 3.11 is the CI-tested version.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
```

### Validate and render

```bash
python -m py_compile course_content.py render.py quant_finance_masterclass.py
pytest -q
python render.py --preview 3       # short smoke render
python render.py --fps 15          # complete narrated course
```

The final video is written to `dist/quant_finance_masterclass.mp4`; the transcript is written to `dist/transcript.md`. The build creates WAV narration chunks and a JSON timing manifest under `build/`.

## GitHub Actions: automatic video build

The workflow at [`.github/workflows/masterclass-video.yml`](.github/workflows/masterclass-video.yml):

- runs on relevant pushes to `main` and manual `workflow_dispatch`;
- installs FFmpeg, eSpeak NG, Manim system libraries and LaTeX;
- compiles Python and runs the curriculum tests;
- synthesises narration and renders the Manim lecture;
- validates that the MP4 contains H.264 video and audio, has at least 640×360 resolution, and is longer than five minutes;
- uploads the MP4, transcript and metadata as a workflow artifact;
- publishes the same files as a versioned GitHub Release.

**Why the MP4 is a Release asset, not a Git commit:** generated video binaries are large and change on every rebuild. Keeping them out of Git history avoids bloating clones and making every source change expensive. The Release is attached to this repository and provides a stable download.

To start a build manually, open **Actions → Build Quant Finance Masterclass → Run workflow**. A push to a course source file also starts the workflow.

## Files

| File | Purpose |
|---|---|
| `course_content.py` | Chapter narration, equations and visual metadata |
| `quant_finance_masterclass.py` | Manim scene and animated mathematical visuals |
| `render.py` | eSpeak narration, timing manifest, Manim orchestration and FFmpeg export |
| `tests/test_course.py` | Curriculum integrity checks |
| `.github/workflows/masterclass-video.yml` | CI build, MP4 validation, artifact and Release publishing |

## Important limitations

- The generated lecture is a structured teaching survey, not a substitute for reproducing every empirical result in the source papers.
- eSpeak NG is intentionally used in CI because it is offline, deterministic and does not require secrets. Its voice is functional rather than studio-quality.
- The video is rendered at 854×480 and 15 fps to keep the CPU-only CI build practical. The source can be adjusted for higher quality.
- Mathematical content should be checked against the source papers before treating it as a replication claim.
