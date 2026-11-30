---
type: Concept
title: "Cluster Miscentering"
description: "Spatial offset between an assigned cluster center (such as an optically identified central galaxy) and the true dark matter halo or intracluster medium potential minimum, which biases stacked weak-lensing profiles and mass calibration."
tags: ["systematic", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:27:35Z }
sources:
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "hollowood-2019"
    resource: "../sources/hollowood-2019.md"
    title: "Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline"
    author: "human:hollowood-devon-l"
    last_modified: 2019-01-01T00:00:00Z
  - id: "hopp-2026"
    resource: "../sources/hopp-2026.md"
    title: "X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates"
    author: "human:hopp-christopher"
    last_modified: 2026-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "seppi-2023"
    resource: "../sources/seppi-2023.md"
    title: "Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations"
    author: "human:seppi-r"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sommer-2022"
    resource: "../sources/sommer-2022.md"
    title: "Weak lensing mass modeling bias and the impact of miscentring"
    author: "human:sommer-martin-w"
    last_modified: 2022-01-01T00:00:00Z
  - id: "sommer-2024"
    resource: "../sources/sommer-2024.md"
    title: "Weak lensing mass bias and the alignment of center proxies"
    author: "human:martin-w-sommer"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zenteno-2020"
    resource: "../sources/zenteno-2020.md"
    title: "A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters"
    author: "human:zenteno-a"
    last_modified: 2020-01-01T00:00:00Z
  - id: "zhang-2019"
    resource: "../sources/zhang-2019.md"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
---

# Cluster Miscentering

## Definition
Cluster miscentering is the spatial displacement between a cluster's assigned center—typically the most probable central galaxy chosen by an optical cluster finder using luminosity, color, and local galaxy over-density—and the true center of the host dark matter halo or intracluster medium (ICM) potential.[^zhang-2019][^seppi-2023] In optical catalogs such as [redMaPPer](../entities/redmapper.md), miscentering arises alongside [Projection Effects](../concepts/projection-effects.md), masking, and [Percolation](../concepts/percolation.md) as a key systematic affecting cluster characterization and mass calibration.[^grandis-2021a]

## Mathematical Formulation
$$\Delta_{\rm X-O} \equiv |\mathbf{x}_{\rm X} - \mathbf{x}_{\rm O}|$$
where $\Delta_{\rm X-O}$ denotes the spatial offset between X-ray (ICM) and optical cluster centers used empirically to trace dynamical state, baryonic physics, and selection effects.[^seppi-2023] In weak-lensing analyses, miscentering smooths the inner projected mass distribution and suppresses the stacked excess surface mass density profile $\Delta\Sigma(R)$ on small scales.[^zhang-2019] When one-parameter **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) models—fitting halo mass $M_{\Delta}$ at fixed concentration–mass relation—are fit to azimuthally averaged reduced shear profiles, miscentering induces a weak-lensing mass modeling bias $b$ that depends on both the offset distribution and any directional alignment between the chosen center proxy and the underlying dark matter shear field.[^sommer-2022][^sommer-2024]

## How It Works
Optical algorithms such as [redMaPPer](../entities/redmapper.md) assign cluster centers by selecting the most probable central galaxy based on galaxy luminosity, color, and local over-density.[^zhang-2019] Astrophysical cluster mergers, recent star formation in the true central galaxy, or line-of-sight projected interlopers can cause the algorithm to misidentify a satellite or foreground galaxy as the cluster center.[^zhang-2019] Because weak-lensing mass calibration relies on radial profiles measured around the assigned center, offsetting the stacking center smears out the central density cusp and lowers the small-scale $\Delta\Sigma(R)$ signal.[^zhang-2019]

Standard empirical treatments correct for this bias using X-ray–optical offset distributions with random azimuthal orientations.[^sommer-2024] However, in merging or disturbed clusters, ICM center proxies traced by X-ray surface brightness or the Sunyaev-Zel'dovich (SZ) effect can be directionally aligned with the underlying dark matter distribution, coupling the miscentering vector to the weak-lensing shear signal.[^sommer-2024]

## Key Points
- Miscentering smooths the inner dark matter density profile and suppresses stacked weak-lensing $\Delta\Sigma(R)$ on small radial scales.[^zhang-2019]
- Calibrating cluster-finder centering accuracy is required alongside calibrating the mean [Mass-Richness Relation](../concepts/mass-richness-relation.md) and its intrinsic scatter for accurate weak-lensing mass calibration and cosmological inference.[^hollowood-2019]
- Spatial offsets between X-ray and optical centers ($\Delta_{\rm X-O}$) trace cluster dynamical state, mergers, baryonic physics, and survey selection effects.[^seppi-2023][^zenteno-2020]
- Ignoring physical alignment between ICM center proxies and the dark matter halo in disturbed systems biases modeled weak-lensing mass bias distributions relative to isotropic miscentering assumptions.[^sommer-2024]
- In binary, post-pericenter mergers, spatial offsets between collisionless galaxies, dark matter halos, and the collisional ICM also provide a probe of self-interacting dark matter (SIDM).[^hopp-2026]

## Measurement & Model Evolution
- **2026:** The X-SORTER program uses brightest cluster galaxy (BCG) properties in the [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) catalog to select 12 binary, post-pericenter cluster mergers and characterize X-ray and spectroscopic spatial offsets between galaxies, dark matter halos, and the ICM.[^hopp-2026]
- **2024:** Archival [Chandra X-ray Observatory](../entities/chandra.md) (via the MATCha pipeline) and [XMM-Newton](../entities/xmm-newton.md) ([XCS](../entities/xcs.md)) X-ray observations calibrate cluster miscentering for the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.4.22+2 volume-limited catalog (21,092 clusters with $\lambda > 20$ over $0.2 < z < 0.65$ across $4,946\,\mathrm{deg}^2$).[^kelly-2024]
- **2024:** Analysis of the 275 most massive simulated clusters demonstrates that empirical miscentering models assuming random azimuthal orientations miss directional alignments between ICM center proxies (SZ or X-ray) and the underlying dark matter distribution in merging or disturbed systems, altering weak-lensing mass bias distributions.[^sommer-2024]
- **2023:** Measurements of X-ray–optical center offsets $\Delta_{\rm X-O}$ combining [eROSITA](../entities/erosita.md) ([eSASS](../entities/esass.md)) data in **eFEDS** (`entities/efeds`, candidate) and **eRASS1** (`entities/erass1`, candidate) with [redMaPPer](../entities/redmapper.md) optical centers are compared directly with simulations to connect offsets to dynamical state, baryonic physics, and selection effects.[^seppi-2023]
- **2022:** A simulation-based framework using dark matter-only halo cut-outs from the Millennium XXL (MXXL) simulation at $z = 0.25$ models the weak-lensing mass bias $b$ induced by fitting one-parameter NFW profiles under miscentering *(extended to account for directional alignment of ICM center proxies by [sommer-2024](../sources/sommer-2024.md))*.[^sommer-2022]
- **2019:** Calibration of cluster miscentering in the [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) catalogs establishes empirical centering priors for DES Y1 weak-lensing mass calibration *(superseded for DES by the Year 3 calibration in [kelly-2024](../sources/kelly-2024.md))*.[^zhang-2019]
- **2019:** The automated MATCha pipeline reduces archival [Chandra X-ray Observatory](../entities/chandra.md) observations of [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters to measure X-ray centroids and X-ray peaks for centering calibration.[^hollowood-2019]

## Applications
- **Weak-lensing mass calibration:** Correcting small-scale suppression of $\Delta\Sigma(R)$ and shear-profile mass modeling bias $b$ in optically selected and ICM-selected cluster samples from [SDSS](../entities/sdss.md), [DES Year 1](../entities/des-y1.md), and [DES Year 3](../entities/des-y3.md).[^zhang-2019][^hollowood-2019][^sommer-2022][^kelly-2024]
- **Multiwavelength X-ray–optical calibration:** Using [Chandra X-ray Observatory](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), and [eROSITA](../entities/erosita.md) X-ray peaks and centroids to benchmark optical center definitions and constrain X-ray–richness scaling relations.[^hollowood-2019][^seppi-2023][^kelly-2024]
- **Cluster dynamical state and SIDM tests:** Using optical, SZ ([SPT-SZ](../entities/spt-sz.md)), and X-ray center offsets to classify disturbed and merging clusters and test dark matter self-interactions.[^zenteno-2020][^hopp-2026]

## Related Concepts
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — suppressed on small scales by cluster miscentering.[^zhang-2019]
- [Miscentering Biases Weak Lensing DeltaSigma](../relationships/miscentering-biases-weak-lensing-deltasigma.md) — details how centering offsets propagate into stacked lensing profiles and mass bias.
- [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — covers the coupling between center assignment and [Cluster Richness](../concepts/cluster-richness.md).
- [Chandra Calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md) — summarizes archival X-ray centering calibration for optical catalogs.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — requires joint calibration with centering accuracy for unbiased cosmological inference.[^hollowood-2019][^kelly-2024]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — co-occurring optical cluster-finding systematic alongside [Projection Effects](../concepts/projection-effects.md) and [Percolation](../concepts/percolation.md).[^grandis-2021a]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — combines optical, X-ray, and SZ center proxies to diagnose dynamical state and mass bias.[^zenteno-2020][^sommer-2024]
- **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) — reference density profile whose one-parameter reduced-shear fits suffer mass bias $b$ under miscentering.[^sommer-2022]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — depends on accurate miscentering priors for unbiased weak-lensing mass calibration.[^hollowood-2019]

## Source History
- [hopp-2026](../sources/hopp-2026.md) — characterizes spatial offsets between galaxies, dark matter, and the ICM in 12 [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) merger candidates.
- [kelly-2024](../sources/kelly-2024.md) — calibrates miscentering in [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) using [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) data.
- [sommer-2024](../sources/sommer-2024.md) — quantifies how directional alignment between ICM center proxies and dark matter shear alters weak-lensing mass bias distributions.
- [seppi-2023](../sources/seppi-2023.md) — investigates X-ray–optical center offsets $\Delta_{\rm X-O}$ in [eROSITA](../entities/erosita.md) **eFEDS** (`entities/efeds`, candidate) and **eRASS1** (`entities/erass1`, candidate) vs. simulations.
- [sommer-2022](../sources/sommer-2022.md) — builds an MXXL simulation framework for weak-lensing NFW mass modeling bias $b$ under miscentering.
- [grandis-2021a](../sources/grandis-2021a.md) — identifies miscentering alongside projection, masking, and percolation as core [redMaPPer](../entities/redmapper.md) systematics.
- [zenteno-2020](../sources/zenteno-2020.md) — characterizes cluster dynamical states across 288 massive clusters using [DES Year 3](../entities/des-y3.md), [SPT-SZ](../entities/spt-sz.md), [Chandra X-ray Observatory](../entities/chandra.md), and [XMM-Newton](../entities/xmm-newton.md).
- [hollowood-2019](../sources/hollowood-2019.md) — introduces MATCha for [Chandra X-ray Observatory](../entities/chandra.md) X-ray centroid/peak follow-up of [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters.
- [zhang-2019](../sources/zhang-2019.md) — explains the physical causes of [redMaPPer](../entities/redmapper.md) miscentering, its small-scale suppression of $\Delta\Sigma(R)$, and its [DES Year 1](../entities/des-y1.md) calibration.

[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. human:grandis-s. 2021.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. human:hollowood-devon-l. 2019.
[^hopp-2026]: X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates. human:hopp-christopher. 2026.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. human:kelly-p-m. 2024.
[^seppi-2023]: Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations. human:seppi-r. 2023.
[^sommer-2022]: Weak lensing mass modeling bias and the impact of miscentring. human:sommer-martin-w. 2022.
[^sommer-2024]: Weak lensing mass bias and the alignment of center proxies. human:martin-w-sommer. 2024.
[^zenteno-2020]: A joint SZ-X-ray-optical analysis of the dynamical state of 288 massive galaxy clusters. human:zenteno-a. 2020.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. human:zhang-y. 2019.
