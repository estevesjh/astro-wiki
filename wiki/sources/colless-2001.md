---
type: Source
title: "The 2dF Galaxy Redshift Survey: spectra and redshifts"
description: "Overview of the 2dF Galaxy Redshift Survey design, adaptive tiling, spectroscopic observations, redshift measurements, and early cosmological and galaxy-population results for ~250,000 local galaxies."
tags: ["cosmology", "large-scale-structure", "redshift-survey"]
aliases: ["2001MNRAS.328.1039C", "astro-ph/0106498"]
bibcode: "2001MNRAS.328.1039C"
arxiv: "astro-ph/0106498"
doi: "10.1046/j.1365-8711.2001.04902.x"
year: 2001
first_author: "Colless, Matthew"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001MNRAS.328.1039C"
sources:
  - id: "raw"
    resource: "../../raw/2001MNRAS.328.1039C"
    title: "The 2dF Galaxy Redshift Survey: spectra and redshifts"
    author: "human:colless"
    last_modified: "2001-01-01T00:00:00Z"
---

# Colless (2001): The 2dF Galaxy Redshift Survey: spectra and redshifts

## Summary
The 2dF Galaxy Redshift Survey (2dFGRS) is designed to measure redshifts for approximately 250,000 galaxies using the 2dF multi-fibre spectrograph on the Anglo-Australian Telescope (AAT), which observes up to 400 objects simultaneously over a $2^\circ$ diameter field of view.[^raw] Targets are selected from a revised and extended version of the Automated Plate Measuring (APM) galaxy catalogue down to an extinction-corrected magnitude limit of $b_J = 19.45$, where the galaxy surface density ($\approx 165\,\text{deg}^{-2}$) exceeds the 2dF fibre density ($127\,\text{deg}^{-2}$).[^raw] The survey covers roughly $2000\,\text{deg}^2$ across two contiguous declination strips—an $80^\circ \times 15^\circ$ strip around the South Galactic Pole (SGP) and a $75^\circ \times 10^\circ$ strip along the celestial equator in the northern Galactic hemisphere (NGP)—plus 99 scattered random $2^\circ$ fields in the southern Galactic cap, reaching a median depth of $\bar{z} = 0.11$.[^raw]

To achieve uniform high completeness while minimizing the number of pointings, the 2dFGRS employs an adaptive tiling algorithm that shifts field centres in right ascension from an initial regular grid, yielding a uniform sampling rate of 93% across the survey area.[^raw] Spectra are obtained with 300B gratings over 3600–8000 Å at a two-pixel FWHM resolution of 9.0 Å and a median $S/N$ of $13\,\text{pixel}^{-1}$ over 4000–7500 Å.[^raw] Redshifts are measured via cross-correlation with template spectra and emission/absorption feature fitting, then visually checked and assigned a quality flag $Q \in \{1, \dots, 5\}$.[^raw] Redshifts with $Q \ge 3$ achieve 98.4% reliability (3% overall blunder rate in repeat/external checks: $<10\%$ for $Q=3$, $<1\%$ for $Q=4,5$), an rms velocity uncertainty of $85\,\text{km}\,\text{s}^{-1}$, and an overall redshift completeness of 91.8% (varying from 99% at bright magnitudes to 90% at the survey limit).[^raw]

The paper also summarizes key scientific results emerging from the survey, including the first clear detection of large-scale redshift-space clustering anisotropy, the measurement of the galaxy power spectrum $P(k)$ showing evidence for baryon acoustic oscillations, luminosity-dependent galaxy clustering, spectral-type-dependent luminosity functions and bivariate brightness distributions, infrared ($J, K_S$) luminosity functions and stellar mass densities via 2MASS cross-matching, and radio-optical counterpart studies with NVSS and FIRST.[^raw]

## Key Claims & Measurements
- **Survey footprint and depth:** Covers $\sim 2000\,\text{deg}^2$ (SGP strip $80^\circ \times 15^\circ$, NGP strip $75^\circ \times 10^\circ$, plus 99 random $2^\circ$ fields separated by $\ge 3^\circ$ with mean extinction $<0.2\,\text{mag}$) with median redshift $\bar{z} = 0.11$ and an effective volume of $1.2 \times 10^8\,\text{Mpc}^3$ out to $z \approx 0.3$ in the strips (2–3 times larger including random fields, for $\Omega_m = 0.3, \Omega_\Lambda = 0.7$).[^raw]
- **Spectroscopic performance and completeness:** Wavelength coverage 3600–8000 Å, 9.0 Å FWHM resolution, median $S/N = 13\,\text{pixel}^{-1}$ (4000–7500 Å), adaptive tiling sampling rate of 93%, overall $Q \ge 3$ redshift completeness of 91.8% (99% bright end to 90% at $b_J = 19.45$), 98.4% reliability, and $85\,\text{km}\,\text{s}^{-1}$ rms redshift uncertainty.[^raw]
- **Source catalogue contamination and incompleteness:** Stellar contamination in the spectroscopic sample is 6%; overall APM source catalogue incompleteness is 10–15% (60% from excluded merged images, 20% from large galaxies split into components, 15% from compact galaxies classified as stars, 5% from undetected/noise-classified low surface brightness galaxies).[^raw]
- **Redshift-space distortions:** Measurement of large-scale clustering anisotropy yields $\beta = \Omega^{0.6}/b = 0.43 \pm 0.07$, favouring $\Omega \approx 0.3$ when combined with CMB anisotropies.[^raw]
- **Galaxy power spectrum and baryons:** Fitting $P(k)$ over $0.02 < k < 0.15\,\text{Mpc}^{-1}$ yields shape parameter $\Gamma = \Omega h = 0.20 \pm 0.03$ (68% CL), with baryon-oscillation models preferred at 95% confidence and baryon fraction $\Omega_b / \Omega_m = 0.15 \pm 0.07$.[^raw]
- **Luminosity-dependent clustering:** Real-space clustering of $L^*$ galaxies ($M_{b_J}^* - 5\log h = -19.7$) is fit by a power law with $\gamma = 1.71 \pm 0.06$ and $r_0^* = (4.9 \pm 0.3)\,\text{Mpc}$, with relative bias scaling as $\delta b / b^* = 0.15\,\delta L / L^*$.[^raw]
- **Luminosity functions and stellar mass density:** Local $b_J$-band luminosity density from the bivariate brightness distribution is $j_B = (2.5 \pm 0.2) \times 10^8\,h\,L_\odot\,\text{Mpc}^{-3}$.[^raw] Combined with 2MASS (>17,000 galaxies), Schechter fits give $M_J^* - 5\log h = -22.36 \pm 0.02$, $\alpha_J = -0.93 \pm 0.04$, $\Phi_J^* = 0.0104 \pm 0.0016\,\text{Mpc}^{-3}$ and $M_K^* - 5\log h = -23.44 \pm 0.03$, $\alpha_K = -0.96 \pm 0.05$, $\Phi_K^* = 0.0108 \pm 0.0016\,\text{Mpc}^{-3}$, yielding stellar mass density $\Omega_{\text{stars}} h = (1.6 \pm 0.2) \times 10^{-3}$ (Kennicutt IMF) or $(2.9 \pm 0.4) \times 10^{-3}$ (Salpeter IMF).[^raw]
- **Radio galaxies (NVSS cross-match):** Across 20% of the 2dFGRS area, 757 NVSS optical counterparts ($z = 0.005$–$0.438$; 60% active, 40% star-forming) yield a local star-formation density of $(2.8 \pm 0.5) \times 10^{-3}\,M_\odot\,\text{yr}^{-1}\,\text{Mpc}^{-3}$.[^raw]

## Key Equations & Formalism
- **Photographic $b_J$ colour equation:**
  $$b_J = B - 0.28(B - V)$$
  where $B$ and $V$ are Johnson–Cousins magnitudes and $b_J$ is zeropointed to Vega (measured colour coefficient $-0.27 \pm 0.02$ against the ESO Imaging Survey, retaining the standard $-0.28$).[^raw]
- **Adaptive tiling field assignment weights:**
  $$w_i = \begin{cases} 0 & \text{if } N_i \ge N_f \\ 1 - \dfrac{N_i}{N_f} & \text{if } N_i < N_f \end{cases}$$
  where $N_i$ is the number of galaxies in field $i$, $N_f$ is the number of available fibres per field, and weights are normalized across the $N_t$ candidate fields containing a given galaxy ($\sum_{i=1}^{N_t} w_i = 1$).[^raw]
- **Adaptive tiling right-ascension field shift:**
  $$\delta\alpha_i = \begin{cases} \Delta\alpha + 0.05\,s\,\dfrac{N_i}{N_f} & \text{if } N_i \ge N_f \\ \Delta\alpha - s'\left(1 - \dfrac{N_i}{N_f}\right) & \text{if } N_i < N_f \end{cases}$$
  where $s$ is the maximum allowed separation between adjacent fields, $s'$ is the current distance to the neighbouring field centre, and $\Delta\alpha$ is the cumulative shift applied to the declination row.[^raw]
- **Analytic redshift distribution:**
  $$dN \propto z^2 \exp\left[-\left(\frac{1.36\,z}{\bar{z}}\right)^{1.55}\right]\,dz$$
  where $\bar{z} = 0.11$ is the median redshift of the survey.[^raw]
- **Luminosity-dependent relative galaxy bias:**
  $$\frac{\delta b}{b^*} = 0.15\,\frac{\delta L}{L^*}, \qquad \frac{b}{b^*} = \left(\frac{r_0}{r_0^*}\right)^{\gamma/2}$$
  where $\delta b = b - b^*$, $\delta L = L - L^*$, $r_0^*$ is the correlation length of $L^*$ galaxies, and $\gamma$ is the correlation function power-law slope.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $b_J$ | Extinction-corrected photographic magnitude (UKST IIIaJ + GG395) | mag (Vega zeropoint) |
| $A_{b_J}$ | Galactic extinction in the $b_J$ band ($4.035\,E(B-V)$) | mag |
| $\bar{z}$ | Median redshift of the 2dFGRS ($\bar{z} = 0.11$) | dimensionless |
| $Q$ | Visual redshift quality parameter (integer 1–5; reliable for $Q \ge 3$) | dimensionless |
| $N_f$ | Number of available fibres per 2dF field (up to 400) | dimensionless |
| $P(k)$ | Three-dimensional galaxy power spectrum | $\text{Mpc}^3$ (survey convention) |
| $\beta$ | Redshift-space distortion parameter ($\beta = \Omega^{0.6}/b$) | dimensionless |
| $b$ | Linear galaxy bias parameter relative to total mass | dimensionless |
| $\Gamma$ | Power-spectrum shape parameter ($\Gamma = \Omega h$) | dimensionless |
| $r_0^*$ | Real-space two-point correlation length for $L^*$ galaxies | $\text{Mpc}$ |
| $\gamma$ | Power-law exponent of the two-point correlation function | dimensionless |
| $\eta$ | Linear combination of the first two spectral PCA components | dimensionless |

## Data, Mocks & Tools Used
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — primary spectroscopic survey using the 2dF multi-fibre spectrograph on the AAT.[^raw]
- [APM Galaxy Catalogue](../entities/apm.md) — revised and extended photometric source catalogue from 390 UKST Southern Sky Survey plates.[^raw]
- [2MASS](../entities/2mass.md) — extended source catalogue cross-matched with 2dFGRS (>17,000 galaxies) for $J$ and $K_S$ luminosity functions and stellar mass estimates.[^raw]
- **NVSS** (`entities/nvss`, candidate) and **FIRST** (`entities/first`, candidate) — radio surveys cross-matched with 2dFGRS spectra for radio-galaxy luminosity functions and star-formation density.[^raw]

## Entities Mentioned
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — survey, 2dF spectrograph instrument, and public mSQL/FITS database.[^raw]
- **Anglo-Australian Telescope (AAT)** (`entities/aat`, candidate) — 3.9m telescope hosting the 2dF prime-focus corrector and spectrographs.[^raw]
- [APM Galaxy Catalogue](../entities/apm.md) — input target catalogue down to $b_J = 20.5$ ($\sim 10^4\,\text{deg}^2$).[^raw]
- **UK Schmidt Telescope (UKST)** (`entities/ukst`, candidate) — telescope acquiring the 390 Southern Sky Survey plates scanned by APM.[^raw]
- [2MASS](../entities/2mass.md) — near-infrared extended source catalogue.[^raw]
- **ESO Imaging Survey** (`entities/eso-imaging-survey`, candidate) — external CCD photometry used to check the $b_J$ colour equation.[^raw]
- **NVSS** (`entities/nvss`, candidate) — 1.4 GHz radio survey cross-matched with 2dFGRS.[^raw]
- **FIRST** (`entities/first`, candidate) — radio survey cross-matched with 2dFGRS.[^raw]
- **DSS** (`entities/dss`, candidate) — Digitized Sky Survey postage-stamp images served in the 2dFGRS web database.[^raw]

## Concepts Covered
- [Redshift-space distortions](../concepts/redshift-space-distortions.md) — first clear detection of large-scale clustering anisotropy, constraining $\beta = \Omega^{0.6}/b = 0.43 \pm 0.07$.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — detection of baryon oscillations in the galaxy power spectrum at 95% confidence ($\Omega_b/\Omega_m = 0.15 \pm 0.07$).[^raw]
- [Galaxy bias](../concepts/galaxy-bias.md) — linear bias $b$, relative bias scaling with luminosity $\delta b/b^* = 0.15\,\delta L/L^*$, and higher-order clustering goals.[^raw]
- [Galaxy stellar mass function](../concepts/stellar-mass-function.md) — estimated from 2dFGRS + 2MASS $J/K_S$ luminosity functions and stellar population models ($\Omega_{\text{stars}} h$).[^raw]
- [Environmental galaxy quenching](../concepts/galaxy-quenching.md) — spatial segregation of PCA spectral types ($\eta$: early-type E/S0 in clusters vs. late-type Sc/Sd/Irr in low-density regions).[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) — goal of defining homogeneous galaxy group and cluster catalogues in redshift space avoiding projection effects.[^raw]
- **Galaxy power spectrum** (`concepts/galaxy-power-spectrum`, candidate) — FFT-based $P(k)$ measurement over $0.02 < k < 0.15\,\text{Mpc}^{-1}$ yielding $\Gamma = \Omega h = 0.20 \pm 0.03$.[^raw]
- **Galaxy luminosity function** (`concepts/galaxy-luminosity-function`, candidate) — $b_J$, $J$, and $K_S$ Schechter fits, spectral-type dependence, and bivariate brightness distribution (BBD).[^raw]

## Limitations & Caveats
- **APM source catalogue incompleteness:** 10–15% of galaxies are missing from the input catalogue, dominated by misclassification (excluded merged images 60%, large resolved galaxies split into components 20%, compact galaxies classified as stars 15%) and low surface brightness non-detections (5%), with 6% stellar contamination.[^raw]
- **Photometric and magnitude-limit variations:** APM magnitudes calibrated to total CCD photometry have a 68% spread of $\sim 0.15\,\text{mag}$ with a non-Gaussian error tail; post-selection calibration and extinction updates cause slight spatial variations in the $b_J = 19.45$ limit tracked by the survey mask.[^raw]
- **Fibre collision / button separation:** Magnetic fibre buttons cannot be placed closer than $800\,\mu\text{m}$ ($\sim 12''$ minimum, typically $\sim 30''$), limiting simultaneous close-pair sampling.[^raw]
- **Instrumental chromatic distortion and flexure:** Corrector chromatic radial dispersion reaches $2''$ over $0.35$–$1.0\,\mu\text{m}$ halfway to the field edge, and spectrograph flexure is $<0.2\,\text{pixel}\,\text{hr}^{-1}$ ($<40\,\text{km}\,\text{s}^{-1}$).[^raw]
- **Schechter function inadequacy and redshift blunders:** At 2dFGRS precision, the standard Schechter function is inadequate for spectral-type luminosity functions; $Q=3$ redshifts carry a $\lesssim 10\%$ blunder rate (3% overall for $Q \ge 3$).[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Colless, Matthew (2001). "The 2dF Galaxy Redshift Survey: spectra and redshifts." 2001MNRAS.328.1039C.
