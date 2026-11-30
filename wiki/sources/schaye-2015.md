---
type: Source
title: "The EAGLE project: simulating the evolution and assembly of galaxies and their environments"
description: "Introduces the Virgo Consortium's EAGLE cosmological hydrodynamical simulation suite, calibrating thermal stellar and AGN feedback to the present-day galaxy stellar mass function and black hole–stellar mass relation to reproduce a wide range of low-redshift galaxy and IGM observables."
tags: ["simulations", "galaxy-formation", "baryonic-feedback"]
aliases: ["2015MNRAS.446..521S", "1407.7040"]
bibcode: "2015MNRAS.446..521S"
arxiv: "1407.7040"
doi: "10.48550/arXiv.1407.7040"
year: 2015
first_author: "Schaye, Joop"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.446..521S"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.446..521S"
    title: "The EAGLE project: simulating the evolution and assembly of galaxies and their environments"
    author: "human:schaye"
    last_modified: "2015-01-01T00:00:00Z"
---

# Schaye (2015): The EAGLE project: simulating the evolution and assembly of galaxies and their environments

## Summary
The [EAGLE](../entities/eagle.md) (Evolution and Assembly of GaLaxies and their Environments) project is a suite of cosmological hydrodynamical simulations of a standard $\Lambda$CDM universe conducted by the Virgo Consortium in volumes of $25$ to $100$ comoving Mpc ($\mathrm{cMpc}$) on a side.[^raw] Its resolution is sufficient to marginally resolve the Jeans scales in the warm ($T \sim 10^4\,\mathrm{K}$) interstellar medium (ISM), while simultaneously following the co-evolution of galaxies, supermassive black holes (BHs), and the intergalactic medium (IGM).[^raw]

A central methodological advance of [EAGLE](../entities/eagle.md) is its simplified subgrid treatment of stellar and active galactic nucleus (AGN) feedback.[^raw] Both stellar feedback (combining stellar winds, radiation pressure on dust grains, and supernovae) and AGN feedback (a single mode rather than separate quasar and radio modes) are injected purely in thermal form without turning off radiative cooling or decoupling hydrodynamical forces, allowing galactic winds to develop naturally without prescribed wind directions, velocities, or mass loading factors, and without ad-hoc boosts to Bondi–Hoyle BH accretion rates.[^raw]

Because subgrid feedback efficiencies cannot be predicted from first principles at cosmological-volume resolution, the authors calibrate stellar feedback and BH accretion efficiencies to match the observed $z \sim 0$ galaxy stellar mass function (GSMF) and galaxy sizes, and calibrate AGN feedback efficiency to the observed BH mass–stellar mass ($M_{\rm BH} - M_\ast$) relation.[^raw] Evaluated against low-redshift observables outside the calibration set, [EAGLE](../entities/eagle.md) reproduces specific star formation rates, passive fractions, the Tully–Fisher relation, total cluster optical luminosities, and intergalactic $\mathrm{C\,IV}$ and $\mathrm{O\,VI}$ column density distributions, while revealing tensions in low-mass metallicities and in reference-model X-ray gas fractions and luminosities of galaxy groups and clusters.[^raw]

## Key Claims & Measurements
- **Galaxy stellar mass function (GSMF):** The $z \sim 0$ GSMF is reproduced over $10^8 < M_\ast / M_\odot \lesssim 10^{11}$ to within $\lesssim 0.2\;\mathrm{dex}$ in number density at fixed mass and $< 0.3\;\mathrm{dex}$ in stellar mass at fixed number density, comparable to semi-analytic models and systematic stellar-evolution uncertainties.[^raw]
- **Aperture sensitivity:** Three-dimensional apertures of $30\;\mathrm{proper\ kpc}$ yield stellar masses close to Petrosian masses used in surveys such as [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), whereas larger apertures produce higher masses at $M_\ast > 10^{11}\,M_\odot$.[^raw]
- **Galaxy formation efficiency:** The central stellar-to-halo mass ratio $M_\ast / M_{200}$ matches abundance-matching expectations and peaks at halo mass $M_{200} \sim 10^{12}\,M_\odot$ and stellar mass $M_\ast \sim 10^{10.4}\,M_\odot$.[^raw]
- **Galaxy sizes:** Across $10^8 < M_\ast / M_\odot < 10^{11.5}$, median stellar half-mass radii of late-type galaxies agree with observed half-light radii to within $0.1\;\mathrm{dex}$.[^raw]
- **Black hole–stellar mass relation:** The median $M_{\rm BH} - M_\ast$ relation matches observations, though with smaller scatter than observed; galaxies with $M_\ast = 10^9\text{--}10^{10}\,M_\odot$ typically host BHs below the high-mass power-law extrapolation.[^raw]
- **Star formation main sequence & quenching:** The median specific star formation rate ($\mathrm{SSFR} = \dot{M}_\ast / M_\ast$) of star-forming galaxies agrees with observations to within $0.2\;\mathrm{dex}$ at high resolution and $0.35\;\mathrm{dex}$ at intermediate resolution over $10^9 < M_\ast / M_\odot < 10^{11}$, and the passive fraction ($\mathrm{SSFR} < 10^{-2}\,\mathrm{Gyr}^{-1}$) rises sharply between $10^{10}$ and $10^{11.5}\,M_\odot$ in agreement with data.[^raw]
- **Tully–Fisher relation:** The median relation between maximum rotation-curve velocity and stellar mass for late-type galaxies agrees with observations to better than $0.03\;\mathrm{dex}$ over $10^9 \lesssim M_\ast / M_\odot < 10^{11}$.[^raw]
- **Mass–metallicity relations:** Predicted gas-phase metallicities agree to within $0.1\;\mathrm{dex}$ for $M_\ast > 10^{9.5}\,M_\odot$ at intermediate resolution and down to $M_\ast \sim 10^{8.5}\,M_\odot$ at high resolution, while stellar metallicities agree to better than $0.2\;\mathrm{dex}$ at $M_\ast > 10^{10}\,M_\odot$ but are too high by $\sim 0.7\;\mathrm{dex}$ (intermediate resolution) and $\sim 0.3\;\mathrm{dex}$ (high resolution) at $M_\ast \sim 10^8\,M_\odot$.[^raw]
- **Groups and clusters (hydrostatic estimates):** Within $R_{500,{\rm hse}}$ for $M_{500,{\rm hse}} > 10^{13}\,M_\odot$, total $I$-band light (including satellites and intracluster light) matches observations, but the reference model overestimates $M_{\rm gas,500,hse}/M_{500,{\rm hse}}$ by $\sim 0.2\;\mathrm{dex}$ and soft X-ray luminosities at $T \sim 1\;\mathrm{keV}$ by $\sim 0.5\;\mathrm{dex}$.[^raw]
- **AGN heating temperature variant:** Increasing the subgrid AGN heating temperature in model `AGNdT9-L050N0752` brings both gas fractions (for $M_{500,{\rm hse}} < 10^{13.5}\,M_\odot$) and soft X-ray luminosities into agreement with group observations.[^raw]
- **Intergalactic metals:** Predicted column density distributions of intergalactic $\mathrm{C\,IV}$ and $\mathrm{O\,VI}$ at low redshift fall between different observational survey determinations.[^raw]

## Key Equations & Formalism
- **Specific star formation rate and passive galaxy criterion:**
  $$\mathrm{SSFR} = \frac{\dot{M}_\ast}{M_\ast}$$
  where $\dot{M}_\ast$ is the star formation rate and $M_\ast$ is the galaxy stellar mass; simulated galaxies are classified as passive when $\mathrm{SSFR} < 10^{-2}\,\mathrm{Gyr}^{-1}$.[^raw]
- **Galaxy formation efficiency:**
  $$\frac{M_\ast}{M_{200}}$$
  where $M_\ast$ is the central stellar mass and $M_{200}$ is the halo mass, peaking at $M_{200} \sim 10^{12}\,M_\odot$ and $M_\ast \sim 10^{10.4}\,M_\odot$.[^raw]
- **Cluster/group hydrostatic gas mass fraction:**
  $$\frac{M_{\rm gas,500,hse}}{M_{500,{\rm hse}}}$$
  where $M_{\rm gas,500,hse}$ and $M_{500,{\rm hse}}$ are the gas mass and total mass within $R_{500,{\rm hse}}$ estimated from virtual observations under the assumption of hydrostatic equilibrium.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\ast$ | Galaxy stellar mass (3D $30\;\mathrm{pkpc}$ aperture default) | $M_\odot$ |
| $M_{200}$ | Dark matter halo mass | $M_\odot$ |
| $M_\ast / M_{200}$ | Central galaxy formation efficiency | dimensionless |
| $M_{\rm BH}$ | Central supermassive black hole mass | $M_\odot$ |
| $\dot{M}_\ast / M_\ast$ | Specific star formation rate (SSFR) | $\mathrm{Gyr}^{-1}$ |
| $M_{500,{\rm hse}}$ | Total group/cluster mass within $R_{500,{\rm hse}}$ under hydrostatic equilibrium | $M_\odot$ |
| $R_{500,{\rm hse}}$ | Hydrostatically estimated cluster radius | length |
| $M_{\rm gas,500,hse} / M_{500,{\rm hse}}$ | Hydrostatic gas mass fraction within $R_{500,{\rm hse}}$ | dimensionless |
| $Z(M_\ast)$ | ISM gas or stellar metallicity as a function of stellar mass | dimensionless / dex |
| $T$ | Gas ISM or X-ray spectroscopic temperature | $\mathrm{K}$ or $\mathrm{keV}$ |

## Data, Mocks & Tools Used
- [EAGLE](../entities/eagle.md) — Main suite of $\Lambda$CDM cosmological hydrodynamical simulations in $25\text{--}100\;\mathrm{cMpc}$ boxes, including physics variations such as `AGNdT9-L050N0752`.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational benchmark for Petrosian stellar masses and low-redshift galaxy properties.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Reference for the SQL database interface planned for public [EAGLE](../entities/eagle.md) galaxy catalog releases.[^raw]

## Entities Mentioned
- [EAGLE](../entities/eagle.md) — Primary cosmological hydrodynamical simulation suite introduced in this paper.[^raw]
- [Illustris](../entities/illustris.md) — Contemporary cosmological hydrodynamical simulation suite referenced in the introduction and discussion.[^raw]
- [OWLS](../entities/owls.md) — Precursor simulation suite referenced regarding self-regulated galaxy growth and AGN feedback in groups/clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Observational survey whose Petrosian masses are compared against $30\;\mathrm{pkpc}$ 3D apertures.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Simulation whose SQL database architecture [EAGLE](../entities/eagle.md) plans to adopt for public data release.[^raw]

## Concepts Covered
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Primary calibration observable ($z \sim 0$ GSMF) and aperture/convergence benchmark.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Thermal stellar and AGN feedback prescriptions, self-regulation of star formation and BH growth, and calibration necessity.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Passive fraction ($\mathrm{SSFR} < 10^{-2}\,\mathrm{Gyr}^{-1}$) rising between $10^{10}$ and $10^{11.5}\,M_\odot$.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Included alongside satellites in the total $I$-band light within $R_{500,{\rm hse}}$ for groups and clusters.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Virtual X-ray observations of groups and clusters evaluated using hydrostatic equilibrium mass estimates $M_{500,{\rm hse}}$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Contrasted with hydrodynamical simulations as a flexible alternative for galaxy–halo connections and mock catalogs.[^raw]

## Limitations & Caveats
- **Calibrated rather than *ab initio* predictions:** Because subgrid feedback efficiencies cannot be derived from first principles at $10^2\text{--}10^3\;\mathrm{pc}$ resolution, the simulations cannot predict the GSMF or BH masses independently of calibration.[^raw]
- **Omitted microphysics:** [EAGLE](../entities/eagle.md) does not include a cold interstellar gas phase, radiation transport, magnetohydrodynamics, cosmic rays, thermal conduction, or non-equilibrium chemistry.[^raw]
- **Dwarf galaxy metallicities:** Gas and stellar metallicities at low masses ($M_\ast \lesssim 10^9\,M_\odot$) are flatter and higher than observed trends, especially at intermediate resolution.[^raw]
- **Cluster ICM thermodynamics:** The reference model overpredicts gas mass fractions ($\sim 0.2\;\mathrm{dex}$) and soft X-ray luminosities ($\sim 0.5\;\mathrm{dex}$ at $T \sim 1\;\mathrm{keV}$); while `AGNdT9-L050N0752` fixes this for groups ($M_{500,{\rm hse}} < 10^{13.5}\,M_\odot$), larger volumes are required to test massive clusters ($M_{500} \gtrsim 10^{14}\,M_\odot$).[^raw]
- **Weak vs. strong convergence:** Recalibrating feedback parameters with resolution (weak convergence) is required to match the GSMF, whereas fixed-parameter runs (strong convergence) converge better on mass–metallicity relations.[^raw]

## Key Figures
- `mf.pdf` — Present-day galaxy stellar mass function (GSMF) compared against low-redshift observations.[^raw]
- `mf_hydro_comp.pdf` — Comparison of the [EAGLE](../entities/eagle.md) GSMF with other hydrodynamical simulations.[^raw]
- `mf_ref100_only_apertures.pdf` — Effect of 3D aperture choice (including $30\;\mathrm{pkpc}$) on the GSMF in the $100\;\mathrm{cMpc}$ reference volume.[^raw]
- `mf_sam_comp.pdf` — Comparison of the [EAGLE](../entities/eagle.md) GSMF against semi-analytic models.[^raw]
- `mf_strong_convergence.pdf` — Strong numerical convergence test of the GSMF at fixed subgrid parameters.[^raw]
- `eta_m200_2scat.pdf` — Galaxy formation efficiency $M_\ast / M_{200}$ as a function of halo mass $M_{200}$.[^raw]
- `eta_mstar_2scat.pdf` — Galaxy formation efficiency $M_\ast / M_{200}$ as a function of stellar mass $M_\ast$.[^raw]
- `bh_2scat_Stars_030kpc_BH_MostMassive_MERGED.pdf` — Relation between central black hole mass $M_{\rm BH}$ and $30\;\mathrm{pkpc}$ stellar mass $M_\ast$.[^raw]
- `Lopt_M500.pdf` — Total $I$-band optical luminosity within $R_{500,{\rm hse}}$ versus $M_{500,{\rm hse}}$ for galaxy groups and clusters.[^raw]
- `fgas_M500.pdf` — Hydrostatic gas mass fraction $M_{\rm gas,500,hse}/M_{500,{\rm hse}}$ versus $M_{500,{\rm hse}}$, comparing the reference model and `AGNdT9-L050N0752`.[^raw]
- `Lx_Tx.pdf` — Soft X-ray luminosity versus spectroscopic temperature for galaxy groups and clusters.[^raw]
- `column_EAGLEsims_CIV_lowz.pdf` — Low-redshift column density distribution function of intergalactic $\mathrm{C\,IV}$.[^raw]
- `column_EAGLEsims_OVI_lowz.pdf` — Low-redshift column density distribution function of intergalactic $\mathrm{O\,VI}$.[^raw]
- `HS_flip.png` — Visualization/comparison figure included in the raw paper bundle.[^raw]
- `highresblowoutofgalaxies_reduced.png` — High-resolution galaxy visualization from the [EAGLE](../entities/eagle.md) simulation suite.[^raw]

[^raw]: Schaye, Joop (2015). "The EAGLE project: simulating the evolution and assembly of galaxies and their environments." 2015MNRAS.446..521S.
