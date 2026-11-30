---
type: Source
title: "X-Ray Morphological Analysis of the Planck ESZ Clusters"
description: "Determines eight X-ray morphological parameters for 150 Planck ESZ galaxy clusters observed with XMM-Newton, finding that concentration and centroid shift best separate relaxed and disturbed systems with no mass dependence."
tags: ["galaxy-clusters", "xray-morphology", "sz-selection", "author-selection"]
author_selection: true
aliases: ["Lovisari2017", "2017ApJ...846...51L", "1708.02590"]
bibcode: "2017ApJ...846...51L"
arxiv: "1708.02590"
doi: "10.3847/1538-4357/aa855f"
year: 2017
first_author: "Lovisari, Lorenzo"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...846...51L"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...846...51L"
    title: "X-Ray Morphological Analysis of the Planck ESZ Clusters"
    author: "human:lovisari"
    last_modified: "2017-01-01T00:00:00Z"
---

# Lovisari (2017): X-Ray Morphological Analysis of the Planck ESZ Clusters

## Summary
Lovisari et al. (2017) investigate the X-ray morphological properties of galaxy clusters in the [Planck Collaboration / CMB](../entities/planck.md) Early Sunyaev-Zel'dovich (ESZ) sample using archival [XMM-Newton](../entities/xmm-newton.md) observations.[^raw] Because Sunyaev-Zel'dovich (SZ) selection depends less strongly on central gas density than X-ray emission (which scales as the square of gas density), comparing SZ-selected and X-ray-selected samples tests selection biases and dynamical-state distributions relevant to cluster mass calibration and [Cluster Cosmology](../concepts/cluster-cosmology.md).[^raw]

Starting from the 189 clusters in the ESZ catalog (188 true detections above $S/N > 6$ and $|b| > 15^\circ$ spanning $0.01 \le z \le 0.55$), the authors analyze 150 clusters with usable [XMM-Newton](../entities/xmm-newton.md) data (155 observed, excluding 5 completely flared observations).[^raw] They extract background-subtracted, vignetting-corrected 0.3–2 keV images at 4.1 arcsec resolution, fit surface brightness profiles with a double $\beta$-model after removing point sources and visible substructures, and determine $R_{500}$ and $M_{500}$ iteratively from spectral temperatures and the $M$–$Y_X$ relation.[^raw]

Across eight morphological parameters—central electron density ($n_e$), cuspiness ($cusp$), surface-brightness concentration ($c$), centroid shift ($w$), multipole power ratios ($P_3/P_0$, $P_4/P_0$, and $P_2/P_0$), Gini coefficient ($Gini$), and ellipticity ($ell$)—the authors find that $c$ and $w$ are the most effective indicators for distinguishing relaxed and disturbed clusters.[^raw] They report no mass dependence in cluster dynamical state and confirm, through comparison with [REXCESS](../entities/rexcess.md), that Planck ESZ clusters tend to be more disturbed than X-ray-selected samples.[^raw]

## Key Claims & Measurements
- Analyzed 150 Planck ESZ clusters with usable [XMM-Newton](../entities/xmm-newton.md) observations out of 188 true ESZ clusters ($S/N > 6$, $|b| > 15^\circ$, $0.01 \le z \le 0.55$; 155 observed in total, 5 excluded due to complete soft-proton flaring).[^raw]
- Computed eight morphological parameters ($n_e$, $cusp$, $c$, $w$, $P_3/P_0$, $P_4/P_0$, $Gini$, $ell$) within $0.5 R_{500}$ (and $R_{500}$ when the cluster fits within the [XMM-Newton](../entities/xmm-newton.md) field of view) and classified clusters dynamically into relaxed (`R`), mixed (`M`), and disturbed (`D`) states.[^raw]
- Found that concentration ($c$) and centroid shift ($w$) are the two best morphological parameters for separating relaxed and disturbed galaxy clusters, and provided selection thresholds for isolating the most relaxed or most disturbed systems.[^raw]
- Found no dependence of the cluster dynamical state on cluster mass.[^raw]
- Confirmed by comparison with [REXCESS](../entities/rexcess.md) clusters that SZ-selected Planck ESZ clusters include a higher fraction of disturbed systems than X-ray-selected samples.[^raw]
- Assumed a flat $\Lambda$CDM cosmology with $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $\Omega_\Lambda = 0.7$, and $\Omega_m = 0.3$.[^raw]

## Key Equations & Formalism
- Double $\beta$-model for cluster X-ray surface brightness profiles:
  $$S_X(r) = \sum_{i=1}^2 S_{0,i} \left[ 1 + \left( \frac{r}{r_{c,i}} \right)^2 \right]^{-3\beta + 0.5}$$
  where $S_{0,i}$ and $r_{c,i}$ are the central surface brightness and core radius of each component, respectively.[^raw]
- Iterative $R_{500}$ and $M_{500}$ estimation from X-ray spectral temperature $T_{\rm init}$ and $Y_{X,500} = M_{\rm gas} T_{\rm init}$:
  $$R_{500,\text{init}} = 1.104 \times \left(\frac{T_{\rm init}}{5\text{ keV}}\right)^{0.57} E(z)^{-1}$$
  $$E(z)^{0.4} M_{500} = 10^{14.567} \left[ \frac{Y_{X,500}}{2 \times 10^{14}\,M_\odot\text{ keV}} \right]^{0.561} M_\odot$$
  where $E(z) = H(z)/H_0$ is the dimensionless Hubble parameter and the temperature is re-extracted in $0.15\text{–}0.75\,R_{500}$ until convergence within $1\%$.[^raw]
- Surface-brightness concentration parameter $c$ (evaluated from PSF-deconvolved surface brightness profiles):
  $$c = \frac{SB(<0.1 R_{500})}{SB(<R_{\max})}$$
  where $R_{\max}$ is either $0.5 R_{500}$ or $R_{500}$.[^raw]
- Centroid shift parameter $w$:
  $$w = \left[\frac{1}{N-1}\sum_i (\Delta_i - \overline{\Delta})^2 \right]^{1/2} \frac{1}{R_{\max}}$$
  where $\Delta_i$ is the projected separation between the smoothed X-ray peak (6 arcsec FWHM Gaussian) and the centroid within 10 apertures of increasing radius up to $R_{\max}$ (default $0.5 R_{500}$, or $R_{500}$ when fully inside the FOV).[^raw]
- Multipole power ratios $P_m/P_0$:
  $$P_0 = [a_0 \ln(R_{\rm ap})]^2, \qquad P_m = \frac{1}{2m^2 R_{\rm ap}^{2m}}(a_m^2 + b_m^2)$$
  $$a_m(R) = \int_{R < R_{\rm ap}} S(x) R^m \cos(m\phi)\,d^2x, \qquad b_m(R) = \int_{R < R_{\rm ap}} S(x) R^m \sin(m\phi)\,d^2x$$
  where $S(x)$ is the X-ray surface brightness at polar coordinates $x = (R,\phi)$ and $a_0$ is the total intensity within aperture radius $R_{\rm ap}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_{500}$ | Radius within which mean density is $500\rho_{\rm crit}(z)$ | kpc or Mpc |
| $M_{500}$ | Total cluster mass enclosed within $R_{500}$ | $M_\odot$ |
| $Y_{X,500}$ | X-ray Compton-like parameter $M_{\rm gas} \times T$ within $R_{500}$ | $M_\odot\text{ keV}$ |
| $S_X(r)$ | X-ray surface brightness profile | counts/area/time |
| $c$ | Surface-brightness concentration $\mathrm{SB}(<0.1 R_{500})/\mathrm{SB}(<R_{\max})$ | dimensionless |
| $w$ | Centroid shift within $R_{\max}$ | dimensionless ($\times 10^{-2}$ in Table H1) |
| $P_m/P_0$ | $m$-th order multipole power ratio ($P_{20}, P_{30}, P_{40}$) | dimensionless |
| $n_e$ | Central electron density | $\text{cm}^{-3}$ ($\times 10^{-2}$ in Table H1) |
| $cusp$ | Surface-brightness profile cuspiness | dimensionless |
| $Gini$ | Gini coefficient of X-ray surface brightness | dimensionless |
| $ell$ | Isophotal ellipticity | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — Early Sunyaev-Zel'dovich (ESZ) cluster catalog (188 true clusters, $S/N > 6$, $|b| > 15^\circ$) used as the parent sample.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Archival EPIC MOS and pn X-ray observations (processed with XMM SAS v16.0.0) for 150 ESZ clusters.[^raw]
- [REXCESS](../entities/rexcess.md) — Representative X-ray-selected cluster sample used as the morphological comparison benchmark.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package used with an absorbed APEC thermal plasma model in 0.3–10 keV.[^raw]
- [CIAO](../entities/ciao.md) — Used via `dmfilth` to refill holes left after removing point-like X-ray sources.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the ESZ and **PSZ1** (`entities/psz1`, candidate) cluster catalogs.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Primary X-ray observatory providing the imaging and spectral data.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Referenced for comparison regarding PSF effects on concentration measurements.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Discussed as a future survey where low photon counts will require scaling relations rather than direct temperature/mass profiles.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced via previous morphological comparisons between SPT-selected and X-ray-selected samples.[^raw]
- [REXCESS](../entities/rexcess.md) — X-ray-selected reference sample compared against Planck ESZ.[^raw]

## Concepts Covered
- **X-Ray Cluster Morphology** (`concepts/xray-cluster-morphology`, candidate) — Continuous quantification of cluster dynamical state using eight image- and profile-based parameters.[^raw]
- **Surface Brightness Concentration** (`concepts/surface-brightness-concentration`, candidate) — Ratio $c = \mathrm{SB}(<0.1 R_{500})/\mathrm{SB}(<R_{\max})$ found to be one of the two best relaxation indicators.[^raw]
- **Centroid Shift** (`concepts/centroid-shift`, candidate) — Variance $w$ of X-ray peak-to-centroid offsets across 10 apertures, paired with $c$ as a primary morphological discriminator.[^raw]
- **Multipole Power Ratios** (`concepts/multipole-power-ratios`, candidate) — 2D multipole decomposition $P_2/P_0$, $P_3/P_0$, $P_4/P_0$ probing large- and small-scale substructure.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivation for understanding how dynamical state and mergers bias hydrostatic mass estimates and scaling-relation scatter.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Discussed via X-ray peak–BCG offsets and centroid shifts as indicators of dynamical disturbance.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Cited as a reason no single morphological parameter works in all cases, motivating multi-parameter classification.[^raw]
- **Cool-Core and Malmquist Bias** (`concepts/cool-core-bias`, candidate) — Discussed as physical/selection explanations for why X-ray surveys over-represent relaxed cool-core clusters relative to SZ surveys.[^raw]

## Limitations & Caveats
- Five of the 155 [XMM-Newton](../entities/xmm-newton.md)-observed ESZ clusters were completely flared by soft protons and had to be excluded from the analysis.[^raw]
- Low-redshift clusters extending beyond the [XMM-Newton](../entities/xmm-newton.md) field of view could not be measured out to $R_{500}$, requiring $0.5 R_{500}$ as the default aperture.[^raw]
- Unlike [Chandra X-ray Observatory](../entities/chandra.md) data, [XMM-Newton](../entities/xmm-newton.md) measurements of $c$ require PSF deconvolution of the surface brightness profile.[^raw]
- Substructures visible by eye were removed prior to fitting double $\beta$-model surface brightness profiles, and projection effects limit the sensitivity of any single morphological indicator.[^raw]
- Hydrostatic mass estimates and scaling relations remain susceptible to bias during mergers when clusters depart from hydrostatic equilibrium.[^raw]

## Key Figures
- `eszsample-eps-converted-to.pdf` — Mass distribution within $R_{500}$ and mass–redshift distribution of the full 188-cluster Planck ESZ sample, the [XMM-Newton](../entities/xmm-newton.md)-observed subset, and the subset fitting completely within the FOV.[^raw]
- `clusters1.pdf` — X-ray images of the investigated galaxy clusters ordered from most relaxed to most disturbed according to visual classification, with white circles marking $R_{500}$.[^raw]
- `clusters2.pdf` — Continuation of the X-ray cluster image gallery ordered by visual dynamical classification.[^raw]
- `05R_R-eps-converted-to.pdf`, `Mpar-eps-converted-to.pdf`, `SB_vs_image-eps-converted-to.pdf`, `binning-eps-converted-to.pdf`, `comprex-eps-converted-to.pdf`, `counts-eps-converted-to.pdf`, `histo-eps-converted-to.pdf`, `newmorprank3-eps-converted-to.pdf`, `par05_lum-eps-converted-to.pdf`, `par05_mass-eps-converted-to.pdf`, `par_lum-eps-converted-to.pdf`, `par_lum_corr-eps-converted-to.pdf` — Additional analysis figures in the raw bundle whose captions lie in the truncated middle sections of the source text.[^raw]

[^raw]: Lovisari, Lorenzo (2017). "X-Ray Morphological Analysis of the Planck ESZ Clusters." 2017ApJ...846...51L.
