---
type: Source
title: "Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing"
description: "Weak-lensing stacking measurement of the projected surface mass density ellipticity and quadrupole shear of 2,275 SDSS redMaPPer galaxy clusters across richness, redshift, and radial scale."
tags: ["weak-lensing", "halo-ellipticity", "redmapper", "author-selection"]
author_selection: true
aliases: ["Gonzalez2021", "2021MNRAS.501.5239G", "2006.08651"]
bibcode: "2021MNRAS.501.5239G"
arxiv: "2006.08651"
doi: "10.1093/mnras/staa3570"
year: 2021
first_author: "Gonzalez, Elizabeth J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.501.5239G"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.501.5239G"
    title: "Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing"
    author: "human:gonzalez"
    last_modified: "2021-01-01T00:00:00Z"
---

# Gonzalez (2021): Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing

## Summary

This paper constrains the average aligned component of the projected surface mass density ellipticity, $\epsilon$, for optically selected galaxy clusters using weak-lensing stacking techniques.[^raw] The cluster sample comprises $2\,275$ [redMaPPer](../entities/redmapper.md) v6.3 clusters from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 8 within $0.1 \leq z_c < 0.4$ and richness $20 \leq \lambda < 150$, combined with shear catalogues from four public weak-lensing surveys ([CFHTLenS](../entities/cfhtlens.md), **CS82** (`entities/cs82`, candidate), **RCSLenS** (`entities/rcslens`, candidate), and **KiDS-450** (`entities/kids-450`, candidate)).[^raw]

To align the stacked clusters, the projected matter orientation angle $\phi$ is estimated from the quadrupole moments of satellite member galaxies under six proxies combining three weighting schemes (uniform, $r$-band luminosity, and inverse-square projected distance) with two membership cuts (all members vs. $p_{\mathrm{mem}} > 0.5$).[^raw] The lensing signal is modelled with a multipole expansion consisting of an azimuthally averaged monopole $\Sigma_0(R)$ and a quadrupole term $\Sigma_2(R)$ proportional to $\epsilon$, fitted across three radial ranges spanning the inner halo ($\le 700\,h_{70}^{-1}\,\mathrm{kpc}$) and outer accretion region ($700\,h_{70}^{-1}\,\mathrm{kpc}$ to $5\,\mathrm{Mpc}$).[^raw]

The authors find that high-probability members ($p_{\mathrm{mem}} > 0.5$) trace the inner mass distribution better, whereas including lower-probability, bluer outer members ($p_{\mathrm{mem}} < 0.5$) improves the alignment at cluster outskirts.[^raw] Splitting the sample at its median redshift ($z = 0.313$) and richness ($\lambda = 27.982$) reveals larger inner ellipticities at higher redshift, consistent with $\Lambda$CDM simulations, and larger outer ellipticities at lower redshift, suggesting more coherent filamentary accretion at later epochs.[^raw]

## Key Claims & Measurements

- **Cluster sample and splits:** From $26\,111$ [redMaPPer](../entities/redmapper.md) v6.3 clusters, $2\,275$ systems within $20 \le \lambda < 150$, $0.1 \le z_c < 0.4$, and $> 2\,\mathrm{Mpc}$ from the [SDSS](../entities/sdss.md) footprint border overlap the weak-lensing surveys, with sample medians $z = 0.313$ and $\lambda = 27.982$.[^raw]
- **Inner projected ellipticity:** Fitting the quadrupole lensing profile in the inner region ($r \le 700\,h_{70}^{-1}\,\mathrm{kpc}$) for the total sample yields $\epsilon = 0.21 \pm 0.04$, which rises to $\epsilon = 0.28 \pm 0.04$ after correcting for Poisson sampling noise in the finite satellite orientation estimate.[^raw]
- **Optimal orientation proxies by scale:** Satellites with membership probability $p_{\mathrm{mem}} > 0.5$ ($\phi^*_1, \phi^*_L, \phi^*_d$) maximize the inner quadrupole signal, while including all classified members ($\phi_1$) yields larger $\epsilon$ in the outer region ($700\,h_{70}^{-1}\,\mathrm{kpc}$ to $5\,\mathrm{Mpc}$).[^raw] Across all six proxies, orientation angle differences have a standard deviation of $\sim 45\text{--}55\,\mathrm{deg}$.[^raw]
- **Redshift and richness trends (inner region):** Higher-redshift clusters ($\langle z \rangle = 0.35$) show larger inner $\epsilon$ than lower-redshift clusters, in agreement with $\Lambda$CDM and [Horizon-AGN](../entities/horizon-agn.md) expectations.[^raw] High-richness clusters show a mild, low-significance ($\lesssim 1\sigma$) tendency toward lower $\epsilon$ than low-richness clusters; tightening the background cut to $\mathrm{Z\_BEST} > z_c + 0.3$ gives $\epsilon = 0.11 \pm 0.06$ (high-mass) and $\epsilon = 0.31 \pm 0.08$ (low-mass), ruling out cluster-member dilution as the primary driver.[^raw]
- **Outer region ($r > 700\,h_{70}^{-1}\,\mathrm{kpc}$) ellipticity with $\phi_1$:** Low- and high-mass subsamples yield $\epsilon = 0.28_{-0.09}^{+0.10}$ and $\epsilon = 0.20_{-0.06}^{+0.04}$ (consistent within errors), while low-redshift clusters exhibit significantly higher outer ellipticity ($\epsilon = 0.28_{-0.05}^{+0.06}$) than high-redshift clusters ($\epsilon = 0.13 \pm 0.08$).[^raw]

## Key Equations & Formalism

- **redMaPPer scale radius:**
  $$R_\lambda = 1\,\mathrm{Mpc}\, h^{-1} \left( \frac{\lambda}{100} \right)^{0.2}$$
  where $\lambda$ is the cluster optical richness summing membership probabilities within $R_\lambda$.[^raw]
- **Satellite quadrupole moments:**
  $$Q_{ij} = \frac{\sum_k (x_{i,k} x_{j,k} w_k)}{\sum_k w_k}$$
  where $(x_{1,k}, x_{2,k})$ are the projected coordinates of the $k$-th satellite relative to the cluster centre and $w_k \in \{1, L_k, (x_{1,k}^2 + x_{2,k}^2)^{-1}\}$ is the assigned weight.[^raw]
- **Raw satellite ellipticity components:**
  $$\epsilon^{\mathrm{sat}}_1 = \frac{Q_{11} - Q_{22}}{Q_{11} + Q_{22}}, \qquad \epsilon^{\mathrm{sat}}_2 = \frac{2 Q_{12}}{Q_{11} + Q_{22}}$$
  measuring the raw projected elongation of the satellite distribution.[^raw]
- **Cluster major-axis position angle:**
  $$\tan 2\phi = \frac{2 Q_{12}}{Q_{11} - Q_{22}}$$
  defining the six orientation proxies ($\phi_1, \phi_L, \phi_d$ for all satellites; $\phi^*_1, \phi^*_L, \phi^*_d$ for $p_{\mathrm{mem}} > 0.5$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\epsilon$ | Aligned component of projected surface mass density ellipticity | dimensionless |
| $q$ | Projected halo axis ratio | dimensionless |
| $\Sigma_0(R)$ | Azimuthally averaged surface mass density (monopole) | $\mathrm{M}_\odot\,\mathrm{pc}^{-2}$ |
| $\Sigma_2(R)$ | Quadrupole surface mass density term | $\mathrm{M}_\odot\,\mathrm{pc}^{-2}$ |
| $\lambda$ | Cluster optical richness | dimensionless |
| $R_\lambda$ | redMaPPer cluster scale radius | $h^{-1}\,\mathrm{Mpc}$ |
| $z_c$ | Adopted cluster redshift (spectroscopic if available, else $z_\lambda$) | dimensionless |
| $p_{\mathrm{mem}}$ | redMaPPer galaxy cluster membership probability | dimensionless |
| $Q_{ij}$ | Weighted quadrupole moment of satellite positions | $\mathrm{Mpc}^2$ or $\mathrm{arcmin}^2$ |
| $\epsilon^{\mathrm{sat}}_1, \epsilon^{\mathrm{sat}}_2$ | Raw satellite distribution ellipticity components | dimensionless |
| $\phi$ | Position angle of cluster major axis | $\mathrm{rad}$ or $\mathrm{deg}$ |
| $w_k$ | Satellite weight ($1$, $r$-band luminosity $L_k$, or $r_k^{-2}$) | varies by proxy |

## Data, Mocks & Tools Used

- [redMaPPer](../entities/redmapper.md) — Public v6.3 cluster catalogue ($26\,111$ total, $2\,275$ selected) providing centres, richnesses $\lambda$, photometric redshifts $z_\lambda$, and member probabilities $p_{\mathrm{mem}}$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 $ugriz$ imaging ($10^4\,\mathrm{deg}^2$, $i = 21$ limit) underlying the redMaPPer cluster catalogue.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — $154\,\mathrm{deg}^2$ ($i' \sim 25.5$, $\sim 15.1\,\mathrm{arcmin}^{-2}$) MegaCam weak-lensing shear catalogue.[^raw]
- **CS82** (`entities/cs82`, candidate) — $129.2\,\mathrm{deg}^2$ ($i' \sim 24$, $0.6''$ PSF, $\sim 12.3\,\mathrm{arcmin}^{-2}$) MegaCam shear catalogue over Stripe 82.[^raw]
- **RCSLenS** (`entities/rcslens`, candidate) — $\sim 785\,\mathrm{deg}^2$ ($r \sim 24.3$, $\sim 5.5\,\mathrm{arcmin}^{-2}$) MegaCam shear catalogue from RCS-2.[^raw]
- **KiDS-450** (`entities/kids-450`, candidate) — $447\,\mathrm{deg}^2$ ($r \sim 25.0$, $0.68''$ PSF, $\sim 8.53\,\mathrm{arcmin}^{-2}$) OmegaCAM shear catalogue.[^raw]
- [THELI](../entities/theli.md), [lensfit](../entities/lensfit.md), [BPZ](../entities/bpz.md), and **GriSPy** (`entities/grispy`, candidate) — Data reduction, galaxy shape measurement, photometric redshift estimation, and background-cluster spatial matching tools.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Photometric survey for cluster finding and Stripe 82 overlap.
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder and member catalog.
- [Dark Energy Survey (DES)](../entities/des.md) — Mentioned as a forthcoming deeper cluster lensing dataset.
- [DES Year 1](../entities/des-y1.md) — Referenced for expanded richness and redshift redMaPPer cluster samples.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a next-generation weak-lensing survey for halo shape studies.
- [CFHTLenS](../entities/cfhtlens.md) — Weak-lensing shear survey.
- **CS82** (`entities/cs82`, candidate) — Weak-lensing shear survey.
- **RCSLenS** (`entities/rcslens`, candidate) — Weak-lensing shear survey.
- **KiDS-450** (`entities/kids-450`, candidate) — Weak-lensing shear survey.
- [Euclid](../entities/euclid.md) — Cited as an upcoming space-based weak-lensing mission.
- [Horizon-AGN](../entities/horizon-agn.md) — Hydrodynamical simulation compared against the high-redshift ellipticity measurement.

## Concepts Covered

- [Stacked Cluster Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked tangential shear and surface mass density multipole modelling.
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ used to select clusters and split into low- and high-mass subsamples.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight interlopers and surrounding halos biasing measured quadrupole ellipticities, especially at high richness.
- [Miscentering](../concepts/miscentering.md) — Central galaxy selection in redMaPPer and misalignment between satellite-inferred orientation and true dark matter major axis.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Using richness $\lambda$ as a mass proxy to test $\Lambda$CDM predictions for halo ellipticity vs. mass.
- **Halo Ellipticity** (`concepts/halo-ellipticity`, candidate) — Triaxial dark matter halo projected ellipticity $\epsilon$, axis ratio $q$, and quadrupole $\Sigma_2(R)$.
- **Cluster Orientation Proxies** (`concepts/cluster-orientation-proxies`, candidate) — Weighted quadrupole moments of satellite galaxies ($\phi_1, \phi_L, \phi_d, \phi^*_1, \phi^*_L, \phi^*_d$) as tracers of halo orientation.

## Limitations & Caveats

- **Orientation misalignment and Poisson noise:** Estimating the major-axis angle from a finite number of satellite galaxies introduces misalignment that dilutes the stacked quadrupole signal, requiring a Poisson sampling correction ($\epsilon = 0.21 \pm 0.04 \to 0.28 \pm 0.04$).[^raw]
- **Line-of-sight projection effects:** Surrounding halos along the line of sight in optically selected clusters can bias the measured projected ellipticity low, particularly for the highest-richness systems, potentially masking the expected $\Lambda$CDM mass dependence.[^raw]
- **Radial dependence of $p_{\mathrm{mem}}$:** Because redMaPPer membership probability decreases with projected radius, cutting at $p_{\mathrm{mem}} > 0.5$ removes outer, bluer, recently accreted satellites that trace the cluster outskirts ($> 700\,h_{70}^{-1}\,\mathrm{kpc}$).[^raw]
- **Boost factor approximation:** Dilution from foreground or cluster galaxies in the background sample is neglected under $\mathrm{Z\_BEST} > z_c + 0.1$ and $\mathrm{ODDS\_BEST} > 0.5$, though a stricter $\mathrm{Z\_BEST} > z_c + 0.3$ test confirms the mass-split trend within $1\sigma$.[^raw]

## Key Figures

- `hist.pdf` — Redshift and richness distributions of the $2\,275$ selected redMaPPer clusters with median lines ($z = 0.313$, $\lambda = 27.982$).[^raw]
- `contours.pdf` — Stacked satellite number density contours in $(x_1/R_\lambda, x_2/R_\lambda)$ unaligned and aligned by each of the six orientation proxies.[^raw]
- `dist.pdf` — Normalized weighted distance-to-centre distributions for all satellites and for $p_{\mathrm{mem}} > 0.5$ under uniform, luminosity, and distance weights.[^raw]
- `ellipticities_medians.pdf` — Fitted projected ellipticities across richness and redshift median splits.[^raw]
- `ellipticities_rrange.pdf` — Fitted projected ellipticities across radial ranges comparing inner and outer halo regions.[^raw]
- `Mass_rtot.pdf`, `profile_compare_monopole.pdf`, `profile_compare_quadrupole.pdf`, `profile_median_bin1.pdf`, `profile_median_bin2.pdf`, `profile_medianz1.pdf`, `profile_medianz2.pdf`, `profile_total.pdf`, `profiles.pdf` — Additional monopole, quadrupole, and mass-fit profile figures extracted in the raw directory.[^raw]

[^raw]: Gonzalez, Elizabeth J. (2021). "Measuring the surface mass density ellipticity of redMaPPer galaxy clusters using weak lensing." 2021MNRAS.501.5239G.
