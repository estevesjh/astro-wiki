---
type: Source
title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
description: "Laboratory characterization of photometry, centroid, and PSF size and shape distortions across six LSST Camera CCDs using projected artificial star grids."
tags: ["instrumentation", "ccd-systematics", "lsstcam", "author-selection"]
author_selection: true
aliases: ["2023PASP..135k5003E", "2308.00919"]
bibcode: "2023PASP..135k5003E"
arxiv: "2308.00919"
doi: "10.1088/1538-3873/ad0a73"
year: 2023
first_author: "Esteves, Johnny H."
journal: "PASP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:29:09Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023PASP..135k5003E"
sources:
  - id: "raw"
    resource: "../../raw/2023PASP..135k5003E"
    title: "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars"
    author: "human:esteves"
    last_modified: "2023-01-01T00:00:00Z"
---

# Esteves (2023): Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars

## Summary
This paper presents a laboratory characterization of sensor-induced anomalies in the **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) focal plane for the [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) using a spot projector mounted beneath the Bench for Optical Testing (BOT) at SLAC.[^raw] A $49 \times 49$ rectangular grid of 450 nm artificial star-like spots ($\text{FWHM} \sim 5\text{ pixels}$, corresponding to $\sim 1^{\prime\prime}$ in the LSSTCam focal plane) was dithered across six selected 4k$\times$4k, $100\,\mu\text{m}$ thick, back-illuminated CCDs from two vendors—Imaging Technology Laboratory (ITL) and Teledyne e2v (e2v)—during electro-optical testing campaigns Run 3 and Run 5.[^raw]

By averaging spot residuals across thousands of dithered exposures, the analysis separates static optical projector aberrations from pixel-level sensor anomalies in flux, centroid, and second-moment PSF size ($T$) and ellipticity ($e_1, e_2$).[^raw] The study classifies observed distortions by physical origin—CCD mid-line breaks, amplifier segmentation boundaries, hardware support-frame imprints, quantum efficiency (QE) patterns, and circular silicon dopant variations ("tree-rings")—demonstrating that overall residual PSF size and shape errors remain below $0.1\%$, consistent with ten-year LSST science requirements, while identifying localized features such as the e2v mid-line break that can be masked during image reduction.[^raw]

## Key Claims & Measurements
- **Overall PSF size and shape residuals:** Residual sensor effects on PSF size and shape are below $0.1\%$, meeting the ten-year LSST survey science requirements.[^raw]
- **Mid-line break distortion (e2v sensors):** The largest centroid and shape distortions occur at the CCD mid-line break (present only on e2v sensors), where the shape distortion amplitude slightly exceeds the LSST requirement; however, the affected region covers less than $0.5\%$ of the CCD area and can be masked during image reduction.[^raw]
- **Hardware support-frame imprint (ITL sensors):** ITL sensors (R03-S12, R10-S11) and e2v R22-S11 show centroid and PSF-size residual patterns aligned with the metallic CCD support frame, alignment pins, and hold-downs, approaching the $0.1\%$ LSST threshold in affected regions.[^raw]
- **Amplifier boundaries and tree-rings:** Centroid distortions from the 16 amplifier segment boundaries and tree-rings are $10\times$ smaller than those from the mid-line break.[^raw]
- **Tree-ring amplitudes and flat-field correlation:** Tree-ring distortions measure $\sim 10^{-4}\text{ pixel}$ in centroid shift and $\sim 10^{-5}$ in PSF size ($dT/T$) and shape ($\delta e$), scaling linearly with the flat-field signal $w(r)$ as expected from lateral shifts in parallel electric fields rather than charge diffusion variability at 450 nm.[^raw]
- **Photometric distortions:** Spatial QE variations produce photometric distortions no larger than $3\text{ mmag}$, dominated by gain variations across the 16 amplifier segments and vendor-specific back-side treatment patterns ("coffee stains" on ITL sensors; laser annealing patterns on e2v sensors).[^raw]
- **Tearing mitigation (Run 3 vs. Run 5):** Adjusting readout voltages between Run 3 and Run 5 rendered mid-line "tearing" mostly invisible to the eye, though residual distortions at the mid-line break and amplifier boundaries remained approximately unchanged.[^raw]

## Key Equations & Formalism
- **Second moments of brightness** measured via the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) HSM algorithm for an object surface brightness $S(\boldsymbol{x})$:
  $$I_{ij} = 2 \frac{\int_{\mathbf{R}^2}(\boldsymbol{x}-\boldsymbol{x}_0)_i(\boldsymbol{x}-\boldsymbol{x}_0)_j w(\boldsymbol{x}) S(\boldsymbol{x})\,\mathrm{d}^2\boldsymbol{x}}{\int_{\mathbf{R}^2} w(\boldsymbol{x}) S(\boldsymbol{x})\,\mathrm{d}^2\boldsymbol{x}}$$
  where $w(\boldsymbol{x})$ are elliptical Gaussian weights maximizing S/N and $\boldsymbol{x}_0$ is the spot centroid.[^raw]
- **Sensor centroid residual** separated from static projector optical distortions:
  $$\delta \vec{\ell} = \delta \vec{\ell}_{\text{optical}} + \delta \vec{\ell}_{\text{sensor}} + \vec{\epsilon}, \qquad \delta \vec{\ell}_{\text{sensor}} = \delta \vec{\ell} - \langle \delta \vec{\ell} \rangle$$
  where $\delta \vec{\ell}$ is the displacement between ideal grid position $\vec{s}$ and detected spot $\vec{d}$, $\langle \delta \vec{\ell} \rangle$ is the per-spot average over CCD pixels, and $\vec{\epsilon}$ is random error.[^raw]
- **PSF size and ellipticity definitions** from second-moment residuals $\delta I_{ij} = I_{ij} - \langle I_{ij} \rangle$:
  $$T = I_{xx} + I_{yy}, \qquad e_1 = \frac{I_{xx} - I_{yy}}{T}, \qquad e_2 = \frac{2 I_{xy}}{T}$$
  where $T$ is the PSF size and $(e_1, e_2)$ are the $x$ and $y$ ellipticity components.[^raw]
- **Gaussian PSF FWHM relation** to PSF size $T$:
  $$\text{FWHM} \equiv 2.355\,\sigma = 2.355\sqrt{T/2}$$
  where $\sigma$ is the Gaussian width.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S(\boldsymbol{x})$ | Surface brightness distribution of a projected spot | $\text{e}^-/\text{px}$ |
| $w(\boldsymbol{x})$ | Elliptical Gaussian weight function maximizing S/N in HSM | dimensionless |
| $I_{ij}$ | Second moments of brightness ($I_{xx}, I_{xy}, I_{yy}$) | $\text{px}^2$ |
| $T$ | PSF size ($I_{xx} + I_{yy}$) | $\text{px}^2$ |
| $e_1, e_2$ | PSF ellipticity components ($(I_{xx}-I_{yy})/T$, $2I_{xy}/T$) | dimensionless |
| $\text{FWHM}$ | Full width at half maximum ($2.355\sqrt{T/2}$) | $\text{px}$ or $\text{arcsec}$ |
| $\delta \vec{\ell}$ | Position residual between ideal grid spot $\vec{s}$ and detected spot $\vec{d}$ | $\text{px}$ |
| $\delta \vec{\ell}_{\text{sensor}}$ | Sensor-induced centroid residual ($\delta \vec{\ell} - \langle \delta \vec{\ell} \rangle$) | $\text{px}$ |
| $\delta I_{ij}$ | Second-moment residual ($I_{ij} - \langle I_{ij} \rangle$) | $\text{px}^2$ |
| $dT/T$ | Fractional PSF size distortion | dimensionless |
| $d(r)$ | Radial tree-ring centroid shift distortion | $\text{px}$ |
| $w(r)$ | Radial tree-ring flat-field signal | dimensionless |

## Data, Mocks & Tools Used
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Six 4k$\times$4k, $100\,\mu\text{m}$ CCDs tested on the SLAC BOT with a 450 nm $49 \times 49$ spot projector: Run 3 (1600 dithered images on R22-S11 [e2v] and R02-S02 [ITL]) and Run 5 (2000 dithered images on R03-S12, R10-S11 [ITL] and R24-S11, R32-S01 [e2v]), with nominal spot flux $\sim 50000\,\text{e}^-/\text{pixel}$ and BOT background $<0.01\,\text{e}^-/\text{s}/\text{pixel}$.[^raw]
- **LSST Science Pipelines** (`entities/lsst-science-pipelines`, candidate) — Version 21.0.0 used for instrument signature removal (ISR: overscan subtraction, 2D bias, defect masking, $\text{Fe}^{55}$ gain correction, without flat-fielding).[^raw]
- **mixcoatl** (`entities/mixcoatl`, candidate) — Custom extension (`CharacterizeSpotsTask`) for spot detection above a $200\,\text{e}^-$ peak threshold, outlier filtering ($2.0 < I_{xx}\text{ or }I_{yy} < 20.0\,\text{px}^2$), convex-hull grid fitting, and HSM moment measurement.[^raw]

## Entities Mentioned
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target 10-year, $18000\text{ deg}^2$ southern-sky survey setting the $<0.1\%$ systematic error requirements.[^raw]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — 3.2-gigapixel focal plane containing 189 science CCDs, 8 guiders, and 4 split wavefront sensors across 21 Science Rafts and 4 Corner Rafts.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Origin of the HSM second-moment measurement algorithm used in `mixcoatl`.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Thick high-resistivity CCD comparison benchmark for tree-rings (1–10% flat-field amplitude) and hardware connector astrometric imprints.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Thick CCD wide-field imager comparison for tree-ring pixel-size variations.[^raw]
- **PanSTARRS GPC1** (`entities/panstarrs-gpc1`, candidate) — Comparison detector exhibiting vertical charge-diffusion variations affecting PSF size but not shape.[^raw]

## Concepts Covered
- [PSF, Brighter-Fatter Effect, and Focal-Plane Sensor Systematics](../concepts/psf-and-sensor-effects.md) — Primary focus: quantifying how mid-line breaks, amplifier boundaries, support-frame stress, QE variations, and silicon dopant tree-rings distort photometry, centroids, and PSF second moments.[^raw]

## Limitations & Caveats
- **Small sensor subsample:** Only 6 of the 189 LSSTCam science CCDs were probed; this pilot study is not intended for operational LSSTCam calibration, which will rely on on-sky star flats across the full focal plane.[^raw]
- **Single wavelength (450 nm):** Measurements were acquired solely with a 450 nm LED; wavelength-dependent sensor systematics (such as red-band charge diffusion or $y$-band fringing) remain untested.[^raw]
- **Pre-processing and dithering:** Vibration-correction pre-processing could remove linearly varying global features or introduce large-scale systematics beyond the spot footprint, though 2000-exposure dithering mitigates local bias.[^raw]
- **CCD edges and test-apparatus artifacts:** The projected spot footprint did not cover outer CCD edges (where edge distortions can extend $\ge 10\text{ pixels}$), and individual maps showed a window fingerprint shadow (on R02-S02 and R03-S12 at $x \approx 2500, y \approx 1500$) and an unexplained flux-normalization noise pattern on R22-S11.[^raw]

## Key Figures
- `spotgrid_example.png` — Example of the $49 \times 49$ artificial star spot grid and zoomed-in region ($\text{FWHM} = 5.2\text{ pixels}$), showing corner vignetting from the projector lens.[^raw]
- `spot_dither_E2V_R24_S11.pdf` — Updated Run 5 dithering pattern of 2000 spot-grid centers spanning the center and four quadrants of e2v sensor R24-S11.[^raw]
- `figure4.pdf` — Back support structure of an ITL CCD (alignment pins and hold-downs) compared with the PSF size residual map of R10/S11, showing matching distortion geometry.[^raw]
- `Figure1.pdf`, `dither.pdf`, `figure2.pdf`, `figure3.pdf` — Additional figure files present in the raw paper directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Esteves, Johnny H. (2023). "Photometry, Centroid and Point-spread Function Measurements in the LSST Camera Focal Plane Using Artificial Stars." 2023PASP..135k5003E.
