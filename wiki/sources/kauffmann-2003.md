---
type: Source
title: "Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey"
description: "Develops a Bayesian stellar population synthesis method combining D_n(4000), H_delta_A, and broad-band photometry to estimate stellar masses, burst fractions, and dust attenuation for 122,808 SDSS DR1 galaxies."
tags: ["galaxy-evolution", "stellar-populations", "sdss"]
aliases: ["2003MNRAS.341...33K", "astro-ph/0204055"]
bibcode: "2003MNRAS.341...33K"
arxiv: "astro-ph/0204055"
doi: "10.48550/arXiv.astro-ph/0204055"
year: 2003
first_author: "Kauffmann, Guinevere"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003MNRAS.341...33K"
sources:
  - id: "raw"
    resource: "../../raw/2003MNRAS.341...33K"
    title: "Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey"
    author: "human:kauffmann"
    last_modified: "2003-01-01T00:00:00Z"
---

# Kauffmann (2003): Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey

## Summary
This paper presents a Bayesian method to constrain the star formation histories, dust attenuation, and stellar masses of galaxies by combining two optical stellar absorption-line indices—the narrow $4000\text{ \AA}$ break $D_n(4000)$ and the Balmer absorption-line index $\mathrm{H}\delta_A$—with broad-band photometry.[^raw] Using a large Monte Carlo library of model star formation histories spanning continuous exponential models, starbursts of varying strength, and a range of metallicities generated with the Bruzual & Charlot (2002) population synthesis code and the high-resolution STELIB stellar library, the authors derive median likelihood estimates and confidence intervals for burst mass fractions $F_{\mathrm{burst}}$, $z$-band dust attenuation $A_z$, stellar masses, and stellar mass-to-light ratios $M/L$.[^raw]

The method is applied to a sample of 122,808 galaxies from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release One (DR1) with Petrosian $r$-band magnitudes $14.5 < r < 17.77$.[^raw] The authors find that $D_n(4000)$ exhibits a strongly bimodal distribution separating galaxies dominated by old stellar populations from those with recent star formation, that $M/L$ depends strongly on galaxy luminosity and concentration index with a factor of $\sim 2$ smaller scatter in the $z$ band than in the $g$ band, and that most of the stellar mass in the local Universe resides in galaxies with stellar masses $\sim 5 \times 10^{10}\,M_\odot$, half-light radii $\sim 3\text{ kpc}$, and half-light surface mass densities $\sim 10^9\,M_\odot\,\mathrm{kpc}^{-2}$.[^raw]

## Key Claims & Measurements
- **Sample selection:** 122,808 spectroscopically classified galaxies from SDSS DR1 with foreground-extinction-corrected Petrosian magnitudes $14.5 < r < 17.77$, adopting a cosmology with $\Omega = 0.3$, $\Lambda = 0.7$, and $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$.[^raw]
- **Stellar mass precision:** The typical 95% confidence range on the derived Bayesian stellar mass estimates is $\pm 40\%$.[^raw]
- **Local stellar mass budget:** Most of the stellar mass in the present-day Universe resides in galaxies within a factor of $\sim 2$ of stellar mass $5 \times 10^{10}\,M_\odot$, half-light radius $3\text{ kpc}$, and half-light surface mass density $10^9\,M_\odot\,\mathrm{kpc}^{-2}$.[^raw]
- **Bimodality of $D_n(4000)$:** The distribution of $D_n(4000)$ is strongly bimodal, cleanly separating galaxies dominated by old stellar populations from galaxies with more recent star formation.[^raw]
- **Passband dependence of $M/L$:** Stellar mass-to-light ratios depend strongly on luminosity across $g$, $r$, $i$, and $z$ bands; luminous galaxies predominantly have high $M/L$, while faint galaxies have lower $M/L$ with a wider spread, and the scatter in $M/L$ at fixed luminosity is $\sim 2$ times smaller in the $z$ band than in the $g$ band.[^raw]
- **K-correction accuracy:** K-correcting Petrosian magnitudes to $z = 0.1$ reproduces $r$, $i$, and $z$ magnitudes to $\sim 1\%$ (photometric level), whereas $g$ and $u$ bands have larger errors of $5\%$ and $20\%$, respectively, leading the authors to exclude the $u$ band.[^raw]
- **Empirical library systematics:** Comparing STELIB ($3\text{ \AA}$), Pickles ($5\text{ \AA}$), and Jacoby, Hunter & Christensen ($4.5\text{ \AA}$) libraries at fixed solar metallicity and age yields systematic differences of $\sim 0.05$ in $D_n(4000)$ and $\sim 1\text{ \AA}$ in $\mathrm{H}\delta_A$.[^raw]

## Key Equations & Formalism
- **Absolute magnitude conversion:**
  $$M = m - \mathrm{DM}(z) - K(z)$$
  where $M$ is the absolute magnitude, $m$ is the apparent Petrosian magnitude corrected for foreground Galactic extinction, $\mathrm{DM}(z)$ is the cosmological distance modulus, and $K(z)$ is the K-correction evaluated at $z = 0.1$.[^raw]
- **Bayesian posterior over model parameter space:**
  $$f(\mathbf{P} \mid \mathbf{d})\,d\mathbf{P} = A\, f_p(\mathbf{P})\, \mathrm{Pr}\{\mathbf{d} \mid \mathbf{P}\}\, d\mathbf{P}$$
  where $\mathbf{P}$ is the model star formation history parameter vector, $\mathbf{d}$ is the observed data vector, $f_p(\mathbf{P})$ is the prior encoded by the Monte Carlo model library, and $A$ is a normalization constant.[^raw]
- **Marginalized likelihood for a derived physical quantity $Y(\mathbf{P})$:**
  $$f(Y \mid \mathbf{d})\,dY = \int_Y f(\mathbf{P} \mid \mathbf{d})\,d\mathbf{P}$$
  where the integral runs over all $\mathbf{P}$ with $Y(\mathbf{P})$ in a bin $\pm dY/2$, yielding the median and symmetric 95% confidence interval (excluding 2.5% tails).[^raw]
- **Gaussian observational likelihood:**
  $$\mathrm{Pr}\{\mathbf{d} \mid \mathbf{P}\} \propto \exp\left[-\frac{1}{2}(\mathbf{d} - \mathbf{d}_p(\mathbf{P})) \cdot \mathrm{C}^{-1} \cdot (\mathbf{d} - \mathbf{d}_p(\mathbf{P}))\right]$$
  where $\mathbf{d}_p(\mathbf{P})$ is the model-predicted observable vector and $\mathrm{C}$ is the observational error covariance matrix (the exponent equals $-\chi^2 / 2$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $D_n(4000)$ | Narrow $4000\text{ \AA}$ break index ($3850$–$3950\text{ \AA}$ vs. $4000$–$4100\text{ \AA}$) | dimensionless |
| $\mathrm{H}\delta_A$ | Balmer $\mathrm{H}\delta$ absorption-line index | $\text{\AA}$ (equivalent width) |
| $M/L$ | Stellar mass-to-light ratio | $M_\odot / L_\odot$ |
| $F_{\mathrm{burst}}$ | Fraction of stellar mass formed in recent bursts | dimensionless |
| $A_z$ | Dust attenuation in the SDSS $z$ band | mag |
| $m$ | Apparent Petrosian magnitude | mag |
| $M$ | Absolute magnitude K-corrected to $z = 0.1$ | mag |
| $\mathrm{DM}(z)$ | Cosmological distance modulus | mag |
| $K(z)$ | Bandpass K-correction to $z = 0.1$ | mag |
| $\mathbf{P}$ | Model star formation history parameter vector | — |
| $\mathbf{d}, \mathbf{d}_p(\mathbf{P})$ | Observed and model-predicted data vectors | — |
| $\mathrm{C}$ | Observational error covariance matrix | — |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR1 main galaxy spectroscopic sample ($122,808$ galaxies, $14.5 < r < 17.77$) and $g, r, i, z$ Petrosian photometry.[^raw]
- **Spectro2d (`v4.9.5`)** (`entities/spectro2d`, candidate) — SDSS spectroscopic reduction pipeline for wavelength and flux calibration.[^raw]
- **Bruzual & Charlot (2002; BC2002)** (`entities/bc2002`, candidate) — Stellar population synthesis code used to build the 39 continuum-fitting templates and the Monte Carlo star formation history library.[^raw]
- **STELIB** (`entities/stelib`, candidate) — Empirical stellar spectral library ($> 250$ stars, $3\text{ \AA}$ FWHM resolution over $3500$–$9500\text{ \AA}$, $0.05$–$2.5\,Z_\odot$).[^raw]
- [`kcorrect v1_11`](../entities/kcorrect.md) — Routine used to compute K-corrections to $z = 0.1$.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey providing the DR1 main galaxy sample.[^raw]
- **STELIB** (`entities/stelib`, candidate) — High-resolution empirical stellar library incorporated into BC2002.[^raw]
- **Lick/IDS** (`entities/lick-ids`, candidate) — Lower-resolution ($9\text{ \AA}$) stellar spectral library used for earlier index calibrations.[^raw]

## Concepts Covered
- [Bayesian Inference](../concepts/bayesian-inference.md) — Monte Carlo prior library and marginalized posterior likelihood estimation for $F_{\mathrm{burst}}$, $A_z$, and $M/L$.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Inventory of the local Universe's stellar mass budget across galaxy mass, size, surface mass density, and concentration.[^raw]
- **4000 Å Break ($D_n(4000)$)** (`concepts/d4000-break`, candidate) — Age-sensitive, reddening-insensitive narrow spectral break diagnostic showing strong bimodality.[^raw]
- **$\mathrm{H}\delta_A$ Absorption Index** (`concepts/hdelta-absorption`, candidate) — Post-burst stellar age diagnostic peaking $0.1$–$1\text{ Gyr}$ after a starburst.[^raw]
- **Dust Attenuation** (`concepts/dust-attenuation`, candidate) — Modeled with a $\lambda^{-0.7}$ power-law attenuation curve and constrained by comparing spectral indices to broad-band colors.[^raw]

## Limitations & Caveats
- **Spectral library coverage:** STELIB under-represents hot ($T_{\mathrm{eff}} > 20{,}000\text{ K}$) sub-solar metallicity stars and lacks very cool ($T_{\mathrm{eff}} < 3500\text{ K}$) stars at all metallicities; systematic differences across empirical libraries cannot be tested at non-solar metallicities due to the lack of alternative high-resolution non-solar libraries.[^raw]
- **Petrosian aperture losses:** SDSS Petrosian magnitudes recover essentially all light for exponential profiles but miss up to $\sim 20\%$ of the light for de Vaucouleurs profiles.[^raw]
- **$u$-band exclusion:** Because `kcorrect v1_11` errors reach $20\%$ in the $u$ band (compared to $\sim 1\%$ in $r, i, z$ and $5\%$ in $g$), $u$-band photometry is excluded from the analysis.[^raw]
- **Gaussian error assumption:** The Bayesian likelihood assumes observational errors are Gaussian with a known covariance matrix $\mathrm{C}$ and does not explicitly include theoretical model uncertainties in $\mathrm{C}$.[^raw]

## Key Figures
- `christy.eps` — Fig. 1: Rest-frame $3700$–$4400\text{ \AA}$ SDSS spectra of a star-forming late-type galaxy (top) and an early-type galaxy (bottom) with best-fit BC2002 stellar absorption models (red) and shaded $D_n(4000)$ and $\mathrm{H}\delta_A$ bandpasses.[^raw]
- `bell.eps`, `burstcheck.eps`, `colcol.eps`, `dust1.eps`, `ml.eps`, `model_cov.eps`, `prior.eps`, `sdssd4.eps` — Additional figure files extracted in the raw directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Kauffmann, Guinevere (2003). "Stellar masses and star formation histories for 10<SUP>5</SUP> galaxies from the Sloan Digital Sky Survey." 2003MNRAS.341...33K.
