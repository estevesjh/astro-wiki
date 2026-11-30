---
type: Source
title: "Measurements of Ω and Λ from 42 High-Redshift Supernovae"
description: "Joint magnitude-redshift analysis of 42 high-redshift and 18 low-redshift Type Ia supernovae establishing a positive cosmological constant and low matter density."
tags: ["cosmology", "type-ia-supernovae", "dark-energy"]
aliases: ["1999ApJ...517..565P", "astro-ph/9812133"]
bibcode: "1999ApJ...517..565P"
arxiv: "astro-ph/9812133"
doi: "10.1086/307221"
year: 1999
first_author: "Perlmutter, S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999ApJ...517..565P"
sources:
  - id: "raw"
    resource: "../../raw/1999ApJ...517..565P"
    title: "Measurements of Ω and Λ from 42 High-Redshift Supernovae"
    author: "human:perlmutter"
    last_modified: "1999-01-01T00:00:00Z"
---

# Perlmutter (1999): Measurements of Ω and Λ from 42 High-Redshift Supernovae

## Summary

This paper presents measurements of the cosmic mass density $\Omega_{\rm M}$ and cosmological-constant energy density $\Omega_\Lambda$ from 42 high-redshift Type Ia supernovae ($0.18 \le z \le 0.83$) discovered by the Supernova Cosmology Project, analyzed jointly with 18 low-redshift ($z \le 0.1$) Type Ia supernovae from the Calán/Tololo Supernova Survey.[^raw] Supernova peak magnitudes are standardized using a lightcurve width-luminosity relation parameterized by a stretch factor $s$, corrected for Galactic extinction and cross-filter $K$-corrections, and fit simultaneously to the Friedmann-Robertson-Walker magnitude-redshift relation while marginalizing over the Hubble-constant-free absolute magnitude ${\cal M}_B$ and stretch slope $\alpha$.[^raw]

The joint fit strongly rules out a flat, matter-dominated ($\Lambda = 0$) universe and favors a positive cosmological constant at 99% confidence including identified systematic uncertainties.[^raw] Extensive systematic checks—comparing Bayesian and frequentist confidence regions, testing host-galaxy extinction priors, checking Malmquist bias and reddening distributions between low- and high-redshift samples, and testing sensitivity to outliers and the width-luminosity correction—confirm that the evidence for $\Lambda > 0$ is robust.[^raw]

## Key Claims & Measurements

- **Joint Cosmological Constraint:** In the region $\Omega_{\rm M} \lesssim 1.5$, the joint probability distribution is approximated by $0.8\,\Omega_{\rm M} - 0.6\,\Omega_\Lambda \approx -0.2 \pm 0.1$.[^raw]
- **Flat-Universe Matter Density:** Assuming a flat cosmology ($\Omega_{\rm M} + \Omega_\Lambda = 1$), the best-fit mass density is $\Omega_{\rm M}^{\rm flat} = 0.28^{+0.09}_{-0.08}$ ($1\sigma$ statistical) $^{+0.05}_{-0.04}$ (identified systematics).[^raw]
- **Detection of Positive $\Lambda$:** The data indicate $\Lambda > 0$ at $P(\Lambda > 0) = 99\%$ confidence, including identified systematic uncertainties, making both flat and open $\Lambda = 0$ cosmologies inconsistent with the observations.[^raw]
- **Age of the Universe:** For a flat cosmology, the best-fit age is $t_0^{\rm flat} = 14.9^{+1.4}_{-1.1}\,(0.63/h)\ {\rm Gyr}$.[^raw]
- **Cosmic Transition Redshifts:** For a flat $\Omega_{\rm M} \approx 0.28$ universe, the crossover between matter-dominated and $\Lambda$-dominated energy density occurred at $z \approx 0.37$, while the transition from deceleration to acceleration occurred at $z \approx 0.73$.[^raw]
- **Dark Energy Equation of State:** For a flat universe with constant $w \equiv p/\rho$, a cosmological constant ($w = -1$) fits the dataset for $0.2 \lesssim \Omega_{\rm M} \lesssim 0.4$.[^raw]
- **Intrinsic SN Ia Dispersion & Systematics:** After width-luminosity correction, the residual SN Ia peak magnitude dispersion is $\approx 0.17\ {\rm mag}$; systematic uncertainties include $0.02\ {\rm mag}$ for cross-filter $K$-corrections and $0.01\ {\rm mag}$ for comparing low-redshift $B$-band and high-redshift $R$-band photometry.[^raw]

## Key Equations & Formalism

- **Width-Luminosity Standardization:** Peak $B$-band magnitudes are standardized to template width $s=1$ via:
  $$\Delta_{\rm corr}(s) = \alpha (s - 1), \qquad m_B^{\rm corr} = m_B + \Delta_{\rm corr}(s)$$
  where $s$ is the lightcurve stretch factor and $\alpha$ is the width-luminosity slope fit simultaneously with the cosmological parameters.[^raw]

- **Effective Rest-Frame Magnitude:** Observed $R$-band peak magnitudes are converted to standardized effective rest-frame $B$ magnitudes:
  $$m_B^{\rm effective} = m_R + \Delta_{\rm corr} - K_{BR} - A_R$$
  where $K_{BR}$ is the cross-filter $K$-correction from observed $R$ to rest-frame $B$ and $A_R$ is the Galactic extinction.[^raw]

- **Friedmann-Robertson-Walker Magnitude-Redshift Relation:**
  $$m_B^{\rm effective} \equiv m_R + \alpha(s - 1) - K_{BR} - A_R = {\cal M}_B + 5 \log {\cal D}_L(z; \Omega_{\rm M}, \Omega_\Lambda)$$
  where ${\cal D}_L \equiv H_0 d_L$ is the Hubble-constant-free luminosity distance and ${\cal M}_B \equiv M_B - 5 \log H_0 + 25$ is the Hubble-constant-free absolute magnitude at maximum for $s=1$.[^raw]

- **Bayesian Extinction Prior Ensemble Bias (Appendix A):** Applying a one-sided Gaussian prior ${\cal G}(A)$ of width $\sigma_{\cal G} = 1\ {\rm mag}$ to individual SNe with measurement uncertainty $\sigma_m$ yields a non-zero ensemble mean bias even when true extinction is zero:
  $$\langle \hat{A}_{\cal G} \rangle = \frac{\sigma_m}{\sqrt{2\pi}} \left( \frac{\sigma_{\cal G}^2}{\sigma_{\cal G}^2 + \sigma_m^2} \right)$$
  demonstrating why joint ensemble likelihoods rather than individual Bayesian mode estimates are required to avoid overcorrecting higher-uncertainty high-redshift supernovae ($\sim 0.13\ {\rm mag}$ worst-case bias for $\sigma_m \sim 0.5$ vs. $\sim 0.07$ at low $z$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm M}$ | Cosmic matter energy density parameter | dimensionless |
| $\Omega_\Lambda$ | Cosmological-constant energy density parameter ($\Lambda / 3 H_0^2$) | dimensionless |
| $w$ | Dark energy equation-of-state ratio ($p/\rho$) | dimensionless |
| $z$ | Supernova redshift | dimensionless |
| $s$ | Lightcurve stretch factor relative to template | dimensionless |
| $\alpha$ | Slope of the stretch width-luminosity relation | mag |
| $m_B^{\rm effective}$ | Standardized effective rest-frame $B$-band peak magnitude | mag |
| $K_{BR}$ | Cross-filter $K$-correction from observed $R$ to rest-frame $B$ | mag |
| $A_R$ | Galactic extinction in the $R$ band | mag |
| ${\cal R}_R$ | Total-to-selective extinction ratio ($A_R / E(B-V)$) | dimensionless |
| ${\cal D}_L$ | Hubble-constant-free luminosity distance ($H_0 d_L$) | km s$^{-1}$ |
| ${\cal M}_B$ | Hubble-constant-free $B$-band absolute magnitude ($M_B - 5\log H_0 + 25$) | mag |
| $t_0^{\rm flat}$ | Age of the universe for a flat cosmology | Gyr |

## Data, Mocks & Tools Used

- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — 42 high-redshift SNe Ia ($0.18 \le z \le 0.83$) discovered at the CTIO 4-m telescope and followed photometrically and spectroscopically.[^raw]
- **Calán/Tololo Supernova Survey** (`entities/calan-tololo`, candidate) — 18 low-redshift SNe Ia ($z \le 0.1$) discovered within five days of peak brightness, plus low-$z$ spectral templates.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — High-resolution follow-up photometry for SN 1997ap ($z=0.83$) and other 1998 supernovae, plus UV spectral templates.[^raw]
- **Cerro Tololo Inter-American Observatory (CTIO) 4-m** (`entities/ctio-4m`, candidate) — Primary discovery and follow-up telescope using the $2048^2$ prime-focus CCD and Big Throughput Camera.[^raw]
- [Keck Observatory](../entities/keck.md) — Keck I and II 10-m telescopes with LRIS used for host-galaxy redshifts and Type Ia spectral confirmation.[^raw]
- **NERSC** (`entities/nersc`, candidate) — High-performance computing facility used for the larger statistical computations.[^raw]

## Entities Mentioned

- **Supernova Cosmology Project** (`entities/supernova-cosmology-project`, candidate) — Collaboration conducting the high-redshift SN Ia search and cosmological analysis.[^raw]
- **Calán/Tololo Supernova Survey** (`entities/calan-tololo`, candidate) — Low-redshift SN Ia survey providing the local Hubble-flow anchor and spectral database.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space observatory providing $z=0.83$ photometry and spectral templates.[^raw]
- **Cerro Tololo Inter-American Observatory (CTIO) 4-m** (`entities/ctio-4m`, candidate) — Discovery and optical follow-up facility.[^raw]
- [Keck Observatory](../entities/keck.md) — Spectroscopic follow-up facility.[^raw]
- **WIYN 3.6-m / ESO 3.6-m / INT 2.5-m / WHT 4.2-m / NOT 2.5-m** (`entities/follow-up-telescopes`, candidate) — Ground-based telescopes used for lightcurve and spectroscopic follow-up.[^raw]

## Concepts Covered

- [Dark Energy](../concepts/dark-energy.md) — Detection of a positive cosmological constant ($\Lambda > 0$) driving cosmic acceleration.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constraints on constant $w = p/\rho$ models in a flat universe relative to $w = -1$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Marginalization over nuisance parameters (${\cal M}_B$, $\alpha$) with $\Omega_{\rm M} \ge 0$ priors, compared against frequentist confidence intervals, plus analysis of Bayesian extinction-prior bias.[^raw]
- **Type Ia Supernovae** (`concepts/type-ia-supernovae`, candidate) — Standardizable candles used to trace the expansion history to $z = 0.83$.[^raw]
- **Magnitude-Redshift Relation** (`concepts/magnitude-redshift-relation`, candidate) — FRW luminosity-distance test separating $\Omega_{\rm M}$ and $\Omega_\Lambda$.[^raw]
- **Width-Luminosity Relation** (`concepts/width-luminosity-relation`, candidate) — Empirical stretch parameterization $\Delta_{\rm corr}(s) = \alpha(s-1)$ reducing peak magnitude scatter to $\approx 0.17\ {\rm mag}$.[^raw]
- **K-Correction** (`concepts/k-correction`, candidate) — Cross-filter transformations from observed $R$-band to rest-frame $B$-band using time- and color-dependent SN Ia templates.[^raw]

## Limitations & Caveats

- **Photometric and Calibration Systematics:** Shared calibration data introduce small correlations among high-redshift SNe (modeled via a covariance matrix), while comparing low-redshift $B$-band and high-redshift $R$-band photometry carries a $0.01\ {\rm mag}$ systematic uncertainty and $K$-corrections carry a $0.02\ {\rm mag}$ systematic uncertainty.[^raw]
- **Host-Galaxy Extinction Priors:** Applying one-sided Bayesian extinction priors to individual supernovae with different measurement uncertainties at low and high redshift ($\sigma_m \sim 0.07$ vs. $\sim 0.5\ {\rm mag}$) can introduce a $\sim 0.13\ {\rm mag}$ ensemble bias if the true extinction distribution is narrower than the prior.[^raw]
- **Cosmological Coincidence & Alternative Models:** While $\Lambda > 0$ fits the data, the paper notes the fine-tuning and coincidence problems ($z \approx 0.37$ matter-$\Lambda$ equality) and that time-varying equation-of-state ("tracker") models with $w \gtrsim -0.8$ remain to be tested with larger datasets.[^raw]
- **Spectroscopic Contamination:** Some lower-confidence SN Ia identifications suffered from host-galaxy spectral contamination, though fewer than 10% of initial candidates were non-SNe Ia (AGN or other SN subclasses).[^raw]

## Key Figures

- `hubblelogfig.eps` — Logarithmic-redshift Hubble diagram of $m_B^{\rm effective}$ vs. $z$ for the 42 high-redshift and 18 low-redshift SNe Ia with flat and $\Lambda=0$ cosmological curves.[^raw]
- `hubblelinfig.eps` — Linear-redshift Hubble diagram showing the magnitude-redshift relation for the combined low- and high-redshift SN Ia sample.[^raw]
- `residfig.eps` — Hubble-diagram magnitude residuals relative to a reference cosmology.[^raw]
- `stretchfig.eps` — Distributions of lightcurve stretch factors $s$ for the low-redshift and high-redshift supernova samples, clustered near $s=1$.[^raw]
- `colorexcessfig.eps` — Color excess / reddening comparison between the low-redshift and high-redshift samples.[^raw]
- `primaryfig.eps` — Primary joint confidence contours in the $(\Omega_{\rm M}, \Omega_\Lambda)$ plane.[^raw]
- `confmultifig.eps` — Comparison of $(\Omega_{\rm M}, \Omega_\Lambda)$ confidence contours across fit variants and systematic tests.[^raw]
- `wconffig.eps` — Confidence contours in the $(\Omega_{\rm M}, w)$ plane for a flat universe with constant dark energy equation of state $w$.[^raw]
- `agefig.eps` — Constraints on the age of the universe $t_0$ in the $(\Omega_{\rm M}, \Omega_\Lambda)$ plane.[^raw]
- `clumpyfig.eps` — Sensitivity test of cosmological contours to gravitational lensing / clumpy matter assumptions.[^raw]

[^raw]: Perlmutter, S. (1999). "Measurements of Ω and Λ from 42 High-Redshift Supernovae." 1999ApJ...517..565P.
