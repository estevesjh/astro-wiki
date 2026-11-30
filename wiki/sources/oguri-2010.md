---
type: Source
title: "Direct measurement of dark matter halo ellipticity from two-dimensional lensing shear maps of 25 massive clusters"
description: "Two-dimensional elliptical NFW shear fitting of Subaru/Suprime-Cam weak lensing maps for 25 X-ray luminous LoCuSS clusters detects dark matter halo ellipticity at 7σ significance with mean ⟨e⟩ = 0.46 ± 0.04."
tags: ["weak-lensing", "dark-matter-halos", "cluster-structure"]
aliases: ["2010MNRAS.405.2215O", "1004.4214"]
bibcode: "2010MNRAS.405.2215O"
arxiv: "1004.4214"
doi: ""
year: 2010
first_author: "Masamune Oguri"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:57Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.405.2215O"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.405.2215O"
    title: "Direct measurement of dark matter halo ellipticity from two-dimensional lensing shear maps of 25 massive clusters"
    author: "human:oguri"
    last_modified: "2010-01-01T00:00:00Z"
---

# Masamune Oguri (2010): Direct measurement of dark matter halo ellipticity from two-dimensional lensing shear maps of 25 massive clusters

## Summary

This paper presents a systematic two-dimensional (2D) weak lensing analysis of 25 X-ray luminous galaxy clusters at $0.15 < z < 0.3$ (plus ZwCl0740 at $z=0.1114$) drawn from the Local Cluster Substructure Survey (LoCuSS) using two-band Subaru/Suprime-Cam imaging.[^raw] Rather than fitting azimuthally averaged one-dimensional (1D) tangential shear profiles around an assumed brightest cluster galaxy (BCG) centre, the author fits pixelised 2D reduced-shear maps ($1'\times 1'$ grid over a $20'\times 20'$ region centred on the BCG, excluding the central $2'\times 2'$ box, yielding $N_{\rm pixel}=396$ pixels and $\mathrm{dof}=786$) directly with an elliptical Navarro-Frenk-White (NFW) mass model.[^raw] The fitting covariance matrix incorporates both intrinsic galaxy shape noise and cosmic shear contamination ($\bm{C}^{\rm lss}$) from uncorrelated large-scale structure along the line of sight.[^raw]

Leaving the halo centroid $(x_{\rm c}, y_{\rm c})$, virial mass $M_{\rm vir}$, concentration $c_{\rm vir}$, projected ellipticity $e \equiv 1 - b/a$, and position angle $\theta_e$ as free parameters, the 2D shear fitting breaks degeneracies with mass and concentration because ellipticity is constrained primarily by the 2D shear pattern rather than the shear amplitude.[^raw] From a clean subsample of 18 clusters, the elliptical shape of dark matter haloes is detected at $7\sigma$ significance relative to a spherical NFW ($e=0$) model, with a mean ellipticity $\langle e \rangle = 0.46 \pm 0.04$ ($1\sigma$) in agreement with collisionless cold dark matter (CDM) triaxial halo predictions.[^raw] Mass centroids are constrained to $\sim 20\text{ arcsec}$ ($\sim 50\,h^{-1}\,\mathrm{kpc}$) per cluster and generally match the BCG position, though several clusters exhibit significant offsets; meanwhile, dark matter orientations correlate only weakly with photometrically selected member galaxy distributions or BCGs.[^raw]

## Key Claims & Measurements

- **Halo ellipticity detection and mean value:** Across 18 well-fitted clusters (excluding 7 flagged clusters from the 25-cluster sample), dark matter halo ellipticity is detected at $7\sigma$ confidence against spherical ($e=0$) NFW fits, with mean projected ellipticity $\langle e \rangle = \langle 1 - b/a \rangle = 0.46 \pm 0.04$ ($1\sigma$).[^raw]
- **Weak degeneracy with mass and concentration:** Constraints on $(e, \theta_e)$ are only weakly degenerate with $(M_{\rm vir}, c_{\rm vir})$, and 2D mass and concentration estimates show no significant systematic bias relative to 1D tangential-shear analyses.[^raw]
- **Mass centroid constraints:** The 2D shear fit constrains individual cluster mass centroids to a typical accuracy of $\sim 20\text{ arcsec}$ ($\sim 50\,h^{-1}\,\mathrm{kpc}$) in radius; centroids generally agree with BCG positions, though several clusters show significant offsets.[^raw]
- **Weak alignment with light:** The orientation of the dark matter distribution is only weakly correlated with the spatial distribution of photometrically selected member galaxies or the BCG.[^raw]
- **Radial sensitivity:** Sensitivity tests on A2390 (and the 18-cluster sample) show that ellipticity constraints are driven primarily by the $3' \lesssim r \lesssim 5'$ ($\sim 400$–$800\,h^{-1}\,\mathrm{kpc}$) radial range where the weak lensing signal-to-noise ratio peaks.[^raw]
- **Robustness to fitting region:** Changing the outer fitting box to $10'\times 10'$ yields $\langle e \rangle = 0.47 \pm 0.04$, and increasing the excluded inner box to $4'\times 4'$ yields $\langle e \rangle = 0.50 \pm 0.05$, both consistent with the fiducial $0.46 \pm 0.04$.[^raw]
- **Robustness to dilution:** Repeating the fit on a magnitude-selected "faint" background catalogue (without colour cuts, hence stronger cluster-member dilution) gives $\langle e \rangle = 0.44 \pm 0.04$.[^raw]
- **Robustness to substructures and cosmic shear:** Removing 4 clusters with probable subpeaks (A267, ZwCl0823, A697, A2631) yields $\langle e \rangle = 0.48 \pm 0.05$, and further removing 4 clusters with large mass-galaxy misalignments/substructures (A68, A209, A291, A383; 10 clusters remaining) yields $\langle e \rangle = 0.46 \pm 0.06$.[^raw] Including or omitting $\bm{C}^{\rm lss}$ leaves parameter uncertainties largely unchanged because shot noise dominates at the "red+blue" source density.[^raw]
- **Example individual fit (A2390):** At $z=0.2329$, A2390 yields $\chi^2 = 735.7$ ($\mathrm{dof}=786$), $(x_{\rm c}, y_{\rm c}) = (-13.0^{+16.7}_{-15.4}, -16.5^{+15.6}_{-7.3})\text{ arcsec}$, $M_{\rm vir} = 7.27^{+3.26}_{-1.98} \times 10^{14}\,h^{-1}\,M_\odot$, $c_{\rm vir} = 6.39^{+4.29}_{-2.31}$, $e = 0.598^{+0.083}_{-0.149}$, and $\theta_e = -45.0^{+7.5}_{-13.5}\text{ deg}$.[^raw]

## Key Equations & Formalism

- **Pixelised reduced shear estimator** in the $l$-th $1'\times 1'$ pixel at angular position $\bm{\theta}_l$:
  $$\langle g_\alpha \rangle(\bm{\theta}_l) = \left[\sum_{\bm{\theta}_i \in \bm{\theta}_l} w_i g_\alpha(\bm{\theta}_i)\right]\left[\sum_{\bm{\theta}_i \in \bm{\theta}_l} w_i\right]^{-1}$$
  where $\alpha \in \{1, 2\}$ indexes the two distortion components, $g_\alpha = \gamma_\alpha / (1 - \kappa) \simeq \gamma_\alpha$ in the fitted weak-lensing regime, and the sum runs over background galaxies at $\bm{\theta}_i$ inside pixel $l$.[^raw]
- **Inverse-variance galaxy shape weight:**
  $$w_i = \frac{1}{a^2 + \sigma_{g(i)}^2}$$
  where $a = 0.4$ and $\sigma_{g(i)}$ is the shape measurement uncertainty of the $i$-th source galaxy.[^raw]
- **Pixel shape-noise variance:**
  $$\sigma_g^2(\bm{\theta}_l) = \frac{1}{2}\left[\sum_{\bm{\theta}_i \in \bm{\theta}_l} w_i^2 \sigma_{g(i)}^2\right]\left[\sum_{\bm{\theta}_i \in \bm{\theta}_l} w_i\right]^{-2}$$
  giving the intrinsic ellipticity shot noise per component in pixel $l$.[^raw]
- **Projected halo ellipticity:**
  $$e \equiv 1 - \frac{b}{a}$$
  where $b/a$ is the minor-to-major axis ratio of the projected elliptical NFW isodensity contours.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $g_\alpha$ | Reduced weak-lensing distortion component ($\alpha=1,2$), $g_\alpha = \gamma_\alpha/(1-\kappa)$ | dimensionless |
| $\gamma_\alpha$ | Gravitational shear component ($\alpha=1,2$) | dimensionless |
| $\kappa$ | Lensing convergence | dimensionless |
| $w_i$ | Shape-measurement weight for source galaxy $i$ | dimensionless |
| $\sigma_{g(i)}$ | Individual galaxy shape measurement uncertainty | dimensionless |
| $\sigma_g(\bm{\theta}_l)$ | Pixel shape-noise uncertainty in pixel $l$ | dimensionless |
| $e$ | Projected halo ellipticity, $e \equiv 1 - b/a$ | dimensionless |
| $\theta_e$ | Position angle of halo major axis | deg (East of North) |
| $(x_{\rm c}, y_{\rm c})$ | Fitted mass centroid offset relative to the BCG | arcsec |
| $M_{\rm vir}$ | Cluster virial mass | $10^{14}\,h^{-1}\,M_\odot$ |
| $c_{\rm vir}$ | Virial concentration parameter | dimensionless |
| $\bm{C}^{\rm lss}$ | Cosmic shear covariance matrix from uncorrelated LSS | dimensionless |

## Data, Mocks & Tools Used

- [Subaru](../entities/subaru.md) (Suprime-Cam) — two-filter optical imaging ($V$- and $i$-bands, sub-arcsecond seeing, $34'\times 27'$ field of view) for 25 LoCuSS clusters.[^raw]
- [LoCuSS](../entities/locuss.md) — X-ray flux-limited cluster survey ($L_X \gtrsim 2\times 10^{44}\,\mathrm{erg\,s^{-1}}$, $0.15 < z < 0.3$) supplying the parent sample.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — source of the X-ray cluster selection catalogues.[^raw]
- [COSMOS](../entities/cosmos.md) — photometric redshift catalogue used to calibrate the effective source redshift and mean lensing depth $D_{ls}/D_s$.[^raw]
- [WMAP](../entities/wmap.md) — source of the fiducial flat $\Lambda$CDM cosmological parameters ($\Omega_M=0.274$, $h=0.704$, $\sigma_8=0.812$, $n_s=0.96$, $\Omega_b h^2=0.02267$).[^raw]

## Entities Mentioned

- [Subaru](../entities/subaru.md) — Suprime-Cam wide-field optical weak lensing observations.[^raw]
- [LoCuSS](../entities/locuss.md) — Local Cluster Substructure Survey parent sample.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray all-sky survey selection.[^raw]
- [RASS](../entities/rass.md) — ROSAT All Sky Survey cluster catalogues.[^raw]
- [COSMOS](../entities/cosmos.md) — photometric redshift reference field for source depth calibration.[^raw]
- [WMAP](../entities/wmap.md) — fiducial cosmology reference.[^raw]

## Concepts Covered

- [NFW Profile](../concepts/nfw-profile.md) — generalized to a 2D elliptical surface mass density profile with shear computed via the 2D Poisson equation.[^raw]
- [Miscentering](../concepts/miscentering.md) — mass centroid $(x_{\rm c}, y_{\rm c})$ fitted freely to measure offsets from the BCG and quantify centroid uncertainty in stacked lensing.[^raw]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — used as the coordinate origin and compared against weak-lensing mass centroids and orientations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — uncorrelated large-scale structure along the line of sight modeled via $\bm{C}^{\rm lss}$ and tested via fitting-box and substructure cuts.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — line-of-sight LSS shear contamination included in the 2D shear covariance matrix.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — combined intrinsic shape-noise and cosmic-shear covariance for pixelised 2D shear fitting.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — motivation for calibrating mass-observable relations and testing collisionless CDM halo structure.[^raw]
- **Halo Ellipticity** (`concepts/halo-ellipticity`, candidate) — primary observable $e \equiv 1 - b/a$ measured from 2D shear patterns.[^raw]

## Limitations & Caveats

- Seven of the 25 clusters (A115, A689, A750, ZwCl1459, RXJ1720, A2261, RXJ2129) are excluded from the 18-cluster statistical ellipticity average due to poor fits or extreme parameter values (e.g., $c_{\rm vir} \to 0$ or large centroid excursions).[^raw]
- The central $2'\times 2'$ box around the BCG is excluded because of dense cluster-member obscuration, breakdown of the single effective source-redshift approximation, and breakdown of the weak-lensing approximation ($g_\alpha \simeq \gamma_\alpha$).[^raw]
- The sample size (18 clusters) is insufficient to distinguish redshift, mass, or cosmological dependencies of halo ellipticity predicted by CDM simulations.[^raw]
- Cluster member galaxies used for mass-light orientation comparisons are selected photometrically from two-band imaging rather than spectroscopic confirmation, which may weaken the measured alignment.[^raw]

## Key Figures

- `f1a.eps` — Measured 2D weak-lensing distortion field (sticks, $1'\times 1'$ pixels smoothed with a $\simeq 1.6'$ FWHM Gaussian) and reconstructed surface mass density contours for A2390 ($12'\times 12'$).[^raw]
- `f1b.eps` — Best-fit elliptical NFW shear field and isodensity contours for A2390 ($e = 0.598$).[^raw]
- `f9.eps` — Best-fit halo ellipticity and position angle with marginalized $1\sigma$ errors for A2390 as a function of outer and inner fitting box sizes.[^raw]
- `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f10.eps` — Additional figures present in the raw directory (captions fall in the truncated middle sections of the source text).

[^raw]: Masamune Oguri (2010). "Direct measurement of dark matter halo ellipticity from two-dimensional lensing shear maps of 25 massive clusters." 2010MNRAS.405.2215O.
