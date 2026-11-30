---
type: Source
title: "A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation"
description: "Re-examines galactic conformity out to >4 Mpc using a volume-limited SDSS DR7 spectroscopic sample (0.017 < z < 0.03) and compares the mass- and scale-dependent trends with Guo et al. (2011) semi-analytic models."
tags: ["galaxy-evolution", "galactic-conformity", "semi-analytic-models"]
aliases: ["2013MNRAS.430.1447K", "1209.3306"]
bibcode: "2013MNRAS.430.1447K"
arxiv: "1209.3306"
doi: "10.48550/arXiv.1209.3306"
year: 2013
first_author: "Kauffmann, Guinevere"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.430.1447K"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.430.1447K"
    title: "A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation"
    author: "human:kauffmann"
    last_modified: "2013-01-01T00:00:00Z"
---

# Kauffmann (2013): A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation

## Summary
This paper investigates "galactic conformity"—the correlation between the star formation activity and cold gas content of central galaxies and those of their surrounding neighbours—using a volume-limited spectroscopic sample from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 7 (`0.017 < z < 0.03`, $\log M_* > 9.25$).[^raw] By restricting the analysis to nearby galaxies with spectroscopic redshifts rather than relying on photometric background subtraction, the authors trace the full distribution function of specific star formation rates ($\mathrm{SFR}/M_*$) and pseudo $\mathrm{H\,\textsc{i}}$ gas fractions out to projected separations of $4\text{–}5\ \mathrm{Mpc}$ across two orders of magnitude in central stellar mass ($5\times 10^9\ M_\odot$ to $3\times 10^{11}\ M_\odot$).[^raw]

The observations reveal a sharp mass-dependent dichotomy in both the physical scale and the star-formation regime of galactic conformity.[^raw] Around low-mass central galaxies ($M_* < 10^{10}\ M_\odot$), conformity is present only when the central has lower-than-average star formation rate or gas content, and the suppression of neighbour $\mathrm{SFR}/M_*$ extends beyond $4\ \mathrm{Mpc}$—well outside the host dark matter halo's virial radius.[^raw] In contrast, around high-mass central galaxies, conformity operates in the gas-rich, strongly star-forming regime and is confined within $1\text{–}2\ \mathrm{Mpc}$, comparable to the virial radius of the host halo.[^raw]

Comparing these measurements against mock catalogues from the **Guo et al. (2011) Semi-Analytic Model** (`entities/guo-2011-sam`, candidate) built on the [Millennium](../entities/millennium.md)-II simulation, the authors find that the models produce much weaker conformity effects than observed.[^raw] In the simulation, apparent large-scale conformity arises primarily from gas-poor satellites misclassified as centrals and only perturbs the low-$\mathrm{SFR}/M_*$ tail of distant neighbours while leaving the median unchanged, in contradiction with the SDSS data.[^raw] The authors propose IGM "pre-heating" at earlier epochs to explain coordinated large-scale quenching around low-mass centrals, and ongoing gas accretion in recently assembled massive halos to explain small-scale conformity around gas-rich massive centrals.[^raw]

## Key Claims & Measurements
- **Sample and central selection:** Selecting $\log M_* > 9.25$ and $0.017 < z < 0.03$ from the NYU-VAGC DR72 parent catalogue yields $11{,}673$ galaxies complete down to $M_* = 2\times 10^9\ M_\odot$ regardless of colour.[^raw] Requiring no neighbour with stellar mass $> M_*/2$ within $R_{\mathrm{proj}} < 500\ \mathrm{kpc}$ and $|\Delta v| < 500\ \mathrm{km\,s^{-1}}$ classifies $4{,}636$ of $7{,}712$ galaxies ($60\%$) with $M_* > 5\times 10^9\ M_\odot$ as centrals.[^raw]
- **Cosmology assumed:** Spatially flat $\Lambda$CDM with $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, and $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$.[^raw]
- **Mass range of conformity:** Conformity between centrals and neighbours spans the full central stellar mass range explored, $5\times 10^9\ M_\odot$ to $3\times 10^{11}\ M_\odot$.[^raw]
- **Low-mass central regime:** For central galaxies with $M_* < 10^{10}\ M_\odot$ (and $\sim 10^{10}\ M_\odot$, e.g., $10.0 < \log M_* < 10.5$), conformity is seen only when centrals have below-median $\mathrm{SFR}/M_*$ or gas fraction; the median neighbour $\mathrm{SFR}/M_*$ for the second quartile does not converge to the gas-rich curves until $R_{\mathrm{proj}} = 3\ \mathrm{Mpc}$, and the lowest-quartile ($0\text{–}25\%$) curve remains depressed beyond $R_{\mathrm{proj}} = 4\ \mathrm{Mpc}$.[^raw]
- **High-mass central regime:** For massive central galaxies, conformity applies in the high gas-fraction / high $\mathrm{SFR}/M_*$ regime and is confined to projected separations $< 1\text{–}2\ \mathrm{Mpc}$, comparable to the dark matter halo virial radius.[^raw]
- **Strongest tracer correlations:** Conformity is strongest when central galaxies are ordered by global $\mathrm{H\,\textsc{i}}$ deficiency and total $\mathrm{SFR}/M_*$ (rather than fibre $\mathrm{SFR}/M_*$), and correlated with central fibre $\mathrm{SFR}/M_*$ (within the $3\ \mathrm{arcsec}$ fibre, corresponding to $1.37\ \mathrm{kpc}$ at the median redshift) in neighbours with $M_* \lesssim \text{a few}\times 10^{10}\ M_\odot$ and $\mu_* \in [10^8, 10^9]\ M_\odot\,\mathrm{kpc}^{-2}$.[^raw]
- **No stellar-mass conformity:** Neither the SDSS DR7 data nor the Guo et al. (2011) models show conformity between central gas fraction and the stellar masses of neighbouring galaxies as a function of $R_{\mathrm{proj}}$.[^raw]
- **Mock satellite contamination:** In the $z=0$ Millennium-II output ($13{,}830$ galaxies with $M_* > 2\times 10^9\ M_\odot$), the true satellite fraction $F(\mathrm{sat})$ drops from $0.55$ at $M_* = 3\times 10^9\ M_\odot$ to $\sim 0.25$ at $M_* = 3\times 10^{11}\ M_\odot$; applying the isolation cut reduces $F(\mathrm{sat})$ by a factor of $2\text{–}5$ at low mass and keeps satellite contamination below $30\%$ across all stellar masses and gas fractions.[^raw]
- **Model discrepancy:** In Guo et al. (2011), misclassified gas-poor satellites only affect the low-end tail of the neighbour $\mathrm{SFR}/M_*$ distribution at large distances, leaving the median and upper percentiles nearly unchanged, in contrast to the smooth shift in median $\mathrm{SFR}/M_*$ observed in SDSS.[^raw]

## Key Equations & Formalism
- **Pseudo $\mathrm{H\,\textsc{i}}$ gas mass fraction estimator** (calibrated by Li et al. 2012 on GASS):
  $$\log(M_{\mathrm{HI}}/M_*) = -0.325\log\mu_* - 0.237(NUV - r) - 0.354\log M_* - 0.513\Delta_{g-i} + 6.504$$
  where $M_*$ is stellar mass, $\mu_*$ is surface stellar mass density, $NUV - r$ is the Galactic-extinction-corrected global near-UV-to-$r$ colour, and $\Delta_{g-i}$ is the $g-i$ colour gradient between the outer ($R_{50}\text{–}R_{90}$) and inner ($< R_{50}$) galaxy regions.[^raw]
- **Surface stellar mass density:**
  $$\log\mu_* = \log M_* - \log(2\pi R_{50}^2)$$
  where $R_{50}$ is the radius (in $\mathrm{kpc}$) enclosing half the total $z$-band Petrosian flux.[^raw]
- **NUV-to-$r$ Galactic extinction correction** (Wyder et al. 2007):
  $$A_{NUV-r} = 1.9807 A_r$$
  where $A_r$ is the $r$-band extinction from the Schlegel, Finkbeiner & Davis (1998) dust maps.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $\mu_*$ | Surface stellar mass density, $M_*/(2\pi R_{50}^2)$ | $M_\odot\,\mathrm{kpc}^{-2}$ |
| $R_{50}$ | Radius enclosing 50% of total $z$-band Petrosian flux | $\mathrm{kpc}$ |
| $R_{90}$ | Radius enclosing 90% of total $z$-band Petrosian flux | $\mathrm{kpc}$ |
| $\log(M_{\mathrm{HI}}/M_*)$ | Pseudo $\mathrm{H\,\textsc{i}}$ gas mass fraction, denoted $\mathrm{GS}(M_*)$ | dimensionless (dex) |
| $NUV - r$ | Extinction-corrected global near-UV minus $r$-band colour | $\mathrm{mag}$ |
| $\Delta_{g-i}$ | Outer ($R_{50}\text{–}R_{90}$) minus inner ($< R_{50}$) $g-i$ colour gradient | $\mathrm{mag}$ |
| $\mathrm{SFR}/M_*$ | Specific star formation rate (3 arcsec fibre or total) | $\mathrm{yr}^{-1}$ |
| $R_{\mathrm{proj}}$ | Projected physical separation from the central galaxy | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $F(\mathrm{sat})$ | Fraction of galaxies that are true satellites | dimensionless |
| $V_{\mathrm{vir}}$ | Dark matter halo circular velocity at the virial radius | $\mathrm{km\,s^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 spectroscopic and photometric galaxy sample ($0.017 < z < 0.03$) providing stellar masses, structural parameters ($R_{50}$, $R_{90}$, $\Delta_{g-i}$), and MPA-JHU fibre/total $\mathrm{SFR}/M_*$.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — dr72 parent catalogue ($r < 17.6$, $-24 < M_r < -16$, $0.01 < z < 0.5$) used to construct the volume-limited sample.[^raw]
- [GALEX](../entities/galex.md) — $NUV$ photometry used in the pseudo $\mathrm{H\,\textsc{i}}$ gas mass fraction estimator.[^raw]
- [Millennium](../entities/millennium.md) — Millennium-II (MSII; $137\ \mathrm{Mpc}$ box, $2160^3$ particles of mass $9.45\times 10^6\ M_\odot$) $z=0$ halo/subhalo merger trees.[^raw]
- **Guo et al. (2011) Semi-Analytic Model** (`entities/guo-2011-sam`, candidate) — Munich semi-analytic galaxy formation model run on MSII ($13{,}830$ galaxies with $M_* > 2\times 10^9\ M_\odot$).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR7).[^raw]
- [GALEX](../entities/galex.md) — UV imaging survey providing $NUV$ magnitudes and GASS $\mathrm{H\,\textsc{i}}$ calibration context.[^raw]
- [Millennium](../entities/millennium.md) — Underlying $N$-body simulation (Millennium-II) for the semi-analytic mock catalogue.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — Value-added galaxy catalogue used for parent sample selection.[^raw]
- **Guo et al. (2011) Semi-Analytic Model** (`entities/guo-2011-sam`, candidate) — Semi-analytic model tested against SDSS conformity.[^raw]
- **HETDEX** (`entities/hetdex`, candidate) — Future emission-line-selected BAO survey potentially affected by large-scale conformity.[^raw]
- **BigBOSS** (`entities/bigboss`, candidate) — Future emission-line-selected BAO survey potentially affected by large-scale conformity.[^raw]

## Concepts Covered
- **Galactic Conformity** (`concepts/galactic-conformity`, candidate) — Core phenomenon studied across central mass, projected scale, and star-formation/gas tracers.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Suppression of star formation in low-mass centrals and their distant neighbours out to $> 4\ \mathrm{Mpc}$.[^raw]
- **IGM Pre-heating** (`concepts/igm-preheating`, candidate) — Proposed early-epoch heating of intergalactic gas to explain $> 4\ \mathrm{Mpc}$ conformity around low-mass gas-poor centrals.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Satellite gas-removal mechanism discussed in semi-analytic models and ejected-satellite scenarios.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova winds, AGN/black-hole winds, and radio-mode feedback regulating gas cooling and re-incorporation.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Standard halo-mass-only clustering framework challenged by large-scale conformity in emission-line-selected samples.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Cosmological clustering experiments (HETDEX, BigBOSS) that may experience systematic bias from emission-line conformity.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Benchmark well-reproduced by the Guo et al. (2011) model, unlike star-formation conformity.[^raw]

## Limitations & Caveats
- Restricting to a nearby spectroscopic volume-limited sample ($0.017 < z < 0.03$) reduces the number of primary galaxies by a large factor compared to photometric satellite studies.[^raw]
- The isolation criterion (no neighbour $> M_*/2$ within $500\ \mathrm{kpc}$) induces an artificial discontinuity in neighbour $\mathrm{SFR}/M_*$ at $R_{\mathrm{proj}} = 500\ \mathrm{kpc}$ and leaves up to $<30\%$ true satellite contamination according to Millennium-II mocks.[^raw]
- The $3\ \mathrm{arcsec}$ SDSS fibre probes only the central $1.37\ \mathrm{kpc}$ at the median redshift, whereas the pseudo $\mathrm{H\,\textsc{i}}$ estimator is calibrated empirically and sensitive to outer-disk stellar populations.[^raw]
- The proposed IGM pre-heating mechanism for large-scale low-mass conformity has not yet been verified with hydrodynamical simulations.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Kauffmann, Guinevere (2013). "A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation." 2013MNRAS.430.1447K.
