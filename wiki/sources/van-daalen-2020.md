---
type: Source
title: "Exploring the effects of galaxy formation on matter clustering through a library of simulation power spectra"
description: "Presents a public library of 92 matter power spectra from OWLS, cosmo-OWLS, and BAHAMAS and introduces an empirical model predicting $z=0$ baryonic power suppression to within 1% for $k < 1\\,h\\,\\mathrm{Mpc}^{-1}$ from the mean group baryon fraction."
tags: ["cosmology", "baryonic-feedback", "matter-power-spectrum"]
aliases: ["2020MNRAS.491.2424V", "1906.00968"]
bibcode: "2020MNRAS.491.2424V"
arxiv: "1906.00968"
doi: "10.48550/arXiv.1906.00968"
year: 2020
first_author: "van Daalen, Marcel P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:17:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2020MNRAS.491.2424V"
sources:
  - id: "raw"
    resource: "../../raw/2020MNRAS.491.2424V"
    title: "Exploring the effects of galaxy formation on matter clustering through a library of simulation power spectra"
    author: "human:van-daalen"
    last_modified: "2020-01-01T00:00:00Z"
---

# van Daalen (2020): Exploring the effects of galaxy formation on matter clustering through a library of simulation power spectra

## Summary
Weak lensing surveys such as DES, LSST, Euclid, and WFIRST require theoretical predictions of the matter power spectrum accurate to better than $1\%$, yet baryonic processes—especially feedback from active galactic nuclei (AGN)—can suppress power well into the quasi-linear regime.[^raw] To expand the range of models available to emulators and baryon-marginalization schemes, this paper presents a public library of $92$ total matter and dark-matter-only (DMO) power spectra drawn from the OWLS, cosmo-OWLS, and BAHAMAS cosmological hydrodynamical simulation suites, spanning multiple $\Lambda$CDM cosmologies, neutrino masses, subgrid prescriptions, and AGN feedback strengths.[^raw]

Using this library, the author investigates how feedback strength, cosmology, neutrino mass, redshift, stellar-AGN feedback interplay, initial conditions, and cosmic variance shape the relative baryonic suppression $\Delta P / P$ and the cold dark matter back-reaction.[^raw] Notably, BAHAMAS is calibrated to the observed present-day galaxy stellar mass function (for $M_* > 10^{10}\,M_\odot$) and X-ray hot gas fractions in groups and clusters, making its fiducial runs the most realistic in the set.[^raw] The paper demonstrates that the large-scale suppression of matter power at $z=0$ is tightly governed by the mean baryon fraction of $\sim 10^{14}$ group-scale haloes, yielding an empirical model accurate to within $1\%$ for $k < 1$ that also explains quantitative discrepancies among EAGLE, Illustris, IllustrisTNG, and Horizon-AGN.[^raw]

## Key Claims & Measurements
- The public library comprises $92$ simulation power spectra (including $35$ runs with AGN feedback) from OWLS, cosmo-OWLS, and BAHAMAS, all with $z=0$ spectra and most covering $z \leq 3$.[^raw]
- Variations in cosmology between WMAP and Planck produce relative shifts of up to $30\%$ in $\Delta P / P$ on scales $1 \lesssim k \lesssim 10$, whereas $\Delta P / P$ is less sensitive to changes in total neutrino mass ($M_\nu = 0, 0.06, 0.12, 0.24, 0.48\,\mathrm{eV}$).[^raw]
- Back-reaction of baryonic redistribution onto cold dark matter causes a mild relative enhancement of dark matter power on large scales ($k \lesssim 3$), provided AGN feedback is not unrealistically strong.[^raw]
- Absent or ineffective stellar feedback in the presence of AGN feedback substantially *increases* large-scale power suppression because more cold gas remains available for supermassive black hole accretion.[^raw]
- Power suppression generally grows toward $z=0$, except on scales $0.8 \lesssim k \lesssim 8$ at $z \leq 0.5$, where suppression can slightly diminish, likely due to re-accretion of ejected gas.[^raw]
- Comparing different realizations of the $400$ (fiducial `L400N1024`) BAHAMAS box indicates that cosmic variance is negligible for the relative total matter power spectrum up to $k \approx 10$.[^raw]
- Differences in initial conditions (transfer functions, particle numbers, or single- vs. two-fluid DMO setups) between hydrodynamical and N-body runs can introduce a $\sim 1\%$ large-scale power discrepancy.[^raw]
- Across simulations with effective AGN feedback (including EAGLE, Illustris, IllustrisTNG, and Horizon-AGN), power is suppressed relative to DMO on all scales $k < 10$ with a maximum suppression $>10\%$.[^raw]
- An empirical model parameterized solely by the rescaled mean baryon fraction in $\sim 10^{14}$ galaxy groups predicts the $z=0$ baryonic power suppression to within $1\%$ for $k < 1$ (and within $0.5\%$ for $k \leq 1$ for most simulations), with the most realistic simulations having $\tilde{f}_\mathrm{bar,500c} \approx 0.59$ and $\tilde{f}_\mathrm{bar,200c} \approx 0.62$.[^raw]

## Key Equations & Formalism
- Relative baryonic effect on the total matter power spectrum:
  $$\frac{\Delta P}{P}$$
  where $\Delta P / P$ is the fractional difference between the total matter power spectrum in a hydrodynamical simulation and its matched dark-matter-only counterpart.[^raw]
- Total neutrino mass across species:
  $$M_\nu = \sum m_\nu$$
  where $m_\nu$ denotes individual neutrino masses, sampled at $0$, $0.06$, $0.12$, $0.24$, and $0.48\,\mathrm{eV}$ in the BAHAMAS suite.[^raw]
- Rescaled mean group baryon fractions entering the empirical $z=0$ power-suppression model:
  $$\tilde{f}_\mathrm{bar,500c}, \quad \tilde{f}_\mathrm{bar,200c}$$
  representing the mean baryon fraction of galaxy groups within overdensity radii $R_{500\mathrm{c}}$ and $R_{200\mathrm{c}}$ (calibrated around $\tilde{f}_\mathrm{bar,500c} \approx 0.59$ and $\tilde{f}_\mathrm{bar,200c} \approx 0.62$ in the most realistic BAHAMAS runs).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $k$ | Fourier wavenumber | comoving inverse length |
| $P$ | Matter power spectrum | comoving volume units |
| $\Delta P / P$ | Relative change in matter power spectrum due to baryons | dimensionless |
| $z$ | Redshift | dimensionless |
| $M_\nu = \sum m_\nu$ | Total mass in neutrino species | $\mathrm{eV}$ |
| $\Omega_\mathrm{m}$ | Total matter density parameter | dimensionless |
| $\Omega_\mathrm{c}$ | Cold dark matter density parameter | dimensionless |
| $M_*$ | Galaxy stellar mass | mass units ($M_* > 10^{10}$ in SMF match) |
| $\tilde{f}_\mathrm{bar,500c}$ | Rescaled mean baryon fraction in groups within $R_{500\mathrm{c}}$ | dimensionless ($\approx 0.59$ fiducial) |
| $\tilde{f}_\mathrm{bar,200c}$ | Rescaled mean baryon fraction in groups within $R_{200\mathrm{c}}$ | dimensionless ($\approx 0.62$ fiducial) |

## Data, Mocks & Tools Used
- [OWLS](../entities/owls.md) — baseline cosmological hydrodynamical simulation suite (`L100N512` fiducial) providing WMAP3 and WMAP7 runs with and without AGN/SN feedback.[^raw]
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — extension of OWLS with larger boxes ($200$ and $400$, `L400N1024` fiducial) and varied AGN heating temperatures.[^raw]
- [BAHAMAS](../entities/bahamas.md) — calibrated cosmological hydrodynamical suite (`L400N1024` fiducial) incorporating massive neutrinos, 2LPT initial conditions, and AGN/SN feedback tuned to the SMF and cluster gas fractions.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used to compute initial power spectra and transfer functions for BAHAMAS and `OWLS_AGN_WMAP7_CAMB`.[^raw]
- **N-GenIC** (`entities/n-genic`, candidate) — modified 2LPT initial-condition generator paired with CAMB in BAHAMAS.[^raw]

## Entities Mentioned
- [DES](../entities/des.md) — Stage-III weak lensing survey motivating $<1\%$ matter power spectrum accuracy.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV weak lensing survey requiring sub-percent matter power predictions.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV weak lensing mission motivating baryonic uncertainty mitigation.[^raw]
- [WFIRST](../entities/wfirst.md) — space-based weak lensing survey requiring accurate small-scale power predictions.[^raw]
- [WMAP](../entities/wmap.md) — WMAP3, WMAP5, WMAP7, and WMAP9 cosmological parameter sets used across OWLS, cosmo-OWLS, and BAHAMAS.[^raw]
- [Planck](../entities/planck.md) — Planck 2013 and Planck 2015 cosmological parameter sets (and 2018 baryon-marginalization context).[^raw]
- [EAGLE](../entities/eagle.md) — hydrodynamical simulation compared against the power-suppression library and empirical model.[^raw]
- [Illustris](../entities/illustris.md) — hydrodynamical simulation compared in the literature; exhibits unrealistically strong $k < 1$ suppression due to low group baryon fractions.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — hydrodynamical simulation compared in the literature; exhibits weaker large-scale suppression due to high group baryon fractions.[^raw]
- [Horizon-AGN](../entities/horizon-agn.md) — hydrodynamical simulation compared in the literature; exhibits weaker large-scale suppression due to high group baryon fractions.[^raw]
- [FABLE](../entities/fable.md) — simulation suite noted alongside BAHAMAS as calibrating subgrid physics to cluster gas fractions.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — core focus of the paper: quantifying how AGN and stellar feedback redistribute gas, induce dark matter back-reaction, and suppress the matter power spectrum.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak lensing observable whose cosmological parameter inference is biased if baryonic effects on $P(k)$ are neglected.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — present-day galaxy SMF ($M_* > 10^{10}$) used alongside hot gas fractions to calibrate BAHAMAS subgrid parameters.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — group- and cluster-scale gas and baryon fractions serve as the primary observational anchor for large-scale power suppression.[^raw]

## Limitations & Caveats
- No currently available simulation suite is expected to match the real Universe at the $1\%$ precision level.[^raw]
- All simulations in the released library share the same underlying AGN subgrid model, varying only parameter values and scalings.[^raw]
- The empirical baryon-fraction model is calibrated only at $z=0$ and for $k < 1$ (up to $k \leq 1$); extending it to higher redshifts and smaller scales requires modelling feedback-induced changes to internal halo density profiles.[^raw]
- Numerical resolution in the fiducial $400$ boxes primarily affects $k \gtrsim 10$ (and may play a larger role for the CDM back-reaction than for total matter), while small simulation boxes ($100$ or smaller) suffer from cosmic variance and missing large-scale modes.[^raw]
- Larger-volume runs are still required to rule out effects from large-scale modes missing across all $400$ BAHAMAS realizations.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: van Daalen, Marcel P. (2020). "Exploring the effects of galaxy formation on matter clustering through a library of simulation power spectra." 2020MNRAS.491.2424V.
