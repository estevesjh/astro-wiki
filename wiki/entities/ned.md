---
type: Entity
title: "NASA/IPAC Extragalactic Database (NED)"
description: "An archival extragalactic database providing redshifts, distances, classifications, Galactic extinction values, and literature cross-identifications for galaxies, AGN, and galaxy clusters."
tags: ["catalog", "extragalactic"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:27:41Z }
sources:
  - id: "blanton-2009"
    resource: "../sources/blanton-2009.md"
    title: "Physical Properties and Environments of Nearby Galaxies"
    author: "human:blanton-michael-r"
    last_modified: 2009-01-01T00:00:00Z
  - id: "dressler-1997"
    resource: "../sources/dressler-1997.md"
    title: "Evolution since z = 0.5 of the Morphology-Density Relation for Clusters of Galaxies"
    author: "human:dressler-alan"
    last_modified: 1997-01-01T00:00:00Z
  - id: "ellis-1997"
    resource: "../sources/ellis-1997.md"
    title: "The Homogeneity of Spheroidal Populations in Distant Clusters"
    author: "human:ellis-richard-s"
    last_modified: 1997-01-01T00:00:00Z
  - id: "ferrarese-2000"
    resource: "../sources/ferrarese-2000.md"
    title: "A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies"
    author: "human:ferrarese-laura"
    last_modified: 2000-01-01T00:00:00Z
  - id: "fraser-mckelvie-2018"
    resource: "../sources/fraser-mckelvie-2018.md"
    title: "Multiple mechanisms quench passive spiral galaxies"
    author: "human:fraser-mckelvie-amelia"
    last_modified: 2018-01-01T00:00:00Z
  - id: "gilmour-2009"
    resource: "../sources/gilmour-2009.md"
    title: "The distribution of active galactic nuclei in a large sample of galaxy clusters"
    author: "human:gilmour-r"
    last_modified: 2009-01-01T00:00:00Z
  - id: "haggard-2010"
    resource: "../sources/haggard-2010.md"
    title: "The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey"
    author: "human:haggard-daryl"
    last_modified: 2010-01-01T00:00:00Z
  - id: "maughan-2008"
    resource: "../sources/maughan-2008.md"
    title: "Images, Structural Properties, and Metal Abundances of Galaxy Clusters Observed with Chandra ACIS-I at 0.1 &lt; z &lt; 1.3"
    author: "human:maughan-b-j"
    last_modified: 2008-01-01T00:00:00Z
  - id: "mehrtens-2012"
    resource: "../sources/mehrtens-2012.md"
    title: "The XMM Cluster Survey: optical analysis methodology and the first data release"
    author: "human:mehrtens-nicola"
    last_modified: 2012-01-01T00:00:00Z
  - id: "oh-2018"
    resource: "../sources/oh-2018.md"
    title: "KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment"
    author: "human:oh-sree"
    last_modified: 2018-01-01T00:00:00Z
  - id: "rossetti-2016"
    resource: "../sources/rossetti-2016.md"
    title: "Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset"
    author: "human:rossetti-m"
    last_modified: 2016-01-01T00:00:00Z
---

# NASA/IPAC Extragalactic Database (NED)

## Overview

The NASA/IPAC Extragalactic Database (NED) is an external extragalactic catalog and literature data service widely used across observational galaxy evolution, AGN, and galaxy cluster studies to compile spectroscopic redshifts, redshift-independent distances, host galaxy properties, classical morphological classifications, and foreground Galactic extinction values.[^fraser-mckelvie-2018][^oh-2018][^blanton-2009][^ferrarese-2000][^dressler-1997] In multiwavelength X-ray, Sunyaev-Zeldovich (SZ), and optical cluster surveys, NED serves as a standard cross-matching reference for resolving ambiguous cluster counterparts, identifying bright X-ray point sources, and distinguishing newly discovered clusters from previously cataloged systems.[^rossetti-2016][^mehrtens-2012][^gilmour-2009][^maughan-2008]

## Key Facts

- **Subtype:** catalog
- **Domain:** Extragalactic astronomy, galaxy evolution, and galaxy clusters[^blanton-2009][^maughan-2008]
- **Key Data Products Provided:** Spectroscopic and published redshifts, redshift-independent distances, foreground Galactic extinction and $A_B$ reddening values, visual morphological classifications, host galaxy properties, and literature X-ray temperature ($T_{\rm X}$) cross-identifications.[^fraser-mckelvie-2018][^oh-2018][^mehrtens-2012][^blanton-2009][^ferrarese-2000][^dressler-1997][^ellis-1997]

## Relevance

Across the compiled studies in this wiki, NED acts as a foundational archival cross-matching and homogenization layer rather than a primary imaging survey:

- **Cluster Redshift & Counterpart Identification:** Archival X-ray cluster samples from [Chandra X-ray Observatory](../entities/chandra.md) and [XCS](../entities/xcs.md) cross-match cluster coordinates against NED (for example within $5\arcmin$ or $10\arcmin$ of the X-ray aimpoint) to retrieve published spectroscopic redshifts, cross-identify bright point sources, and verify newly discovered clusters or literature $T_{\rm X}$ measurements alongside **X-Ray Clusters Database (BAX)** (`entities/bax`, candidate).[^mehrtens-2012][^gilmour-2009][^maughan-2008]
- **BCG & Optical Follow-up Outside Major Footprints:** In [Planck Collaboration / CMB](../entities/planck.md) PSZ1 cluster follow-up, NED is combined with [SDSS](../entities/sdss.md), [2MASS](../entities/2mass.md), and **DSS** (`entities/dss`, candidate) to resolve ambiguous brightest cluster galaxies (BCGs) and identify BCGs for 16 clusters lying outside the [SDSS](../entities/sdss.md) footprint.[^rossetti-2016]
- **Wide-Field Galaxy, AGN & Cluster Member Catalogs:** Spectroscopic surveys such as **KYDISC** (`entities/kydisc`, candidate) record NED among the redshift provenance sources ($z_{\rm origin}$) for cluster members, while the **Chandra Multiwavelength Project (ChaMP)** (`entities/champ`, candidate) combines NED spectroscopy with [SDSS](../entities/sdss.md) DR7 to measure the field X-ray AGN fraction out to $z = 0.7$.[^oh-2018][^haggard-2010]
- **Local Galaxy Distances, Morphology & Extinction:** Local Universe studies rely on NED for redshift-independent distances in passive spiral selection, classical morphological classifications alongside **Third Reference Catalogue of Bright Galaxies (RC3)** (`entities/rc3`, candidate), host galaxy compilations for supermassive black hole scaling relations, and foreground Galactic extinction corrections in intermediate-redshift [Hubble Space Telescope (HST)](../entities/hst.md) cluster fields.[^fraser-mckelvie-2018][^blanton-2009][^ferrarese-2000][^dressler-1997][^ellis-1997]

## Related

- [SDSS](../entities/sdss.md) — Frequently paired with NED for optical spectroscopy, photometry, and BCG identification inside and outside the SDSS footprint.[^rossetti-2016][^haggard-2010]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival cluster and ChaMP X-ray studies cross-match NED for cluster redshifts, AGN spectroscopy, and point-source identifications.[^haggard-2010][^gilmour-2009][^maughan-2008]
- [XCS](../entities/xcs.md) — Cross-matched XCS-DR1 candidates against NED and BAX to identify newly discovered clusters and prior $T_{\rm X}$ measurements.[^mehrtens-2012]
- **X-Ray Clusters Database (BAX)** (`entities/bax`, candidate) — Complementary X-ray cluster database used alongside NED in XCS-DR1 and Chandra archival cluster compilations.[^mehrtens-2012][^maughan-2008]
- **Third Reference Catalogue of Bright Galaxies (RC3)** (`entities/rc3`, candidate) — Used alongside NED for classical visual morphological classifications and host galaxy properties.[^blanton-2009][^ferrarese-2000]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — NED archival data assist in resolving ambiguous BCGs and locating BCGs outside the SDSS footprint.[^rossetti-2016]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — NED supplied Galactic extinction values for the 10-cluster HST WFPC-2 study of morphology-density evolution.[^dressler-1997]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — NED distances and spectroscopic redshifts support local passive-spiral and KYDISC cluster-quenching samples.[^fraser-mckelvie-2018][^oh-2018]

## Source History

- [fraser-mckelvie-2018](../sources/fraser-mckelvie-2018.md) — Cited NED (via Bonne et al. 2015) as the source of redshift-independent distances for local passive spiral galaxies.[^fraser-mckelvie-2018]
- [oh-2018](../sources/oh-2018.md) — Included NED among the spectroscopic redshift provenance sources ($z_{\rm origin}$) in the KYDISC 14-cluster catalog.[^oh-2018]
- [rossetti-2016](../sources/rossetti-2016.md) — Used NED to resolve ambiguous BCGs and identify BCGs for 16 Planck PSZ1 clusters outside the SDSS footprint.[^rossetti-2016]
- [mehrtens-2012](../sources/mehrtens-2012.md) — Cross-matched XCS-DR1 clusters against NED (with BAX) to flag new cluster discoveries and literature $T_{\rm X}$ values.[^mehrtens-2012]
- [haggard-2010](../sources/haggard-2010.md) — Cross-correlated Extended ChaMP fields with NED for additional optical spectroscopy and redshifts to $z = 0.7$.[^haggard-2010]
- [blanton-2009](../sources/blanton-2009.md) — Used NED (with RC3) for classical visual morphological classifications of nearby red-sequence galaxies.[^blanton-2009]
- [gilmour-2009](../sources/gilmour-2009.md) — Queried NED for cluster redshifts ($z > 0.1$ within $5\arcmin$ of the aimpoint) and bright X-ray source identifications.[^gilmour-2009]
- [maughan-2008](../sources/maughan-2008.md) — Cross-matched 115 Chandra ACIS-I cluster targets with NED within $10\arcmin$ of the aimpoint for redshifts.[^maughan-2008]
- [ferrarese-2000](../sources/ferrarese-2000.md) — Utilized NED when compiling host galaxy properties for the black hole mass–velocity dispersion sample.[^ferrarese-2000]
- [dressler-1997](../sources/dressler-1997.md) — Obtained Galactic extinction values from NED for 10 intermediate-redshift ($0.36 < z < 0.57$) cluster fields.[^dressler-1997]
- [ellis-1997](../sources/ellis-1997.md) — Obtained foreground Galactic $A_B$ reddening values from NED for three $z \simeq 0.54$ clusters.[^ellis-1997]

[^blanton-2009]: Physical Properties and Environments of Nearby Galaxies. human:blanton-michael-r. 2009.
[^dressler-1997]: Evolution since z = 0.5 of the Morphology-Density Relation for Clusters of Galaxies. human:dressler-alan. 1997.
[^ellis-1997]: The Homogeneity of Spheroidal Populations in Distant Clusters. human:ellis-richard-s. 1997.
[^ferrarese-2000]: A Fundamental Relation between Supermassive Black Holes and Their Host Galaxies. human:ferrarese-laura. 2000.
[^fraser-mckelvie-2018]: Multiple mechanisms quench passive spiral galaxies. human:fraser-mckelvie-amelia. 2018.
[^gilmour-2009]: The distribution of active galactic nuclei in a large sample of galaxy clusters. human:gilmour-r. 2009.
[^haggard-2010]: The Field X-ray AGN Fraction to z = 0.7 from the Chandra Multiwavelength Project and the Sloan Digital Sky Survey. human:haggard-daryl. 2010.
[^maughan-2008]: Images, Structural Properties, and Metal Abundances of Galaxy Clusters Observed with Chandra ACIS-I at 0.1 &lt; z &lt; 1.3. human:maughan-b-j. 2008.
[^mehrtens-2012]: The XMM Cluster Survey: optical analysis methodology and the first data release. human:mehrtens-nicola. 2012.
[^oh-2018]: KYDISC: Galaxy Morphology, Quenching, and Mergers in the Cluster Environment. human:oh-sree. 2018.
[^rossetti-2016]: Measuring the dynamical state of Planck SZ-selected clusters: X-ray peak - BCG offset. human:rossetti-m. 2016.
