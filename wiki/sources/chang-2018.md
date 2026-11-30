---
type: Source
title: "The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles"
description: "Measures the splashback feature around DES Y1 redMaPPer galaxy clusters in both galaxy number density and weak lensing mass profiles, demonstrating splashback-like steepening in the matter profile for the first time."
tags: ["cluster-cosmology", "splashback-radius", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2018ApJ...864...83C", "1710.06808"]
bibcode: "2018ApJ...864...83C"
arxiv: "1710.06808"
doi: "10.48550/arXiv.1710.06808"
year: 2018
first_author: "Chang, C."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...864...83C"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...864...83C"
    title: "The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles"
    author: "human:chang"
    last_modified: "2018-01-01T00:00:00Z"
---

# Chang (2018): The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles

## Summary
Chang et al. (2018) measure the stacked galaxy number density and weak lensing mass profiles around [redMaPPer cluster finder](../entities/redmapper.md) galaxy clusters in the first year [Dark Energy Survey (DES)](../entities/des.md) data ([DES Year 1](../entities/des-y1.md)).[^raw] Applying the methodology developed in [More et al. (2016)](../sources/more-2016.md) and Baxter et al. (2017) to a fiducial sample of 3,684 clusters at $0.2 < z < 0.55$ and richness $20 < \lambda < 100$ (mean mass $M_{\rm 200m} \approx 2.5 \times 10^{14}\,M_{\odot}$), the authors detect strong evidence for a splashback-like steepening in the outer galaxy density profile and demonstrate for the first time a corresponding splashback-like steepening in the weak lensing matter profile of galaxy clusters.[^raw]

The splashback radius $r_{\rm sp}$ inferred from weak lensing agrees well with the galaxy density measurement, and across cluster and galaxy subsamples $r_{\rm sp}$ scales with $R_{\rm 200m}$ and shows no redshift evolution over $0.3 < z < 0.6$, consistent with $\Lambda$CDM simulations.[^raw] Consistent with earlier [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) findings, $r_{\rm sp}$ measured from galaxies is smaller than that of subhalos in dark matter N-body simulations, while the Authors show that selection effects in [redMaPPer cluster finder](../entities/redmapper.md) (such as the aperture scale $R_0$ used to cut off member galaxies) can bias the inferred location of $r_{\rm sp}$ and must be quantified before invoking new physics.[^raw]

## Key Claims & Measurements
- **Fiducial cluster sample:** 3,684 [redMaPPer cluster finder](../entities/redmapper.md) clusters in [DES Year 1](../entities/des-y1.md) covering $0.2 < z < 0.55$ and $20 < \lambda < 100$, with mean mass $M_{\rm 200m} \approx 2.5 \times 10^{14}\,M_{\odot}$.[^raw]
- **Galaxy density splashback radius:** $r_{\rm sp} = 1.13 \pm 0.07\,h^{-1}\mathrm{Mpc}$ around the fiducial cluster sample, consistent with earlier [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) measurements of [More et al. (2016)](../sources/more-2016.md) and Baxter et al. (2017).[^raw]
- **Weak lensing splashback radius (first detection in mass):** $r_{\rm sp} = 1.34 \pm 0.21\,h^{-1}\mathrm{Mpc}$ from stacked weak lensing mass profiles, in good agreement with the galaxy density measurement.[^raw]
- **Significance of steepening relative to NFW:** The cluster density profile at $r_{\rm sp}$ is steeper than an NFW profile at $3.0\sigma$ ($2.0\sigma$) significance for the total galaxy density (weak lensing) profile, and at $4.6\sigma$ ($2.9\sigma$) when considering only the collapsed material obtained by subtracting the infalling component.[^raw]
- **Richness and redshift scaling:** Across cluster subsamples, $r_{\rm sp}$ scales with $R_{\rm 200m}$ as expected in $\Lambda$CDM simulations and exhibits no significant redshift evolution over $0.3 < z < 0.6$.[^raw]
- **Dynamical friction test:** Splitting galaxies into luminosity bins shows that the highest-luminosity galaxies exhibit a slightly smaller $r_{\rm sp}$, matching the qualitative trend of subhalos in dark matter simulations, though the difference is smaller than predicted by simulations, within measurement uncertainties, and sensitive to the [redMaPPer cluster finder](../entities/redmapper.md) aperture scale $R_0$.[^raw]
- **Simulation comparison and selection systematics:** Galaxy-measured $r_{\rm sp}$ is smaller than subhalo $r_{\rm sp}$ in N-body simulations (while the weak lensing discrepancy is marginal due to larger uncertainties and slightly higher $r_{\rm sp}$), and changing the [redMaPPer cluster finder](../entities/redmapper.md) cutoff radius $R_0$ shifts the inferred $r_{\rm sp}$ while leaving the relative $r_{\rm sp}$ between galaxies and weak lensing unaffected.[^raw]

## Key Equations & Formalism
*(Note: The detailed profile-fitting and weak-lensing model equations reside in the middle sections omitted from the provided excerpt; only the formal quantities defined in the available text are summarized below.)*[^raw]
- **Spherical overdensity halo boundary:** $R_{\rm 200m}$ is defined as the radius within which the mean density is 200 times the mean matter density of the Universe at that redshift, with corresponding enclosed mass $M_{\rm 200m}$.[^raw]
- **Collapsed vs. infalling profile decomposition:** Following Baxter et al. (2017), the total projected profile (such as the projected galaxy density $\Sigma_g(R)$) is separated into collapsed material and an infalling component so that the steepening at $r_{\rm sp}$ can be isolated and quantified independently of Einasto profile degeneracies.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm sp}$ | Splashback radius (first orbital apocenter / steepest profile slope) | $h^{-1}\mathrm{Mpc}$ |
| $R_{\rm 200m}$ | Radius enclosing mean density $200\times$ mean matter density | $h^{-1}\mathrm{Mpc}$ |
| $M_{\rm 200m}$ | Halo mass enclosed within $R_{\rm 200m}$ | $M_{\odot}$ |
| $\lambda$ | [redMaPPer cluster finder](../entities/redmapper.md) optical richness | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $\Sigma_g(R)$ | Projected galaxy number density profile | $(h^{-1}\mathrm{Mpc})^{-2}$ |
| $\langle R_{\rm mem} \rangle$ | Weighted average member galaxy distance to cluster center | $h^{-1}\mathrm{Mpc}$ |
| $R_0$ | [redMaPPer cluster finder](../entities/redmapper.md) aperture cutoff scale for member richness estimation | $h^{-1}\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — First-year [Dark Energy Survey (DES)](../entities/des.md) imaging, galaxy catalog, and weak lensing shear data used for stacked galaxy density and mass profile measurements around 3,684 clusters.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster catalog providing the fiducial $0.2 < z < 0.55$, $20 < \lambda < 100$ cluster sample and testing sensitivity to the member-cutoff scale $R_0$.[^raw]
- [MultiDark simulations](../entities/multidark.md) — N-body dark matter simulation suite from the CosmoSim database used for comparing subhalo and dark matter splashback profiles with DES Y1 observations.[^raw]
- [Bolshoi simulations](../entities/bolshoi.md) — N-body dark matter simulation used alongside MultiDark for theoretical splashback comparisons.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary survey collaboration and dataset.[^raw]
- [DES Year 1](../entities/des-y1.md) — First-year DES data release analyzed in this work.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finding algorithm used to select clusters and tested for $R_0$ and $\langle R_{\rm mem} \rangle$ selection biases.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Earlier DR8 redMaPPer splashback measurements ([More et al. (2016)](../sources/more-2016.md); Baxter et al. 2017) compared against DES Y1.[^raw]
- [MultiDark simulations](../entities/multidark.md) — Dark matter N-body simulation suite acknowledged via CosmoSim.[^raw]
- [Bolshoi simulations](../entities/bolshoi.md) — Dark matter N-body simulation acknowledged for comparison.[^raw]

## Concepts Covered
- [Splashback Radius](../concepts/splashback-radius.md) — Core physical halo boundary measured via both galaxy density and weak lensing profiles.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked cluster weak lensing mass profile used for the first lensing detection of splashback steepening.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to bin and scale cluster samples ($20 < \lambda < 100$).[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Selection effects in [redMaPPer cluster finder](../entities/redmapper.md) induced by the aperture scale $R_0$ and $\langle R_{\rm mem} \rangle$ impacting the inferred $r_{\rm sp}$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection systematics affecting optical cluster splashback measurements.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Halo miscentering flexibility in profile models affecting Bayesian evidence and steepening tests.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo/two-halo transition regime contrasted with the dynamical splashback steepening.[^raw]

## Limitations & Caveats
- **Optical cluster-finder selection bias:** [redMaPPer cluster finder](../entities/redmapper.md) selection depends on the member-cutoff scale $R_0$ (and $\langle R_{\rm mem} \rangle$), which can bias the absolute inferred $r_{\rm sp}$ relative to mass-selected halos in simulations; the authors conclude they cannot rule out selection effects as the source of the galaxy–simulation $r_{\rm sp}$ offset.[^raw]
- **Weak lensing statistical precision:** The DES Y1 weak lensing splashback steepening is detected at $2.0\sigma$ ($2.9\sigma$ for collapsed material), leaving the comparison between lensing-inferred $r_{\rm sp}$ and dark matter simulations statistically marginal.[^raw]
- **Profile shape discrepancies:** Overall shapes of both galaxy and weak lensing profiles, including across high- and low-richness subsamples, show differences from dark matter-only simulations that require more realistic mock catalogs to interpret.[^raw]
- **Dynamical friction sensitivity:** The luminosity-dependent $r_{\rm sp}$ shift is within measurement uncertainties and sensitive to changes in $R_0$.[^raw]

## Key Figures
- `hist.pdf` — Sample distribution histogram.[^raw]
- `plot_sigmag.pdf` — Stacked projected galaxy number density profile $\Sigma_g(R)$ around DES Y1 clusters.[^raw]
- `plot_deltasigma.pdf` — Stacked weak lensing excess surface mass density profile around DES Y1 clusters.[^raw]
- `plot_der_deltasigma.pdf` — Logarithmic derivative of the stacked weak lensing profile showing the splashback minimum.[^raw]
- `plot_rsp_dist_metacal.pdf` — Posterior distribution of $r_{\rm sp}$ from weak lensing (Metacalibration) and galaxy density measurements.[^raw]
- `plot_sigma_sims.pdf` — Comparison of observed projected profiles with dark matter N-body simulations.[^raw]
- `plot_logder_sims.pdf` — Comparison of logarithmic derivatives between DES Y1 data and dark matter simulations.[^raw]
- `plot_lambda_scaling.pdf` — Richness ($\lambda$) scaling of $r_{\rm sp}$ and profile properties.[^raw]
- `plot_lambda_z_evol.pdf` — Redshift evolution test of $r_{\rm sp}$ across $0.3 < z < 0.6$.[^raw]
- `plot_dynamicalfriction_highlambda.pdf` — Dynamical friction test of $r_{\rm sp}$ across galaxy luminosity bins in high-richness clusters.[^raw]
- `plot_rc_test.pdf` — Systematic test of varying the [redMaPPer cluster finder](../entities/redmapper.md) aperture scale $R_0$ on $r_{\rm sp}$.[^raw]
- `plot_rc_test_df.pdf` — Impact of varying $R_0$ on the dynamical friction luminosity-bin measurement.[^raw]
- `plot_rc_test_highlambda.pdf` — Impact of varying $R_0$ on high-richness cluster profiles.[^raw]
- `plot_hmax.pdf` — Diagnostic plot of maximum profile steepness / model parameter $h_{\rm max}$.[^raw]
- `sample_priors.pdf` — Prior distributions used in the profile fitting analysis.[^raw]

[^raw]: Chang, C. (2018). "The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles." 2018ApJ...864...83C.
