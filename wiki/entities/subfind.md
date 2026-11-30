---
type: Entity
title: "SUBFIND"
description: "Halo finder used in cosmological N-body and hydrodynamical simulations to construct halo catalogs and extract spherical overdensity halo masses."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:35:31Z }
sources:
  - id: "bocquet-2016"
    resource: "../sources/bocquet-2016.md"
    title: "Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology"
    author: "human:bocquet-sebastian"
    last_modified: 2016-01-01T00:00:00Z
  - id: "busch-2017"
    resource: "../sources/busch-2017.md"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch-philipp"
    last_modified: 2017-01-01T00:00:00Z
  - id: "castro-2021"
    resource: "../sources/castro-2021.md"
    title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
    author: "human:castro-tiago"
    last_modified: 2021-01-01T00:00:00Z
  - id: "euclid-2023"
    resource: "../sources/euclid-2023.md"
    title: "Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2023-01-01T00:00:00Z
  - id: "euclid-2024c"
    resource: "../sources/euclid-2024c.md"
    title: "Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies"
    author: "human:euclid-collaboration"
    last_modified: 2024-01-01T00:00:00Z
  - id: "pop-2022"
    resource: "../sources/pop-2022.md"
    title: "Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations"
    author: "human:ana-roxana-pop"
    last_modified: 2022-01-01T00:00:00Z
---

# SUBFIND

## Overview
SUBFIND is a halo finder used in cosmological $N$-body and hydrodynamical simulations to build halo catalogs and measure spherical overdensity (SO) halo masses[^bocquet-2016][^euclid-2023][^euclid-2024c]. In the **Magneticum** (`entities/magneticum`, candidate) simulation suite, SUBFIND extracts SO masses for overdensities $\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, and $\Delta_{500\mathrm{c}}$ on top of friends-of-friends (FoF) groups identified with linking length $b=0.16$[^bocquet-2016].

In preparation for **Euclid** (`entities/euclid`, candidate) cluster cosmology analyses, SUBFIND is evaluated alongside **Rockstar** (`entities/rockstar`, candidate), **AHF** (`entities/ahf`, candidate), and **VELOCIraptor** (`entities/velociraptor`, candidate) to calibrate the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and to test the sensitivity of peak-background split (PBS) halo linear bias models to halo-finder definitions[^euclid-2023][^euclid-2024c].

## Key Facts
- **Subtype:** code[^bocquet-2016][^euclid-2023]
- **Domain:** cluster-cosmology[^bocquet-2016][^euclid-2023]
- **Key Specifications:** Extracts SO halo masses ($\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, $\Delta_{500\mathrm{c}}$) from FoF ($b=0.16$) groups, applied for example to halos with $>10^4$ dark matter particles within $r_\Delta$[^bocquet-2016]; produces halo catalogs used to calibrate the **Halo Mass Function** (`concepts/halo-mass-function`, candidate) and halo linear bias across $\Lambda$CDM and $\Lambda(\nu)$CDM simulations[^euclid-2023][^euclid-2024c].

## Relevance
SUBFIND halo catalogs underpin simulation-based calibrations of cluster abundance and clustering statistics used in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^bocquet-2016][^euclid-2023][^euclid-2024c]. Using SUBFIND SO masses from six **Magneticum** (`entities/magneticum`, candidate) hydrodynamical and dark-matter-only boxes (`4/uhr` to `0/mr`, spanning $L_{\mathrm{box}} = 68.1~\mathrm{Mpc}$ to $3818~\mathrm{Mpc}$), [bocquet-2016](../sources/bocquet-2016.md) quantify baryonic suppression of the HMF (up to $\sim 15\%$ at $M \lesssim 10^{14}\,M_\odot$ and $z \lesssim 0.5$) and assess its impact on **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate), **Planck Collaboration / CMB** (`entities/planck`, candidate), and **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) analyses[^bocquet-2016].

Cross-finder comparisons in **Euclid** (`entities/euclid`, candidate) studies highlight both where SUBFIND agrees with other finders and where halo-finder definitions matter[^euclid-2023][^euclid-2024c]. In the **Piccolo** (`entities/piccolo`, candidate) calibration of the HMF across nine $\Lambda$CDM cosmologies and four halo finders, differences between halo-finder definitions can introduce cosmological parameter biases comparable to formal uncertainties in an idealized **Euclid** (`entities/euclid`, candidate) cluster counts experiment when the richness–mass relation is calibrated to better than $3\%$[^euclid-2023]. Conversely, comparing **Rockstar** (`entities/rockstar`, candidate) and SUBFIND halo catalogs for the halo linear bias shows that the choice of halo finder has an almost negligible impact on PBS performance[^euclid-2024c].

## Related
- **Magneticum** (`entities/magneticum`, candidate) — hydrodynamical and dark-matter-only simulation suite analyzed with SUBFIND SO halo catalogs[^bocquet-2016]
- **Piccolo** (`entities/piccolo`, candidate) — $N$-body simulation suite calibrated with SUBFIND and three other halo finders[^euclid-2023]
- **Rockstar** (`entities/rockstar`, candidate) — peer halo finder compared with SUBFIND in HMF and halo linear bias calibrations[^euclid-2023][^euclid-2024c]
- **AHF** (`entities/ahf`, candidate) — peer halo finder included alongside SUBFIND in the Euclid HMF calibration[^euclid-2023]
- **VELOCIraptor** (`entities/velociraptor`, candidate) — peer halo finder included alongside SUBFIND in the Euclid HMF calibration[^euclid-2023]
- **Halo Mass Function** (`concepts/halo-mass-function`, candidate) — cluster abundance observable calibrated on SUBFIND halo catalogs[^bocquet-2016][^euclid-2023]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — cosmological inference sensitive to halo-finder definitions in cluster counts[^euclid-2023]

## Source History
- [bocquet-2016](../sources/bocquet-2016.md) — Extracted SO masses ($\Delta_{200\mathrm{m}}$, $\Delta_{200\mathrm{c}}$, $\Delta_{500\mathrm{c}}$) with SUBFIND from FoF ($b=0.16$) groups in **Magneticum** (`entities/magneticum`, candidate) Hydro and DMonly simulations to calibrate the HMF and quantify baryonic mass suppression[^bocquet-2016].
- [busch-2017](../sources/busch-2017.md) — Analyzed simulated galaxy and cluster catalogs from the $z=0.24$ snapshot of the **Millennium Simulation** (`entities/millennium-simulation`, candidate) with the Guo et al. (2011) semi-analytic galaxy formation model to study **Halo Assembly Bias** (`concepts/assembly-bias`, candidate) and **Splashback Radius** (`concepts/splashback-radius`, candidate) in **redMaPPer cluster finder** (`entities/redmapper`, candidate)-like clusters[^busch-2017].
- [castro-2021](../sources/castro-2021.md) — Measured halo abundances and power spectra for $\Delta \in \{200\text{m}, 200\text{c}\}$ across four paired Hydro and DMO **Magneticum** (`entities/magneticum`, candidate) boxes ($0 \le z \le 2$, $>10^4$ DM particles) to quantify baryonic impacts on the HMF, linear halo bias, and Euclid-like cluster cosmology forecasts[^castro-2021].
- [pop-2022](../sources/pop-2022.md) — Analyzed over 30,000 central haloes with $M_{500{\rm crit}} \geq 10^{12}\,M_\odot$ from the $z=0$ TNG300 volume of **IllustrisTNG** (`entities/illustristng`, candidate) to model X-ray and thermal Sunyaev-Zel'dovich scaling relations[^pop-2022].
- [euclid-2023](../sources/euclid-2023.md) — Included SUBFIND as one of four halo finders (with **Rockstar** (`entities/rockstar`, candidate), **AHF** (`entities/ahf`, candidate), and **VELOCIraptor** (`entities/velociraptor`, candidate)) calibrating the Euclid HMF across $\Lambda$CDM and $\Lambda(\nu)$CDM simulations and quantifying halo-finder definition systematics[^euclid-2023].
- [euclid-2024c](../sources/euclid-2024c.md) — Compared SUBFIND and **Rockstar** (`entities/rockstar`, candidate) halo catalogs to test PBS halo linear bias predictions on fixed-and-paired $N$-body simulations, finding negligible sensitivity to the halo-finder choice[^euclid-2024c].

[^bocquet-2016]: Halo mass function: baryon impact, fitting formulae, and implications for cluster cosmology. Bocquet, Sebastian. 2016.
[^busch-2017]: Assembly bias and splashback in galaxy clusters. Busch, Philipp. 2017.
[^castro-2021]: On the impact of baryons on the halo mass function, bias, and cluster cosmology. Castro, Tiago. 2021.
[^euclid-2023]: Euclid preparation. XXIV. Calibration of the halo mass function in Λ(ν)CDM cosmologies. Euclid Collaboration. 2023.
[^euclid-2024c]: Euclid preparation: L. Calibration of the halo linear bias in Λ(v)CDM cosmologies. Euclid Collaboration. 2024.
[^pop-2022]: Sunyaev-Zel'dovich effect and X-ray scaling relations of galaxies, groups and clusters in the IllustrisTNG simulations. Ana-Roxana Pop. 2022.
