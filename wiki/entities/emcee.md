---
type: Entity
title: "emcee"
description: "Parameter-space sampling code used in cluster cosmology and multi-probe large-scale structure likelihood analyses to infer cosmological, scaling-relation, and nuisance parameters."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:31:22Z }
sources:
  - id: "bulbul-2019"
    resource: "../sources/bulbul-2019.md"
    title: "X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton"
    author: "human:esra-bulbul"
    last_modified: 2019-01-01T00:00:00Z
  - id: "eifler-2021"
    resource: "../sources/eifler-2021.md"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler-tim"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "mcclintock-2019a"
    resource: "../sources/mcclintock-2019a.md"
    title: "The Aemulus Project. II. Emulating the Halo Mass Function"
    author: "human:mcclintock-thomas"
    last_modified: 2019-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
---

# emcee

## Overview
`emcee` is a parameter-space sampling code employed in cosmological and galaxy-cluster likelihood analyses to explore joint posteriors over cosmological, scaling-relation, and nuisance parameters.[^eifler-2021] In simulated multi-probe forecasts for the Wide-Field Infrared Survey Telescope (WFIRST, now the Nancy Grace Roman Space Telescope) High Latitude Survey, `emcee` samples the joint likelihood formed from a multi-probe covariance matrix under the Limber approximation across cosmic shear, photometric galaxy clustering, galaxy-galaxy lensing, galaxy cluster number counts, and cluster weak lensing.[^eifler-2021]

More broadly across the cluster cosmology literature in this wiki, chain-based posterior sampling and likelihood inference workflows underpin X-ray scaling-relation fits that marginalize over $\approx 25\%$ Sunyaev-Zel'dovich Effect (SZE) mass uncertainties while recomputing $R_{500}$ at each step in the chain, hierarchical Bayesian cluster population modeling, halo mass function emulator inference, forward-modeled Halo Occupation Distribution (HOD) cluster fits, and multi-probe cross-correlation self-calibration analyses.[^bulbul-2019][^grandis-2021a][^mcclintock-2019a][^salcedo-2024][^zeng-2023]

## Key Facts
- **Subtype:** code[^eifler-2021]
- **Domain:** cluster-cosmology[^eifler-2021]
- **Key Specifications:** Samples joint multi-dimensional cosmological and nuisance parameter spaces in likelihood analyses, including combined five-probe imaging likelihoods for the $2000\;\mathrm{deg}^2$ WFIRST High Latitude Survey achieving a cumulative dark energy Figure of Merit (FoM) of $300.11$ when combined with spectroscopic BAO/RSD and SNIa priors.[^eifler-2021]

## Relevance
Multi-probe cosmological forecasts and galaxy-cluster mass-calibration studies require simultaneous marginalization over cosmological parameters, astrophysical scaling-relation parameters, and observational nuisance parameters.[^eifler-2021][^bulbul-2019][^grandis-2021a] Using `emcee` to sample joint likelihoods enables consistent error propagation across correlated probes—such as combining $3\times2\mathrm{pt}$ ($23.46$ FoM) and cluster counts plus weak lensing ($3.86$ standalone cluster FoM) to reach $31.56$ before adding BAO/RSD and SNIa—without relying solely on Fisher approximations for the imaging probes.[^eifler-2021]

In cluster population and scaling-relation analyses, chain-based and likelihood inference frameworks similarly support self-consistent marginalization over mass uncertainties and selection effects, including calibrating X-ray observable–mass relations for 59 **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters observed with **XMM-Newton** (`entities/xmm-newton`, candidate), quantifying low-mass group contamination in **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters, constraining $\Omega_m$ ($4.1\%$) and $\sigma_8$ ($12.4\%$) via cross-correlation self-calibration, and fitting **DES Year 1** (`entities/des-y1`, candidate) cluster abundances and weak lensing profiles at fixed **Planck Collaboration / CMB** (`entities/planck`, candidate) cosmology.[^bulbul-2019][^grandis-2021a][^zeng-2023][^salcedo-2024]

## Related
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — primary cosmological inference domain where `emcee` samples joint cluster and large-scale structure parameter spaces[^eifler-2021]
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — survey context for cluster abundance, weak lensing, and cross-correlation likelihood analyses[^grandis-2021a][^salcedo-2024][^zeng-2023]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — SZ cluster survey analyzed in X-ray scaling-relation chains and DES-Y1 cross-validation models[^bulbul-2019][^grandis-2021a]
- **XMM-Newton** (`entities/xmm-newton`, candidate) — X-ray observatory whose EPIC-MOS cluster observables are modeled in scaling-relation chains[^bulbul-2019]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — optical imaging survey paired with WFIRST NIR bands in `emcee`-sampled multi-probe forecasts and targeted by Aemulus HMF error budgets[^eifler-2021][^mcclintock-2019a]
- **Halo mass function dn/dM** (`concepts/halo-mass-function`, candidate) — theoretical ingredient whose emulator residual uncertainty is propagated in cluster abundance inference[^mcclintock-2019a]
- **Mass-observable / richness-mass scaling relation P(lambda|M,z)** (`concepts/mass-richness-relation`, candidate) — key scaling relation inferred in hierarchical Bayesian cluster population models[^grandis-2021a]
- **Optical cluster selection bias (b_sel / DeltaSigma boost)** (`concepts/optical-selection-bias`, candidate) — systematic constrained in cross-correlation likelihoods and forward-modeled cluster fits[^zeng-2023][^salcedo-2024]
- **Stacked cluster weak lensing excess surface mass density (DeltaSigma)** (`concepts/weak-lensing-deltasigma`, candidate) — weak-lensing observable modeled across richness and redshift bins in cluster likelihood analyses[^salcedo-2024]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — multiwavelength calibration strategy combining optical, SZ, and X-ray cluster observables[^bulbul-2019][^grandis-2021a]

## Source History
- [salcedo-2024](../sources/salcedo-2024.md) — Fits 6504 **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) cluster abundances and stacked $\Delta\Sigma(r_p)$ profiles with a forward-modeled HOD in **AbacusSummit** (`entities/abacussummit`, candidate) at fixed **Planck Collaboration / CMB** (`entities/planck`, candidate) cosmology ($\chi^2/\mathrm{d.o.f.} = 145.66/129$, $p = 0.150$).[^salcedo-2024]
- [zeng-2023](../sources/zeng-2023.md) — Performs a likelihood analysis of projected cluster–matter, cluster–galaxy, and galaxy–galaxy correlation functions ($10\text{--}100\,h^{-1}\mathrm{Mpc}$) on **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) mocks for a **Dark Energy Survey (DES)** (`entities/des`, candidate)-like survey, recovering cluster and galaxy biases at $10\%$ and constraining $\Omega_m$ ($4.1\%$) and $\sigma_8$ ($12.4\%$).[^zeng-2023]
- [eifler-2021](../sources/eifler-2021.md) — Explicitly uses `emcee` to sample the cosmological and nuisance parameter space for a joint five-probe imaging likelihood of the WFIRST High Latitude Survey, achieving a combined dark energy FoM of $300.11$ with BAO/RSD and SNIa priors.[^eifler-2021]
- [grandis-2021a](../sources/grandis-2021a.md) — Applies a hierarchical Bayesian cluster population model informed by weak-lensing-calibrated SZE masses to cross-match **DES Year 1** (`entities/des-y1`, candidate) and **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters, finding $\sigma_\lambda = 0.22 \pm 0.06$ and $>12\%$ ($>22\%$) low-mass group contamination at richness $40$ ($20$).[^grandis-2021a]
- [mcclintock-2019a](../sources/mcclintock-2019a.md) — Builds a Gaussian Process emulator for the $M_{\rm 200b}$ halo mass function across 7D flat $w$CDM using **Aemulus** (`entities/aemulus`, candidate) simulations and calibrates an empirical residual uncertainty model for cluster cosmological inference.[^mcclintock-2019a]
- [bulbul-2019](../sources/bulbul-2019.md) — Fits X-ray scaling relations ($L_X$, $M_{\mathrm{ICM}}$, $T_X$, $Y_X$) for 59 **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) clusters observed with **XMM-Newton** (`entities/xmm-newton`, candidate), marginalizing over $\approx 25\%$ SZE mass uncertainties and recomputing $R_{500}$ at each step in the chain.[^bulbul-2019]

[^bulbul-2019]: X-ray Properties of SPT Selected Galaxy Clusters at 0.2<z<1.5 Observed with XMM-Newton. Esra Bulbul. 2019.
[^eifler-2021]: Cosmology with the Roman Space Telescope - multiprobe strategies. Eifler, Tim. 2021.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S. 2021.
[^mcclintock-2019a]: The Aemulus Project. II. Emulating the Halo Mass Function. McClintock, Thomas. 2019.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. Salcedo, Andrés N. 2024.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Zeng, Chenxiao. 2023.
