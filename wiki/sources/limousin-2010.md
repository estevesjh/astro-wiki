---
type: Source
title: "MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54"
description: "Joint strong- and weak-lensing, optical, and spectroscopic analysis of MACS J1423.8+2404 (z = 0.545), demonstrating a uni-modal, relaxed mass distribution with low substructure and mild line-of-sight elongation."
tags: ["cluster-lensing", "strong-lensing", "weak-lensing", "galaxy-clusters"]
aliases: ["2010MNRAS.405..777L", "0911.4125"]
bibcode: "2010MNRAS.405..777L"
arxiv: "0911.4125"
doi: "10.1111/j.1365-2966.2010.16518.x"
year: 2010
first_author: "Limousin, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.405..777L"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.405..777L"
    title: "MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54"
    author: "human:limousin"
    last_modified: "2010-01-01T00:00:00Z"
---

# Limousin (2010): MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54

## Summary

This paper presents a combined strong-lensing, weak-lensing, photometric, and spectroscopic study of MACS J1423.8+2404 ($z = 0.545$), the most dynamically relaxed cluster in the high-redshift ($z > 0.5$) Massive Cluster Survey (MACS) subsample.[^raw] Using Hubble Space Telescope (HST) Advanced Camera for Surveys (ACS) imaging in F555W and F814W, multi-band ground-based imaging from Subaru and CFHT, and Keck spectroscopy of both lensed arcs and 396 field galaxies, the authors test the cluster's dynamical relaxation state only $\sim 7\ {\rm Gyr}$ after the Big Bang.[^raw]

Combining 18 strong-lensing constraints from two spectroscopically confirmed multiple-image systems ($z = 2.84$ and $z = 1.779$) with 192 weak-lensing background galaxy constraints in the F814W band, the authors fit a parametric dual Pseudo Isothermal Elliptical Mass Distribution (dPIE) model in the image plane using `lenstool`.[^raw] A single uni-modal cluster-scale halo centred on the cD galaxy—augmented by galaxy-scale perturbers—reproduces all 210 constraints with a reduced $\chi^2 = 175/202$, and its centroid, ellipticity, and position angle align closely with both the K-band galaxy light and *Chandra* X-ray gas surface brightness.[^raw]

The cluster exhibits a very low substructure fraction ($f_{\rm sub}(<500\ {\rm kpc}) = 0.045 \pm 0.025$) and a large K-band luminosity gap ($K_{\rm gap} = 2.06\ {\rm mag}$) between the cD and second-brightest galaxy, confirming a highly evolved core undisturbed by major mergers for at least $\sim 1\ {\rm Gyr}$.[^raw] Nevertheless, the lensing mass within $65''$ ($415\ {\rm kpc}$) is $\sim 30\%$ higher than spherical *Chandra* X-ray estimates, and the redshift distribution reveals a spatially concentrated foreground group at $z \sim 0.531$, pointing to mild prolate elongation and residual infall along the line of sight.[^raw]

## Key Claims & Measurements

- **Cluster redshift and velocity dispersion:** From $n_z = 140$ spectroscopic cluster members across the full field, $z_{\rm cl} = 0.5450$ and $\sigma = 1320^{+93}_{-91}\ {\rm km\,s^{-1}}$; restricted to the HST/ACS field of view ($n_z = 40$), $z_{\rm cl} = 0.5424$ and $\sigma = 1470^{+170}_{-120}\ {\rm km\,s^{-1}}$.[^raw]
- **Line-of-sight infall group:** A one-sided Kolmogorov-Smirnov test rejects a Gaussian velocity distribution at the $2\sigma$ level, and galaxies in a secondary peak around $z \sim 0.531$ are $3.3\sigma$ more concentrated on the sky than the main cluster population, indicating a bound group falling into the core along the line of sight.[^raw]
- **Strong-lensing systems:** System 1-2 is an Einstein-cross configuration (including a central fifth image 1.5 detected after cD light subtraction) with spectroscopic redshift $z = 2.84$ (from Ly$\alpha$ emission), while System 3 is a three-image naked-cusp configuration at $z = 1.779$ (from UV absorption lines); the effective Einstein radius for $z = 2$ is $R_{\rm E} = 21''$.[^raw]
- **cD dominance and light distribution:** Fitting a 2D Sérsic profile with `galfit` yields $K = 16.27$ for the cD galaxy and $K = 18.33$ for the second-brightest cluster member, giving a luminosity gap $K_{\rm gap} = 2.06\ {\rm mag}$.[^raw]
- **Best-fit dPIE mass model ($3\sigma$ uncertainties):** The cluster-scale halo has $\delta x = -1.0 \pm 1.2''$, $\delta y = 0.0 \pm 1.0''$ (relative to the cD), ellipticity $e = 0.4 \pm 0.1$, position angle $\theta = 116.0 \pm 1.7^\circ$ (matching the cD orientation of $126 \pm 10^\circ$), core radius $r_{\rm core} = 78.7 \pm 25.2\ {\rm kpc}$, and $\sigma = 1081 \pm 110\ {\rm km\,s^{-1}}$; galaxy-scale perturbers have $r_s = 32^{+66}_{-30}\ {\rm kpc}$ and $\sigma = 141^{+54}_{-21}\ {\rm km\,s^{-1}}$ ($\chi^2/{\rm dof} = 175/202$).[^raw]
- **Projected cluster mass and X-ray comparison:** The lensing projected mass is $M(<65''\ [415\ {\rm kpc}]) = (4.35 \pm 0.6) \times 10^{14}\ M_\odot$ ($3\sigma$; quoted as $(4.3 \pm 0.6) \times 10^{14}\ M_\odot$ in the abstract), $\sim 30\%$ higher than the spherical *Chandra* X-ray estimate of $3.1^{+0.9}_{-0.7} \times 10^{14}\ M_\odot$ ($3\sigma$) and consistent with the Sunyaev-Zel'dovich estimate of $5.0^{+3.1}_{-0.9} \times 10^{14}\ M_\odot$.[^raw]
- **Inner mass and low substructure:** Within $250\ {\rm kpc}$, $M(<250\ {\rm kpc}) = (2.46 \pm 0.2) \times 10^{14}\ M_\odot$, matching the LoCuSS undisturbed-cluster expectation ($2.55^{+0.90}_{-0.65} \times 10^{14}\ M_\odot$ for $R_{\rm E} = 21''$); the substructure fraction is $f_{\rm sub}(<250\ {\rm kpc}) = 0.048 \pm 0.025$ and $f_{\rm sub}(<500\ {\rm kpc}) = 0.045 \pm 0.025$.[^raw]

## Key Equations & Formalism

- **Ellipticity convention** used for the dPIE mass component:
  $$e = \frac{a^2 - b^2}{a^2 + b^2}$$
  where $a$ and $b$ are the semi-major and semi-minor axes of the elliptical mass distribution.[^raw]
- **Effective Einstein radius** ($R_{\rm E} = 21''$ for a source at $z = 2$):
  $$\bar{\kappa}(<R_{\rm E}) = 1$$
  defined as the angular radius from the cluster centre within which the average lensing convergence equals unity.[^raw]
- **Substructure fraction** ($f_{\rm sub}$):
  $$f_{\rm sub}(<R) = \frac{M_{\rm sub}(<R)}{M_{\rm tot}(<R)}$$
  where $M_{\rm sub}(<R)$ is the mass within cluster-centric radius $R$ attributed to substructure (cluster galaxies excluding the cD) and $M_{\rm tot}(<R)$ is the total projected mass within $R$.[^raw]
- **K-band luminosity gap** ($K_{\rm gap}$):
  $$K_{\rm gap} = K_2 - K_{\rm cD} = 2.06\ {\rm mag}$$
  where $K_{\rm cD} = 16.27$ and $K_2 = 18.33$ are the AB K-band magnitudes of the cD and second-brightest cluster member, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm cl}$ | Cluster spectroscopic redshift | dimensionless ($0.5450$ full field; $0.5424$ ACS) |
| $\sigma$ | Line-of-sight or dPIE fiducial velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $n_z$ | Number of spectroscopic cluster members | dimensionless |
| $L_{\rm X, bol}$ | Bolometric X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $K_{\rm gap}$ | K-band magnitude gap between cD and 2nd brightest member | $\mathrm{mag}$ (AB system) |
| $R_{\rm E}$ | Effective Einstein radius (at $z_s = 2$) | $\mathrm{arcsec}$ |
| $e$ | Ellipticity of mass distribution, $(a^2-b^2)/(a^2+b^2)$ | dimensionless |
| $\theta$ | Position angle of mass or light distribution | $\mathrm{deg}$ |
| $r_{\rm core}$ | Core radius of dPIE cluster halo | $\mathrm{kpc}$ or $\mathrm{arcsec}$ |
| $r_s$ | Scale radius of dPIE mass component | $\mathrm{kpc}$ or $\mathrm{arcsec}$ |
| $M(<R)$ | Projected total mass enclosed within radius $R$ | $M_\odot$ |
| $f_{\rm sub}(<R)$ | Substructure mass fraction within radius $R$ | dimensionless |

## Data, Mocks & Tools Used

- [Hubble Space Telescope (HST)](../entities/hst.md) — ACS F555W ($4.5\ {\rm ks}$) and F814W ($4.6\ {\rm ks}$) imaging for strong-lensing identification and weak-lensing shear measurement.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Suprime-Cam $B, V, R_c, I_c, z'$ imaging over a $0.5 \times 0.5\ {\rm deg}^2$ field for photometric redshifts.[^raw]
- [CFHT](../entities/cfht.md) — MEGACAM ($u^*$) and WIRCAM ($K$) imaging for photometric redshifts and K-band cluster luminosity mapping.[^raw]
- [Keck Telescopes](../entities/keck.md) — LRIS arc spectroscopy ($10.8\ {\rm ks}$) and LRIS/DEIMOS galaxy redshift survey ($396$ objects).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray surface brightness map and prior spherical X-ray mass estimate for comparison with lensing.[^raw]
- **Lenstool** (`entities/lenstool`, candidate) — Parametric image-plane strong + weak gravitational lensing mass reconstruction with MCMC optimization.[^raw]
- **GALFIT** (`entities/galfit`, candidate) — 2D Sérsic profile fitting of the K-band cD galaxy.[^raw]
- **multidrizzle** (`entities/multidrizzle`, candidate) — HST/ACS image registration and drizzling onto a $0.03''$ pixel grid.[^raw]
- **asmooth** (`entities/asmooth`, candidate) — Adaptive smoothing of K-band luminosity and *Chandra* X-ray surface brightness maps to $3\sigma$ significance.[^raw]

## Entities Mentioned

- [MAssive Cluster Survey (MACS)](../entities/macs.md) — Parent X-ray-selected cluster survey providing the $z > 0.5$ subsample containing MACS J1423.8+2404.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based imaging facility (ACS).[^raw]
- [Subaru Telescope](../entities/subaru.md) — Ground-based optical imaging (Suprime-Cam).[^raw]
- [CFHT](../entities/cfht.md) — Ground-based optical/NIR imaging (MEGACAM, WIRCAM).[^raw]
- [Keck Telescopes](../entities/keck.md) — Ground-based optical spectroscopy (LRIS, DEIMOS).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray imaging and mass comparison.[^raw]
- [Local Cluster Substructure Survey (LoCuSS)](../entities/locuss.md) — $z \sim 0.2$ strong-lensing cluster sample used as a relaxed-cluster benchmark.[^raw]
- **Lenstool** (`entities/lenstool`, candidate) — Gravitational lens modelling software.[^raw]
- **GALFIT** (`entities/galfit`, candidate) — Galaxy surface-brightness fitting code.[^raw]

## Concepts Covered

- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — Multiple-image constraints (Einstein cross + central 5th image, naked cusp) near the cluster core.[^raw]
- **Weak Gravitational Lensing** (`concepts/weak-gravitational-lensing`, candidate) — Background galaxy shear measurements outside $R_{\rm E} = 21''$ in HST/ACS F814W.[^raw]
- **dPIE Mass Profile** (`concepts/dpie-mass-profile`, candidate) — Dual Pseudo Isothermal Elliptical Mass Distribution used for both the cluster halo and galaxy perturbers.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cD galaxy dominating the K-band light ($K_{\rm gap} = 2.06\ {\rm mag}$) and aligned with the total mass centroid.[^raw]
- **Cluster Substructure** (`concepts/cluster-substructure`, candidate) — Quantified via $f_{\rm sub}$ ($0.048$ within $250\ {\rm kpc}$, $0.045$ within $500\ {\rm kpc}$).[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Foreground group at $z \sim 0.531$ and prolate line-of-sight elongation inflating the lensing-to-X-ray mass ratio by $\sim 30\%$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Calibrated with Keck spectroscopy to select cluster members within $\pm 0.05$ of $z_{\rm cl}$.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Literature SZ mass estimate ($5.0^{+3.1}_{-0.9} \times 10^{14}\ M_\odot$) compared against lensing.[^raw]

## Limitations & Caveats

- **Parametric and scatter-free galaxy scaling:** Galaxy-scale perturbers are modelled using empirical luminosity scaling relations without scatter, with geometrical parameters fixed to the light distribution and $r_{\rm core} = 0$.[^raw]
- **Fixed cluster halo scale radius:** The dPIE scale radius of the main cluster halo is fixed to $r_s = 1000''$ because the HST/ACS field of view only constrains the mass profile out to $100''$ ($640\ {\rm kpc}$).[^raw]
- **Line-of-sight degeneracy:** Although the core is relaxed in 2D projection, a $\sim 30\%$ excess of the lensing mass over spherical X-ray estimates and a $3.3\sigma$-concentrated group at $z \sim 0.531$ indicate line-of-sight elongation and mild ongoing infall that inflate the spectroscopic velocity dispersion.[^raw]
- **Single-band weak-lensing shear:** Weak-lensing constraints are derived from F814W shapes of 192 background galaxies inside the limited ACS field, with full weak-lensing details deferred to a companion paper.[^raw]

## Key Figures

- `f1a.jpg` — HST/ACS image ($152'' \times 152''$, $965 \times 965\ {\rm kpc}^2$) of MACS J1423.8+2404 with multiple-image systems labelled and the weak-shear field overlaid in cyan.[^raw]
- `f1b.jpg` — Zoomed cutout ($4.7'' \times 4.7''$) showing multiple-image system 1-2.[^raw]
- `f1c.jpg` — Zoomed cutout ($4.7'' \times 4.7''$) showing multiple-image system 1-2.[^raw]
- `f1d.jpg` — Zoomed cutout ($4.7'' \times 4.7''$) showing multiple-image system 1-2.[^raw]
- `f1e.jpg` — Zoomed cutout ($4.7'' \times 4.7''$) showing multiple-image system 1-2.[^raw]
- `f1f.jpg` — Central cutout ($7.9'' \times 7.9''$, $50 \times 50\ {\rm kpc}^2$) showing central fifth image 1.5 after cD light subtraction and star-forming regions in the cD core.[^raw]
- `f1g.jpg` — Cutout ($9.4'' \times 9.4''$, $60 \times 60\ {\rm kpc}^2$) of naked-cusp image 3.1.[^raw]
- `f1h.jpg` — Cutout ($9.4'' \times 9.4''$, $60 \times 60\ {\rm kpc}^2$) of naked-cusp image 3.2.[^raw]
- `f1i.jpg` — Cutout ($9.4'' \times 9.4''$, $60 \times 60\ {\rm kpc}^2$) of naked-cusp image 3.3.[^raw]
- `f2a.jpg` — Co-added Keck/LRIS spectrum of multiple-image system 1-2 at $z = 2.84$ showing Ly$\alpha$ emission.[^raw]
- `f2b.jpg` — Co-added Keck/LRIS spectrum of multiple-image system 3 at $z = 1.779$ showing UV absorption lines.[^raw]
- `f3a.pdf` — Redshift histogram of galaxies in the field of MACS J1423 with best-fit Gaussian ($z_{\rm cl} = 0.5450$, $\sigma = 1320^{+93}_{-91}\ {\rm km\,s^{-1}}$) and coloured velocity subsamples.[^raw]
- `f3b.pdf` — Sky distribution of spectroscopic cluster members showing the tightly concentrated foreground group at $z \sim 0.531$ relative to the HST/ACS footprint.[^raw]
- `f4.jpg` — Overlay of adaptively smoothed K-band galaxy luminosity (red), total gravitational-lensing mass (black), and adaptively smoothed *Chandra* X-ray surface brightness (blue) in the cluster core.[^raw]

[^raw]: Limousin, M. (2010). "MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54." 2010MNRAS.405..777L.
