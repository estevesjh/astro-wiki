---
type: Source
title: "K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared"
description: "Presents a nonnegative matrix factorization (NMF) method and the kcorrect v4_1_4 software to construct stellar-population-synthesis-based galaxy SED templates for computing K-corrections, filter transformations, and stellar masses across 0 < z < 1.5."
tags: ["galaxies", "k-corrections", "sed-fitting", "photometry"]
aliases: ["2007AJ....133..734B", "astro-ph/0606170"]
bibcode: "2007AJ....133..734B"
arxiv: "astro-ph/0606170"
doi: "10.48550/arXiv.astro-ph/0606170"
year: 2007
first_author: "Blanton, Michael R."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007AJ....133..734B"
sources:
  - id: "raw"
    resource: "../../raw/2007AJ....133..734B"
    title: "K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared"
    author: "human:blanton"
    last_modified: "2007-01-01T00:00:00Z"
---

# Blanton (2007): K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared

## Summary
Blanton & Roweis (2007) introduce a model-based method using nonnegative matrix factorization (NMF) to construct a compact set of five spectral energy distribution (SED) templates from heterogeneous spectroscopic and broadband photometric galaxy observations across the ultraviolet, optical, and near-infrared at redshifts $0 < z < 1.5$. Unlike standard principal component analysis (PCA), NMF constrains template coefficients to be nonnegative, operates directly on a physical basis of stellar population synthesis and nebular emission models rather than delta functions, and naturally accommodates measurement uncertainties, missing bands, and arbitrary redshift-dependent filter projections.[^raw]

The method is trained on a combined dataset spanning 20 broadband filters and optical spectra from SDSS, GALEX, 2MASS, DEEP2, and GOODS, yielding templates with direct physical interpretations in terms of stellar masses, mass-to-light ratios, and recent star-formation histories. The authors also release the `kcorrect v4_1_4` software package (a C library with IDL wrappers), tabulate Vega-to-AB conversions and solar absolute magnitudes, and provide linear AB magnitude transformations between common filter systems.[^raw]

## Key Claims & Measurements
- Five nonnegative templates $F_i(\lambda)$, constructed as nonnegative linear combinations of 485 basis models (450 Bruzual & Charlot 2003 instantaneous-burst models with a Chabrier 2003 IMF and Padova1994 isochrones across 6 metallicities, 25 ages from $1\ \mathrm{Myr}$ to $13.75\ \mathrm{Gyr}$, and 3 dust models; plus 35 MAPPINGS-III nebular emission templates with Ly$\alpha$ removed, all smoothed to $300\ \mathrm{km\ s^{-1}}$), are sufficient to explain the multiwavelength training data.[^raw]
- The training set combines SDSS spectra ($3800 < \lambda < 9000\ \text{\AA}$) for 400 Luminous Red Galaxies ($0.15 < z < 0.5$) and 1600 Main sample galaxies ($0.001 < z < 0.4$), SDSS photometry for 2000 LRGs ($griz$) and 7000 Main galaxies ($ugriz$) with 2MASS $JHK_s$ where available, GALEX DR1 FUV ($\sim 1500\ \text{\AA}$) and NUV ($\sim 2300\ \text{\AA}$) photometry for 4000 SDSS galaxies, DEEP2 DR1 $BRI$ photometry for 4000 galaxies ($0.6 < z < 1.5$), and GOODS $BVizJHK_s$ photometry for 1000 galaxies ($0.5 < z < 2$).[^raw]
- Broadband model projections are precomputed on a redshift grid spaced by $\Delta z = 0.005$ over $0 \le z \le 2$.[^raw]
- Correcting AB magnitudes to blue-shifted bandpasses $^{z_0}b$ (such as $^{0.1}r$ for SDSS galaxies near $z = 0.1$) minimizes $K$-correction uncertainties; at $z = z_0$, the $K$-correction is SED-independent and equals $-2.5\log_{10}(1 + z)$ for AB magnitudes.[^raw]
- Stellar masses $M_\ast$ derived from `kcorrect` agree with the spectroscopic $z$-band mass-to-light estimates of Kauffmann et al. (2003) with a scatter of $0.1\ \mathrm{dex}$ and systematic trends below $0.2\ \mathrm{dex}$ with stellar mass; the total time-integrated star formation is typically about twice the current mass remaining in stars.[^raw]
- For blue galaxies ($B - V < 0.8$), $V$-band mass-to-light ratios follow the Bell & de Jong (2001) spiral-galaxy relation, whereas for typical red galaxies Bell & de Jong (2001) predict larger stellar masses than the `kcorrect` fits.[^raw]
- For galaxies with rest-frame $u - r < 2.5$, the 1 Gyr birthrate parameter $b_G$ follows $\log_{10} b_G = -0.55(u - r)$ with a $1\sigma$ scatter of $\sim 0.3\ \mathrm{dex}$.[^raw]
- Linear AB magnitude transformations among GALEX, Bessell, SDSS, and 2MASS bandpasses are typically accurate to $0.05\ \mathrm{mag}$ or better.[^raw]

## Key Equations & Formalism
- Generalized $K$-correction between observed bandpass $R$ at redshift $z$ and rest-frame (or shifted) bandpass $Q$:
  $$m_R = M_Q + \mathrm{DM}(z) + K_{QR}(z) - 5 \log_{10} h$$
  where $m_R$ is the apparent magnitude, $M_Q$ is the absolute magnitude, $\mathrm{DM}(z) = 25 - 5\log_{10}(d_L / (h^{-1}\ \mathrm{Mpc}))$ is the bolometric distance modulus, and $d_L$ is the luminosity distance.[^raw]
- Template expansion of a galaxy SED $\hat{F}_k(\lambda)$ in terms of the five NMF templates $F_i(\lambda)$ and 485 basis models $M_j(\lambda)$:
  $$F_i(\lambda) = \sum_j b_{ij} M_j(\lambda), \qquad \hat{F}_k(\lambda) = \sum_i a_{ki} F_i(\lambda)$$
  where $a_{ki} \ge 0$ and $b_{ij} \ge 0$.[^raw]
- Predicted AB maggie $\mu_{jp}$ for basis template flux density $m_j(\lambda)$ in photon-counting filter response $R_p(\lambda)$:
  $$\mu_{jp} = \frac{\int_0^\infty d\lambda\, \lambda R_p(\lambda) m_j(\lambda)}{\int_0^\infty d\lambda\, \lambda R_p(\lambda) f_{\mathrm{AB}}(\lambda)}, \qquad m = -2.5 \log_{10} \mu$$
  where $f_{\mathrm{AB}}(\nu) = 3631\ \mathrm{Jy} = 3.631 \times 10^{-20}\ \mathrm{erg\ s^{-1}\ cm^{-2}\ Hz^{-1}}$.[^raw]
- Joint spectroscopic and photometric $\chi^2$ objective minimized by NMF:
  $$\chi^2 = \sum_{kn} \left[ \frac{x_{kn} - \sum_{ij} a_{ki} b_{ij} M_{jn}}{\sigma_{kn}} \right]^2$$
  where $x_{kn}$ and $\sigma_{kn}$ combine rest-frame spectra and broadband maggies (with $1/\sigma_{kp}^2 = 0$ for unobserved filters/redshifts).[^raw]
- Recent star-formation birthrate parameter $b_G$ and filter effective wavelength $\lambda_{\mathrm{eff}}$:
  $$b_G = \frac{\int_0^{1\ \mathrm{Gyr}} dt\, \mathrm{SFR}(t)}{\int_0^{a_{\mathrm{Univ}}} dt\, \mathrm{SFR}(t)}, \qquad \lambda_{\mathrm{eff}} = \exp\left[\frac{\int d(\ln\lambda)\, R(\lambda)\ln\lambda}{\int d(\ln\lambda)\, R(\lambda)}\right]$$
  where $a_{\mathrm{Univ}}$ is the age of the Universe and $\mathrm{SFR}(t)$ is the star-formation rate.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $K_{QR}(z)$ | $K$-correction from observed band $R$ to band $Q$ | mag |
| $m_R, M_Q$ | Apparent magnitude in band $R$ and absolute magnitude in band $Q$ | AB mag |
| $\mathrm{DM}(z)$ | Bolometric distance modulus | mag |
| $d_L(z)$ | Luminosity distance | $h^{-1}\ \mathrm{Mpc}$ (or $\mathrm{cm}$ in flux conversion) |
| $M_j(\lambda)$ | Basis spectral template ($j = 1, \dots, 485$) | $\mathrm{erg\ s^{-1}\ \text{\AA}^{-1}}$ |
| $F_i(\lambda)$ | NMF galaxy SED template ($i = 1, \dots, 5$) | $\mathrm{erg\ s^{-1}\ \text{\AA}^{-1}}$ |
| $b_{ij}$ | Nonnegative basis-to-template mixing coefficients | dimensionless |
| $a_{ki}$ | Nonnegative template weights for galaxy $k$ | dimensionless |
| $\mu, \mu_{jp}$ | Flux in AB maggies ($m = -2.5\log_{10}\mu$) | dimensionless (relative to AB) |
| $R_p(\lambda)$ | Photon-counting filter response function ($R_p(\lambda) \propto R_p'(\lambda)/\lambda$) | dimensionless |
| $M_\ast$ | Current stellar mass remaining in galaxy | $M_\odot$ |
| $b_G$ | Fraction of total star formation occurring in the past $1\ \mathrm{Gyr}$ | dimensionless |
| $\lambda_{\mathrm{eff}}$ | Logarithmic effective wavelength of a filter | $\text{\AA}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — spectroscopy (400 LRGs, 1600 Main galaxies) and photometry (2000 LRGs, 7000 Main galaxies) via `idlspec2d v4_9` and ubercalibrated Petrosian magnitudes.[^raw]
- [GALEX](../entities/galex.md) — DR1 FUV and NUV SExtractor `auto` photometry for 4000 SDSS Main sample galaxies.[^raw]
- [2MASS](../entities/2mass.md) — $JHK_s$ Extended Source Catalog extrapolated magnitudes matched to SDSS galaxies.[^raw]
- [DEEP2](../entities/deep2.md) — DR1 $BRI$ photometry for 4000 high-redshift galaxies ($0.6 < z < 1.5$).[^raw]
- **GOODS (Great Observatories Origins Deep Survey)** (`entities/goods`, candidate) — $BVizJHK_s$ SExtractor `auto` photometry for 1000 galaxies ($0.5 < z < 2$).[^raw]
- [SExtractor](../entities/sextractor.md) — Kron-like `auto` photometry for GALEX and GOODS.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — sample selection and cross-matching of SDSS, 2MASS, and GALEX galaxies.[^raw]
- [kcorrect](../entities/kcorrect.md) — public C and IDL software (`v4_1_4`, plus `NMF_SPARSE` in `idlutils`) implementing template fitting, $K$-corrections, filter conversions, and stellar mass estimation.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary low-redshift spectroscopic and optical photometric training set.[^raw]
- [GALEX](../entities/galex.md) — UV photometry constraining rest-frame UV templates.[^raw]
- [2MASS](../entities/2mass.md) — NIR photometry for low-redshift galaxies.[^raw]
- [DEEP2](../entities/deep2.md) — intermediate/high-redshift optical photometry.[^raw]
- **GOODS (Great Observatories Origins Deep Survey)** (`entities/goods`, candidate) — deep optical-NIR photometry at $0.5 < z < 2$.[^raw]
- [HST](../entities/hst.md) — archival research grant support (AR-9912) and GOODS imaging.[^raw]
- [SExtractor](../entities/sextractor.md) — photometric extraction tool used for GALEX and GOODS catalogs.[^raw]
- [kcorrect](../entities/kcorrect.md) — released C/IDL template-fitting software package.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — value-added galaxy catalog used for cross-matched training samples.[^raw]

## Concepts Covered
- **K-corrections** (`concepts/k-corrections`, candidate) — generalized bandpass-to-bandpass and blue-shifted $^{z_0}b$ $K$-correction formalism.[^raw]
- **Spectral Energy Distribution (SED) Fitting** (`concepts/sed-fitting`, candidate) — nonnegative linear template fitting to joint spectroscopic and broadband photometric data.[^raw]
- **Nonnegative Matrix Factorization (NMF)** (`concepts/nonnegative-matrix-factorization`, candidate) — sparse weighted NMF algorithm for learning nonnegative basis combinations from incomplete, noisy data.[^raw]
- **Stellar Population Synthesis** (`concepts/stellar-population-synthesis`, candidate) — Bruzual & Charlot (2003) SSP bursts and MAPPINGS-III nebular emission basis models.[^raw]
- **Filter Transformations** (`concepts/filter-transformations`, candidate) — Vega-to-AB conversions, solar absolute magnitudes, and linear AB color equations across filter sets.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — stellar mass and mass-to-light ratio estimation from broadband template fits.[^raw]

## Limitations & Caveats
- The NMF optimization problem is non-convex and admits multiple local minima, so different initial conditions can yield different local minima of $\chi^2$.[^raw]
- Broadband template fits constrain star-formation histories and stellar masses less tightly than detailed spectroscopic indices; for $b_G$ vs. $u - r$, the $1\sigma$ scatter is $\sim 0.3\ \mathrm{dex}$.[^raw]
- Because the basis templates span up to $\sim 14\ \mathrm{Gyr}$ of star-formation history, `kcorrect` can significantly overestimate stellar masses for high-redshift galaxies (e.g., at $z \sim 1$, where the Universe is only $\sim 6\ \mathrm{Gyr}$ old).[^raw]
- Ly$\alpha$ emission is removed from the MAPPINGS-III nebular templates because model predictions generally exceed observed galactic Ly$\alpha$ fluxes.[^raw]
- While the core `kcorrect` fitting routines are in C, significant high-level functionality (`idlutils`) relies on the proprietary IDL language.[^raw]

## Key Figures
- `f1.eps`, `f2.eps`, `f3.eps`, `f4.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f13.eps`, `f14.eps`, `f15.eps`, `f16.eps`, `f17.eps`, `f18.eps`, `f19.eps`, `f20.eps` — figure files present in the raw directory (figure environments were truncated in the provided excerpt; the text references plots of SDSS $[ugriz]$ and $^{0.1}[ugriz]$ $K$-corrections vs. redshift, stellar mass comparison against Kauffmann et al. 2003, $V$-band $M/L$ vs. $B - V$, and rest-frame $u - r$ vs. $b_G$).[^raw]

[^raw]: Blanton, Michael R. (2007). "K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared." 2007AJ....133..734B.
