---
type: Source
title: "Weak lensing mass bias and the alignment of center proxies"
description: "Tests weak lensing cluster mass bias from ICM-based (SZE and X-ray) center proxies against randomized miscentring distributions using 825 projected Magneticum halos at z = 0.67."
tags: ["weak-lensing", "miscentering", "cluster-cosmology", "author-selection"]
author_selection: true
aliases: ["2024MNRAS.532.3359S", "2306.13187"]
bibcode: "2024MNRAS.532.3359S"
arxiv: "2306.13187"
doi: ""
year: 2024
first_author: "Martin W. Sommer"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.532.3359S"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.532.3359S"
    title: "Weak lensing mass bias and the alignment of center proxies"
    author: "human:sommer"
    last_modified: "2024-01-01T00:00:00Z"
---

# Martin W. Sommer (2024): Weak lensing mass bias and the alignment of center proxies

## Summary

This paper investigates how directional correlations between intra-cluster medium (ICM) center proxies and weak lensing (WL) shear affect cluster mass bias distributions.[^raw] While empirical miscentring distributions with random azimuthal orientations are routinely used to model and correct WL mass bias, they ignore the physical alignment between the ICM (observed via the Sunyaev-Zeldovich effect or X-ray surface brightness) and the underlying dark matter distribution, particularly in merging or disturbed systems.[^raw]

Using the 275 most massive galaxy clusters at $z = 0.67$ from the box2b-hr run of the Magneticum Pathfinder Simulation—projected along three orthogonal axes to form 825 quasi-independent targets—the author extracts noiseless reduced shear profiles alongside SZE and X-ray center proxies.[^raw] Centered and miscentered azimuthally symmetric Navarro-Frenk-White (NFW) profiles are fit to the tangential reduced shear within $r_{\max} \le 2.2\,\mathrm{Mpc}$ (physical), and the resulting mass bias distributions are compared against those obtained by applying randomized miscentring offsets drawn from matching radial distributions.[^raw]

The study demonstrates that using randomized miscentring distributions around the gravitational potential minimum leads to a systematic over-estimation of weak lensing cluster masses by 2--6% compared to using the actual simulated ICM centers, even when the radial miscentring amplitudes match.[^raw] Furthermore, testing the resulting bias distributions against normal and log-normal models via the Wasserstein 1-distance shows that neither functional form is universally reliable when miscentring is present, although deviations from log-normality decrease when a sufficiently large inner core ($r_{\min}$) is excised.[^raw]

## Key Claims & Measurements

- **Over-estimation from randomized miscentring:** Applying random-orientation miscentring distributions around the gravitational center over-estimates weak lensing cluster masses by 2--6% relative to analyses using actual simulated ICM centers, even when the underlying radial miscentring amplitudes match.[^raw]
- **Sample and precision:** Selecting 275 halos at $z = 0.67$ from Magneticum box2b-hr ($640^3\,h^{-3}\,\mathrm{Mpc}^3$, $2 \times 2880^3$ particles) with mean $M_{500} = 1.69 \times 10^{14}\,h^{-1}\,M_{\odot}$ and median $M_{500} = 1.45 \times 10^{14}\,h^{-1}\,M_{\odot}$, projected along three orthogonal axes to yield 825 targets, constrains the normalization of the mass bias distribution to better than 1%.[^raw]
- **Centered vs. miscentered radial models:** Fitting centered versus azimuthally symmetric miscentered NFW models produces no significant differences in the shape of the mass bias distribution, affecting only its normalization.[^raw]
- **Non-log-normality of mass bias:** Neither normal nor log-normal probability distributions reliably describe the WL mass bias distribution across general radial fitting ranges in the presence of miscentring, as quantified by the Wasserstein 1-distance; however, excising a sufficiently large central region ($r_{\min}$) reduces both the deviation from log-normality and the discrepancy between random and ICM-correlated miscentring.[^raw]
- **Mass dependence:** No significant mass dependence in the WL mass bias is detected within the limited mass range of the Magneticum sample, leaving the bias distribution shape stable to sub-percent precision in the simulation setup.[^raw]
- **Implications for survey cosmology:** For typical inner fitting radii of $r_{\min} \approx 0.3$--$0.7\,\mathrm{Mpc}$, ignoring ICM-shear alignment can bias miscentring-corrected WL masses high by several percent, potentially affecting scaling relations and $\sigma_8$ tensions (such as between Planck and SPT).[^raw]

## Key Equations & Formalism

- **Lensing distortion matrix:**
  $$\mathbf{A}(\boldsymbol{\theta}) = \begin{bmatrix} 1 - \kappa(\boldsymbol{\theta}) - \gamma_1(\boldsymbol{\theta}) & -\gamma_2(\boldsymbol{\theta}) \\ -\gamma_2(\boldsymbol{\theta}) & 1 - \kappa(\boldsymbol{\theta}) + \gamma_1(\boldsymbol{\theta}) \end{bmatrix}$$
  where $\kappa(\boldsymbol{\theta}) = \Sigma(\boldsymbol{\theta}) / \Sigma_{\mathrm{crit}}$ is the convergence and $\gamma = \gamma_1 + \mathrm{i}\gamma_2$ is the complex shear.[^raw]

- **Critical surface mass density and lensing efficiency:**
  $$\frac{1}{\Sigma_{\mathrm{crit}}} = \frac{4 \pi G}{c^2} D_{\mathrm{l}} \beta, \qquad \beta = \frac{D_{\mathrm{ls}}}{D_{\mathrm{s}}} H(z_{\mathrm{s}} - z_{\mathrm{l}})$$
  where $D_{\mathrm{l}}$, $D_{\mathrm{s}}$, and $D_{\mathrm{ls}}$ are angular diameter distances and $H$ is the Heaviside step function.[^raw]

- **Reduced shear and tangential shear profile:**
  $$g = \frac{\gamma}{1 - \kappa}, \qquad \gamma_{\mathrm{t}}(r) = \bar{\kappa}(<r) - \bar{\kappa}(r) = \frac{\overline{\Sigma}(<r) - \overline{\Sigma}(r)}{\Sigma_{\mathrm{crit}}}$$
  where $g$ is estimated from ensemble-averaged source ellipticities $\langle \epsilon \rangle = g$ and $\gamma_{\mathrm{t}}(r)$ is the azimuthally averaged tangential shear at projected radius $r$.[^raw]

- **Broad SZE miscentring distribution (`SZ-R`):**
  $$p(r_{\mathrm{mis}}) = \frac{r_{\mathrm{mis}}}{\sigma_R^2} \exp\left(\frac{-r_{\mathrm{mis}}^2}{2 \sigma_R^2}\right) \frac{G_0}{1 + \left(\frac{r_{\mathrm{mis}}}{t}\right)^2}$$
  modeling a Rayleigh distribution coupled with a first-order Butterworth low-pass filter, with $\sigma_R = 23''$, $t = 46''$, and normalization constant $G_0$, added to the narrow SZE peak distribution (`SZ-0`) to approximate the reference distribution (`SZ-ref`).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Halo mass within $r_{500}$ | $h^{-1}\,M_{\odot}$ ($\Delta = 500$ wrt $\rho_{\mathrm{crit}}$, $h=0.703$) |
| $r_{500}$ | Cluster radius enclosing mean density $500\,\rho_{\mathrm{crit}}(z)$ | physical Mpc |
| $r_{\mathrm{mis}}$ | Projected sky-plane offset between measured center and potential minimum | arcsec or physical Mpc |
| $\kappa(\boldsymbol{\theta})$ | Lensing convergence, $\Sigma(\boldsymbol{\theta})/\Sigma_{\mathrm{crit}}$ | dimensionless |
| $\gamma = \gamma_1 + \mathrm{i}\gamma_2$ | Complex gravitational shear | dimensionless |
| $g = g_1 + \mathrm{i}g_2$ | Complex reduced shear, $\gamma / (1 - \kappa)$ | dimensionless |
| $\gamma_{\mathrm{t}}(r)$ | Azimuthally averaged tangential shear at radius $r$ | dimensionless |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density | $M_{\odot}\,\mathrm{Mpc}^{-2}$ |
| $\beta$ | Lensing efficiency, $(D_{\mathrm{ls}}/D_{\mathrm{s}})H(z_{\mathrm{s}}-z_{\mathrm{l}})$ | dimensionless (fixed to $0.3$) |
| $r_{\min}, r_{\max}$ | Inner and outer radial bounds for shear profile fitting | physical Mpc ($r_{\max} \le 2.2\,\mathrm{Mpc}$) |
| $\sigma_R, t$ | Rayleigh scale and Butterworth cutoff of `SZ-R` miscentring kernel | arcsec ($\sigma_R = 23''$, $t = 46''$) |

## Data, Mocks & Tools Used

- [Magneticum Pathfinder Simulation](../entities/magneticum.md) — Source of 275 massive halos at $z = 0.67$ from `box2b-hr` ($640^3\,h^{-3}\,\mathrm{Mpc}^3$), projected along three orthogonal axes ($825$ targets) to generate $512 \times 512$ pixel maps of projected mass density, thermal/kinematic SZE Compton-$Y$, and X-ray bolometric luminosity over $8\,r_{500}$ and $30\,\mathrm{Mpc}$ depth.[^raw]
- **g3read** (`entities/g3read`, candidate) — Software used to derive lensing convergence ($\kappa$) and reduced shear ($g_1, g_2$) maps from Magneticum projected mass images.[^raw]

## Entities Mentioned

- [Magneticum Pathfinder Simulation](../entities/magneticum.md) — Primary hydrodynamic simulation suite used for lensing, SZE, and X-ray mock maps and reference miscentring distributions (`SZ-ref`, `X-ref`).
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Referenced for SZE cluster selection methodology and $\sigma_8$ cosmological constraints.
- [Planck](../entities/planck.md) — Referenced for CMB cosmological constraints ($\sigma_8$) compared against SPT cluster lensing results.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as an upcoming survey requiring $\sim 1\%$ absolute WL mass calibration accuracy.
- [Euclid](../entities/euclid.md) — Cited alongside LSST as an upcoming survey targeting $\sim 1\%$ WL mass calibration systematics.
- **g3read** (`entities/g3read`, candidate) — Publicly available code used to compute lensing maps from simulation projections.

## Concepts Covered

- [Cluster Miscentring](../concepts/miscentering.md) — Central focus: compares ICM-derived center proxies (SZE and X-ray) against randomized miscentring distributions around the gravitational potential minimum.
- [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) — Uses tangential reduced shear profiles around centered and miscentered NFW models to measure cluster mass bias.
- [Mass-Observable Scaling Relations](../concepts/mass-richness-relation.md) — Discusses how over-estimated WL mass biases propagate into calibrated mass-observable relations.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Connects WL mass calibration accuracy to dark energy and $\sigma_8$ constraints in large-scale surveys.
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — Accounts for correlated LSS within $30\,\mathrm{Mpc}$ projections and discusses halo-filament alignment.
- [Halo Model](../concepts/halo-model.md) — Limits radial fits to $r_{\max} \le 2.2\,\mathrm{Mpc}$ so the two-halo term remains negligible.
- [S_8 / sigma_8 Tension](../concepts/s8-tension.md) — Notes that correcting for ICM-shear alignment would increase the $\sigma_8$ discrepancy between Planck and SPT.
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Evaluates SZE and X-ray center proxies in optical/lensing mass calibration.

## Limitations & Caveats

- Results are derived from a single redshift slice ($z = 0.67$) of a single hydrodynamic simulation (Magneticum `box2b-hr`) without a realistic cluster mass selection function, and may vary with redshift, mass, and simulation physics.[^raw]
- The reference miscentring distributions (`SZ-ref`, `X-ref`) are themselves uncertain, and a broad X-ray miscentring distribution was not tested because the narrow X-ray distribution already exceeded `X-ref` at small radii.[^raw]
- The analysis uses noiseless radial profiles of reduced shear with a uniform background galaxy distribution and fixed lensing efficiency $\beta = 0.3$; while valid under a log-normal bias model, noise independence is not guaranteed for non-log-normal distributions.[^raw]
- The NFW concentration parameter is tied to mass via a fixed concentration-mass relation rather than marginalized over.[^raw]
- The outer fitting radius $r_{\max} \le 2.2\,\mathrm{Mpc}$ is relatively small compared to some ground- and space-based surveys, limiting exploration of larger-scale outskirts.[^raw]

## Key Figures

- `geom.pdf` — Schematic geometry of cluster miscentring offsets.[^raw]
- `g_avg_differentrmis.pdf` — Azimuthally averaged reduced shear profiles for different miscentring radii $r_{\mathrm{mis}}$.[^raw]
- `integrated.sz.x.distr.linscale.pdf` — Cumulative SZE and X-ray miscentring distributions on a linear scale.[^raw]
- `integrated.sz.x.distr.logscale.pdf` — Cumulative SZE and X-ray miscentring distributions on a logarithmic scale.[^raw]
- `massbias_histos_SZ_narrowmiscentr_defaultsetup.pdf` — Mass bias histograms for the narrow SZE miscentring setup (`SZ-0`).[^raw]
- `massbias_histos_SZ_broadmiscentr_defaultsetup.pdf` — Mass bias histograms for the broad SZE miscentring setup (`SZ-0` + `SZ-R`).[^raw]
- `massbias_histos_X_narrowmiscentr_defaultsetup.pdf` — Mass bias histograms for the narrow X-ray miscentring setup.[^raw]
- `massdep_noRayleigh_c_m_fit_SZ_0-C-Cr.pdf` — Mass dependence test of WL mass bias for SZE centers without the `SZ-R` Rayleigh kernel.[^raw]
- `massdep_noRayleigh_c_m_fit_X_0-CXP-CXPr.pdf` — Mass dependence test of WL mass bias for X-ray centers.[^raw]
- `musigma_sz1_varyingrminrmax.pdf` — Mean and dispersion ($\mu, \sigma$) of the mass bias distribution across varying $r_{\min}$ and $r_{\max}$ for narrow SZE centers.[^raw]
- `musigma_sz1r_varyingrminrmax.pdf` — Mean and dispersion ($\mu, \sigma$) of the mass bias distribution across varying $r_{\min}$ and $r_{\max}$ for broad SZE centers.[^raw]
- `tau_varyingrminrmax.pdf` — Comparison metric ($\tau$) across varying radial fitting ranges $r_{\min}$ and $r_{\max}$.[^raw]
- `wasserst_sz1_varyingrminrmax.pdf` — Wasserstein 1-distance to normal/log-normal distributions across varying $r_{\min}$ and $r_{\max}$ for narrow SZE centers.[^raw]
- `wasserst_sz1r_varyingrminrmax.pdf` — Wasserstein 1-distance to normal/log-normal distributions across varying $r_{\min}$ and $r_{\max}$ for broad SZE centers.[^raw]

[^raw]: Martin W. Sommer (2024). "Weak lensing mass bias and the alignment of center proxies." 2024MNRAS.532.3359S.
