---
type: Concept
title: "Cluster Miscentering"
description: "Spatial offset between an assigned optical or baryonic galaxy cluster center proxy and the true gravitational potential minimum, which biases weak-lensing mass calibration and cluster observables."
tags: ["systematic", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:32:14Z }
sources:
  - id: "cross-2024"
    resource: "../sources/cross-2024.md"
    title: "Examining the self-interaction of dark matter through central cluster galaxy offsets"
    author: "human:cross-d"
    last_modified: 2024-01-01T00:00:00Z
  - id: "fu-2026"
    resource: "../sources/fu-2026.md"
    title: "Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order"
    author: "human:fu-shenming"
    last_modified: 2026-01-01T00:00:00Z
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
---

# Cluster Miscentering

## Definition

Cluster miscentering is the spatial displacement between a cluster's assigned observational center—such as an optical brightest cluster galaxy (BCG) or central cluster galaxy (CCG) identified by a cluster finder—and the true center of the underlying dark matter halo's gravitational potential, typically traced in multiwavelength studies by the X-ray emission peak or centroid.[^hollowood-2019][^seppi-2023][^cross-2024] Optically selected cluster catalogs such as those constructed with [redMaPPer](../entities/redmapper.md) are susceptible to miscentering alongside line-of-sight [Projection Effects](../concepts/projection-effects.md), masking, and [Percolation](../concepts/percolation.md), requiring explicit calibration for accurate stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) mass calibration and [Cluster Cosmology](../concepts/cluster-cosmology.md).[^hollowood-2019][^grandis-2021a][^kelly-2024]

## Mathematical Formulation

Empirically, miscentering between X-ray and optical center proxies is quantified by the spatial offset $\Delta_{\rm X-O}$ between the X-ray and optical centers, or by the spatial offset between the CCG and the X-ray centroid tracing the gravitational potential center.[^seppi-2023][^cross-2024] Optical cluster finders such as [redMaPPer](../entities/redmapper.md) assign ranked centering probabilities to candidate central galaxies, denoted $P0$ or `pcen0`, to quantify the likelihood that the chosen galaxy sits at the cluster center.[^fu-2026][^hopp-2026]

In stacked weak-lensing analyses, miscentering alters the observed projected shear and surface mass density profiles relative to a halo-centered profile; when one-parameter [NFW Profile](../concepts/nfw-profile.md) models (fitting halo mass $M_{\Delta}$ while fixing the [Concentration-Mass Relation](../concepts/concentration-mass-relation.md)) are fitted to cluster lensing signals without accounting for center-proxy offsets—or for directional correlations between intracluster medium (ICM) center proxies and weak-lensing shear—the recovered mass $M_{\Delta}$ incurs a weak-lensing mass modeling bias.[^sommer-2022][^sommer-2024]

## How It Works

Optical cluster finders identify clusters as overdensities of red-sequence galaxies and select a putative central galaxy (such as the BCG) using photometric properties and ranked membership probabilities.[^grandis-2021a][^hopp-2026] When the selected galaxy is displaced from the halo potential minimum—whether due to cluster-finder centering errors, dynamical mergers, baryonic physics, or survey selection effects—a non-zero offset $\Delta_{\rm X-O}$ arises between the optical center and the ICM X-ray center.[^seppi-2023]

Two modeling assumptions govern how miscentering enters weak-lensing mass calibration:
- **Isotropic miscentering vs. directional alignment:** Standard empirical miscentering models assume random azimuthal orientations for the center offset, whereas hydrodynamical simulations show that directional correlations between ICM center proxies and weak-lensing shear modify the resulting weak-lensing mass bias distributions.[^sommer-2024]
- **Dynamical mergers and relaxed systems:** Post-pericenter binary cluster mergers naturally produce offsets and multiple BCG candidates with competing $P0$ probabilities, whereas in dynamically relaxed clusters any residual CCG–X-ray centroid offset can serve as a probe of dark matter self-interactions.[^cross-2024][^hopp-2026]

## Key Points

- Centering accuracy of optical cluster finders must be calibrated alongside the mean [Mass-Richness Relation](../concepts/mass-richness-relation.md) and its intrinsic scatter before stacked weak-lensing measurements can yield unbiased cosmological constraints.[^hollowood-2019]
- Miscentering operates alongside line-of-sight [Projection Effects](../concepts/projection-effects.md), masking, and [Percolation](../concepts/percolation.md) as a core systematic in red-sequence optical catalogs such as [redMaPPer](../entities/redmapper.md).[^grandis-2021a]
- One-parameter [NFW Profile](../concepts/nfw-profile.md) fits that fix the [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) suffer mass modeling biases in the presence of miscentering and when directional correlations between ICM center proxies and weak-lensing shear are neglected.[^sommer-2022][^sommer-2024]
- X-ray–optical center offsets $\Delta_{\rm X-O}$ trace cluster dynamical state, baryonic physics, and survey selection effects across both X-ray and optical samples.[^seppi-2023]
- High centering-probability cuts (e.g., `pcen0` $> 0.9$) are used in weak-lensing analyses to select well-centered subsamples when isolating higher-order structural signals such as cluster triaxiality.[^fu-2026]

## Measurement & Model Evolution

- **2026:** In [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) weak-lensing triaxiality studies, selecting 9,076 clusters ($0.2 < z < 0.65$, $20 < \lambda < 222$) with `pcen0` $> 0.9$ isolates a well-centered sample;[^fu-2026] separately, the X-SORTER program uses [SDSS](../entities/sdss.md) DR18 and [redMaPPer](../entities/redmapper.md) ranked BCG probabilities $P0$ and positions to identify 12 binary post-pericenter cluster merger candidates.[^hopp-2026]
- **2024:** Archival X-ray follow-up of the [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.4.22+2 volume-limited catalog (21,092 clusters over $4,946\,\mathrm{deg}^2$) calibrates cluster miscentring alongside X-ray–richness scaling relations (updating earlier [SDSS](../entities/sdss.md)-era calibration in `hollowood-2019` to [DES Year 3](../entities/des-y3.md)).[^kelly-2024] Using 275 massive halos ($z = 0.67$, 825 projections) from the [Magneticum](../entities/magneticum.md) `box2b-hr` simulation ($640^3\,h^{-3}\,\mathrm{Mpc}^3$), directional correlations between ICM center proxies and weak-lensing shear are shown to alter mass bias distributions relative to standard empirical miscentring models that assume random azimuthal orientations (extending the isotropic miscentring bias framework of `sommer-2022`).[^sommer-2024] Spatial offsets between CCGs and X-ray centroids in relaxed [DES Year 3](../entities/des-y3.md) and [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters are also used to test dark matter self-interactions.[^cross-2024]
- **2023:** Using [eROSITA](../entities/erosita.md) observations in **eFEDS** (`entities/efeds`, candidate) ($\sim 140\,\mathrm{deg}^2$, 542 clusters with $\mathcal{L}_{\rm det} > 5$ and $\mathcal{L}_{\rm ext} > 6$) and eRASS1 paired with simulations, the X-ray–optical center offset $\Delta_{\rm X-O}$ is established as a joint tracer of dynamical state, baryonic physics, and survey selection effects.[^seppi-2023]
- **2022:** A simulation-based framework using [Millennium / Millennium-XXL](../entities/millennium.md) (e.g., at $z = 0.25$) and [OWLS](../entities/owls.md) quantifies the weak-lensing mass modeling bias of one-parameter [NFW Profile](../concepts/nfw-profile.md) fits under miscentring *(superseded by [sommer-2024](../sources/sommer-2024.md) regarding directional alignment between ICM center proxies and weak-lensing shear)*.[^sommer-2022]
- **2021:** Cross-comparison of 7,066 [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($\hat{\lambda} > 20$, $0.2 < z < 0.7$; 1,005 at $\hat{\lambda} > 40$) with [SPT-SZ](../entities/spt-sz.md) highlights miscentering as one of the principal optical catalog systematics alongside projection effects, masking, and percolation.[^grandis-2021a]
- **2019:** Archival [Chandra X-ray Observatory](../entities/chandra.md) ACIS-I and ACIS-S imaging and spectroscopy of 863 [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters processed with the MATCha pipeline calibrate cluster-finder centering accuracy for stacked weak-lensing mass calibration *(superseded by [kelly-2024](../sources/kelly-2024.md) for [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) X-ray miscentring calibration)*.[^hollowood-2019]

## Applications

- **Weak-lensing mass calibration:** Correcting stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) profiles and one-parameter [NFW Profile](../concepts/nfw-profile.md) mass estimates in [SDSS](../entities/sdss.md), [DES Year 1](../entities/des-y1.md), and [DES Year 3](../entities/des-y3.md) cluster cosmology analyses.[^hollowood-2019][^sommer-2022][^kelly-2024][^sommer-2024]
- **Multiwavelength cross-calibration and selection checks:** Using X-ray centroids from [Chandra X-ray Observatory](../entities/chandra.md) and [eROSITA](../entities/erosita.md) to benchmark optical centering accuracy and diagnose survey selection effects.[^hollowood-2019][^seppi-2023][^kelly-2024]
- **Cluster triaxiality and merger identification:** Applying `pcen0` cuts to isolate well-centered halos for triaxiality measurements, or using ranked $P0$ BCG probabilities to detect post-pericenter binary cluster mergers.[^fu-2026][^hopp-2026]
- **Tests of dark matter physics:** Using CCG–X-ray centroid offsets in dynamically relaxed clusters to constrain dark matter self-interactions.[^cross-2024]

## Related Concepts

- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Stacked lensing profiles are directly attenuated and mass-biased by cluster miscentering.[^hollowood-2019][^sommer-2022]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ estimation depends on the assigned cluster center and centering probabilities.[^kelly-2024][^hopp-2026]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Centering accuracy must be calibrated jointly with the observable-mass scaling relation and scatter.[^hollowood-2019][^kelly-2024]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Co-occurring optical catalog systematic affecting richness-selected cluster samples.[^grandis-2021a]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight contamination that accompanies miscentering in red-sequence cluster finders.[^grandis-2021a]
- [Percolation](../concepts/percolation.md) — Masking and blending effect in optical cluster finding that interacts with centering assignments.[^grandis-2021a]
- [NFW Profile](../concepts/nfw-profile.md) — One-parameter NFW mass fits suffer modeling bias when center offsets or ICM–shear alignments are mis-specified.[^sommer-2022][^sommer-2024]
- [Brightest Cluster Galaxy](../concepts/brightest-cluster-galaxy.md) — Primary optical center proxy whose offset from the X-ray potential center defines miscentering.[^seppi-2023][^cross-2024][^hopp-2026]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Archival X-ray and SZ follow-up provides independent centers to calibrate optical miscentering.[^hollowood-2019][^grandis-2021a][^kelly-2024]
- [Chandra Calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md) — Dedicated relationship summarizing archival Chandra X-ray centering calibration.[^hollowood-2019]
- [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md) — Impact of center offsets on optical richness assignment and X-ray–richness calibration.[^kelly-2024]
- [Miscentering Biases Weak Lensing DeltaSigma](../relationships/miscentering-biases-weak-lensing-deltasigma.md) — Impact of miscentering and ICM–shear alignment on weak-lensing mass estimates.[^sommer-2022][^sommer-2024]

## Source History

- [fu-2026](../sources/fu-2026.md) — Uses `pcen0 > 0.9` in [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) to select 9,076 well-centered clusters for triaxiality lensing preparation.
- [hopp-2026](../sources/hopp-2026.md) — Uses [redMaPPer](../entities/redmapper.md) ranked BCG probabilities $P0$ and positions in [SDSS](../entities/sdss.md) to identify 12 binary cluster merger candidates in X-SORTER.
- [kelly-2024](../sources/kelly-2024.md) — Calibrates miscentring and X-ray–richness scaling relations for 21,092 volume-limited [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters using archival X-ray data.
- [sommer-2024](../sources/sommer-2024.md) — Demonstrates in [Magneticum](../entities/magneticum.md) simulations that directional correlations between ICM center proxies and weak-lensing shear alter cluster mass bias distributions compared to random-orientation miscentring models.
- [cross-2024](../sources/cross-2024.md) — Measures spatial offsets between CCGs and X-ray centroids in relaxed [DES Year 3](../entities/des-y3.md) and [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters to test dark matter self-interactions.
- [seppi-2023](../sources/seppi-2023.md) — Investigates the X-ray–optical center offset $\Delta_{\rm X-O}$ in [eROSITA](../entities/erosita.md) **eFEDS** (`entities/efeds`, candidate), eRASS1, and simulations as a probe of dynamical state, baryonic physics, and selection effects.
- [sommer-2022](../sources/sommer-2022.md) — Develops a simulation-based framework using [Millennium / Millennium-XXL](../entities/millennium.md) and [OWLS](../entities/owls.md) to quantify one-parameter NFW weak-lensing mass modeling bias under miscentring.
- [grandis-2021a](../sources/grandis-2021a.md) — Identifies miscentering alongside projection effects, masking, and percolation as key systematics in [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) compared against [SPT-SZ](../entities/spt-sz.md).
- [hollowood-2019](../sources/hollowood-2019.md) — Uses archival [Chandra X-ray Observatory](../entities/chandra.md) imaging and spectroscopy of 863 [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters to calibrate centering accuracy for stacked weak-lensing mass calibration.

[^cross-2024]: Examining the self-interaction of dark matter through central cluster galaxy offsets. human:cross-d. 2024.
[^fu-2026]: Constraining Galaxy Cluster Triaxiality via Weak Lensing --- I. Preparation for the Rubin Data Beyond Leading Order. human:fu-shenming. 2026.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. human:grandis-s. 2021.
[^hollowood-2019]: Chandra Follow-up of the SDSS DR8 Redmapper Catalog Using the MATCha Pipeline. human:hollowood-devon-l. 2019.
[^hopp-2026]: X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates. human:hopp-christopher. 2026.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. human:kelly-p-m. 2024.
[^seppi-2023]: Offset between X-ray and optical centers in clusters of galaxies: Connecting eROSITA data with simulations. human:seppi-r. 2023.
[^sommer-2022]: Weak lensing mass modeling bias and the impact of miscentring. human:sommer-martin-w. 2022.
[^sommer-2024]: Weak lensing mass bias and the alignment of center proxies. human:martin-w-sommer. 2024.
