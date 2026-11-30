---
type: Source
title: "Planck 2018 results. V. CMB power spectra and likelihoods"
description: "Presents the legacy Planck 2018 (PR3) low- and high-multipole CMB temperature and polarization power spectra and likelihoods, incorporating HFI 100- and 143-GHz polarization data."
tags: ["cmb", "cosmology", "likelihoods", "power-spectra"]
aliases: ["2020A&A...641A...5P", "1907.12875"]
bibcode: "2020A&A...641A...5P"
arxiv: "1907.12875"
doi: "10.48550/arXiv.1907.12875"
year: 2020
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:16:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020A&A...641A...5P"
sources:
  - id: "raw"
    resource: "../../raw/2020A&A...641A...5P"
    title: "Planck 2018 results. V. CMB power spectra and likelihoods"
    author: "human:planck"
    last_modified: "2020-01-01T00:00:00Z"
---

# Planck Collaboration (2020): Planck 2018 results. V. CMB power spectra and likelihoods

## Summary

This paper describes the legacy [Planck Collaboration](../entities/planck.md) (2018 / PR3) cosmic microwave background (CMB) power spectra and likelihoods derived from full-mission Stokes intensity and linear polarization maps from 30 to 353 GHz, complemented by 545 and 857 GHz intensity maps.[^raw] Following the 2013 and 2015 releases, the baseline likelihood adopts a hybrid approach split at $\ell = 30$: at low multipoles ($2 \le \ell < 30$), it combines a `Commander` Gibbs-sampling Blackwell-Rao temperature ($TT$) likelihood using Planck-only data ($f_{\mathrm{sky}} = 0.86$) with a simulation-based `SimAll` HFI 100- and 143-GHz $E$-mode ($EE$) cross-spectrum likelihood.[^raw] An updated map-based LFI 70-GHz low-$\ell$ polarization likelihood (`bflike` / `lowTEB`) is also released, though it is not part of the baseline because of its lower signal-to-noise ratio.[^raw]

At high multipoles ($\ell \ge 30$), the baseline `Plik` likelihood uses pseudo-$C_\ell$ half-mission cross-frequency spectra across $30 \le \ell \lesssim 2500$ in $TT$ and $30 \le \ell \lesssim 2000$ in $TE$ and $EE$, assuming smooth foreground/nuisance templates and a Gaussian likelihood approximation.[^raw] Improved modelling of temperature-to-polarization leakage and HFI polarization efficiencies (PE) enables full use of high-$\ell$ polarization in the baseline cosmological analysis, alongside two alternative high-$\ell$ implementations (`CamSpec` and `Plik_lite`).[^raw] Overall, temperature and polarization data show strong consistency under $\Lambda$CDM, while previously noted $>2\,\sigma$ curiosities—the low-$\ell$ $TT$ power deficit, $A_{\rm L} > 1$, and mild $\ell < 800$ vs. $\ell > 800$ parameter shifts—remain driven by statistical excursions in the $TT$ bandpowers.[^raw]

## Key Claims & Measurements

- **Reionization optical depth ($\tau$):** Low-$\ell$ $EE$ cross-spectra from HFI 100- and 143-GHz data (combined with low-$\ell$ $TT$ and high-$\ell$ $TT$, $TE$, $EE$) constrain the $\Lambda$CDM optical depth $\tau$ to better than 15%.[^raw]
- **High-$\ell$ polarization parameter gains:** Including $TE$ and $EE$ polarization improves $\Lambda$CDM constraints on $\theta_{\rm MC}$, $\Omega_c h^2$, $\Omega_b h^2$, and $H_0$ by more than 30%, and on $n_s$ by more than 20%, relative to $TT$-only constraints.[^raw]
- **Baseline likelihood consistency:** Across robustness tests, end-to-end (E2E) simulations, and comparisons with `CamSpec`, parameter consistency is better than $0.5\,\sigma$ for $\Lambda$CDM and single-parameter extensions (compared to $0.3\,\sigma$ in 2015 for $TT$-only $\Lambda$CDM).[^raw]
- **Polarization efficiency (PE) uncertainty:** PE corrections measured at 143 GHz in $EE$ and $TE$ differ by $\sim 2\,\sigma$; switching from map-based to spectrum-based PE models leaves $\Lambda$CDM parameters stable in `Plik` and shifts extended parameters (such as $A_{\rm L}$) by at most $\sim 0.5\,\sigma$.[^raw]
- **Relaxed-prior and simulation shifts:** Relaxing priors produces shifts below $2\,\sigma$ (e.g., $\sim 1.1\,\sigma$ in $N_{\rm eff}$), consistent with statistical fluctuations; simulation tests show $n_s$ shifts of $0.1\,\sigma$ ($TT$-only), $0.16\,\sigma$ ($TE$-only), and $0.3\,\sigma$ between E2E approximation levels in $EE$-only, with no $0.1\,\sigma$-level bias in joint $TTTEEE$ tests.[^raw]
- **Low-$\ell$ $TT$ sky fraction:** Moving to a Planck-only `Commander` foreground model reduces the effective sky fraction from $f_{\mathrm{sky}} = 0.94$ (2015) to $f_{\mathrm{sky}} = 0.86$ (2018).[^raw]
- **High-$\ell$ mask coverage:** `Plik` retains roughly 80% of the sky at 100 GHz before apodization.[^raw]

## Key Equations & Formalism

- **Parametric `Commander` data model:**
  $$\vec{d}_{\nu} = \sum_{i=1}^{N_{\mathrm{comp}}} \mathbf{F}_i(\theta_i) \vec{a}_i + \vec{n}_{\nu}$$
  where $\vec{d}_\nu$ is the observed sky map at frequency $\nu$, $\mathbf{F}_i(\theta_i)$ is the effective spectral energy density matrix for component $i$ with parameters $\theta_i$, $\vec{a}_i$ is the component amplitude vector, and $\vec{n}_\nu$ is instrumental noise.[^raw]
- **Blackwell-Rao low-$\ell$ $TT$ likelihood estimator:**
  $$\mathcal{L}(C_{\ell}) \propto \sum_{i=1}^{N} \prod_{\ell=\ell_{\mathrm{min}}}^{\ell_{\mathrm{max}}} \frac{1}{\sigma^i_{\ell}} \left(\frac{\sigma^i_{\ell}}{C_{\ell}}\right)^{\frac{2\ell+1}{2}} \exp\left(-\frac{2\ell+1}{2} \frac{\sigma^i_{\ell}}{C_{\ell}}\right)$$
  where $N$ is the number of Gibbs samples and $\ell_{\mathrm{min}}, \ell_{\mathrm{max}}$ bound the multipole range (implemented in Gaussianized form with $\log\mathcal{L}(\langle\sigma_\ell\rangle) = 0$).[^raw]
- **Gibbs sample power spectrum:**
  $$\sigma_{\ell}^i = \frac{1}{2\ell+1}\sum_{m=-\ell}^{\ell} |a_{\ell m}^i|^2$$
  where $a_{\ell m}^i$ are the spherical harmonic coefficients of the $i$-th Gibbs CMB sky sample.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\ell$ | Multipole moment | dimensionless (hybrid split at $\ell = 30$) |
| $C_\ell$ | CMB angular power spectrum ($TT$, $TE$, $EE$, $BB$) | $\mu\mathrm{K}^2$ (variance $\langle \|a_{\mathrm{CMB}}\|^2 \rangle$) |
| $\tau$ | Reionization optical depth | dimensionless |
| $A_{\rm L}$ | Lensing amplitude consistency parameter | dimensionless ($A_{\rm L} = 1$ in $\Lambda$CDM) |
| $\theta_{\rm MC}$ | Approximate angular scale of the sound horizon | radians / dimensionless |
| $\Omega_c h^2$ | Physical cold dark matter density | dimensionless |
| $\Omega_b h^2$ | Physical baryon density | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $n_s$ | Scalar spectral index | dimensionless |
| $N_{\rm eff}$ | Effective number of relativistic species | dimensionless |
| $f_{\mathrm{sky}}$ | Effective sky fraction | dimensionless ($0.86$ for 2018 low-$\ell$ $TT$) |
| $\sigma_\ell^i$ | Observed power spectrum of $i$-th Gibbs sample | $\mu\mathrm{K}^2$ |

## Data, Mocks & Tools Used

- [Planck Collaboration](../entities/planck.md) — PR3 full-mission LFI (30–70 GHz) and HFI (100–857 GHz) Stokes intensity and polarization maps, plus FFP10 end-to-end simulations.[^raw]
- [WMAP](../entities/wmap.md) — External dataset included in the 2015 `Commander` low-$\ell$ analysis (dropped in 2018 in favor of Planck-only maps) and historical CMB benchmark.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann solver used in likelihood and parameter validation.[^raw]
- [CLASS](../entities/class.md) — Boltzmann solver used in parts of the likelihood and validation work.[^raw]
- [CosmoMC](../entities/cosmomc.md), **Monte Python** (`entities/monte-python`, candidate), and **CosmoPMC / pmclib** (`entities/cosmopmc`, candidate) — MCMC sampling and likelihood software infrastructure.[^raw]

## Entities Mentioned

- [Planck Collaboration](../entities/planck.md) — Mission, instruments (LFI, HFI), legacy likelihoods (`Commander`, `SimAll`, `Plik`, `CamSpec`, `Plik_lite`, `bflike`), and PR3 data release.
- [WMAP](../entities/wmap.md) — External low-frequency data used in 2015 and predecessor CMB benchmark.
- [CAMB](../entities/camb.md) — Boltzmann code used for theoretical CMB spectra.
- [CLASS](../entities/class.md) — Boltzmann code used for theoretical CMB spectra.

## Concepts Covered

- [CMB Lensing](../concepts/cmb-lensing.md) — Weak gravitational lensing of CMB temperature/polarization and the $A_{\rm L}$ consistency test.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Gibbs sampling (`Commander`), Blackwell-Rao likelihood approximation, and MCMC parameter estimation.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Signal/noise covariance matrices for pixel-based low-$\ell$ and Gaussian high-$\ell$ pseudo-$C_\ell$ likelihoods.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — HFI polarization efficiencies, temperature-to-polarization leakage, beam residuals, and detector-set correlated noise.

## Limitations & Caveats

- **Polarization efficiency modelling:** High-$\ell$ robustness is limited primarily by PE modelling accuracy; PE parameters are fixed in the baseline `Plik` likelihood because marginalizing them pulls the 217-GHz PE correction high due to small-scale data.[^raw]
- **Missing low-$\ell$ $TE$ in baseline:** `SimAll` includes $EE$ and $BB$ but not $TE$, as incorporating $TE$ requires modelling $TT$–$TE$ and $TE$–$EE$ correlations; extra variance at $\ell = 2, 3$ in $EE$ also limits $\tau$ precision.[^raw]
- **LFI calibration:** Low-$\ell$ LFI 70-GHz calibration remains largely unchanged from 2015, and 44-GHz data remain insufficiently consistent for low-$\ell$ cosmology.[^raw]
- **No $BB$ detection:** Galactic foregrounds and lensing $B$-modes prevent a direct $BB$ power-spectrum detection; Planck $BB$ spectra are compatible with zero after foreground removal.[^raw]
- **Detector-set noise and dust masks:** Half-mission cross-spectra are used instead of detector-set maps due to unmodelled correlated noise in detector sets, and power-spectrum dust templates are used instead of map-level dust cleaning at high $\ell$.[^raw]

## Key Figures

- `C50_vs_Ps.pdf` — High-$\ell$ power spectrum / residual comparison figure (`C50` vs. `Ps`).[^raw]
- `CMB_spectra_ratio_v2.pdf` — Ratio comparison of CMB power spectra.[^raw]
- `Commander2017_gray.pdf` — `Commander` 2018 low-$\ell$ $TT$ map/analysis figure.[^raw]
- `Commander_VS_compsep2015_final.pdf` — Comparison between `Commander` 2018 and 2015 component separation.[^raw]
- `Commander_VS_compsep_final.pdf` — Comparison between `Commander` and other component-separation solutions.[^raw]
- `Commander_difference_media_final.pdf` — `Commander` difference map/spectrum diagnostic.[^raw]
- `Commander_difference_sigma_final.pdf` — `Commander` normalized ($\sigma$) difference diagnostic.[^raw]
- `Commander_final.pdf` — Final `Commander` low-$\ell$ $TT$ spectrum/likelihood figure.[^raw]
- `Diff2017-2015_gray.pdf` — Difference between 2018 (`2017`) and 2015 low-$\ell$ solutions.[^raw]
- `Diff2017-smica_gray.pdf` — Difference between `Commander` 2018 (`2017`) and `SMICA`.[^raw]
- `EE_head_comp_2015.pdf` — Low-$\ell$ $EE$ comparison against the 2015 release.[^raw]
- `EE_nocrossfreq+nofreq_paper_nolowlTTTEEE.pdf` — High-$\ell$ $EE$ cross-frequency consistency test without low-$\ell$ $TTTEEE$.[^raw]
- `EE_v22_cnoise_paper.pdf` — $EE$ correlated-noise diagnostic figure.[^raw]
- `My_Alens_plot.pdf` — Lensing consistency parameter $A_{\rm L}$ test across likelihoods.[^raw]
- `P41.pdf` — High-$\ell$ likelihood diagnostic figure (`P41`).[^raw]

[^raw]: Planck Collaboration (2020). "Planck 2018 results. V. CMB power spectra and likelihoods." 2020A&A...641A...5P.
