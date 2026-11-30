---
type: Source
title: "Examining the self-interaction of dark matter through central cluster galaxy offsets"
description: "Measurement of central cluster galaxy to X-ray centroid offsets in 23 relaxed DES Y3 and SDSS clusters with Chandra observations to test self-interacting dark matter."
tags: ["cluster-astrophysics", "dark-matter", "x-ray-astronomy"]
aliases: ["2024MNRAS.529...52C", "2304.10128"]
bibcode: "2024MNRAS.529...52C"
arxiv: "2304.10128"
doi: "10.1093/mnras/stae442"
year: 2024
first_author: "Cross, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:01Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.529...52C"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.529...52C"
    title: "Examining the self-interaction of dark matter through central cluster galaxy offsets"
    author: "human:cross"
    last_modified: "2024-01-01T00:00:00Z"
---

# Cross (2024): Examining the self-interaction of dark matter through central cluster galaxy offsets

## Summary
This paper tests whether dark matter exhibits non-negligible self-interactions by measuring spatial offsets between the central cluster galaxy (CCG) and the gravitational potential center, traced by the X-ray centroid, in relaxed galaxy clusters.[^raw] In self-interacting dark matter (SIDM) models, heat transfer produces lower-density cores in which CCGs can oscillate on long-lived orbits around the halo center of mass, whereas collisionless cold dark matter (CDM) tightly anchors the CCG to the high-density cusp.[^raw]

The authors select 23 relaxed clusters at $0.1 \le z \le 0.3$ from the [DES Year 3](../entities/des-y3.md) Gold and [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) catalogs ($\lambda > 20$) that have archival [Chandra](../entities/chandra.md) X-ray observations with signal-to-noise ratio $\ge 25$ within $500\ \mathrm{kpc}$ and X-ray concentration $C \ge 0.5$.[^raw] Using an iterative centroiding algorithm within $0.15 R_{500}$ and Monte Carlo Poisson noise realizations, they measure non-zero CCG-to-X-ray offsets in most clusters and fit the distribution with a log-normal probability density function.[^raw]

After applying a stricter concentration cut ($C > 0.6$, 17 clusters) to remove a merging outlier (Abell S0592) and subtracting combined X-ray and optical astrometric uncertainties in quadrature, the authors obtain a mean offset of $\mu = 5.5^{+1.5}_{-1.7}\ \mathrm{kpc}$ (reported as $\mu = 5.5 \pm 1.0\ \mathrm{kpc}$ in the abstract).[^raw] Compared against [BAHAMAS](../entities/bahamas.md) hydrodynamical SIDM simulations, the measured offsets are consistent with $\sigma/m \sim 1.0\ \mathrm{cm}^2/\mathrm{g}$ and mildly in tension with resolution-corrected CDM predictions, though simulation and baryonic-physics uncertainties prevent ruling out CDM.[^raw]

## Key Claims & Measurements
- **Sample selection:** 23 clusters at $0.1 \le z \le 0.3$ with [redMaPPer](../entities/redmapper.md) richness $\lambda > 20$, [Chandra](../entities/chandra.md) signal-to-noise $\ge 25$ within $500\ \mathrm{kpc}$, and X-ray concentration $\ge 0.5$ (defined as the ratio of exposure-corrected photon counts within $0.15 R_{500}$ to those in the $0.15 R_{500}$–$R_{500}$ annulus); a stricter cut of $C > 0.6$ yields 17 clusters.[^raw]
- **Cosmology assumed:** Flat $\Lambda$CDM with $H_0 = 67.7\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ and $\Omega_M = 0.31$.[^raw]
- **Individual cluster offsets:** Across the 23 clusters, measured CCG-to-X-ray offsets span $1.6\ \mathrm{kpc}$ (ZwCl 2089) to $119.6\ \mathrm{kpc}$ (Abell S0592, a known merger), with most clusters between $4$ and $15\ \mathrm{kpc}$ (and $1.5$ to $20.5\ \mathrm{kpc}$ for the $C > 0.6$ sample).[^raw]
- **Poisson centroiding uncertainties:** Estimated from 100 Poisson noise resamplings, offset errors range from $0.1$ to $1.3\ \mathrm{kpc}$ (average $0.5\ \mathrm{kpc}$, typically $0.1$–$0.4\ \mathrm{kpc}$), an order of magnitude smaller than the measured offsets.[^raw]
- **Astrometric uncertainty budget:** Combined X-ray and optical positional uncertainty is $0.74''$, combining Chandra absolute astrometric accuracy ($\sim 0.7''$, 68%) with DES Y3 Gold astrometric accuracy ($0.158''$) and [SExtractor](../entities/sextractor.md)/[ngmix](../entities/ngmix.md) modeling differences ($0.18''$, total optical $0.24''$); this corresponds to $2.7$–$5.6\ \mathrm{kpc}$ (mean $4.0\ \mathrm{kpc}$ for $C > 0.6$), and all but six clusters exceed their combined positional uncertainty.[^raw]
- **Log-normal fit ($C \ge 0.5$, 23 clusters):** Maximum-likelihood log-normal parameters with 100,000-trial bootstrap errors are $\mu = 7.9 \pm 1.6\ \mathrm{kpc}$ and $\sigma = 0.9 \pm 0.2$; removing only Abell S0592 gives $\mu = 7.0\ \mathrm{kpc}$, and subtracting positional uncertainty in quadrature gives $\mu = 6.8^{+1.8}_{-1.9}\ \mathrm{kpc}$.[^raw]
- **Log-normal fit ($C > 0.6$, 17 clusters):** Raw log-normal fit yields $\mu = 6.8 \pm 1.3\ \mathrm{kpc}$ and $\sigma = 0.8 \pm 0.1$; subtracting the $4.0\ \mathrm{kpc}$ average positional uncertainty in quadrature yields $\mu = 5.5^{+1.5}_{-1.7}\ \mathrm{kpc}$ (summarized as $\mu = 5.5 \pm 1.0\ \mathrm{kpc}$ in the abstract).[^raw]

## Key Equations & Formalism
- **Log-normal offset probability density function:**
  $$f(x) = \frac{1}{x \sigma \sqrt{2\pi}} \exp{\left(- \frac{1}{2\sigma^2} \ln^2{\left(\frac{x}{\mu}\right)}\right)}$$
  where $x$ is the projected CCG-to-X-ray centroid offset, $\mu$ is the characteristic/mean offset parameter in kpc, and $\sigma$ is the dimensionless log-space width.[^raw]
- **CDM central halo density scaling (core/cusp baseline):**
  $$\rho_{DM} \propto r^{-1}$$
  where $\rho_{DM}$ is the dark matter density at small galactocentric/cluster-centric radius $r$ in collisionless CDM halos.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $\lambda$ | redMaPPer optical richness | dimensionless ($\lambda > 20$ cut) |
| $R_{500}$ | Radius enclosing $500\rho_{\mathrm{crit}}$ | Mpc (from X-ray temperature) |
| $x$ | CCG to X-ray centroid offset | kpc |
| $\mu$ | Log-normal offset scale/mean parameter | kpc |
| $\sigma$ | Log-normal offset width parameter | dimensionless |
| $\sigma/m$, $\sigma_{\mathrm{DM}}/m$ | Dark matter self-interaction cross section per unit mass | $\mathrm{cm}^2\,\mathrm{g}^{-1}$ |
| $H_0$ | Hubble constant | $67.7\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_M$ | Cosmic matter density parameter | $0.31$, dimensionless |
| $\rho_{DM}$ | Dark matter halo density profile | $\propto r^{-1}$ in CDM cusps |
| $\epsilon$ | Simulation gravitational softening length | $4\,h^{-1}\,\mathrm{kpc}$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — DES Y3 Gold imaging and redMaPPer v6.4.22+2 cluster/CCG catalog (kept in overlap with SDSS).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR8 imaging and redMaPPer v6.3.1 cluster/CCG catalog.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival high-resolution X-ray imaging ($\sim 0.5''$ on-axis resolution, $\sim 0.7''$ absolute astrometry) used for relaxation selection and core centroiding.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder providing cluster redshifts, richnesses ($\lambda > 20$), and initial CCG positions.[^raw]
- **MATCha** (`entities/matcha`, candidate) — Pipeline used to reduce archival Chandra data and determine cluster temperatures, $R_{500}$, and initial X-ray peaks.[^raw]
- [SExtractor](../entities/sextractor.md) & [ngmix](../entities/ngmix.md) — Optical galaxy photometry/shape codes compared in DES Y3 Gold to estimate CCG positional modeling uncertainty ($0.18''$).[^raw]
- [SciPy](../entities/scipy.md) — Maximum Likelihood Estimator (MLE) used to fit the log-normal offset distribution.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Reference hydrodynamical CDM and SIDM simulations (softening $\epsilon = 4\,h^{-1}\,\mathrm{kpc}$) used for theoretical offset comparison.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Optical survey providing cluster sample.[^raw]
- [DES Year 3](../entities/des-y3.md) — DES Y3 Gold catalog and astrometric calibration.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey (DR8) providing cluster sample.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory providing archival cluster observations.[^raw]
- [redMaPPer](../entities/redmapper.md) — Photometric cluster finder used to build the DES Y3 and SDSS catalogs.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction software compared for CCG astrometric modeling uncertainty.[^raw]
- [ngmix](../entities/ngmix.md) — Galaxy fitting code compared for CCG astrometric modeling uncertainty.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation suite used for CDM/SIDM offset benchmarks.[^raw]
- **MATCha** (`entities/matcha`, candidate) — Mass Analysis Tool for Chandra pipeline.[^raw]
- [SciPy](../entities/scipy.md) — Python scientific library used for MLE fitting.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Referred to as Central Cluster Galaxies (CCGs), whose spatial offsets from the X-ray centroid serve as an SIDM probe.[^raw]
- [Miscentering](../concepts/miscentering.md) — Physical CCG-to-halo-center offsets induced by SIDM cores and redMaPPer misidentification corrected via X-ray proximity.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda > 20$ selection threshold from redMaPPer.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Cuspy $\rho_{DM} \propto r^{-1}$ CDM inner density profile contrasted with SIDM cores.[^raw]
- **Self-Interacting Dark Matter (SIDM)** (`concepts/self-interacting-dark-matter`, candidate) — Dark matter model with non-zero scattering cross section $\sigma/m$ predicting CCG oscillations in cored halos.[^raw]
- **Core-Cusp Problem** (`concepts/core-cusp-problem`, candidate) — Small-scale discrepancy between CDM $\rho_{DM} \propto r^{-1}$ cusps and observed cored density profiles.[^raw]
- **X-Ray Concentration** (`concepts/x-ray-concentration`, candidate) — Ratio of Chandra counts within $0.15 R_{500}$ to $0.15$–$1.0 R_{500}$ used to select relaxed clusters.[^raw]

## Limitations & Caveats
- **X-ray centroid as mass proxy:** The analysis measures offsets between the CCG and the X-ray centroid within $0.15 R_{500}$ rather than the true dark matter center of mass directly.[^raw]
- **Merger contamination at lower concentration:** A concentration cut of $0.5$ admitted the known merging cluster Abell S0592 ($\text{offset} = 119.6\ \mathrm{kpc}$), requiring a stricter $C > 0.6$ cut that reduced the sample to 17 clusters.[^raw]
- **Astrometric resolution floor:** Combined X-ray and optical positional uncertainty ($0.74''$, or $2.7$–$5.6\ \mathrm{kpc}$) is comparable to several measured offsets and exceeds the measured offset in six of the 23 clusters.[^raw]
- **Simulation comparison uncertainties:** Reference [BAHAMAS](../entities/bahamas.md) resolution corrections rely on small ($\sim 20$-cluster) re-simulated samples for only two models (CDM and SIDM $1.0\ \mathrm{cm}^2/\mathrm{g}$), alter inner stellar profiles, and represent a single baryonic-physics implementation, preventing a definitive exclusion of CDM.[^raw]

## Key Figures
- `final_no_harvey.png` — Histogram of CCG offsets from X-ray centroids with best-fit log-normal curves and bootstrap $1\sigma$ uncertainties for concentration cuts of $0.5$ ($\mu = 7.9 \pm 1.6\ \mathrm{kpc}$, top) and $0.6$ ($\mu = 6.8 \pm 1.3\ \mathrm{kpc}$, bottom).[^raw]
- `cross_sections.png` — Extracted figure present in the raw archive (not directly referenced by filename in the provided LaTeX body).[^raw]

[^raw]: Cross, D. (2024). "Examining the self-interaction of dark matter through central cluster galaxy offsets." 2024MNRAS.529...52C.
