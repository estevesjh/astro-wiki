---
type: Source
title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
description: "Calibrates an analytic halo mass function to sub-percent precision across nine ΛCDM and massive-neutrino N-body cosmologies for Euclid cluster counts, and quantifies systematic impacts from halo finders."
tags: ["cluster-cosmology", "halo-mass-function", "neutrinos", "author-selection"]
author_selection: true
aliases: ["2023A&A...671A.100E", "2208.02174"]
bibcode: "2023A&A...671A.100E"
arxiv: "2208.02174"
doi: "10.48550/arXiv.2208.02174"
year: 2023
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023A&A...671A.100E"
sources:
  - id: "raw"
    resource: "../../raw/2023A&A...671A.100E"
    title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
    author: "human:euclid"
    last_modified: "2023-01-01T00:00:00Z"
---

# Euclid Collaboration (2023): Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies

## Summary
This paper presents a new Bayesian calibration of the analytic halo mass function (HMF) for [Euclid](../entities/euclid.md) photometric galaxy cluster number counts, accounting for numerical systematics in $N$-body simulations[^raw]. The authors first test HMF convergence across different $N$-body gravity solvers, initial condition perturbation orders (Lagrangian Perturbation Theory), box sizes, mass resolutions, and round-off errors in initial particle positions, and also analyse scale-free power-spectrum simulations with both Einstein–de Sitter and $\Lambda$CDM expansion histories to trace HMF non-universality[^raw].

Calibrated against nine $\Lambda$CDM cosmologies and four different halo finders, the resulting HMF fitting function achieves better than $1\%$ precision for virial halos above $3 \times 10^{13}\,M_\odot$, and—combined with the Castorina et al. (2014) prescription—above $4 \times 10^{13}\,M_\odot$ for massive-neutrino cosmologies with total neutrino mass $\sum m_\nu \in [0.0, 0.6]\,\mathrm{eV}$[^raw]. Forecasting an idealized [Euclid](../entities/euclid.md) cluster counts experiment shows that statistical calibration uncertainties on the HMF are subdominant to expected mass–observable uncertainties, whereas differences between halo-finder definitions can introduce cosmological parameter biases comparable to formal uncertainties when the richness–mass relation is calibrated to better than $3\%$[^raw].

## Key Claims & Measurements
- **Gravity-solver agreement:** Different $N$-body gravity solvers agree to better than $1\%$ on the HMF of cluster-sized halos for particle masses smaller than $10^{10}\,M_\odot$, while the adaptive mesh refinement integrator **RAMSES** (`entities/ramses`, candidate) systematically predicts fewer halos at $M \lesssim 10^{14}\,M_\odot$, especially at lower mass resolutions[^raw].
- **Convergence of the calibration suite:** The **Piccolo** (`entities/piccolo`, candidate) simulation suite (nine cosmological models) achieves percent-level convergence on the HMF model relative to higher-resolution simulations[^raw].
- **Non-universality of virial halos:** Scale-free simulations confirm that HMF non-universality depends on both the background expansion history and the power spectrum shape, consistent with Ondaro-Mallea et al. (2021)[^raw].
- **$\Lambda$CDM calibration precision:** Calibrated across nine $\Lambda$CDM cosmologies evenly covering the $95\%$ confidence level constraints from [Dark Energy Survey (DES)](../entities/des.md) + [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) cluster counts (`DES:2020cbm`) and four halo finders ([Rockstar](../entities/rockstar.md), **AHF** (`entities/ahf`, candidate), [Subfind](../entities/subfind.md), **VELOCIraptor** (`entities/velociraptor`, candidate)), the HMF model reproduces virial halo abundances at $M > 3 \times 10^{13}\,M_\odot$ to better than $1\%$ precision and is validated on the more extreme **Aetiology** (`entities/aetiology`, candidate) simulation set[^raw].
- **Massive-neutrino accuracy:** Validated against two external massive-neutrino simulation sets using the Castorina et al. (2014) model, the calibration reproduces virial halo abundances at $M > 4 \times 10^{13}\,M_\odot$ to better than $1\%$ precision over total neutrino masses $[0.0, 0.6]\,\mathrm{eV}$[^raw].
- **Halo-finder tension (Index of Inconsistency, $\mathrm{IOI}$):** Using [Rockstar](../entities/rockstar.md) as the synthetic truth and analyzing with fixed alternative halo-finder calibrations yields $\mathrm{IOI}$ values in $(\Omega_{\rm m}, \sigma_8)$ for $1\%$, $3\%$, and $5\%$ richness–mass priors of: $1.66 \pm 0.01$, $0.77 \pm 0.01$, and $0.65 \pm 0.01$ for **VELOCIraptor** (`entities/velociraptor`, candidate); $1.70 \pm 0.02$, $0.84 \pm 0.01$, and $0.61 \pm 0.01$ for [Subfind](../entities/subfind.md); and $0.90 \pm 0.02$, $0.61 \pm 0.01$, and $0.47 \pm 0.00$ for **AHF** (`entities/ahf`, candidate)[^raw].
- **Calibration error impact ($\Delta\mathrm{FOM}/\mathrm{FOM}$):** Marginalizing over HMF parameter uncertainties versus fixing them yields relative Figure of Merit shifts of $0.04 \pm 0.05$ ($1\%$ prior), $0.06 \pm 0.04$ ($3\%$ prior), and $-0.01 \pm 0.02$ ($5\%$ prior) for [Rockstar](../entities/rockstar.md), and $-0.09 \pm 0.05$ ($1\%$ prior), $0.00 \pm 0.03$ ($3\%$ prior), and $-0.02 \pm 0.03$ ($5\%$ prior) for **VELOCIraptor** (`entities/velociraptor`, candidate); only at the $1\%$ prior with half the simulation set (**VELOCIraptor**) is the FOM overestimated by $\sim 10\%$ when HMF parameters are fixed[^raw].

## Key Equations & Formalism
- **Relative Figure of Merit attenuation:**
  $$\frac{\Delta \mathrm{FOM}}{\mathrm{FOM}}$$
  where $\mathrm{FOM}$ is the Figure of Merit in the $(\Omega_{\rm m}, \sigma_8)$ plane and $\Delta\mathrm{FOM}$ measures the attenuation when marginalizing over HMF calibration parameter uncertainties relative to fixing them[^raw].
- **Validity regimes of the calibrated HMF:**
  $$M > 3 \times 10^{13}\,M_\odot \quad (\Lambda\mathrm{CDM}), \qquad M > 4 \times 10^{13}\,M_\odot \quad (\Lambda(\nu)\mathrm{CDM},\ \sum m_\nu \in [0.0, 0.6]\,\mathrm{eV})$$
  where $M$ is the virial halo mass (the full analytic HMF fitting formula is presented in the middle sections omitted from the provided excerpt)[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\sigma_8$ | Root-mean-square linear matter fluctuation in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $M$ | Dark matter halo mass (virial definition) | $M_\odot$ |
| $M_\odot$ | Solar mass | mass unit |
| $\mathrm{IOI}$ | Index of Inconsistency between $(\Omega_{\rm m}, \sigma_8)$ posteriors | dimensionless |
| $\mathrm{FOM}$ | Figure of Merit in the $(\Omega_{\rm m}, \sigma_8)$ plane | dimensionless |
| $\Delta\mathrm{FOM}/\mathrm{FOM}$ | Fractional change in Figure of Merit under HMF parameter marginalization | dimensionless |
| $\Lambda(\nu)\mathrm{CDM}$ | Flat $\Lambda$CDM cosmology with massive neutrinos | cosmological model |

## Data, Mocks & Tools Used
- **Piccolo simulations** (`entities/piccolo`, candidate) — primary suite of nine $\Lambda$CDM cosmologies used to calibrate the HMF[^raw]
- **Aetiology simulations** (`entities/aetiology`, candidate) — extreme-cosmology simulation set used to validate HMF extrapolation[^raw]
- [Rockstar](../entities/rockstar.md) — reference phase-space halo finder used for the main HMF calibration[^raw]
- **AHF** (`entities/ahf`, candidate) — spherical-overdensity halo finder used for auxiliary HMF calibration and forecast comparison[^raw]
- [Subfind](../entities/subfind.md) — subhalo/halo finder used for auxiliary HMF calibration and forecast comparison[^raw]
- **VELOCIraptor** (`entities/velociraptor`, candidate) — phase-space halo finder used for auxiliary HMF calibration and forecast comparison[^raw]
- **RAMSES** (`entities/ramses`, candidate) — adaptive mesh refinement $N$-body code tested in gravity-solver convergence checks[^raw]
- **PKDGRAV3** (`entities/pkdgrav3`, candidate), [MONOFONIC](../entities/monofonic.md), and **MUSIC** (`entities/music`, candidate) — $N$-body and initial-condition codes acknowledged for simulation setup[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — photometric galaxy cluster survey for which the HMF calibration and cosmological forecasts are performed[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — source of prior DES+SPT cluster-count $95\%$ confidence region (`DES:2020cbm`)[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — joint cluster-count constraint (`DES:2020cbm`) defining the calibration parameter space[^raw]
- [Rockstar](../entities/rockstar.md) — primary halo finder for the HMF calibration[^raw]
- **AHF** (`entities/ahf`, candidate) — halo finder tested for HMF systematic differences[^raw]
- [Subfind](../entities/subfind.md) — halo finder tested for HMF systematic differences[^raw]
- **VELOCIraptor** (`entities/velociraptor`, candidate) — halo finder tested for HMF systematic differences[^raw]
- **RAMSES** (`entities/ramses`, candidate) — AMR $N$-body integrator compared against other gravity solvers[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — primary theoretical quantity calibrated to sub-percent precision across $\Lambda(\nu)$CDM cosmologies[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — cosmological inference from cluster number counts and $(\Omega_{\rm m}, \sigma_8)$ forecasts for Euclid[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — richness–mass scaling relation priors ($1\%$, $3\%$, $5\%$) governing whether halo-finder systematics bias cosmological parameters[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — photometric cluster observable linked to halo mass in Euclid cluster counts[^raw]
- [Projection Effects](../concepts/projection-effects.md) — identified as a key observational systematic that must be controlled and convolved with the predicted HMF[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — selection-function systematic in photometric cluster samples noted as remaining open work[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — noted as an observational effect requiring control alongside the HMF[^raw]

## Limitations & Caveats
- **Halo-to-cluster correspondence:** The analysis does not model how dark matter halos identified in $N$-body simulations correspond to clusters detected in optical/NIR photometric surveys such as Euclid; uncertainties in richness–mass, projection effects in the selection function, and miscentering remain open issues[^raw].
- **Halo-finder systematics:** Differences between halo finders (**Rockstar**, **VELOCIraptor**, **Subfind**, **AHF**) dominate all other numerical systematics and can bias cosmological inference if the richness–mass relation is calibrated to $<3\%$ precision[^raw].
- **Baryonic physics and beyond-$\Lambda(\nu)$CDM:** Baryonic astrophysics and departures from standard $\Lambda(\nu)$CDM are not included and are deferred to future work[^raw].
- **Gravity-solver resolution dependence:** **RAMSES** (`entities/ramses`, candidate) systematically predicts fewer halos with $M \lesssim 10^{14}\,M_\odot$, an effect that becomes more pronounced at lower mass resolution[^raw].

## Key Figures
- `neutrino-impact.pdf` — figure from the massive-neutrino HMF impact analysis (detailed caption in omitted middle sections)[^raw]
- `neutrino.pdf` — figure from the massive-neutrino HMF calibration/validation analysis (detailed caption in omitted middle sections)[^raw]
- `sample-variance.pdf` — figure from the sample-variance analysis (detailed caption in omitted middle sections)[^raw]

[^raw]: Euclid Collaboration (2023). "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies." 2023A&A...671A.100E.
