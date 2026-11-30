---
type: Source
title: "HSC-XXL: Baryon budget of the 136 XXL groups and clusters"
description: "Joint Bayesian multivariate scaling-relation and baryon-budget analysis of 136 X-ray-selected XXL groups and clusters combining HSC-SSP weak-lensing masses, XMM-Newton gas masses, and HSC/SDSS stellar masses."
tags: ["galaxy-clusters", "baryon-budget", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2022PASJ...74..175A", "2111.10080"]
bibcode: "2022PASJ...74..175A"
arxiv: "2111.10080"
doi: "10.1093/pasj/psab115"
year: 2022
first_author: "Akino, Daichi"
journal: "PASJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PASJ...74..175A"
sources:
  - id: "raw"
    resource: "../../raw/2022PASJ...74..175A"
    title: "HSC-XXL: Baryon budget of the 136 XXL groups and clusters"
    author: "human:akino"
    last_modified: "2022-01-01T00:00:00Z"
---

# Akino (2022): HSC-XXL: Baryon budget of the 136 XXL groups and clusters

## Summary
Akino et al. (2022) determine the baryon budget of 136 X-ray-selected galaxy groups and clusters from the XXL second data release (DR2) across nearly two orders of magnitude in mass ($M_{500} \sim 10^{13}$–$10^{15}\,M_\odot$) and redshift $0.031 \le z \le 1.033$.[^raw] The analysis combines HSC-SSP weak-lensing mass measurements ($M_{500}^{\rm WL}$ and overdensity radii $r_{500}^{\rm WL}$), XXL X-ray gas mass and soft-band luminosity measurements from *XMM-Newton*, and optical multiband photometry from HSC-SSP and SDSS DR16.[^raw] Unlike earlier studies that measured gas and stellar masses within radii derived from X-ray scaling relations, this work self-consistently evaluates all baryonic components within the same weak-lensing overdensity radius $r_{500}^{\rm WL}$.[^raw]

Using Bayesian forward modeling, the authors simultaneously fit multivariate scaling relations for gas mass ($M_g$), total stellar mass ($M_*$), brightest cluster galaxy stellar mass ($M_{\rm BCG}$), and soft-band X-ray luminosity ($L_X$) against true total mass $M_{500}$, while accounting for selection effects, weak-lensing mass calibration, the full observational error covariance matrix (including aperture-induced correlations), and intrinsic covariance.[^raw] They find that the gas mass fraction rises steeply with halo mass while the stellar mass fraction declines, yielding a total baryon fraction that increases from roughly half the universal value $\Omega_b/\Omega_m$ at group scales ($10^{13}\,M_\odot$) to unity at massive cluster scales ($10^{15}\,M_\odot$), indicating that groups and lower-mass clusters behave as open-box systems.[^raw]

## Key Claims & Measurements
- **Sample properties:** 136 spectroscopically confirmed XXL DR2 systems (83 C1 and 53 C2) in the $25\,\mathrm{deg}^2$ HSC-SSP/XXL overlap, spanning $0.031 \le z \le 1.033$ with mean redshifts $\langle z_c \rangle = 0.38$ (all), $0.34$ (C1), and $0.45$ (C2), and median redshifts $z_{c,\rm med} = 0.30$ (all), $0.30$ (C1), and $0.43$ (C2).[^raw]
- **Weak-lensing mass range:** $M_{500}^{\rm WL} \sim 10^{13}$–$6 \times 10^{14}\,M_\odot$ (reaching $10^{15}\,M_\odot$ within upper uncertainties), measured with a weighted background source density $n_{\rm gal} \simeq 22.1\,\mathrm{arcmin}^{-2}$ and median weak-lensing $S/N = 1.1$.[^raw]
- **Gas mass–total mass slope:** $\beta = 1.29_{-0.10}^{+0.16}$, significantly steeper than the self-similar prediction of unity.[^raw]
- **Total stellar mass–total mass slope:** $\beta = 0.85_{-0.09}^{+0.12}$, shallower than unity.[^raw]
- **BCG stellar mass–total mass slope:** $\beta = 0.49_{-0.10}^{+0.11}$, showing a weak dependence on halo mass.[^raw]
- **Weak-lensing mass calibration prior & $L_X$ fit (Table 1):** $M_{500}^{\rm WL}E(z)$ has $\alpha = -0.11_{-0.02}^{+0.02}$, $\beta = 1.08_{-0.02}^{+0.02}$, and $\sigma_{\rm int} = 0.21_{-0.02}^{+0.02}$; soft-band X-ray luminosity $L_X E(z)^{-1}$ has $\alpha = 0.29_{-0.13}^{+0.13}$ and $\beta = 1.38_{-0.18}^{+0.27}$.[^raw]
- **Baryon, gas, and stellar mass fractions:** Relative to the universal baryon fraction $\Omega_b/\Omega_m$:
  - $f_g (\Omega_b/\Omega_m)^{-1}$ increases from $\sim 0.3$ at $M_{500}E(z) \sim 10^{13}\,M_\odot$ to $\sim 0.9$ at $\sim 10^{15}\,M_\odot$.[^raw]
  - $f_* (\Omega_b/\Omega_m)^{-1}$ decreases from $\sim 0.2$ at $M_{500}E(z) \sim 10^{13}\,M_\odot$ to $\sim 0.1$ at $\sim 10^{15}\,M_\odot$.[^raw]
  - $f_b (\Omega_b/\Omega_m)^{-1}$ increases from $\sim 0.5$ at $10^{13}\,M_\odot$ to $\sim 0.6$ at $10^{14}\,M_\odot$ and $\sim 1.0$ at $10^{15}\,M_\odot$.[^raw]
- **Intrinsic scatter hierarchy:** $\sigma_g < \sigma_* < \sigma_{\rm BCG}$ at fixed halo mass, consistent with hydrodynamical simulations; C2 clusters exhibit larger intrinsic scatter in $M_*$ and $M_{\rm BCG}$ than higher-mass C1 clusters.[^raw]
- **Intrinsic correlations:** Significant positive intrinsic correlation between total (and satellite) stellar mass and BCG stellar mass, and no statistically significant intrinsic correlation between gas mass and stellar mass.[^raw]
- **Redshift evolution and AGN activity:** No significant redshift evolution is detected in any baryonic component, and no significant difference is found between clusters with and without central radio sources.[^raw]

## Key Equations & Formalism
- **Background-subtracted cylindrical stellar mass:**
  $$M_{*}^{\rm cyl}=\sum_i M_{*i}(r_i<r_{500}^{\rm WL})F - \sum_i M_{*i}(2\,{\rm Mpc}<r_i<4\,{\rm Mpc})F_b$$
  where $M_{*i}$ is the stellar mass of the $i$-th red or spectroscopically confirmed member galaxy above $10^{10}\,M_\odot$, $F$ and $F_b$ are bright-star mask area correction factors, and the $2$–$4\,\mathrm{Mpc}$ annulus subtracts line-of-sight projection from surrounding large-scale structure.[^raw]
- **Spherical stellar mass via NFW deprojection:**
  $$M_* = M_{\rm BCG} + C D_{\rm dpj}(M_{*}^{\rm cyl} - M_{\rm BCG}) = M_{\rm BCG} + M_{\rm sat}$$
  where $M_{\rm BCG}$ is the stellar mass of the most massive galaxy within $200\,\mathrm{kpc}$ of the XXL center, $D_{\rm dpj}$ is the cylindrical-to-spherical NFW deprojection factor (using individual cluster concentrations with unweighted mean $\langle c_{500}^{\rm WL}\rangle = 2.8 \pm 1.5$), $C = 1.0025$ corrects for incompleteness below $10^{10}\,M_\odot$ using a quiescent Schechter function, and $M_{\rm sat}$ is the spherical satellite stellar mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | True total cluster mass within $r_{500}$ | $M_\odot$; $\Omega_{m,0}=0.28, \Omega_{\Lambda,0}=0.72, h=0.7$ |
| $M_{500}^{\rm WL}$ | Weak-lensing mass within $r_{500}^{\rm WL}$ | $M_\odot$ |
| $r_{500}^{\rm WL}$ | Weak-lensing overdensity radius ($500\,\rho_c(z)$) | $\mathrm{Mpc}$ |
| $M_g$ | X-ray gas mass within $r_{500}^{\rm WL}$ | $M_\odot$ |
| $M_*$ | Spherical total stellar mass within $r_{500}^{\rm WL}$ | $M_\odot$; Chabrier IMF |
| $M_{\rm BCG}$ | Stellar mass of the central brightest cluster galaxy | $M_\odot$; within $200\,\mathrm{kpc}$ |
| $M_{\rm sat}$ | Spherical stellar mass of satellite galaxies | $M_\odot$ |
| $M_*^{\rm cyl}$ | Background-subtracted cylindrical stellar mass | $M_\odot$ |
| $L_X$ | Soft-band ($0.5$–$2\,\mathrm{keV}$) X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $f_b, f_g, f_*$ | Baryon, gas, and stellar mass fractions | dimensionless |
| $\Omega_b/\Omega_m$ | Universal baryon fraction | dimensionless |
| $\alpha, \beta, \sigma_{\rm int}$ | Scaling-relation normalization, slope, and intrinsic scatter | dimensionless |
| $D_{\rm dpj}$ | NFW cylindrical-to-spherical deprojection factor | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used
- [XXL Survey](../entities/xxl.md) — X-ray-selected DR2 cluster catalog (136 C1+C2 clusters) and *XMM-Newton* gas mass and luminosity data.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing the XXL survey observations down to $6\times 10^{-15}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$ in $[0.5$–$2]\,\mathrm{keV}$.[^raw]
- **HSC-SSP** (`entities/hsc-ssp`, candidate) — Optical $grizy$ photometry (S19A / 2nd DR) for stellar masses and shape catalog for weak-lensing masses.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR16 photometry used to supplement bright galaxies saturated in HSC-SSP.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — X-ray facility for the XXL survey.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Supplementary optical photometry for bright cluster members.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Cited among optically selected cluster samples for future baryon-physics selection studies.[^raw]
- [XXL Survey](../entities/xxl.md) — Primary $50\,\mathrm{deg}^2$ X-ray cluster survey.[^raw]
- **HSC-SSP** (`entities/hsc-ssp`, candidate) — Primary optical imaging and weak-lensing survey ($25\,\mathrm{deg}^2$ overlap with XXL).[^raw]

## Concepts Covered
- [Mass-Richness / Scaling Relations](../concepts/mass-richness-relation.md) — Multivariate Bayesian scaling relations of $M_g$, $M_*$, $M_{\rm BCG}$, and $L_X$ with $M_{500}$.[^raw]
- [Weak Lensing](../concepts/weak-lensing-deltasigma.md) — NFW weak-lensing mass measurements and mass calibration priors.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint X-ray, optical, and weak-lensing mass calibration within consistent apertures.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Annular ($2$–$4\,\mathrm{Mpc}$) background subtraction and NFW deprojection of cylindrical stellar masses.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Discussion of selection effects and cosmological independence of the parent-population modeling.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Notes that the Bayesian scaling-relation method is independent of $\sigma_8$ uncertainties.[^raw]
- **Baryon Mass Fraction** (`concepts/baryon-fraction`, candidate) — Total baryon fraction $f_b/(\Omega_b/\Omega_m)$ from group to cluster scales.[^raw]
- **Intrinsic Covariance** (`concepts/intrinsic-covariance`, candidate) — Full intrinsic scatter and pairwise correlation matrix among $M_g$, $M_*$, and $M_{\rm BCG}$.[^raw]

## Limitations & Caveats
- **C2 selection function:** The C2 subsample consists of fainter, less-characterized systems allowing up to $50\%$ point-source contamination and relies on heterogeneous literature/XXL spectroscopic follow-up, so its selection function is strictly undefined.[^raw]
- **Low individual WL $S/N$:** Weak-lensing mass measurements for $\sim 10^{13}\,M_\odot$ groups are noisy (median $S/N = 1.1$), requiring simulation-based weak-lensing mass calibration priors and making aperture-radius uncertainties account for $>90\%$ of the stellar mass error budget.[^raw]
- **Aperture-radius and ICL systematics:** `cmodel` magnitudes miss diffuse intracluster light (ICL) in the outer regions of massive galaxies such as BCGs; stellar masses also depend on the assumed Chabrier IMF (a Salpeter IMF increases masses by $\sim 1.5\times$).[^raw]
- **Redshift evolution precision:** Large uncertainties prevent placing tight constraints on redshift evolution across $0 < z < 1$.[^raw]

## Key Figures
- `fig1.pdf`, `fig2.pdf`, `fig3.pdf`, `fig4.pdf`, `fig10_1.pdf`, `fig10_2.pdf`, `fig10_3.pdf`, `fig11.pdf`, `fig12_1.pdf`, `fig12_2.pdf`, `fig13_1.pdf`, `fig13_2.pdf`, `fig14.pdf`, `fig15.pdf`, `fig16.pdf` — Figures extracted from the raw source (captions truncated in input; paper discusses baryon/gas/stellar mass fractions vs. $M_{500}$, scaling-relation slopes, comparisons with simulations and literature, and AGN/radio-source subsamples).[^raw]

[^raw]: Akino, Daichi (2022). "HSC-XXL: Baryon budget of the 136 XXL groups and clusters." 2022PASJ...74..175A.
