---
type: Source
title: "The Remarkable Similarity of Massive Galaxy Clusters from z ∼ 0 to z ∼ 1.9"
description: "Chandra X-ray surface brightness analysis of 8 SPT-SZ clusters at 1.2 < z < 1.9 combined with 139 lower-redshift clusters reveals self-similar outer ICM density evolution, unevolving cool cores, and constant disturbed fractions over ~10 Gyr."
tags: ["cluster-cosmology", "intracluster-medium", "xray-observations"]
aliases: ["2017ApJ...843...28M", "1702.05094"]
bibcode: "2017ApJ...843...28M"
arxiv: "1702.05094"
doi: "10.3847/1538-4357/aa7740"
year: 2017
first_author: "McDonald, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017ApJ...843...28M"
sources:
  - id: "raw"
    resource: "../../raw/2017ApJ...843...28M"
    title: "The Remarkable Similarity of Massive Galaxy Clusters from z ∼ 0 to z ∼ 1.9"
    author: "human:mcdonald"
    last_modified: "2017-01-01T00:00:00Z"
---

# McDonald (2017): The Remarkable Similarity of Massive Galaxy Clusters from z ∼ 0 to z ∼ 1.9

## Summary

This paper presents a [Chandra X-ray Observatory](../entities/chandra.md) survey of the 8 most massive galaxy clusters at $z > 1.2$ ($1.2 < z < 1.9$, $2 \times 10^{14} < M_{500} < 4 \times 10^{14}\,M_{\odot}$) selected from the 2500 $\mathrm{deg}^2$ [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey, termed the SPT-Hi$z$ sample.[^raw] These observations are combined with previously published *Chandra* samples of 49 X-ray-selected clusters at $0 < z < 0.1$ (from which 27 clusters with $M_{500} > 4 \times 10^{14}\,M_{\odot}$ are used as a descendant-matched low-$z$ baseline) and 90 SPT-SZ-selected clusters (SPT-XVP) at $0.25 < z < 1.2$ to trace the evolution of the intracluster medium (ICM) over the past $\sim 10\,\mathrm{Gyr}$.[^raw] Using uniform-depth X-ray surface brightness imaging ($\sim 1500\text{--}2000$ counts per cluster), the authors deproject 3D electron density profiles and measure azimuthal photon asymmetry ($a_{\mathrm{phot}}$) across the full redshift baseline.[^raw]

The study finds that the outer ICM ($r > 0.2\,R_{500}$) evolves self-similarly as $n_e \propto E(z)^2$ from $z \sim 0$ to $z \sim 1.9$, whereas cluster centers ($r \lesssim 0.01\,R_{500}$) show no significant density evolution ($n_e \propto E(z)^{0.1 \pm 0.5}$).[^raw] Isolating cool-core clusters reveals an over-density profile whose central density, radial extent ($\sim 100\text{--}200\,\mathrm{kpc}$), and integrated mass remain constant from $z = 0$ to $z = 1.2$, explaining previously reported X-ray "cuspiness" evolution as a fixed cool core embedded within a self-similarly growing cluster.[^raw] Furthermore, the fraction of morphologically disturbed clusters shows no measurable redshift evolution, which reconciles with the rising major-merger rate from cosmological simulations if the post-merger relaxation time scales with the cluster crossing time ($\tau_{\mathrm{cr}} \propto H(z)^{-1}$).[^raw]

## Key Claims & Measurements

- **High-$z$ Sample Properties:** The 8 SPT-Hi$z$ clusters span $1.258 \le z \le 1.85$, $2.01_{-0.31}^{+1.54} \times 10^{14}\,M_{\odot} \le M_{500} \le 3.90_{-0.40}^{+0.57} \times 10^{14}\,M_{\odot}$, and $0.49 \le R_{500} \le 0.69\,\mathrm{Mpc}$, each observed to a target depth of $\sim 1500$ *Chandra* X-ray counts.[^raw]
- **Self-Similar Outer ICM:** At $r > 0.2\,R_{500}$, the ICM electron density profile scales self-similarly as $n_e \propto E(z)^2$ across $0 < z < 1.9$.[^raw]
- **Unevolving Cluster Cores:** At $r \lesssim 0.01\,R_{500}$, the central electron density exhibits no significant redshift evolution, scaling as $n_{e, 0.01 R_{500}} \propto E(z)^{0.1 \pm 0.5}$.[^raw]
- **Frozen Cool Cores:** The average cool-core over-density profile is constant in central density, physical radial extent ($\sim 100\text{--}200\,\mathrm{kpc}$), and total integrated mass from $z = 0$ to $z = 1.2$, with only a $\sim 2\sigma$ hint of evolution at $z > 1.2$ based on 4 cool-core systems.[^raw]
- **Morphological Demographics at $z > 1.2$:** The SPT-Hi$z$ sample populates all four quadrants of the $a_{\mathrm{phot}}\text{--}n_{e,0}$ plane (relaxed cool cores, disturbed cool cores, relaxed non-cool cores, and disturbed non-cool cores), including one of the 10 strongest cool cores in the combined SPT sample at $z \sim 1.5$ and two highly disturbed systems.[^raw]
- **Constant Disturbed Fraction & Relaxation Timescale:** Assuming a constant post-merger relaxation time with the halo major-merger rate ($M_1/M_2 > 0.3$, increasing from $\sim 0.07\,\mathrm{Gyr}^{-1}$ at $z \sim 0$ to $0.2\,\mathrm{Gyr}^{-1}$ at $z \sim 1$) is ruled out at $>97\%$ confidence; scaling the relaxation time with the crossing time ($\propto H(z)^{-1}$, a factor of $\sim 2$ shorter at $z \sim 1$ than $z \sim 0$) reproduces the observed flat disturbed fraction.[^raw]

## Key Equations & Formalism

- **Cluster Mass and Radius Definition** (assuming $\Lambda$CDM with $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_M = 0.3$, $\Omega_{\Lambda} = 0.7$):
  $$M_{500} \equiv \frac{4\pi}{3} 500 \rho_{\mathrm{crit}}(z) R_{500}^3$$
  where $\rho_{\mathrm{crit}}(z)$ is the critical density of the Universe at redshift $z$, and $M_{500}$ and $R_{500}$ are refined iteratively via the $M_{\mathrm{gas}}\text{--}M_{500}$ relation.[^raw]

- **Radial Annuli for Surface Brightness Extraction** (0.7–2.0 keV):
  $$r_{\mathrm{out}, i} = (a + b i + c i^2 + d i^3) R_{500}, \qquad i = 1 \dots 20$$
  where $(a, b, c, d) = (13.779, -8.8148, 7.2829, -0.15633) \times 10^{-3}$, ensuring the innermost bin exceeds 1 ACIS-I pixel in radius at all redshifts.[^raw]

- **Modified Beta Model for 3D Gas Density Deprojection:**
  $$n_e n_p = n_0^2 \frac{(r/r_c)^{-\alpha}}{(1 + r^2/r_c^2)^{3\beta - \alpha/2}} \frac{1}{(1 + r^3/r_s^3)^{\epsilon/3}}$$
  where $n_e$ and $n_p$ are the electron and proton densities, $n_0$ is the density normalization, $r_c$ and $r_s$ are the core and extended scaling radii, and $\alpha, \beta, \epsilon$ are profile shape parameters; gas mass density is obtained via $\rho_g = m_p n_e A / Z$ with $A = 1.397$ and $Z = 1.199$ for $0.3\,Z_{\odot}$ plasma.[^raw]

- **Crossing Time Scaling for Post-Merger Relaxation:**
  $$\tau_{\mathrm{cr}} \propto \frac{R}{\sigma} \propto H(z)^{-1}$$
  where $R$ is cluster radius, $\sigma$ is velocity dispersion, and $H(z)$ is the Hubble parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $M_{500}$ | Total mass within $R_{500}$ | $M_{\odot}$ (overdensity $500\,\rho_{\mathrm{crit}}(z)$) |
| $R_{500}$ | Radius enclosing $500\,\rho_{\mathrm{crit}}(z)$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the Universe at $z$ | $\mathrm{g\,cm^{-3}}$ |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $H(z)$ | Hubble parameter at redshift $z$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $n_e, n_p$ | Electron and proton number densities | $\mathrm{cm^{-3}}$ |
| $n_{e,0}$ | Central electron number density | $10^{-2}\,\mathrm{cm^{-3}}$ |
| $\rho_g$ | Three-dimensional ICM gas mass density | $\mathrm{g\,cm^{-3}}$ |
| $M_{\mathrm{gas}}$ | Integrated ICM gas mass within $R_{500}$ | $M_{\odot}$ |
| $kT_{500}$ | Characteristic ICM temperature | $\mathrm{keV}$ |
| $a_{\mathrm{phot}}$ | X-ray azimuthal photon asymmetry statistic | dimensionless |
| $\tau_{\mathrm{cr}}$ | Cluster dynamical crossing time | $\mathrm{Gyr}$ |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I X-ray imaging for the 8 SPT-Hi$z$ clusters (Cycle 16 Large Program), 90 SPT-XVP clusters, and 49 low-$z$ comparison clusters.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 2500 $\mathrm{deg}^2$ SZ survey providing the mass-complete SPT-Hi$z$ ($z > 1.2$) and SPT-XVP ($0.25 < z < 1.2$) cluster samples.[^raw]
- [CIAO](../entities/ciao.md) — v4.7 with CALDB v4.7.1 used for *Chandra* flare filtering, blank-sky background scaling, and wavelet point-source masking.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFC3-UVIS and WFC3-IR imaging used to measure the red-sequence photometric redshift ($z = 1.85$) of SPT-CLJ0459-4947.[^raw]
- [Spitzer](../entities/spitzer.md) — Infrared photometry providing an independent redshift constraint ($z > 1.5$) for SPT-CLJ0459-4947.[^raw]
- [REXCESS](../entities/rexcess.md) — Literature X-ray-selected sample used to benchmark the low-$z$ merging cluster fraction ($39 \pm 12\%$).[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for all three redshift samples.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ survey from which the intermediate- and high-$z$ cluster samples are drawn.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction software suite.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Optical/NIR follow-up for SPT-CLJ0459-4947.[^raw]
- [Spitzer](../entities/spitzer.md) — Infrared follow-up for SPT-CLJ0459-4947.[^raw]
- [REXCESS](../entities/rexcess.md) — Low-$z$ X-ray cluster morphology comparison sample.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Next-generation SZ survey cited for future high-$z$ cluster studies.[^raw]
- [ACT](../entities/act.md) — Referenced via Advanced ACT-Pol for future SZ cluster surveys.[^raw]
- [WFIRST](../entities/wfirst.md) — Future infrared survey cited for high-$z$ cluster synergy.[^raw]
- [Euclid](../entities/euclid.md) — Future infrared survey cited for high-$z$ cluster synergy.[^raw]

## Concepts Covered

- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Redshift- and dynamical-state-independent cluster selection method enabling mass-complete sampling to $z \sim 1.9$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Self-similar evolution of massive halos and their ICM across cosmic time.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Gentle, tightly self-regulated AGN feedback preserving cool-core density, size ($\sim 100\text{--}200\,\mathrm{kpc}$), and mass over $\sim 10\,\mathrm{Gyr}$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Use of $\xi\text{--}M$, $M\text{--}L_X$, and $M_{\mathrm{gas}}\text{--}M_{500}$ scaling relations for exposure targeting and mass estimation.[^raw]
- [Miscentering](../concepts/miscentering.md) — Comparison of X-ray peak centers versus large-scale 250–500 kpc centroid centers when measuring $a_{\mathrm{phot}}$ and $n_{e,0}$.[^raw]

## Limitations & Caveats

- The $z > 1.2$ sample contains only 8 clusters (with only 4 cool cores), yielding a $\sim 2\sigma$ hint of cool-core evolution at $z > 1.2$ that remains statistically limited.[^raw]
- Analysis is restricted to X-ray surface brightness quantities; detailed spectroscopic temperature and entropy profiles are deferred to future work.[^raw]
- Surface brightness deprojection assumes a universal temperature profile (normalized to $kT_{500}$) and a constant, unevolving metallicity of $0.3\,Z_{\odot}$.[^raw]
- One cluster (SPT-CLJ0459-4947) lacks optical spectroscopy and relies on photometric and X-ray redshift estimates ($z = 1.85$ with $\Delta z \sim 0.1$ uncertainty).[^raw]
- High-redshift clusters are faint and redshifted to lower energies where *Chandra* sensitivity is reduced, limiting precision without next-generation X-ray observatories.[^raw]

## Key Figures

- `Mz.eps` — Mass ($M_{500}$) versus redshift for the SPT-Hi$z$, SPT-XVP, and low-$z$ *Chandra* samples, overlaid with expected halo growth tracks demonstrating progenitor-descendant continuity.[^raw]
- `aphotfrac_centroid_pred_mantz.eps` — Observed disturbed cluster fraction versus redshift (combining this work and literature symmetry measurements) compared against simulation major-merger rate predictions assuming either a fixed relaxation time or a crossing-time ($\propto H(z)^{-1}$) relaxation scaling.[^raw]
- `aphot_ne0_peak.eps` — Photon asymmetry ($a_{\mathrm{phot}}$) versus peak electron density ($n_{e,0}$) for SPT-XVP and SPT-Hi$z$ clusters, illustrating that $z > 1.2$ systems span all four morphological quadrants.[^raw]
- `aphotfrac_centroid.eps`, `cc_growth_forpres.eps`, `cc_profiles.eps`, `images_inset.eps`, `medprof_macsis_sims.eps`, `nepeak+centroid.eps`, `rhog_wvik09_fixMz.eps`, `rhog_wvik09_nok0_6panel.eps`, `selfsim_radius.eps` — Additional figures present in the raw source directory (captions not included in the provided text excerpt).[^raw]

[^raw]: McDonald, M. (2017). "The Remarkable Similarity of Massive Galaxy Clusters from z ∼ 0 to z ∼ 1.9." 2017ApJ...843...28M.
