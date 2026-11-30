---
type: Source
title: "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology"
description: "Calibrates the halo mass function for spherical overdensity masses using the hydrodynamical and dark-matter-only Magneticum simulations, quantifying baryonic suppression and its impact on SPT, Planck, and eROSITA cluster cosmology."
tags: ["cluster-cosmology", "halo-mass-function", "baryonic-physics", "author-selection"]
author_selection: true
aliases: ["2016MNRAS.456.2361B", "1502.07357"]
bibcode: "2016MNRAS.456.2361B"
arxiv: "1502.07357"
doi: "10.1093/mnras/stv2657"
year: 2016
first_author: "Bocquet, Sebastian"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.456.2361B"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.456.2361B"
    title: "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology"
    author: "human:bocquet"
    last_modified: "2016-01-01T00:00:00Z"
---

# Bocquet (2016): Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology

## Summary

Bocquet et al. (2016) calibrate the [Halo Mass Function](../concepts/halo-mass-function.md) (HMF) using a suite of cosmological hydrodynamical (Hydro) and dark-matter-only (DMonly) simulations from the [Magneticum](../entities/magneticum.md) project, spanning box sizes from $68.1~\mathrm{Mpc}$ up to $(3818~\mathrm{Mpc})^3$.[^raw] The Hydro runs include radiative cooling, star formation, chemical enrichment, and supernova and AGN feedback, while the DMonly runs use two collisionless particle species matching the Hydro dark matter and gas particle masses to minimize initialization differences.[^raw] Haloes are identified with a friends-of-friends (FoF) finder ($b=0.16$) and spherical overdensity (SO) masses are extracted with [SUBFIND](../entities/subfind.md) for $\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, and $\Delta_{500\mathrm{c}}$, requiring $>10^4$ dark matter particles within $r_\Delta$.[^raw]

The authors find that baryonic processes globally reduce cluster masses, lowering the HMF at fixed mass by up to $\sim 15\%$ at low masses ($M \lesssim 10^{14}\,M_\odot$) and low redshifts ($z \lesssim 0.5$), whereas the effect vanishes at $z \sim 2$ and for $M_{200\mathrm{m}} \gtrsim 10^{14}\,M_\odot$.[^raw] To preserve the approximate universality of the $\Delta_{200\mathrm{m}}$ HMF when working with critical overdensity definitions ($\Delta_{500\mathrm{c}}$ and $\Delta_{200\mathrm{c}}$), they introduce an analytic mass-conversion mapping $M_{500\mathrm{c}}/M_{200\mathrm{m}}$ (and $M_{200\mathrm{c}}/M_{200\mathrm{m}}$) as a function of mass, redshift, and $\Omega_{\mathrm{m}}$ based on NFW profiles and the Duffy et al. (2008) mass-concentration relation.[^raw]

Finally, they evaluate the cosmological impact of their Hydro, DMonly, and previous literature HMFs ([Tinker et al. 2008](../sources/tinker-2008.md) and Watson et al. 2013) on idealized cluster abundance analyses mimicking [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md), [Planck Collaboration / CMB](../entities/planck.md), and [SRG/eROSITA](../entities/erosita.md).[^raw] Baryonic effects on the HMF are negligible for SPT-like and *Planck*-like samples, but neglecting them in an eROSITA-like sample underestimates $\Omega_{\mathrm{m}}$ by $\sim 0.01$, comparable to the expected statistical uncertainty.[^raw] For the *Planck*-like sample, switching from Tinker08 to the Magneticum HMF shifts $\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}$ by $\simeq +0.02$, reducing the tension between *Planck* cluster counts and CMB anisotropy constraints.[^raw]

## Key Claims & Measurements

- **Simulation volumes and halo counts:** Six [Magneticum](../entities/magneticum.md) boxes (`4/uhr` to `0/mr`) cover $L_{\mathrm{box}} = 68.1~\mathrm{Mpc}$ to $3818~\mathrm{Mpc}$, with `Box0/mr` ($2\times 4563^3$ particles, $m_{\mathrm{DM}} = 1.9\times 10^{10}\,M_\odot$) yielding $227\,400$ Hydro haloes above $M_{200\mathrm{m}} = 2.2\times 10^{14}\,M_\odot$ at $z=0$.[^raw]
- **Baryonic suppression of the HMF:** Baryonic feedback reduces halo masses and decreases the HMF at fixed mass by up to $\sim 15\%$ for $M \lesssim 10^{14}\,M_\odot$ at $z \lesssim 0.5$, vanishing at $z \sim 2$ and for $M_{200\mathrm{m}} \gtrsim 10^{14}\,M_\odot$.[^raw]
- **SPT-like sample:** Baryonic effects are negligible (identical constraints from Hydro and DMonly HMFs), and results broadly agree with [Tinker et al. 2008](../sources/tinker-2008.md), whereas the Watson et al. (2013) parametrization biases results toward $\Omega_{\mathrm{m}} \sim 0.27$ due to artificial cosmological sensitivity from parametrizing redshift evolution with $\Omega_{\mathrm{m}}(z)$.[^raw]
- ***Planck*-like sample ($639$ clusters, $65\%$ sky):** Baryonic impact is negligible, but using the Magneticum HMF instead of [Tinker et al. 2008](../sources/tinker-2008.md) shifts $\sigma_8$ and $\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}$ by $\Delta \simeq +0.02$, accounting for roughly half of the difference between *Planck* cluster and CMB anisotropy constraints.[^raw]
- **eROSITA-like sample ($\sim 1.45\times 10^5$ clusters, full sky, $M_{500\mathrm{c}} > \max(7\times 10^{13}, 2.3\,z\times 10^{14})\,M_\odot$):** Neglecting baryonic effects (using DMonly or Tinker08 instead of Hydro) biases $\Omega_{\mathrm{m}}$ low by $\Delta\Omega_{\mathrm{m}} \simeq -0.01$ and similarly underestimates $\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}$ by $\simeq -0.01$, comparable to the expected eROSITA uncertainty $\sigma(\Omega_{\mathrm{m}}) \simeq 0.012$; $\sigma_8$ constraints agree within $\Delta(\sigma_8) \simeq 0.006$.[^raw]
- **Mass-conversion accuracy:** The analytic NFW-based fit for $M_{500\mathrm{c}}/M_{200\mathrm{m}}$ reproduces the conversion at the few-percent level across $0 < z < 2$, $10^{13} < M_{500\mathrm{c}}/M_\odot < 10^{16}$, and $0.1 < \Omega_{\mathrm{m}} < 0.5$.[^raw]

## Key Equations & Formalism

- Differential comoving halo mass function:
  $$\frac{dn}{dM} = f(\sigma) \frac{\bar\rho_{\mathrm{m}}}{M} \frac{d\ln\sigma^{-1}}{dM}$$
  where $\bar\rho_{\mathrm{m}}$ is the mean matter density at $z=0$ and $f(\sigma)$ is the multiplicity function.[^raw]
- Variance of the smoothed linear matter density field:
  $$\sigma^2(M,z) \equiv \frac{1}{2\pi^2} \int P(k,z) \hat W^2(kR) k^2 dk$$
  where $P(k,z)$ is the linear matter power spectrum and $\hat W(kR)$ is the Fourier transform of the real-space top-hat filter of radius $R = (3M/4\pi\bar\rho_{\mathrm{m}})^{1/3}$.[^raw]
- Multiplicity function and its $(1+z)$ power-law redshift evolution:
  $$f(\sigma) = A\left[ \left(\frac{\sigma}{b} \right)^{-a} + 1\right] \exp \left(-\frac{c}{\sigma^2} \right)$$
  with $A(z) = A_0 (1+z)^{A_z}$, $a(z) = a_0 (1+z)^{a_z}$, $b(z) = b_0 (1+z)^{b_z}$, and $c(z) = c_0 (1+z)^{c_z}$.[^raw]
- Quasi-universal $\Delta_{500\mathrm{c}}$ HMF mapped from $\Delta_{200\mathrm{m}}$:
  $$\frac{dn}{dM_{500\mathrm{c}}} = \left(f(\sigma)\frac{\bar\rho_{\mathrm{m}}}{M_{500\mathrm{c}}}\frac{d\ln\sigma^{-1}}{dM_{500\mathrm{c}}}\right) \frac{M_{500\mathrm{c}}}{M_{200\mathrm{m}}}$$
  where $M_{500\mathrm{c}}/M_{200\mathrm{m}} \equiv \alpha(\Omega_{\mathrm{m}}, z) + \beta(\Omega_{\mathrm{m}})\ln(M_{500\mathrm{c}}/M_\odot)$ with $\beta(\Omega_{\mathrm{m}}) = -1.70\times 10^{-2} + 3.74\times 10^{-3}\,\Omega_{\mathrm{m}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200\mathrm{m}}$ | Spherical overdensity mass within $r_{200\mathrm{m}}$ ($200\bar\rho_{\mathrm{m}}(z)$) | $M_\odot$ |
| $M_{500\mathrm{c}}$ | Spherical overdensity mass within $r_{500\mathrm{c}}$ ($500\rho_{\mathrm{crit}}(z)$) | $M_\odot$ |
| $M_{200\mathrm{c}}$ | Spherical overdensity mass within $r_{200\mathrm{c}}$ ($200\rho_{\mathrm{crit}}(z)$) | $M_\odot$ |
| $\bar\rho_{\mathrm{m}}(z)$ | Mean universal matter density ($\Omega_{\mathrm{m}}(z)\rho_{\mathrm{crit}}(z)$) | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\rho_{\mathrm{crit}}(z)$ | Critical density of the Universe, $3H^2(z)/8\pi G$ | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $E(z)$ | Dimensionless Hubble parameter, $H(z)/H_0$ | dimensionless |
| $\sigma(M,z)$ | RMS linear matter density fluctuation on scale $R(M)$ | dimensionless |
| $f(\sigma)$ | Halo mass function multiplicity function | dimensionless |
| $dn/dM$ | Comoving differential halo mass function | $\mathrm{Mpc}^{-3}\,M_\odot^{-1}$ |
| $\Omega_{\mathrm{m}}$ | Present-day total matter density parameter | dimensionless |
| $\sigma_8$ | Linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $f_{\mathrm{bar}}$ | Halo baryon mass fraction | dimensionless |

## Data, Mocks & Tools Used

- [Magneticum](../entities/magneticum.md) — Hydrodynamical and dark-matter-only cosmological simulation suite (`Box4/uhr` through `Box0/mr`) used to calibrate the HMF.[^raw]
- [P-GADGET3](../entities/p-gadget3.md) — Parallel TreePM-SPH code used to run the Magneticum simulations.[^raw]
- [SUBFIND](../entities/subfind.md) — Parallel halo/subhalo finder used to compute SO masses around the deepest gravitational potential point.[^raw]
- [CLOUDY](../entities/cloudy.md) — Photo-ionization code used to pre-compute element-by-element radiative cooling rates.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Idealized SZE-selected cluster sample used to test HMF cosmological sensitivity.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Idealized SZE-selected cluster sample and CMB anisotropy reference ($\Omega_{\mathrm{m}}=0.316$, $\sigma_8=0.83$, $H_0=67.3~\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Idealized X-ray flux-selected full-sky cluster sample used to test low-mass baryonic HMF sensitivity.[^raw]

## Entities Mentioned

- [Magneticum](../entities/magneticum.md) — Primary simulation suite providing paired Hydro and DMonly boxes.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Idealized SZE cluster survey benchmark.
- [Planck Collaboration / CMB](../entities/planck.md) — Idealized SZE cluster survey benchmark and CMB $\sigma_8$–$\Omega_{\mathrm{m}}$ reference.
- [SRG/eROSITA](../entities/erosita.md) — Idealized X-ray cluster survey benchmark sensitive to low-mass baryonic effects.
- [P-GADGET3](../entities/p-gadget3.md) — Cosmological TreePM-SPH simulation code.
- [SUBFIND](../entities/subfind.md) — Spherical overdensity halo mass extraction algorithm.
- **WMAP7** (`entities/wmap7`, candidate) — Cosmological parameter baseline ($\Omega_{\mathrm{m}}=0.272$, $\Omega_{\mathrm{b}}=0.0456$, $\sigma_8=0.809$, $n_s=0.963$, $H_0=70.4~\mathrm{km\,s^{-1}\,Mpc^{-1}}$) for Magneticum initial conditions.

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Core subject: calibration of $f(\sigma)$, SO mass-definition mapping, universality, and baryonic suppression.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Idealized SPT, *Planck*, and eROSITA abundance forecasts testing HMF systematics on $(\Omega_{\mathrm{m}}, \sigma_8)$.
- [S_8 / sigma_8 Tension](../concepts/s8-tension.md) — Shift of $\Delta(\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}) \simeq +0.02$ in *Planck* clusters relative to Tinker08 toward CMB agreement.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Discussed as an omitted source of uncertainty and cosmological dependence in the idealized mass-threshold tests.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Referenced in the context of weak-lensing mass bias measurements for *Planck* clusters and $\Delta_{200\mathrm{c}}$ shear profiles.

## Limitations & Caveats

- Cosmological forecasts assume idealized survey selection functions with exact knowledge of $M_{500\mathrm{c}}$ and omit mass-observable scatter and systematic uncertainties, yielding artificially tight parameter contours and potentially removing additional cosmological dependencies.[^raw]
- Baryonic impact on the HMF depends on sub-grid astrophysics (particularly AGN feedback strength); although Magneticum reproduces observed AGN luminosity functions and cluster pressure profiles, simulated high-redshift ($z \sim 0.9$) baryon fractions appear systematically higher than observations unless $\sim 44\%$ hydrostatic-to-abundance-matching mass shifts are accounted for.[^raw]
- Only one cosmology (WMAP7) is simulated, so departures from universality across varying $\Omega_{\mathrm{m}}$, $w$, or neutrino masses are not directly calibrated from simulations.[^raw]
- Subhaloes are excluded from the main HMF (unlike [Tinker et al. 2008](../sources/tinker-2008.md), who include subhaloes in their SO finder), though this primarily affects $M_{500\mathrm{c}} \lesssim 10^{13}\,M_\odot$ below current cluster-survey thresholds.[^raw]

## Key Figures

- `fbaryon.pdf` — Baryon fraction $f_{\mathrm{bar}}$ versus halo mass for Magneticum haloes at $z=0.07$ and $z=0.9$ compared with low- and high-redshift observations.[^raw]
- `dNdM_only.pdf` — Differential halo mass function across Magneticum simulation boxes.[^raw]
- `relative_Hydro.pdf` — Relative difference between Hydro and DMonly halo mass functions showing baryonic suppression.[^raw]
- `surveys.pdf` — Idealized selection limits in mass and redshift for the SPT-like, *Planck*-like, and eROSITA-like cluster samples.[^raw]
- `Oms8_SPT_022.pdf` — Cosmological constraints in $\Omega_{\mathrm{m}}$–$\sigma_8$ space for the SPT-like sample.[^raw]
- `Oms8_SPT_027.pdf` — Cosmological constraints in $\Omega_{\mathrm{m}}$–$\sigma_8$ space for the SPT-like sample (alternate fiducial cosmology).[^raw]
- `Oms8_Planck.pdf` — Cosmological likelihood contours in $\Omega_{\mathrm{m}}$–$\sigma_8$–$\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}$ space for the *Planck*-like sample.[^raw]
- `Oms8_eROSITA.pdf` — Cosmological likelihood contours in $\Omega_{\mathrm{m}}$–$\sigma_8$–$\sigma_8(\Omega_{\mathrm{m}}/0.27)^{0.3}$ space for the eROSITA-like sample.[^raw]
- `exposed.pdf` — Diagnostic figure illustrating artificial cosmological sensitivity from HMF parametrizations.[^raw]
- `z60z80z100.pdf` — Initialization redshift comparison ($z_{\mathrm{ini}} = 60, 80, 100$) from Appendix A.[^raw]

[^raw]: Bocquet, Sebastian (2016). "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology." 2016MNRAS.456.2361B.
