---
type: Source
title: "KiDS-1000 Cosmology: Constraints beyond flat ΛCDM"
description: "Joint KiDS-1000, BOSS DR12, and 2dFLenS 3x2pt analysis testing spatial curvature, neutrino mass, dark energy equation of state, f(R) modified gravity, and parameter-space restrictions against the S8 tension with Planck."
tags: ["cosmology", "cosmic-shear", "s8-tension"]
aliases: ["2021A&A...649A..88T", "2010.16416"]
bibcode: "2021A&A...649A..88T"
arxiv: "2010.16416"
doi: "10.48550/arXiv.2010.16416"
year: 2021
first_author: "Tröster, Tilman"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...649A..88T"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...649A..88T"
    title: "KiDS-1000 Cosmology: Constraints beyond flat ΛCDM"
    author: "human:troster"
    last_modified: "2021-01-01T00:00:00Z"
---

# Tröster (2021): KiDS-1000 Cosmology: Constraints beyond flat ΛCDM

## Summary

This paper tests extensions and restrictions to the standard flat $\Lambda$CDM cosmological model using late-time large-scale structure data independently of primary cosmic microwave background (CMB) temperature and polarisation anisotropies.[^raw] Combining KiDS-1000 cosmic shear band powers, BOSS DR12 anisotropic galaxy clustering wedges, and galaxy-galaxy lensing (GGL) from the overlap of KiDS-1000 with BOSS and 2dFLenS into a $3\times2$pt analysis, the authors constrain non-flat curvature ($o\Lambda$CDM), the sum of neutrino masses ($\nu\Lambda$CDM), a constant dark energy equation of state ($w$CDM), and Hu-Sawicki $f(R)$ modified gravity.[^raw]

Across all four extensions, the $3\times2$pt and cosmic shear measurements remain fully consistent with flat $\Lambda$CDM, and three complementary Bayesian and information-theoretic model selection criteria (DIC, WAIC, and Bayes ratio) show no statistical preference for any extended model over fiducial flat $\Lambda$CDM.[^raw] The authors also evaluate whether restricting the primordial power spectrum amplitude $A_{\rm s}$ to the *Planck* best-fit value or adding external Type Ia supernovae (SNe) and CMB lensing data alters the $\sim 3\,\sigma$ tension in $S_8$ between KiDS-1000 and *Planck* TTTEEE+lowE.[^raw] Neither parameter-space extensions, $A_{\rm s}$ restrictions, nor external late-time probes resolve the tension; although $w$CDM lowers the marginal 1D $S_8$ discrepancy to $1.3\text{--}1.8\,\sigma$, a $3.2\,\sigma$ tension persists in the joint $S_8$--$w$ parameter space.[^raw]

## Key Claims & Measurements

- **Curvature ($o\Lambda$CDM):** The CMB-independent $3\times2$pt analysis constrains spatial curvature to $\Omega_K = 0.011^{+0.054}_{-0.057}$, consistent with a spatially flat Universe.[^raw]
- **Neutrino mass ($\nu\Lambda$CDM):** The $3\times2$pt analysis places a CMB-independent upper limit on the sum of neutrino masses of $\sum m_\nu < 1.76\,{\rm eV}$ (95% CL), with no model-selection preference over a fixed minimal mass of $0.06\,{\rm eV}$.[^raw]
- **Dark energy equation of state ($w$CDM):** Under a uniform prior $w \sim \mathcal{U}(-3.0, -0.33)$, BOSS DR12 galaxy clustering yields $w = -1.05^{+0.21}_{-0.26}$, while the joint $3\times2$pt analysis tightens this by roughly a factor of two to $w = -0.99^{+0.11}_{-0.13}$.[^raw]
- **Modified gravity ($f(R)$):** Using full non-linear matter power spectrum modelling via the reaction formalism, KiDS-1000 cosmic shear alone cannot constrain $\log_{10}|f_{R0}|$ within the prior $\mathcal{U}(-8, -2)$.[^raw]
- **Joint $3\times2$pt + CMB lensing (flat $\Lambda$CDM):** Combining $3\times2$pt with *Planck* CMB lensing yields $\Omega_{\rm m} = 0.307^{+0.008}_{-0.013}$, $\sigma_8 = 0.769^{+0.022}_{-0.010}$, and $S_8 = 0.779^{+0.013}_{-0.013}$.[^raw]
- **External data degeneracy breaking:** Adding Type Ia SNe and CMB lensing improves KiDS-1000 cosmic shear constraints on $S_8$ by $\sim 45\%$ and $\sim 75\%$, respectively, while improving constraints on the degeneracy-aligned parameter $\Sigma_8 = \sigma_8(\Omega_{\rm m}/0.3)^{0.58}$ by $\sim 5\%$.[^raw]
- **Persistence of the $S_8$ tension:** Fixing $A_{\rm s}$ to the *Planck* best-fit value, adding SNe or CMB lensing, or opening $\Omega_K$, $\sum m_\nu$, or $f_{R0}$ fails to resolve the $\sim 3\,\sigma$ $S_8$ tension with *Planck*.[^raw] In $w$CDM, the marginal $S_8$ tension drops to $1.3\,\sigma$ (cosmic shear) and $1.7\text{--}1.8\,\sigma$ ($3\times2$pt), but tension remains at $3.2\,\sigma$ in the 2D $S_8$--$w$ space, $2.1\,\sigma$ via the suspiciousness statistic, and $2.4\,\sigma$ via $Q_{\rm DMAP}$ over the 6D shared parameter space (Bayes ratio $9 \pm 3$, or model probabilities $0.89$ vs $0.11$).[^raw]

## Key Equations & Formalism

- **Deviance Information Criterion (DIC):** Evaluates goodness of fit at the maximum a posteriori (MAP) estimate $\vec\theta_p$ penalised by the effective model complexity $p_{\rm DIC}$:
  $$\text{DIC} = -2\ln\mathcal{L}(\vec\theta_p) + 2 p_{\rm DIC}\,,\quad p_{\rm DIC} = 2\ln\mathcal{L}(\vec\theta_p) - 2\langle\ln\mathcal{L}\rangle_P$$
  where $\mathcal{L}(\vec\theta) = P(\vec d|\vec\theta, M)$ is the likelihood and $\langle\cdot\rangle_P$ denotes the expectation over the posterior $P(\vec\theta|\vec d, M)$.[^raw]
- **Watanabe-Akaike Information Criterion (WAIC):** A fully Bayesian generalisation of the DIC independent of point estimates:
  $$\text{WAIC} = -2\ln\langle\mathcal{L}\rangle_P + 2 p_{\rm WAIC}\,,\quad p_{\rm WAIC} = 2\ln\langle\mathcal{L}\rangle_P - 2\langle\ln\mathcal{L}\rangle_P$$
  where $\langle\mathcal{L}\rangle_P$ is the posterior-averaged likelihood.[^raw]
- **Bayesian Evidence and Model Weights:** Model comparison via the marginal likelihood $Z$ and normalised Akaike-style or evidence weights $w_i$ across $N$ candidate models:
  $$Z = \int \mathrm{d}^n\vec\theta\,\mathcal{L}(\vec\theta)\pi(\vec\theta)$$
  $$w_i = \frac{\mathrm{e}^{-\frac{1}{2}\Delta_i}}{\sum_{j=1}^N \mathrm{e}^{-\frac{1}{2}\Delta_j}}\,,\quad w_i = \frac{Z_i}{\sum_{j=1}^N Z_j}$$
  where $\pi(\vec\theta) = P(\vec\theta|M)$ is the prior and $\Delta_i$ is the difference in DIC or WAIC relative to the lowest-scoring model.[^raw]
- **Lensing Amplitude Parameters:** Structure growth and matter density combinations probed by weak lensing:
  $$S_8 = \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}\,,\quad \Sigma_8 = \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{0.58}$$
  where $\sigma_8$ is the linear matter fluctuation amplitude at $8\,h^{-1}{\rm Mpc}$ and $\Omega_{\rm m}$ is the total matter density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\Omega_K$ | Spatial curvature density parameter | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation in $8\,h^{-1}{\rm Mpc}$ spheres | dimensionless |
| $S_8$ | Lensing amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{1/2}$ | dimensionless |
| $\Sigma_8$ | Degeneracy-aligned amplitude parameter, $\sigma_8(\Omega_{\rm m}/0.3)^{0.58}$ | dimensionless |
| $\sum m_\nu$ | Sum of active neutrino masses | ${\rm eV}$ |
| $w$ | Constant dark energy equation of state parameter | dimensionless |
| $f_{R0}$ | Present-day Hu-Sawicki $f(R)$ gravity scalar field amplitude | dimensionless |
| $A_{\rm s}$ | Amplitude of the primordial scalar power spectrum | dimensionless |
| $n_{\rm s}$ | Scalar spectral index of the primordial power spectrum | dimensionless |
| $h$ | Dimensionless Hubble parameter, $H_0 / (100\,{\rm km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\ell$ | Angular multipole of shear and GGL band powers | dimensionless; $\ell \in [100, 1500]$ |

## Data, Mocks & Tools Used

- [KiDS](../entities/kids.md) — KiDS-1000 fourth data release covering $1006\,\mathrm{deg}^2$ in 9 optical-to-NIR bands, providing cosmic shear and background source catalogues in 5 tomographic bins ($0.1 \le z \le 1.2$) with band-power estimates across $\ell \in [100, 1500]$.[^raw]
- [BOSS](../entities/boss.md) — BOSS DR12 sample of 1.2 million luminous red galaxies over $9329\,\mathrm{deg}^2$ ($z < 0.75$), providing anisotropic galaxy clustering wedges ($20\text{--}160\,h^{-1}{\rm Mpc}$) and foreground lenses in $z \in (0.2, 0.5]$ and $z \in (0.5, 0.75]$, plus 2048 mock realisations for the clustering covariance.[^raw]
- [2dFLenS](../entities/2dflens.md) — Spectroscopic survey of $70\,000$ galaxies over $731\,\mathrm{deg}^2$ ($z < 0.9$) overlapping KiDS-1000 for galaxy-galaxy lensing.[^raw]
- [Planck](../entities/planck.md) — *Planck* 2018 primary CMB anisotropy likelihood (TTTEEE+lowE) as the early-Universe baseline, plus *Planck* CMB lensing reconstruction for joint late-time constraints.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Base likelihood and inference framework, extended into the KiDS cosmology analysis pipeline **kcap** (`entities/kcap`, candidate).[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used for background quantities and linear matter power spectra.[^raw]
- [HMCode](../entities/hmcode.md) — Halo-model non-linear matter power spectrum and baryonic feedback prescription.[^raw]
- **ReACT** (`entities/react`, candidate) — Halo-model reaction code used to compute non-linear matter power spectra in $f(R)$ gravity.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampling algorithm (500 or 1000 live points, efficiency $0.3$) for posterior sampling and Bayesian evidence computation.[^raw]

## Entities Mentioned

- [KiDS](../entities/kids.md) — Primary weak lensing survey (KiDS-1000) providing cosmic shear and GGL source galaxies.[^raw]
- [BOSS](../entities/boss.md) — Spectroscopic LRG survey (DR12) providing galaxy clustering wedges and GGL lenses; also referenced for eBOSS (`entities/eboss`, candidate) BAO/RSD comparisons.[^raw]
- [2dFLenS](../entities/2dflens.md) — Overlapping spectroscopic survey used for GGL measurements with KiDS-1000.[^raw]
- [Planck](../entities/planck.md) — CMB primary anisotropy and CMB lensing reference datasets.[^raw]
- [DES](../entities/des.md) — Referenced for weak lensing and extended-model comparisons.[^raw]
- [HSC](../entities/hsc.md) — Referenced for weak lensing $S_8$ comparisons.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Underlying modular cosmological inference framework.[^raw]
- [CAMB](../entities/camb.md) — Linear power spectrum and background cosmology solver.[^raw]
- [MultiNest](../entities/multinest.md) — Nested sampler used for parameter estimation and evidence calculation.[^raw]

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Measured via 8 log-spaced angular band powers ($\ell \in [100, 1500]$) across 5 tomographic redshift bins.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Central diagnostic evaluated across $o\Lambda$CDM, $\nu\Lambda$CDM, $w$CDM, $f(R)$, fixed-$A_{\rm s}$ restrictions, and external SNe/CMB-lensing combinations.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constrained via $w$CDM ($w = -0.99^{+0.11}_{-0.13}$ from $3\times2$pt) and evaluated for its impact on $S_8$ concordance.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Marginalised in the non-linear matter power spectrum using `hmcode`, with sensitivity checks comparing feedback models in Appendix A.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Contributes geometric constraining power in BOSS DR12 clustering wedges.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Modelled in BOSS DR12 anisotropic correlation function wedges using renormalised perturbation theory.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Modelled in cosmic shear and mitigated in GGL by excluding overlapping source-lens bins.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — KiDS-1000 9-band `gold` sample redshift distributions calibrated with spectroscopic fields and clustering redshifts.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical covariance for lensing ($3\times2$pt lensing block) combined with 2048-mock covariance (with Hartlap/Kaufman correction) for BOSS clustering.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — Combined with KiDS-1000 cosmic shear and $3\times2$pt to break parameter degeneracies and tighten $S_8$ constraints.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Applied via nested sampling, MAP optimisation, DIC/WAIC/Bayes-ratio model selection, and multi-dimensional tension metrics ($Q_{\rm DMAP}$, suspiciousness, parameter shift).[^raw]

## Limitations & Caveats

- GGL measurements at small physical scales and in overlapping source-lens redshift bins are excluded because non-linear galaxy bias and intrinsic alignments are not sufficiently modelled in those regimes.[^raw]
- The non-linear $f(R)$ gravity reaction code `ReACT` supports matter power spectrum modelling for cosmic shear only and does not yet model non-linear galaxy bias, preventing a $3\times2$pt $f(R)$ analysis.[^raw]
- Numerical noise in the galaxy clustering likelihood surface causes poor convergence of individual Nelder-Mead MAP optimisation runs, requiring a weighted median over 18 starting points.[^raw]
- Model complexity definitions based on the posterior variance of the log-likelihood ($p_{\rm DIC} = 2 p_{\rm WAIC} = 2\mathrm{Var}_P[\ln\mathcal{L}]$) proved unstable for $\mathcal{O}(1)$ datasets, occasionally predicting dimensionalities exceeding the number of varied parameters.[^raw]
- In $w$CDM, the prior $w \sim \mathcal{U}(-3.0, -0.33)$ combined with KiDS $h$ priors excludes high-$h$ ($h > 0.82$) regions of the *Planck* $w$CDM posterior, and the Bayes ratio is biased toward concordance due to double-counting prior volumes in separate-model hypotheses.[^raw]

## Key Figures

- `oCDM_omegam_sigma8_s8_h_omegak.pdf` — Marginalised posterior contours for $\Omega_{\rm m}$, $\sigma_8$, $S_8$, $h$, and $\Omega_K$ in the $o\Lambda$CDM model.[^raw]
- `nuCDM_omegam_sigma8_s8_h_mnu.pdf` — Marginalised posterior contours for $\Omega_{\rm m}$, $\sigma_8$, $S_8$, $h$, and $\sum m_\nu$ comparing KiDS-1000 cosmic shear, $3\times2$pt, and *Planck* TTTEEE+lowE in $\nu\Lambda$CDM.[^raw]
- `wCDM_omegam_sigma8_s8_h_w.pdf` — Marginalised posterior contours for $\Omega_{\rm m}$, $\sigma_8$, $S_8$, $h$, and $w$ comparing KiDS-1000 cosmic shear, BOSS DR12 galaxy clustering, $3\times2$pt, and *Planck* in $w$CDM.[^raw]
- `fR_omegam_sigma8_s8_logfr0.pdf` — Marginalised posterior contours for $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and $\log_{10}|f_{R0}|$ comparing $f(R)$ gravity against flat $\Lambda$CDM for KiDS-1000 cosmic shear.[^raw]
- `amplitude_omegam_sigma8_s8_h.pdf` — Posterior constraints on $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and $h$ when restricting the primordial power spectrum amplitude $A_{\rm s}$ to the *Planck* best-fit value.[^raw]
- `SN_omegam_sigma8_s8_h.pdf` — Joint constraints on $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and $h$ combining KiDS-1000 lensing with Type Ia supernovae.[^raw]
- `CMBlensing_omegam_sigma8_s8_h.pdf` — Joint constraints on $\Omega_{\rm m}$, $\sigma_8$, $S_8$, and $h$ combining KiDS-1000 lensing with *Planck* CMB lensing.[^raw]
- `HMCode2020_omegam_sigma8_s8_h_logt_agn.pdf` — Systematic check comparing baryonic feedback modelling (including $\log T_{\rm AGN}$) in Appendix A.[^raw]
- `blind_C_EE_nE_w_ns_and_smax.pdf` — Sensitivity check on $n_{\rm s}$ priors and excluding large-scale galaxy clustering information in Appendix B.[^raw]

[^raw]: Tröster, Tilman (2021). "KiDS-1000 Cosmology: Constraints beyond flat ΛCDM." 2021A&A...649A..88T.
