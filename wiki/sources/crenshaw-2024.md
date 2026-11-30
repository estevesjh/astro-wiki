---
type: Source
title: "Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System"
description: "Introduces and validates a ResNet-18 deep learning wavefront estimator for the Vera C. Rubin Observatory Active Optics System, outperforming the baseline transport of intensity equation solver in speed, vignetted regimes, and crowded fields."
tags: ["instrumentation", "active-optics", "wavefront-estimation", "deep-learning"]
aliases: ["2024AJ....167...86C", "2402.08094"]
bibcode: "2024AJ....167...86C"
arxiv: "2402.08094"
doi: "10.3847/1538-3881/ad1661"
year: 2024
first_author: "Crenshaw, John Franklin"
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:14:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024AJ....167...86C"
sources:
  - id: "raw"
    resource: "../../raw/2024AJ....167...86C"
    title: "Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System"
    author: "human:crenshaw"
    last_modified: "2024-01-01T00:00:00Z"
---

# Crenshaw (2024): Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System

## Summary
The [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) requires high, uniform optical quality across its $3.5^\circ$ field of view (FoV) using an Active Optics System (AOS) that corrects mirror surface and alignment perturbations every 36 seconds within a 12-second inference-and-correction window.[^raw] Curvature wavefront sensors (CWFSs) at the four corners of the focal plane record out-of-focus stellar images ("donuts") offset $\pm 1.5\text{ mm}$ from focus, from which annular Zernike coefficients (Noll indices 4–22) must be inferred despite a large central obscuration ($R_\text{inner}/R_\text{outer} = 0.61$), a fast $f/1.23$ beam, edge-of-field vignetting, and non-simultaneous observations of different stars on intra- and extra-focal sensors.[^raw]

This work designs, trains, and integrates a deep learning (DL) wavefront estimator into the Rubin AOS pipeline and benchmarks it against the baseline iterative solver of the transport of intensity equation (TIE).[^raw] The chosen architecture pairs an unfrozen, ImageNet-pretrained ResNet-18 convolutional neural network (extracting 512 image features from a single $160\times 160$-pixel donut stamp) with observation metadata (intra-/extra-focal flag, field angle, and effective wavelength) and three fully connected layers of sizes $(171, 57, 19)$ trained to minimize the PSF FWHM-weighted residual sum of squares of the 19 Zernike coefficients.[^raw]

Trained on 256,000 simulated donuts generated with **Batoid** (`entities/batoid`, candidate) and [GalSim](../entities/galsim.md), and tested on an independent 32,000-donut test set as well as closed-loop **PhoSim** (`entities/phosim`, candidate) simulations, the DL model achieves the atmospheric turbulence error floor and surpasses optical quality requirements.[^raw] Compared to the baseline TIE solver, the DL estimator is $40\times$ faster and delivers $2\times$ lower median error under ideal conditions, $5\times$ lower error under camera vignetting, and $14\times$ lower error under crowding/blending, potentially increasing the survey area usable for precision science by up to $8\%$.[^raw]

## Key Claims & Measurements
- **Speed and accuracy gains over TIE:** The DL wavefront estimator is $40\times$ faster than the baseline TIE algorithm, with median wavefront error $2\times$ better under ideal conditions, $5\times$ better in the presence of camera-body vignetting, and $14\times$ better in crowded fields with blending.[^raw]
- **Precision science survey area:** By overcoming TIE failures in the densest $8\%$ of fields affected by crowding and vignetting, the DL system promises to increase the LSST survey area useful for precision science by up to $8\%$.[^raw]
- **Rubin AOS error budget and cadence:** Median seeing at Cerro Pachón is $0.65''$, and the optical system must degrade seeing by no more than $0.4''$; the AOS must keep optical aberration contributions to $\le 0.09''$ PSF FWHM, including $\le 0.079''$ from wavefront misestimation ($< 10\%$ of the total error budget), completing inference and correction in $< 12\text{ s}$ every $36\text{ s}$.[^raw]
- **Atmospheric turbulence floor:** For a $15\text{ s}$ exposure under 6-layer von Kármán turbulence, the sum in quadrature of median $1\sigma$ atmospheric Zernike errors is $0.072''$, which the DL model reaches on both high-quality and heavily blended/vignetted images.[^raw]
- **Training and evaluation dataset:** Simulated 320,000 donut stamps ($160\times 160$ pixels, 100 atmospheres $\times$ 100 pointings $\times$ 32 donuts per exposure) using **Batoid** (`entities/batoid`, candidate) and [GalSim](../entities/galsim.md) with [Gaia](../entities/gaia.md) DR2 stars, split 80%/10%/10% into 256,000 training, 32,000 validation, and 32,000 test stamps.[^raw]
- **Cross-simulator closed-loop validation:** Evaluated on independent **PhoSim** (`entities/phosim`, candidate) raytracing simulations (which include features absent from Batoid, such as mirror print-through), the unfrozen ResNet-18 model surpasses the required optical quality in closed-loop AOS simulations and outperforms an earlier custom CNN architecture in domain adaptation.[^raw]
- **Zernike-to-FWHM conversion validity:** Converting Zernike coefficient errors into equivalent PSF FWHM degradation is accurate for FWHM degradations $\lesssim 0.25''$ and mildly overestimates above this threshold due to inter-mode cancellations.[^raw]
- **Filter and mode consistency:** Wavefront estimation errors are consistent across all four CWFS pairs and all six LSST bands (with slightly larger errors in $u$, $z$, and $y$ due to lower average SNR), and the DL method outperforms TIE on every individual Zernike mode (Noll indices 4–22) and on Normalized Point Source Sensitivity ($\mathrm{PSSN}$, requirement $0.91$).[^raw]

## Key Equations & Formalism
- **Annular Zernike wavefront expansion:**
  $$\alpha_i = \frac{1}{A} \int d^2\rho \, Z_i(\rho) \, \varphi(\rho)$$
  where $\varphi(\rho)$ is the optical wavefront over pupil area $A$, $\rho$ is the 2D pupil position vector, $Z_i(\rho)$ are annular Zernike polynomials, and $\alpha_i$ (Noll indices $4\text{--}22$, with intrinsic off-axis aberrations $\alpha_i^0$ subtracted) are the expansion coefficients.[^raw]
- **Transport of Intensity Equation (baseline TIE):**
  $$\nabla_\rho \cdot \left[ I(\rho, 0) \nabla_\rho \varphi(\rho) \right] + k \left. \frac{\partial I(\rho, z)}{\partial z} \right|_{z=0} = 0$$
  where $I(\rho, 0)$ is the pupil intensity at $z=0$ and $k$ is the optical wavenumber; intra- and extra-focal images approximate $I(\rho, 0)$ and $\partial I/\partial z$.[^raw]
- **Zernike-to-PSF-FWHM conversion:**
  $$\sigma^2 = \frac{1}{2} \sum_i \left[ (\alpha_i^x)^2 + (\alpha_i^y)^2 \right], \qquad \mathrm{FWHM} = 2\sqrt{2 \ln 2}\,\sigma$$
  where $\alpha_i^x$ and $\alpha_i^y$ are the Zernike expansion coefficients of $\partial\varphi/\partial x$ and $\partial\varphi/\partial y$, yielding telescope-specific scale factors $s_i$ (in $\text{arcsec}/\mu\text{m}$) of order $\mathcal{O}(1)$.[^raw]
- **von Kármán atmospheric phase covariance:**
  $$\langle \varphi(\rho)\varphi(\rho') \rangle = 0.0858 \left(\frac{L_0}{r_0}\right)^{5/3} \left(\frac{2\pi r}{L_0}\right)^{5/6} K_{5/6}\left(\frac{2\pi r}{L_0}\right)$$
  where $r \equiv |\rho - \rho'|$, $L_0$ is the turbulence outer scale, $r_0$ is the Fried parameter, and $K_{5/6}$ is a modified Bessel function of the second kind; over a $15\text{ s}$ exposure, phase covariance scales down by $N = 15\text{ s}/\tau_0$ with coherence time $\tau_0 = 0.31\,r_0 / v_e$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\varphi(\rho)$ | Optical wavefront phase perturbation (intrinsic aberrations $\alpha_i^0$ subtracted) | $\mu\text{m}$ or $\text{rad}$ |
| $Z_i(\rho)$ | Annular Zernike polynomial (Noll index $i = 4\text{--}22$) | dimensionless |
| $\alpha_i$ | Annular Zernike expansion coefficient | $\mu\text{m}$ |
| $s_i$ | Scale factor converting Zernike amplitude to PSF FWHM degradation | $\text{arcsec}\,\mu\text{m}^{-1}$ |
| $A$ | Pupil area of the telescope | $\text{m}^2$ |
| $\rho$ | 2D position vector on the telescope pupil | $\text{m}$ |
| $I(\rho, z)$ | Optical intensity pattern as a function of defocus $z$ | $\text{counts}$ |
| $r_0$ | Atmospheric Fried parameter | $\text{m}$ |
| $L_0$ | von Kármán turbulence outer scale | $\text{m}$ |
| $\tau_0$ | Atmospheric turbulence coherence time | $\text{s}$ |
| $v_e$ | Turbulence-weighted average wind speed | $\text{m}\,\text{s}^{-1}$ |
| $\mathrm{FWHM}$ | Point Spread Function Full Width at Half Maximum | $\text{arcsec}$ |

## Data, Mocks & Tools Used
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target optical system ($3.5^\circ$ FoV, $f/1.23$, $R_\text{inner}/R_\text{outer} = 0.61$, 228 mirror actuators, 2 hexapods, 4 corner CWFS pairs).[^raw]
- **Batoid** (`entities/batoid`, candidate) — Optical raytracing package used to generate the 320,000-donut training, validation, and test datasets.[^raw]
- [GalSim](../entities/galsim.md) — Used to simulate the 6-layer von Kármán atmosphere, photometric bandpasses, image sensors, and Zernike-to-FWHM validation tests.[^raw]
- **PhoSim** (`entities/phosim`, candidate) — Independent raytracing simulator used to validate closed-loop AOS performance and test domain adaptation.[^raw]
- **LSST OpSim** (`entities/opsim`, candidate) — Baseline LSST observing simulation providing pointings, photometric bands, airmass, zenith seeing, and sky brightness.[^raw]
- [Gaia](../entities/gaia.md) — Gaia DR2 star catalog queried at OpSim pointings for stellar positions and $(G, G_\text{BP}, G_\text{RP})$ magnitudes.[^raw]
- [SDSS](../entities/sdss.md) — SDSS $r$-band transformation from Gaia DR2 photometry used as a proxy for LSST $r$ magnitude prior to blackbody SED scaling.[^raw]

## Entities Mentioned
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Observatory and survey whose Active Optics System is modeled and tested.[^raw]
- **LSST Camera (LSSTCam)** (`entities/lsstcam`, candidate) — Camera body whose geometry causes sharp vignetting on edge CWFS donuts and whose position is controlled by a hexapod.[^raw]
- [GalSim](../entities/galsim.md) — Atmosphere, sensor, bandpass, and Zernike simulation framework.[^raw]
- **Batoid** (`entities/batoid`, candidate) — Raytracing engine for training/testing donuts.[^raw]
- **PhoSim** (`entities/phosim`, candidate) — Independent raytracer for closed-loop AOS validation.[^raw]
- **LSST OpSim** (`entities/opsim`, candidate) — Observing conditions and pointing simulator.[^raw]
- [Gaia](../entities/gaia.md) — DR2 astrometric and photometric reference catalog.[^raw]
- [SDSS](../entities/sdss.md) — $r$-band photometric calibration reference.[^raw]

## Concepts Covered
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF FWHM degradation budget, corner curvature wavefront sensors, and optical aberration metrics (FWHM and PSSN).[^raw]
- **Active Optics System (AOS)** (`concepts/active-optics-system`, candidate) — Real-time closed-loop correction of mirror figure (M1M3, M2) and hexapod alignment.[^raw]
- **Wavefront Estimation** (`concepts/wavefront-estimation`, candidate) — Inferring pupil phase aberrations from intra- and extra-focal donut images.[^raw]
- **Zernike Polynomials** (`concepts/zernike-polynomials`, candidate) — Annular Zernike basis (Noll indices 4–22) for representing optical wavefronts.[^raw]
- **Transport of Intensity Equation (TIE)** (`concepts/transport-of-intensity-equation`, candidate) — Baseline iterative wavefront solver using intra-/extra-focal intensity differences.[^raw]
- **Convolutional Neural Networks** (`concepts/convolutional-neural-networks`, candidate) — Unfrozen ResNet-18 + fully connected architecture for single-donut wavefront regression.[^raw]
- **Atmospheric Turbulence** (`concepts/atmospheric-turbulence`, candidate) — 6-layer von Kármán turbulence imposing an irreducible $0.072''$ wavefront estimation noise floor.[^raw]

## Limitations & Caveats
- **Simulation-based validation prior to on-sky data:** All training and testing are performed on simulated images (Batoid/GalSim and PhoSim) prior to Rubin Observatory commissioning data; real telescope effects not modeled in Batoid could still impact deployment.[^raw]
- **Bright-star magnitude clipping:** Simulated stars brighter than $r = 14$ are clipped at magnitude 14 to reduce photon raytracing runtime.[^raw]
- **Photometric approximation:** SDSS $r$-band magnitudes derived from Gaia DR2 are assumed equal to LSST $r$-band magnitudes and extrapolated to other LSST bands using a random blackbody temperature in $4 \times 10^3\text{ K} < T < 10^4\text{ K}$.[^raw]
- **High-aberration FWHM overestimation:** The linear Zernike-to-FWHM conversion scheme mildly overestimates PSF FWHM degradation above $\sim 0.25''$ due to unmodeled inter-mode degeneracies and cancellations.[^raw]
- **Single-donut vs. paired-star formulation:** While the DL network estimates wavefronts from individual donuts, TIE formally assumes paired intra-/extra-focal images of the same star, which is violated by Rubin's split CWFS layout.[^raw]

## Key Figures
- `donuts.png` — Eight example $160\times 160$-pixel donut stamps simulated with Batoid and GalSim illustrating varying SNR, soft mirror vignetting, sharp camera-body vignetting, and single/multiple blending.[^raw]
- `atm_err_per_zernike.pdf` — Median $1\sigma$ atmospheric turbulence error floor for each Zernike coefficient $\alpha_i$ (summing in quadrature to $0.072''$).[^raw]
- `ideal_tie_vs_ml_nm.pdf` — Distribution of wavefront estimation errors in nanometers for DL vs. TIE under ideal conditions (no camera vignetting or bright blends).[^raw]
- `ideal_tie_vs_ml_pssn.pdf` — Distribution of PSSN values after aberration correction using DL vs. TIE relative to the $0.91$ AOS requirement.[^raw]
- `filter_violin.pdf` — Violin plot of DL and TIE wavefront estimation errors across each LSST photometric band.[^raw]
- `err_per_zernike.pdf` — Error distribution for each individual Zernike coefficient $\alpha_i$ comparing DL and TIE.[^raw]
- `ideal_tie_vs_ml.pdf` — Extracted figure file comparing ideal DL and TIE wavefront estimation errors (caption omitted in provided excerpt).[^raw]
- `closed_loop.pdf` — Extracted figure file showing closed-loop AOS simulation results (caption omitted in provided excerpt).[^raw]
- `bright_blend_hist.pdf` — Extracted figure file showing error distributions with bright blends (caption omitted in provided excerpt).[^raw]
- `blend_dist_scatter.pdf` — Extracted figure file showing wavefront error versus blend separation (caption omitted in provided excerpt).[^raw]
- `faint_blend_scatter.pdf` — Extracted figure file showing wavefront error with faint blends (caption omitted in provided excerpt).[^raw]
- `dl_intra_vs_extra_pairs.pdf` — Extracted figure file comparing DL performance on intra-/extra-focal donuts and pairs (caption omitted in provided excerpt).[^raw]
- `dFWHM_image_vs_zernikes.pdf` — Extracted figure file validating image-measured $\Delta\mathrm{FWHM}$ against Zernike-converted $\Delta\mathrm{FWHM}$ (caption omitted in provided excerpt).[^raw]
- `dFWHM_per_dAmplitude.pdf` — Extracted figure file showing PSF FWHM scale factors $s_i$ per Zernike mode (caption omitted in provided excerpt).[^raw]
- `fractional_error_vs_amplitude.pdf` — Extracted figure file showing fractional wavefront error versus Zernike amplitude (caption omitted in provided excerpt).[^raw]

[^raw]: Crenshaw, John Franklin (2024). "Using AI for Wave-front Estimation with the Rubin Observatory Active Optics System." 2024AJ....167...86C.
