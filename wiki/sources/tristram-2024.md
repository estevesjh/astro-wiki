---
type: Source
title: "Cosmological parameters derived from the final Planck data release (PR4)"
description: "Derives updated LambdaCDM and single-parameter extension constraints from Planck PR4 (NPIPE) maps using the HiLLiPoP V4.2 high-ell and LoLLiPoP low-ell likelihoods, reducing uncertainties by 10-20% and alleviating Alens, OmegaK, and S8 tensions."
tags: ["cosmology", "cmb", "planck-pr4"]
aliases: ["2024A&A...682A..37T", "2309.10034"]
bibcode: "2024A&A...682A..37T"
arxiv: "2309.10034"
doi: "10.1051/0004-6361/202348015"
year: 2024
first_author: "Tristram, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:20:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...682A..37T"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...682A..37T"
    title: "Cosmological parameters derived from the final Planck data release (PR4)"
    author: "human:tristram"
    last_modified: "2024-01-01T00:00:00Z"
---

# Tristram (2024): Cosmological parameters derived from the final Planck data release (PR4)

## Summary
This paper presents cosmological parameter constraints from the final [Planck Collaboration](../entities/planck.md) data release (PR4), processed with the **NPIPE** (`entities/npipe`, candidate) pipeline.[^raw] Compared to PR3 (*Planck* 2018), NPIPE incorporates data from satellite repointing periods, processes LFI and HFI channels within a unified framework, and lowers noise and systematic residuals in both temperature and polarization maps.[^raw] To obtain unbiased angular power spectra without correlated detector noise, the analysis cross-correlates independent detector-set ("detset") splits at 100, 143, and 217 GHz rather than time-split maps.[^raw]

The authors introduce **HiLLiPoP** (`entities/hillipop`, candidate) V4.2, an upgraded high-$\ell$ ($30 < \ell < 2500$) multi-frequency Gaussian likelihood that retains up to 75% of the sky and models Galactic and extragalactic foreground residuals directly in the spectral domain.[^raw] Combined with the PR4 low-$\ell$ $EE$ likelihood **LoLLiPoP** (`entities/lollipop`, candidate) (using **Commander** (`entities/commander`, candidate)-cleaned maps over 50% of the sky) and the PR3 low-$\ell$ temperature likelihood, the analysis yields $\Lambda$CDM constraints consistent with *Planck* 2018 but with 10% to 20% smaller uncertainties.[^raw]

Beyond the baseline 6-parameter $\Lambda$CDM model, the paper examines single-parameter extensions ($A_{\mathrm{lens}}$, $\Omega_K$, $N_{\mathrm{eff}}$, and $\sum m_\nu$) and combines primary CMB spectra with PR4 [CMB Lensing](../concepts/cmb-lensing.md) and [SDSS](../entities/sdss.md) [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO) data.[^raw] The PR4 results substantially reduce previously noted internal and external tensions, bringing $A_{\mathrm{lens}}$ and $\Omega_K$ into consistency with flat $\Lambda$CDM expectations and lowering the [S8 Tension](../concepts/s8-tension.md) with large-scale structure surveys to the $1.5\,\sigma$ level.[^raw]

## Key Claims & Measurements
- **$\Lambda$CDM precision improvement:** Combining HiLLiPoP V4.2 (high-$\ell$ $TTTEEE$) with LoLLiPoP (low-$\ell$ $EE$) and PR3 low-$\ell$ $TT$ produces $\Lambda$CDM parameters in good agreement with *Planck* 2018, with uncertainties reduced by 10% to 20% and the reionization optical depth $\tau$ constrained at the 10% level.[^raw]
- **Foreground robustness:** Foreground residuals are accurately described in the spectral domain with negligible impact on $\Lambda$CDM parameters, and effective sky fractions of 75%, 66%, and 52% are retained at 100, 143, and 217 GHz, respectively.[^raw]
- **$S_8$ and Hubble tension:** The inferred $S_8$ value shifts closer to large-scale structure survey measurements (alleviating the tension to $1.5\,\sigma$), while $H_0$ remains consistent with previous CMB measurements and in tension with distance-ladder results.[^raw]
- **Lensing amplitude ($A_{\mathrm{lens}}$):** HiLLiPoP V4.2 + LoLLiPoP yields $A_{\mathrm{lens}} = 1.039 \pm 0.052$ ($0.75\,\sigma$ from unity) for $TTTEEE$, and $A_{\mathrm{lens}} = 0.912 \pm 0.150$ ($-0.59\,\sigma$) for $EE$-only; adding PR4 CMB lensing ($1.004 \pm 0.024$ relative to *Planck* 2018 best-fit) tightens this to $A_{\mathrm{lens}} = 1.037 \pm 0.037$.[^raw]
- **Spatial curvature ($\Omega_K$):** $TTTEEE$ gives $\Omega_K = -0.012 \pm 0.010$ ($1.2\,\sigma$ from flat, with $H_0 = 63.03 \pm 3.60\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$), improving to $\Omega_K = -0.0078 \pm 0.0058$ with PR4 lensing and $\Omega_K = 0.0000 \pm 0.0016$ with lensing+BAO (consistent with spatial flatness to 0.16% at $1\,\sigma$).[^raw]
- **Effective number of relativistic species ($N_{\mathrm{eff}}$):** $TTTEEE$ yields $N_{\mathrm{eff}} = 3.08 \pm 0.17$, closely aligned with the theoretical expectation $N_{\mathrm{eff}} = 3.044$.[^raw]
- **Sum of neutrino masses ($\sum m_\nu$):** Upper limits at 95% CL are $\sum m_\nu < 0.39\ \mathrm{eV}$ ($TTTEEE$), $\sum m_\nu < 0.26\ \mathrm{eV}$ ($TTTEEE$+lensing), and $\sum m_\nu < 0.11\ \mathrm{eV}$ ($TTTEEE$+lensing+BAO).[^raw]

## Key Equations & Formalism
- **Cosine apodizing kernel for low-$\ell$ downgraded maps** (applied to $N_{\mathrm{side}} = 16$ [HEALPix](../entities/healpix.md) maps before quadratic maximum-likelihood cross-spectrum estimation):
  $$b_\ell = \frac{1}{2}\left\{1+\cos\frac{\pi(\ell-1)}{3N_{\mathrm{side}}-1}\right\}$$
  where $\ell$ is the multipole moment and $N_{\mathrm{side}} = 16$ is the HEALPix resolution parameter.[^raw]
- **Pseudo cross-power spectra between detset maps $i$ and $j$** (computed across the four CMB modes $\{\widetilde{C}_\ell^{TT}, \widetilde{C}_\ell^{EE}, \widetilde{C}_\ell^{TE}, \widetilde{C}_\ell^{ET}\}$):
  $$\widetilde{\vec{C}}_\ell^{ij} = \frac{1}{2\ell+1} \sum_{m} \vec{\tilde{a}}^{i*}_{\ell m} \vec{\tilde{a}}^{j}_{\ell m}$$
  where $\vec{\tilde{a}}_{\ell m}^X = \{\tilde{a}^T_{\ell m}, \tilde{a}^E_{\ell m}, \tilde{a}^B_{\ell m}\}$ are the spherical harmonic coefficients of the masked $(I, Q, U)$ maps.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\ell$ | Spherical harmonic multipole | dimensionless |
| $N_{\mathrm{side}}$ | HEALPix map resolution parameter | dimensionless ($N_{\mathrm{side}} = 16$ for low-$\ell$) |
| $b_\ell$ | Cosine apodizing kernel | dimensionless |
| $\widetilde{\vec{C}}_\ell^{ij}$ | Pseudo cross-power spectrum between maps $i$ and $j$ | $\mu\mathrm{K}^2$ (or $D_\ell = \ell(\ell+1)C_\ell / 2\pi$) |
| $\tilde{a}^X_{\ell m}$ | Masked spherical harmonic coefficient ($X \in \{T, E, B\}$) | $\mu\mathrm{K}$ |
| $A_{\mathrm{lens}}$ | Phenomenological CMB lensing amplitude consistency parameter | dimensionless ($A_{\mathrm{lens}} = 1$ in $\Lambda$CDM) |
| $\Omega_K$ | Spatial curvature density parameter | dimensionless ($\Omega_K = 0$ for flat) |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $N_{\mathrm{eff}}$ | Effective number of relativistic species | dimensionless ($3.044$ standard) |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |
| $\tau$ | Reionization optical depth | dimensionless |
| $S_8$ | Matter clustering amplitude parameter | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration](../entities/planck.md) — PR4 (NPIPE) calibrated frequency maps (LFI and HFI, especially 100, 143, 217, and 353 GHz), PR4 End-to-End Monte Carlo simulations, PR4 CMB lensing reconstruction, and PR3 low-$\ell$ $TT$ likelihood.[^raw]
- [SDSS](../entities/sdss.md) — Baryon acoustic oscillation (BAO) measurements combined with PR4 CMB and lensing to constrain $\Omega_K$ and $\sum m_\nu$.[^raw]
- [HEALPix](../entities/healpix.md) — Spherical pixelization and map downgrading ($N_{\mathrm{side}} = 16$ for low-$\ell$ polarization).[^raw]
- [Cobaya](../entities/cobaya.md) — MCMC likelihood sampler hosting the public HiLLiPoP and LoLLiPoP likelihoods.[^raw]
- [CAMB](../entities/camb.md) and [CLASS](../entities/class.md) — Boltzmann solvers used to compute theoretical CMB angular power spectra.[^raw]
- **Xpol** (`entities/xpol`, candidate) and **xQML** (`entities/xqml`, candidate) — Pseudo-$C_\ell$ (high-$\ell$) and quadratic maximum-likelihood (low-$\ell$) cross-power spectrum and covariance estimators.[^raw]
- **Commander** (`entities/commander`, candidate) — Component-separation code used to produce foreground-cleaned polarized maps (CMB, synchrotron, thermal dust) from 30 to 353 GHz for LoLLiPoP.[^raw]

## Entities Mentioned
- [Planck Collaboration](../entities/planck.md) — Primary CMB satellite dataset (PR4/NPIPE and PR3).[^raw]
- [SDSS](../entities/sdss.md) — External BAO dataset used in joint constraints.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver for theoretical power spectra.[^raw]
- [CLASS](../entities/class.md) — Boltzmann solver for theoretical power spectra.[^raw]
- [Cobaya](../entities/cobaya.md) — Likelihood sampling framework.[^raw]
- [HEALPix](../entities/healpix.md) — Map pixelization scheme.[^raw]
- **HiLLiPoP** (`entities/hillipop`, candidate) — High-$\ell$ multi-frequency CMB likelihood (V4.2).[^raw]
- **LoLLiPoP** (`entities/lollipop`, candidate) — Low-$\ell$ $EE$ CMB likelihood.[^raw]
- **NPIPE** (`entities/npipe`, candidate) — *Planck* PR4 mapmaking and data-processing pipeline.[^raw]
- **CamSpec** (`entities/camspec`, candidate) — Alternative *Planck* PR4 high-$\ell$ likelihood compared for consistency.[^raw]
- **Plik** (`entities/plik`, candidate) — *Planck* PR3 high-$\ell$ likelihood compared for consistency.[^raw]

## Concepts Covered
- [CMB Lensing](../concepts/cmb-lensing.md) — Gravitational lensing of CMB anisotropies ($A_{\mathrm{lens}}$ consistency parameter and PR4 lensing reconstruction).[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Comparison of CMB-inferred $S_8$ against large-scale structure survey measurements (reduced to $1.5\,\sigma$).[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External SDSS BAO distance constraints combined with CMB+lensing to break geometrical degeneracies.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Multi-frequency Gaussian likelihood construction and MCMC parameter estimation via Cobaya.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Analytical pseudo-$C_\ell$ covariance matrices (Xpol) and simulation-derived $\ell$-by-$\ell$ covariance matrices (LoLLiPoP).[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Baseline cosmological-constant-dominated $\Lambda$CDM model and spatial curvature tests.[^raw]

## Limitations & Caveats
- The low-$\ell$ temperature likelihood still relies on PR3 (`Commander`), as no significant large-scale temperature improvement is expected between PR3 and PR4.[^raw]
- Although half-ring difference cross-spectra between detsets are consistent with zero over $\ell = 30$–$2500$, this null test is insensitive to systematic effects shared by both halves of a ring at scales shorter than the half-ring period.[^raw]
- While $\Lambda$CDM parameters are insensitive to foreground-modeling details, extensions to $\Lambda$CDM can depend more critically on accurate foreground modeling, particularly at smaller angular scales.[^raw]
- Higher flux cuts in the common point-source mask (340, 250, and 200 mJy at 100, 143, and 217 GHz) leave slightly more unmasked extragalactic sources in order to better preserve Galactic dust power spectra.[^raw]
- The 95% CL upper limit on $\sum m_\nu$ from $TTTEEE$ alone ($\sum m_\nu < 0.39\ \mathrm{eV}$) is weaker than the *Planck* 2018 limit ($< 0.26\ \mathrm{eV}$) because $A_{\mathrm{lens}}$ shifts closer to unity.[^raw]

## Key Figures
- `Dl_variance.pdf` — Uncertainties on each angular cross-power spectrum and their combination for *Planck* $TT$, $TE$, and $EE$ compared to 75% sky sample variance.[^raw]
- `Dl_residuals.pdf` — Frequency cross-power spectra with respect to the mean spectra for $TT$, $EE$, $TE$, and $ET$ ($\Delta\ell = 40$ binning).[^raw]
- `Amp_dust.pdf` — Extracted raw figure (dust amplitude modeling).[^raw]
- `Amp_ps_model.pdf` — Extracted raw figure (point-source model amplitudes).[^raw]
- `Dl_100x100_TT_components.pdf` — Extracted raw figure ($100 \times 100$ GHz $TT$ spectral components).[^raw]
- `Dl_100x143_TT_components.pdf` — Extracted raw figure ($100 \times 143$ GHz $TT$ spectral components).[^raw]
- `Dl_100x217_TT_components.pdf` — Extracted raw figure ($100 \times 217$ GHz $TT$ spectral components).[^raw]
- `Dl_143x143_TT_components.pdf` — Extracted raw figure ($143 \times 143$ GHz $TT$ spectral components).[^raw]
- `Dl_143x217_TT_components.pdf` — Extracted raw figure ($143 \times 217$ GHz $TT$ spectral components).[^raw]
- `Dl_217x217_TT_components.pdf` — Extracted raw figure ($217 \times 217$ GHz $TT$ spectral components).[^raw]
- `Dl_EE_residuals.pdf` — Extracted raw figure ($EE$ spectrum residuals).[^raw]
- `Dl_TE_residuals.pdf` — Extracted raw figure ($TE$ spectrum residuals).[^raw]
- `Dl_TT_residuals.pdf` — Extracted raw figure ($TT$ spectrum residuals).[^raw]
- `Dl_dust.pdf` — Extracted raw figure (dust power spectrum).[^raw]
- `LCDM_correlations.pdf` — Extracted raw figure ($\Lambda$CDM parameter correlations).[^raw]

[^raw]: Tristram, M. (2024). "Cosmological parameters derived from the final Planck data release (PR4)." 2024A&A...682A..37T.
