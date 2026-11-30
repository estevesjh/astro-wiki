---
type: Source
title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
description: "Cosmological constraints from 439 Planck full-mission Sunyaev-Zeldovich galaxy clusters using a 2D redshift–signal-to-noise likelihood and weak-lensing and CMB-lensing mass bias priors."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2016A&A...594A..24P", "1502.01597"]
bibcode: "2016A&A...594A..24P"
arxiv: "1502.01597"
doi: "10.48550/arXiv.1502.01597"
year: 2016
first_author: "Planck Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016A&A...594A..24P"
sources:
  - id: "raw"
    resource: "../../raw/2016A&A...594A..24P"
    title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck"
    last_modified: "2016-01-01T00:00:00Z"
---

# Planck Collaboration (2016): Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts

## Summary
This paper presents galaxy cluster counts and cosmological parameter constraints from the full-mission [Planck](../entities/planck.md) data set.[^raw] The cosmology sample comprises 439 galaxy clusters detected via their Sunyaev-Zeldovich (SZ) signal down to a signal-to-noise ratio of 6, more than doubling the size of the 2013 Planck cluster cosmology catalogue.[^raw] Extending the 2013 one-dimensional redshift analysis, the authors implement a two-dimensional likelihood over cluster counts in both redshift and signal-to-noise, which is implemented in [CosmoMC](../entities/cosmomc.md) and yields more robust constraints that are less sensitive to the scaling-relation mass slope $\alpha$.[^raw]

To calibrate the hydrostatic mass bias parameter $(1-b)$, the analysis incorporates priors from two galaxy weak-lensing studies of Planck clusters—**Weighing the Giants (WtG)** (`entities/wtg`, candidate) and the **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate)—as well as a newer mass calibration from gravitational lensing of cosmic microwave background (CMB) temperature anisotropies behind Planck clusters.[^raw] Depending on the adopted $(1-b)$ prior, the resulting constraints on $(\Omega_{\rm m}, \sigma_8)$ show varying degrees of tension with primary CMB measurements from Planck, ranging from mild (just over $1\sigma$) for the lowest $(1-b)$ prior (WtG) to $3.7\sigma$ for the largest $(1-b)$ value.[^raw] Extensions to base flat $\Lambda$CDM such as variable neutrino mass ($\sum m_\nu$) or baryonic feedback are explored, showing that non-minimal neutrino masses do not cleanly resolve the discrepancy because they simultaneously lower $H_0$ and exacerbate tension with direct astrophysical estimates.[^raw]

## Key Claims & Measurements
- The full-mission Planck SZ cosmology catalogue contains 439 clusters down to $\mathrm{S/N} = 6$, more than a factor of 2 larger than the 2013 sample, with counts consistent with the 2013 analysis under identical modelling assumptions.[^raw]
- External validation of the selection function using [MCXC](../entities/mcxc.md) and [South Pole Telescope (SPT)](../entities/spt-sz.md) catalogues as truth tables agrees with internal simulations of the Planck catalogue construction and with a noise-dominated analytical model.[^raw]
- The WtG and CCCP galaxy-shear mass bias priors differ by roughly $1\sigma$, with WtG favouring a larger mass bias (lower $1-b$), while CMB temperature lensing yields an independent sample-averaged constraint on $(1-b)$ with larger statistical uncertainty.[^raw]
- Tension between cluster-count $(\Omega_{\rm m}, \sigma_8)$ constraints and Planck primary CMB (TT, TE, EE+lowP) ranges from slightly above $1\sigma$ for the lowest $(1-b)$ estimate (WtG nearly eliminates the tension, though not completely) to $3.7\sigma$ for the highest $(1-b)$ estimate, with both CCCP and CMB lensing priors remaining in noticeable disagreement.[^raw]
- Reconciling the 2015 Planck cluster counts with primary CMB constraints in base $\Lambda$CDM requires a mass bias of $1-b = 0.58 \pm 0.04$, which is larger bias than indicated by any of the three mass-calibration priors.[^raw]
- Current mass-bias accuracy is estimated at the 10–15% level based on inter-analysis differences; a future 1% mass calibration (illustrated with $1-b = 0.78 \pm 0.01$ combined with SZ+BAO+BBN or primary CMB) would sharply test base $\Lambda$CDM and sensitivity to $\sum m_\nu$.[^raw]
- Allowing variable $\sum m_\nu$ in joint cluster + primary CMB fits favours non-minimal neutrino masses, but simultaneously increases $\Omega_{\rm m}$ and lowers $H_0$, worsening tension with direct Hubble constant measurements.[^raw]

## Key Equations & Formalism
- *(Note: The middle sections containing the full SZ scaling-relation and likelihood derivations are truncated in the provided source text; the quantitative relations and parameters explicitly present in the excerpt are recorded below.)*[^raw]
- Hydrostatic mass bias required for full agreement between Planck SZ cluster counts and Planck primary CMB in base $\Lambda$CDM:
  $$1 - b = 0.58 \pm 0.04$$
  where $(1-b)$ parametrizes the ratio between hydrostatic X-ray/SZ mass and true halo mass.[^raw]
- Projected future mass-bias prior used to forecast sensitivity in $(\Omega_{\rm m}, \sigma_8)$ and $\sum m_\nu$:
  $$1 - b = 0.78 \pm 0.01$$
  representing the 1% calibration precision targeted by upcoming lensing surveys.[^raw]
- Mass- and redshift-dependent bias in the scaling-relation formalism is absorbed by the scaling-relation mass slope $\alpha$ and redshift evolution parameter $\beta$, while external X-ray-to-weak-lensing comparison for the RBC catalogue is cited as $\langle M_{\rm X}/M_{\rm WL} \rangle = 0.66^{+0.07}_{-0.12}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Present-day cosmic matter density parameter | dimensionless |
| $\sigma_8$ | Present-day rms linear matter density fluctuation in spheres of radius $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $1 - b$ | Hydrostatic mass bias parameter (ratio of hydrostatic to true cluster mass) | dimensionless |
| $\alpha$ | Mass slope of the SZ observable–mass scaling relation | dimensionless |
| $\beta$ | Redshift evolution parameter in the SZ observable–mass scaling relation | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | eV |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $A_{\rm L}$ | CMB lensing amplitude parameter | dimensionless |
| $Y_{\rm X}$ | X-ray Comptonization parameter proxy (product of gas mass and temperature) | $M_\odot\,\mathrm{keV}$ / proxy |
| $\langle M_{\rm X}/M_{\rm WL} \rangle$ | Mean ratio of X-ray hydrostatic mass to weak-lensing mass | dimensionless |

## Data, Mocks & Tools Used
- [Planck](../entities/planck.md) — Full-mission SZ cluster cosmology catalogue (439 clusters at $\mathrm{S/N} \ge 6$), primary CMB (TT, TE, EE+lowP), and CMB temperature lensing mass calibration[^raw]
- **Weighing the Giants (WtG)** (`entities/wtg`, candidate) — Galaxy weak-lensing mass calibration prior for Planck clusters[^raw]
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — Galaxy weak-lensing mass calibration prior for Planck clusters[^raw]
- [MCXC](../entities/mcxc.md) — External X-ray cluster catalogue used as a truth table to test the Planck SZ selection function[^raw]
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — External SZ cluster catalogue used as a truth table to test the Planck selection function and compare cosmological results[^raw]
- [CosmoMC](../entities/cosmomc.md) — Markov Chain Monte Carlo cosmological parameter estimation package implementing the 2D Planck cluster likelihood[^raw]

## Entities Mentioned
- [Planck](../entities/planck.md) — Primary SZ cluster survey and CMB experiment
- [South Pole Telescope (SPT)](../entities/spt-sz.md) — SZ cluster survey used for selection-function validation and cosmological comparison
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ cluster survey compared for $\sigma_8$ and CMB lensing cluster mass measurements
- [MCXC](../entities/mcxc.md) — X-ray cluster catalogue used for selection-function tests
- **Weighing the Giants (WtG)** (`entities/wtg`, candidate) — Weak-lensing mass calibration survey
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — Weak-lensing mass calibration survey
- [REFLEX](../entities/reflex.md) — X-ray cluster luminosity function survey cited in comparison
- **WMAP9** (`entities/wmap9`, candidate) — CMB data set referenced in comparison with SPT constraints
- [Dark Energy Survey (DES)](../entities/des.md) — Near-term gravitational shear survey for cluster mass calibration
- [Euclid](../entities/euclid.md) — Future space lensing mission targeting 1% cluster mass calibration
- [WFIRST](../entities/wfirst.md) — Future space lensing mission targeting 1% cluster mass calibration
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future ground-based lensing survey targeting 1% cluster mass calibration
- [CosmoMC](../entities/cosmomc.md) — Cosmological likelihood and MCMC software

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — 2D redshift and signal-to-noise likelihood analysis of 439 Planck SZ clusters
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical cluster abundance predictions relative to dark-matter-only simulations
- [Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — SZ observable–mass scaling with slope $\alpha$, redshift evolution $\beta$, and hydrostatic mass bias $(1-b)$
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint calibration using SZ counts, galaxy weak lensing (WtG, CCCP), CMB lensing, and X-ray proxies
- [S_8 Tension](../concepts/s8-tension.md) — Discrepancy in $(\Omega_{\rm m}, \sigma_8)$ between low-redshift cluster counts and Planck primary CMB
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Central systematic $(1-b)$ governing the cluster mass scale
- **CMB Cluster Lensing** (`concepts/cmb-cluster-lensing`, candidate) — Mass calibration of Planck clusters via lensing of CMB temperature anisotropies
- **Neutrino Mass Constraints** (`concepts/neutrino-mass`, candidate) — Impact of variable $\sum m_\nu$ on joint cluster and primary CMB posteriors
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Potential damping of matter fluctuations and halo mass reduction via AGN feedback

## Limitations & Caveats
- The hydrostatic mass bias $(1-b)$ remains the largest source of modelling uncertainty, with current inter-analysis differences at the 10–15% level exceeding quoted statistical errors.[^raw]
- Fits to the 1D redshift distribution with the X-ray prior on the scaling-relation slope $\alpha$ are only marginal, reducing the statistical gain expected from doubling the catalogue size.[^raw]
- Infrared (IR) emission from cluster member galaxies is identified as a potential systematic effect requiring further study.[^raw]
- CMB lensing cluster mass measurements are still a novel technique with larger statistical uncertainties and are considered less robust at present than galaxy weak-lensing shear measurements.[^raw]
- The mass bias $(1-b)$ is expected in general to depend on both cluster mass and redshift, requiring much larger lensing samples (e.g., Euclid or LSST) to constrain functional forms.[^raw]
- Strong AGN feedback models capable of significantly lowering $\sigma_8$ or halo masses may conflict with observations of the baryon content of dark matter halos.[^raw]

## Key Figures
- `base_mnu_cccp_final.pdf` — Constraints in the $(\Omega_{\rm m}, \sigma_8)$ and $(H_0, \sigma_8)$ planes for the CCCP mass bias prior when marginalizing over variable neutrino mass $\sum m_\nu$ compared with base $\Lambda$CDM and primary CMB + lensing + BAO.[^raw]
- `pdf_mnu_alpha_final.pdf` — Marginalized posterior distributions on $\sum m_\nu$ from joint Planck cluster counts and primary CMB, including marginalization over $A_{\rm L}$ and a projected $1-b = 0.78 \pm 0.01$ prior.[^raw]
- `oms8_proj_final.pdf` — Predicted $(\Omega_{\rm m}, \sigma_8)$ constraints from the 2015 Planck cluster sample with a projected $1-b = 0.78 \pm 0.01$ prior (SZ+BAO+BBN) compared with primary CMB and CMB+BAO.[^raw]
- `MlensMyz_cosmo_2dilc_dx11d_witherrorbars_v4.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `Myz_vs_redshift_cosmo_samples_2014_v4.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `best_fits_2D_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `best_fits_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `cmbSZ_bias_priors_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `cmbSZ_correl_2D_alpha_mnu_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `omw_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `pdf_tau_nobao_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `szalone_beta_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `szalone_correl_cccp_bins_final_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `szalone_correl_cccp_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]
- `szalone_psz1_final.pdf` — Figure in the raw source bundle (caption truncated in provided text).[^raw]

[^raw]: Planck Collaboration (2016). "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts." 2016A&A...594A..24P.
