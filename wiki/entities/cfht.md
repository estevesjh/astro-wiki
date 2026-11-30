---
type: Entity
title: "Canada-France-Hawaii Telescope (CFHT)"
description: "A 3.6-meter optical and near-infrared telescope widely used for prime-focus wide-field imaging and cluster spectroscopy in weak-lensing mass calibration, galaxy cluster surveys, and galaxy evolution studies."
tags: ["telescope", "galaxy-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:30Z }
sources:
  - id: "balogh-2000"
    resource: "../sources/balogh-2000.md"
    title: "The Origin of Star Formation Gradients in Rich Galaxy Clusters"
    author: "human:balogh-michael-l"
    last_modified: 2000-01-01T00:00:00Z
  - id: "bildfell-2008"
    resource: "../sources/bildfell-2008.md"
    title: "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters"
    author: "human:bildfell-chris"
    last_modified: 2008-01-01T00:00:00Z
  - id: "euclid-2026a"
    resource: "../sources/euclid-2026a.md"
    title: "Euclid Quick Data Release (Q1): I. Data release overview"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "hoekstra-2015"
    resource: "../sources/hoekstra-2015.md"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra-henk"
    last_modified: 2015-01-01T00:00:00Z
  - id: "limousin-2010"
    resource: "../sources/limousin-2010.md"
    title: "MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54"
    author: "human:limousin-m"
    last_modified: 2010-01-01T00:00:00Z
  - id: "loh-2008"
    resource: "../sources/loh-2008.md"
    title: "The Color Bimodality in Galaxy Clusters since z ~ 0.9"
    author: "human:loh-yeong-shang"
    last_modified: 2008-01-01T00:00:00Z
  - id: "smith-2005"
    resource: "../sources/smith-2005.md"
    title: "Evolution since z = 1 of the Morphology-Density Relation for Galaxies"
    author: "human:smith-graham-p"
    last_modified: 2005-01-01T00:00:00Z
  - id: "umetsu-2011"
    resource: "../sources/umetsu-2011.md"
    title: "A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data"
    author: "human:keiichi-umetsu"
    last_modified: 2011-01-01T00:00:00Z
  - id: "von-der-linden-2014b"
    resource: "../sources/von-der-linden-2014b.md"
    title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
    author: "human:von-der-linden-anja"
    last_modified: 2014-01-01T00:00:00Z
---

# Canada-France-Hawaii Telescope (CFHT)

## Overview

The **Canada-France-Hawaii Telescope (CFHT)** is a $3.6\,\mathrm{m}$ ground-based observatory that plays a central role across optical and near-infrared studies of galaxy clusters, gravitational lensing, and galaxy evolution.[^loh-2008][^hoekstra-2015][^balogh-2000] Equipped with wide-field prime-focus optical cameras—including **MegaCam** (`entities/megacam`, candidate) (also referred to as MegaPrime) and the earlier **CFH12K** (`entities/cfh12k`, candidate) mosaic—as well as the WIRCAM near-infrared imager, CFHT has supplied multi-band imaging for cluster weak-lensing mass calibration, photometric redshift estimation, brightest cluster galaxy (BCG) surface-brightness profiling, and red-sequence cluster finding.[^von-der-linden-2014b][^limousin-2010][^bildfell-2008][^loh-2008][^smith-2005]

In addition to cluster-targeted programs and earlier spectroscopic cluster surveys such as **CNOC1** (`entities/cnoc1`, candidate), CFHT contributes wide-field ground-based optical imaging to **UNIONS** (`entities/unions`, candidate) alongside [Pan-STARRS](../entities/pan-starrs.md) and [Subaru Telescope](../entities/subaru.md), supporting external optical calibration for [Euclid](../entities/euclid.md).[^balogh-2000][^euclid-2026a]

## Key Facts

- **Subtype:** telescope
- **Domain:** Optical/NIR wide-field imaging, cluster weak lensing, and galaxy evolution[^hoekstra-2015][^limousin-2010][^bildfell-2008]
- **Key Specifications:**
  - $3.6\,\mathrm{m}$ aperture telescope used for northern sky optical imaging in programs such as the **Red-Sequence Cluster Survey (RCS)** (`entities/rcs`, candidate) ($R_c, z'$ bands over $72\,\mathrm{deg}^2$ analyzed out of $\sim 100\,\mathrm{deg}^2$ total).[^loh-2008]
  - Wide-field optical cameras: **MegaCam** (`entities/megacam`, candidate) ($u^*, g', r'$ imaging, including 1-hour $r'$-band integrations for CCCP) and **CFH12K** (`entities/cfh12k`, candidate) ($B, V, R, I$ imaging).[^hoekstra-2015][^limousin-2010][^bildfell-2008][^smith-2005]
  - Near-infrared imaging with WIRCAM ($K$ band) for photometric redshifts and cluster luminosity mapping.[^limousin-2010]
  - Automated bias, flat-field, and zero-point reduction via **Elixir** (`entities/elixir`, candidate), with archival data distribution through the **Canadian Astronomical Data Centre (CADC)** (`entities/cadc`, candidate).[^bildfell-2008]

## Relevance

Across the compiled literature, CFHT serves as a workhorse facility linking cluster astrophysics and observational cosmology:

- **Weak-Lensing Mass Calibration & Mass Profiles:** CFHT $r'$-band imaging forms the backbone of 30 of the 50 clusters ($0.15 < z < 0.55$) in the **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate), underpinning updated weak-lensing mass calibrations that constrain the [Planck Collaboration / CMB](../entities/planck.md) [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) to $1 - b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$.[^hoekstra-2015] CFHT MegaPrime/MegaCam imaging was similarly combined with [Subaru Telescope](../entities/subaru.md) data in **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) to calibrate Sunyaev–Zel'dovich masses for 51 [ROSAT All-Sky Survey (RASS)](../entities/rass.md)-selected clusters.[^von-der-linden-2014b] It has also been used in wide-field cluster weak-lensing studies and combined with [Hubble Space Telescope (HST)](../entities/hst.md) ACS and Subaru observations for joint strong- and weak-lensing mass reconstructions (e.g., MACS J1423.8+2404 at $z = 0.545$).[^umetsu-2011][^limousin-2010]
- **Cluster Galaxy Evolution & BCGs:** CFHT spectroscopy for **CNOC1** (`entities/cnoc1`, candidate) (12 X-ray luminous clusters at $0.19 < z < 0.45$) established radial gradients in [OII]$\lambda 3727$ star formation and colors explained by gradual [Galaxy Quenching](../concepts/galaxy-quenching.md).[^balogh-2000] CFH12K $BVRI$ mosaics around Cl 0024+1654 supported measurements of the [Morphology-Density Relation](../concepts/morphology-density-relation.md) at $z \simeq 1$, while CFHT MegaCam and CFH12K imaging of 48 CCCP clusters showed that 25% of [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) host extended blue star-forming cores exclusively in relaxed cool-core systems.[^smith-2005][^bildfell-2008] At $0.45 < z_{\mathrm{ph}} < 0.90$, CFHT $R_c, z'$ imaging for **RCS** (`entities/rcs`, candidate) traced cluster color bimodality across $\sim 1000$ clusters.[^loh-2008]
- **Space-Survey Synergy:** Through **UNIONS** (`entities/unions`, candidate), CFHT optical data complement [Euclid](../entities/euclid.md) Quick Data Release (Q1) external ground-based coverage.[^euclid-2026a]

## Related

- [Subaru Telescope](../entities/subaru.md) — Paired with CFHT for wide-field weak-lensing shear, [Photometric Redshifts](../concepts/photometric-redshifts.md), and **UNIONS** (`entities/unions`, candidate) optical survey coverage.[^euclid-2026a][^hoekstra-2015][^von-der-linden-2014b][^limousin-2010]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based ACS and WFPC2 imaging complemented by CFHT ground-based multi-band photometry and wide-field lensing.[^limousin-2010][^smith-2005]
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster masses calibrated using CFHT-based CCCP and WtG weak-lensing mass measurements.[^hoekstra-2015][^von-der-linden-2014b]
- [Euclid](../entities/euclid.md) — Receives ground-based optical support from **UNIONS** (`entities/unions`, candidate), which combines CFHT, [Pan-STARRS](../entities/pan-starrs.md), and [Subaru Telescope](../entities/subaru.md) data.[^euclid-2026a]
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — Major CFHT cluster sample for weak-lensing mass calibration and BCG optical color profiling.[^hoekstra-2015][^bildfell-2008]
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — Weak-lensing cluster mass calibration project utilizing CFHT MegaPrime/MegaCam imaging.[^von-der-linden-2014b]
- **Red-Sequence Cluster Survey (RCS)** (`entities/rcs`, candidate) — Northern $R_c, z'$ imaging conducted on CFHT to build a $\sim 1000$-cluster sample at $0.45 < z_{\mathrm{ph}} < 0.90$.[^loh-2008]
- **CNOC1** (`entities/cnoc1`, candidate) — Spectroscopic cluster and field redshift survey obtained at CFHT.[^balogh-2000]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Constrained via CFHT weak-lensing mass calibration of Planck SZ clusters.[^hoekstra-2015][^von-der-linden-2014b]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Optical surface-brightness and color profiles measured in 48 CCCP clusters with CFHT MegaCam and CFH12K.[^bildfell-2008]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Measured at $z \simeq 1$ using HST/WFPC2 combined with CFHT/CFH12K $BVRI$ field imaging.[^smith-2005]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Radial star-formation gradients measured in CFHT CNOC1 spectra.[^balogh-2000]

## Source History

- [euclid-2026a](../sources/euclid-2026a.md) — Notes CFHT as a contributing facility to **UNIONS** (`entities/unions`, candidate) ground-based optical external data for Euclid Q1.[^euclid-2026a]
- [hoekstra-2015](../sources/hoekstra-2015.md) — Uses CFHT $r'$-band imaging for 30 CCCP clusters to update weak-lensing masses and constrain Planck $1 - b$.[^hoekstra-2015]
- [von-der-linden-2014b](../sources/von-der-linden-2014b.md) — Uses CFHT MegaPrime/MegaCam optical imaging within Weighing the Giants to calibrate Planck SZ cluster masses.[^von-der-linden-2014b]
- [umetsu-2011](../sources/umetsu-2011.md) — Cites CFHT for wide-field prime-focus cluster weak-lensing imaging.[^umetsu-2011]
- [limousin-2010](../sources/limousin-2010.md) — Uses CFHT MegaCam ($u^*$) and WIRCAM ($K$) imaging of MACS J1423.8+2404 for photometric redshifts and $K$-band luminosity mapping.[^limousin-2010]
- [bildfell-2008](../sources/bildfell-2008.md) — Uses CFHT MegaCam ($g', r'$) and CFH12K ($B, R$) imaging (processed with **Elixir** (`entities/elixir`, candidate)) to study BCG color profiles in 48 CCCP clusters.[^bildfell-2008]
- [loh-2008](../sources/loh-2008.md) — Uses the $3.6\,\mathrm{m}$ CFHT for northern $R_c, z'$ imaging in the Red-Sequence Cluster Survey.[^loh-2008]
- [smith-2005](../sources/smith-2005.md) — Uses panoramic CFHT/CFH12K $BVRI$ imaging of the Cl 0024 field alongside HST/WFPC2 to measure the $z \simeq 1$ morphology–density relation.[^smith-2005]
- [balogh-2000](../sources/balogh-2000.md) — Uses CFHT spectroscopy from CNOC1 for 12 clusters ($0.19 < z < 0.45$) to explain radial star-formation gradients via gas-consumption quenching.[^balogh-2000]

[^balogh-2000]: The Origin of Star Formation Gradients in Rich Galaxy Clusters. human:balogh-michael-l. 2000.
[^bildfell-2008]: Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters. human:bildfell-chris. 2008.
[^euclid-2026a]: Euclid Quick Data Release (Q1): I. Data release overview. human:euclid-collaboration. 2026.
[^hoekstra-2015]: The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses. human:hoekstra-henk. 2015.
[^limousin-2010]: MACS J1423.8+2404: gravitational lensing by a massive, relaxed cluster of galaxies at z = 0.54. human:limousin-m. 2010.
[^loh-2008]: The Color Bimodality in Galaxy Clusters since z ~ 0.9. human:loh-yeong-shang. 2008.
[^smith-2005]: Evolution since z = 1 of the Morphology-Density Relation for Galaxies. human:smith-graham-p. 2005.
[^umetsu-2011]: A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data. human:keiichi-umetsu. 2011.
[^von-der-linden-2014b]: Robust weak-lensing mass calibration of Planck galaxy clusters. human:von-der-linden-anja. 2014.
