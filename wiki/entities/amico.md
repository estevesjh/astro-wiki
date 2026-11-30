---
type: Entity
title: "AMICO"
description: "Linear optimal matched-filter galaxy cluster detection code for wide-field photometric surveys that operates without colour selection and performs iterative probabilistic membership cleaning."
tags: ["code", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "esteves-2025"
    resource: "../sources/esteves-2025.md"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves-j-h"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2019"
    resource: "../sources/euclid-2019.md"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid-collaboration"
    last_modified: 2019-01-01T00:00:00Z
  - id: "euclid-2025a"
    resource: "../sources/euclid-2025a.md"
    title: "Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2026b"
    resource: "../sources/euclid-2026b.md"
    title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "lesci-2022a"
    resource: "../sources/lesci-2022a.md"
    title: "AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing"
    author: "human:lesci-g-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "lesci-2022b"
    resource: "../sources/lesci-2022b.md"
    title: "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering"
    author: "human:lesci-g-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
---

# AMICO

## Overview

**AMICO** (Adaptive Matched Identifier of Clustered Objects) is a linear, unbiased, minimum-variance Optimal Filtering algorithm developed to detect galaxy clusters in wide-field photometric surveys.[^bellagamba-2018] Modelling the observed galaxy density field as the sum of a cluster template $M_c$ with unknown amplitude $A$ and a field background $N$, AMICO constructs a matched filter $\Psi_c = M_c / N$ on a regular 3D grid in sky coordinates and redshift.[^bellagamba-2018] Unlike red-sequence cluster finders, AMICO deliberately omits galaxy colours in its core detection step—using only angular positions, single-band magnitudes (such as $r$-band in **KiDS-DR3** (`entities/kids-dr3`, candidate)), and full photometric redshift probability distribution functions $p_i(z)$—in order to avoid selection biases tied to the presence or evolution of a cluster red sequence.[^maturi-2019]

A defining feature of AMICO is its iterative candidate extraction and probabilistic cleaning procedure: after identifying the highest-likelihood peak above a minimum signal-to-noise threshold, it assigns probabilistic cluster memberships $P(i \in j)$ to surrounding galaxies and updates each galaxy's remaining field probability $P_{f,i}$ to subtract the detected cluster's imprint before searching for subsequent objects.[^bellagamba-2018] This iterative cleaning enables deblending of close or line-of-sight aligned systems without imposing hard radial exclusion apertures, while also allowing survey masks to be treated consistently by integrating normalization constants strictly over unmasked area and incorporating local background corrections for large-scale structure fluctuations.[^bellagamba-2018] In addition to the detection amplitude $A$, AMICO provides an apparent richness $\lambda$ and an intrinsic richness $\lambda^*$ (or $\lambda_*$), defined as the sum of membership probabilities within $R < R_{200}$ and $m < m_* + 1.5$.[^bellagamba-2019][^maturi-2019]

## Key Facts

- **Subtype:** code[^bellagamba-2018]
- **Domain:** Galaxy cluster detection and **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^bellagamba-2018][^lesci-2022a]
- **Key Specifications:**
  - **Input observables:** Galaxy angular positions, magnitudes, and arbitrary photometric redshift PDFs $p_i(z)$, with no galaxy colour selection required.[^bellagamba-2018][^maturi-2019]
  - **Mass proxies:** Matched-filter amplitude $A$, apparent richness $\lambda$, and intrinsic richness $\lambda^*$ ($\lambda_*$), accompanied by per-galaxy probabilistic membership associations $P_i(j)$.[^maturi-2019][^bellagamba-2019]
  - **Mock benchmark performance:** Achieves near-unity completeness for $M \sim 10^{14}\,M_\odot/h$ haloes across $0.3 < z < 1.0$, negligible false detections above $\mathrm{S/N} > 5$, redshift scatter $\sim 0.5\,\sigma_z$ without significant bias, and $>50\%$ deblending success down to $0.5 \times R_{200}$ in projected radius or $2 \times \sigma_z$ along the line of sight.[^bellagamba-2018]
  - **KiDS-DR3 sample properties:** Detected 7988 cluster candidates at $S/N > 3.5$ over $0.1 < z < 0.8$ across $377\ \mathrm{deg}^2$ effective area ($\sim 32$ million galaxies with $r < 24$), reaching $\sim 90\text{--}95\%$ purity and cluster redshift scatter $\Delta z / (1+z) \sim 0.02$ (with external bias correction $z_{\rm corrected} = z - 0.02\,(1+z)$).[^maturi-2019]
  - **Euclid selection & Q1 validation:** Selected alongside **PZWav** (`entities/pzwav`, candidate) in the fourth *Euclid* Cluster Finder Challenge (where top codes achieved $>80\%$ completeness at $80\%$ mean purity down to $M \sim 10^{14}\,\mathrm{M}_\odot$ up to $z = 2$) and jointly deployed on **Euclid** (`entities/euclid`, candidate) Q1 data to produce 426 high-$\mathrm{S/N}$ detections at $0.2 \leq z_p \leq 1.5$ plus 58 detections at $1.5 \leq z \leq 2$.[^euclid-2019][^euclid-2026b]

## Relevance

AMICO serves as both the primary cluster-finding engine for **KiDS-DR3** (`entities/kids-dr3`, candidate) cosmology and one of the two official cluster detection algorithms selected for the **Euclid** (`entities/euclid`, candidate) wide photometric survey.[^maturi-2019][^euclid-2019] In KiDS-DR3, AMICO's probabilistic membership outputs enabled data-driven mock catalogues that preserve survey masks and spatial correlations to characterize the model-independent selection function, demonstrating that $\lambda^*$ and $\lambda$ remain unbiased across redshift whereas amplitude $A$ suffers Malmquist bias near the completeness limit at $z > 0.3$.[^maturi-2019] Subsequent stacked **Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) calibration of 6962 AMICO KiDS-DR3 clusters ($0.1 \le z < 0.6$) established power-law **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) scalings down to $M_{200,\mathrm{c}} \sim 2 \times 10^{13}\,M_\odot/h$ at $z = 0.2$ and $\sim 5 \times 10^{13}\,M_\odot/h$ at $z = 0.5$, with steeper slopes ($\beta = 1.99 \pm 0.10$ for $A$; $\beta = 1.71 \pm 0.08$ for $\lambda^*$) than red-sequence finders due to AMICO's fixed-aperture kernel.[^bellagamba-2019]

These calibrated KiDS-DR3 AMICO catalogues have delivered competitive cosmological constraints across multiple probes: a joint counts and stacked weak-lensing analysis of 3652 clusters ($\lambda^* \ge 20$, $z \in [0.1, 0.6]$) yielded $\Omega_{\rm m} = 0.24^{+0.03}_{-0.04}$, $\sigma_8 = 0.86^{+0.07}_{-0.07}$, and $S_8 = 0.78^{+0.04}_{-0.04}$, consistent within $1\sigma$ with **Planck** (`entities/planck`, candidate) and cosmic shear probes while in tension with the lower $S_8 = 0.65^{+0.04}_{-0.04}$ from **DES** (`entities/des`, candidate) cluster counts and weak lensing ([Abbott et al. 2020](../sources/abbott-2020.md)).[^lesci-2022a] An independent analysis of the redshift-space two-point correlation function across 4934 AMICO KiDS-DR3 clusters ($\lambda^* > 15$, purity $>97\%$) similarly recovered $S_8$ consistent within $1\sigma$ with Planck and constrained the mass-richness normalization $\alpha$ consistently with the counts and weak-lensing result.[^lesci-2022b]

For **Euclid** (`entities/euclid`, candidate), AMICO's completeness, **Miscentering** (`concepts/miscentering`, candidate), and redshift uncertainties are directly incorporated into weak-lensing mass-bias calibration tests with **COMB-CL** (`entities/comb-cl`, candidate) on **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) mocks, showing that ensemble average maximum-likelihood mass biases for AMICO-like clusters remain consistent with the ideal large-scale structure and shape-noise baseline.[^euclid-2025a] On real Euclid Quick Data Release (Q1) observations across EDFF, EDFS, and EDFN, joint **AMICO** and **PZWav** (`entities/pzwav`, candidate) runs produced 426 high-$\mathrm{S/N}$ clusters at $0.2 \leq z_p \leq 1.5$ (349 matched to external counterparts, 77 new candidates, and 20 flagged as likely spurious) and 15 visually confirmed high-redshift overdensities among 58 detections at $1.5 \leq z \leq 2$.[^euclid-2026b]

## Related

- **PZWav** (`entities/pzwav`, candidate) — Adaptive wavelet cluster finder co-selected with AMICO for the Euclid cluster pipeline and run jointly on Q1 data.[^euclid-2019][^euclid-2026b]
- **Euclid** (`entities/euclid`, candidate) — Wide and deep space survey adopting AMICO and PZWav for optical/NIR galaxy cluster detection up to $z = 2$.[^euclid-2019][^euclid-2026b]
- **KiDS-DR3** (`entities/kids-dr3`, candidate) — Kilo-Degree Survey data release where AMICO generated the 7988-cluster catalogue used for selection-function, weak-lensing mass, counts, and clustering analyses.[^maturi-2019][^bellagamba-2019][^lesci-2022a][^lesci-2022b]
- **redMaPPer** (`entities/redmapper`, candidate) — Red-sequence optical cluster finder cross-checked against AMICO in SDSS-DR8/KiDS-DR3 overlap and contrasted with colour-free detection.[^maturi-2019]
- **WaZP** (`entities/wazp`, candidate) — Non-parametric (2+1)D wavelet cluster finder applied to **DES Year 1** (`entities/des-y1`, candidate) that likewise operates without assuming a red sequence or parametric matched-filter profile.[^aguena-2021]
- **Copacabana** (`entities/copacabana`, candidate) — Bayesian probabilistic membership assignment method operating on both red and blue galaxies independent of cluster-finder selection.[^esteves-2025]
- **COMB-CL** (`entities/comb-cl`, candidate) — Official Euclid weak-lensing cluster mass estimation pipeline tested with AMICO-like completeness, miscentering, and redshift uncertainty models on **DEMNUni-Cov** (`entities/demnuni-cov`, candidate).[^euclid-2025a]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — Cosmological analysis library (`CBL` V5.3/V5.4) used to extract counts, weak-lensing, and clustering constraints from the AMICO KiDS-DR3 catalogues.[^lesci-2022a][^lesci-2022b]
- **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) — Forward-modelling framework calibrating **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate), **Projection Effects** (`concepts/projection-effects`, candidate), miscentring, and baryonic biases for Euclid richness-selected clusters.[^euclid-2026]
- **Cluster Richness** (`concepts/cluster-richness`, candidate) — Probabilistic optical mass proxy ($\lambda$, $\lambda^*$) computed from AMICO galaxy membership probabilities.[^maturi-2019][^bellagamba-2019]
- **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) — Scaling relations of AMICO amplitude $A$ and richness $\lambda^*$ against $M_{200,\mathrm{c}}$ calibrated via stacked weak lensing and clustering.[^bellagamba-2019][^lesci-2022a][^lesci-2022b]
- **S8 Tension** (`concepts/s8-tension`, candidate) — Cosmological $S_8$ constraint from AMICO KiDS-DR3 counts + weak lensing ($S_8 = 0.78^{+0.04}_{-0.04}$) and clustering relative to **Planck** (`entities/planck`, candidate) and **DES** (`entities/des`, candidate) clusters.[^lesci-2022a][^lesci-2022b]

## Source History

- [bellagamba-2018](../sources/bellagamba-2018.md) — Introduced AMICO's linear optimal matched-filter formalism, arbitrary $p_i(z)$ handling, mask integration, and iterative probabilistic membership cleaning, validated on idealized and cosmological mocks.[^bellagamba-2018]
- [euclid-2019](../sources/euclid-2019.md) — Benchmarked six blind detection codes in the fourth *Euclid* Cluster Finder Challenge and selected AMICO alongside **PZWav** (`entities/pzwav`, candidate) for the Euclid pipeline.[^euclid-2019]
- [maturi-2019](../sources/maturi-2019.md) — Constructed the 7988-cluster AMICO KiDS-DR3 catalogue without colour selection and built data-driven mocks to characterize purity, completeness, richness estimators ($\lambda, \lambda_*$), and redshift calibration.[^maturi-2019]
- [bellagamba-2019](../sources/bellagamba-2019.md) — Performed the first stacked weak-lensing mass calibration of AMICO KiDS-DR3 clusters ($0.1 \le z < 0.6$) for both amplitude $A$ and richness $\lambda^*$.[^bellagamba-2019]
- [aguena-2021](../sources/aguena-2021.md) — Described the non-parametric (2+1)D wavelet finder **WaZP** (`entities/wazp`, candidate) on **DES Year 1** (`entities/des-y1`, candidate) as an alternative to red-sequence and parametric matched-filter cluster finders.[^aguena-2021]
- [lesci-2022a](../sources/lesci-2022a.md) — Derived joint flat $\Lambda$CDM cosmological and mass-richness constraints from counts and stacked weak lensing of 3652 AMICO KiDS-DR3 clusters ($\lambda^* \ge 20$).[^lesci-2022a]
- [lesci-2022b](../sources/lesci-2022b.md) — Derived cosmological parameters and mass-richness normalization $\alpha$ from the redshift-space 2PCF of 4934 AMICO KiDS-DR3 clusters ($\lambda^* > 15$).[^lesci-2022b]
- [esteves-2025](../sources/esteves-2025.md) — Introduced **Copacabana** (`entities/copacabana`, candidate) for Bayesian probabilistic cluster membership assignment independent of cluster-finder selection.[^esteves-2025]
- [euclid-2025a](../sources/euclid-2025a.md) — Propagated AMICO-like cluster completeness, miscentering, and redshift uncertainties through **COMB-CL** (`entities/comb-cl`, candidate) on **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) to budget Euclid weak-lensing mass biases.[^euclid-2025a]
- [euclid-2026](../sources/euclid-2026.md) — Presented **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) to forward-model weak-lensing selection, projection, miscentring, and baryonic biases for Euclid richness-selected clusters.[^euclid-2026]
- [euclid-2026b](../sources/euclid-2026b.md) — Validated the joint AMICO + **PZWav** (`entities/pzwav`, candidate) Euclid cluster workflow on real Q1 data, yielding 426 high-$\mathrm{S/N}$ detections at $0.2 \leq z_p \leq 1.5$ and 58 detections at $1.5 \leq z \leq 2$.[^euclid-2026b]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^bellagamba-2018]: AMICO: optimized detection of galaxy clusters in photometric surveys. Bellagamba, Fabio. 2018.
[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. Bellagamba, Fabio. 2019.
[^esteves-2025]: Copacabana: a probabilistic membership assignment method for galaxy clusters. Esteves, J. H. 2025.
[^euclid-2019]: Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection. Euclid Collaboration. 2019.
[^euclid-2025a]: Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters. Euclid Collaboration. 2025.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^euclid-2026b]: Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow. Euclid Collaboration. 2026.
[^lesci-2022a]: AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing. Lesci, G. F. 2022.
[^lesci-2022b]: AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering. Lesci, G. F. 2022.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Maturi, Matteo. 2019.
