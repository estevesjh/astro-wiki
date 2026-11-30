---
type: Entity
title: "New York University Value-Added Galaxy Catalog (NYU-VAGC)"
description: "Value-added catalog of SDSS galaxies providing improved photometric reductions, completeness masks, K-corrections, and multi-survey cross-matches across SDSS data releases."
tags: ["catalog", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:28:01Z }
sources:
  - id: "blanton-2007"
    resource: "../sources/blanton-2007.md"
    title: "K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared"
    author: "human:blanton-michael-r"
    last_modified: 2007-01-01T00:00:00Z
  - id: "calderon-2018"
    resource: "../sources/calderon-2018.md"
    title: "Small- and large-scale galactic conformity in SDSS DR7"
    author: "human:calderon-victor-f"
    last_modified: 2018-01-01T00:00:00Z
  - id: "hearin-2015"
    resource: "../sources/hearin-2015.md"
    title: "Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias"
    author: "human:hearin-andrew-p"
    last_modified: 2015-01-01T00:00:00Z
  - id: "kauffmann-2013"
    resource: "../sources/kauffmann-2013.md"
    title: "A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation"
    author: "human:kauffmann-guinevere"
    last_modified: 2013-01-01T00:00:00Z
  - id: "mahajan-2011"
    resource: "../sources/mahajan-2011.md"
    title: "The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies"
    author: "human:mahajan-smriti"
    last_modified: 2011-01-01T00:00:00Z
  - id: "man-2019"
    resource: "../sources/man-2019.md"
    title: "The dependence of AGN activity on environment in SDSS"
    author: "human:man-zhong-yi"
    last_modified: 2019-01-01T00:00:00Z
  - id: "mandelbaum-2005"
    resource: "../sources/mandelbaum-2005.md"
    title: "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing"
    author: "human:mandelbaum-rachel"
    last_modified: 2005-01-01T00:00:00Z
  - id: "roberts-2017"
    resource: "../sources/roberts-2017.md"
    title: "Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies"
    author: "human:roberts-ian-d"
    last_modified: 2017-01-01T00:00:00Z
  - id: "ross-2015"
    resource: "../sources/ross-2015.md"
    title: "The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15"
    author: "human:ross-ashley-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "schawinski-2014"
    resource: "../sources/schawinski-2014.md"
    title: "The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies"
    author: "human:schawinski-kevin"
    last_modified: 2014-01-01T00:00:00Z
  - id: "skibba-2011"
    resource: "../sources/skibba-2011.md"
    title: "Are Brightest Halo Galaxies Central Galaxies?"
    author: "human:ramin-a-skibba"
    last_modified: 2011-01-01T00:00:00Z
  - id: "smethurst-2015"
    resource: "../sources/smethurst-2015.md"
    title: "Galaxy Zoo: evidence for diverse star formation histories through the green valley"
    author: "human:smethurst-r-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "van-den-bosch-2008"
    resource: "../sources/van-den-bosch-2008.md"
    title: "The importance of satellite quenching for the build-up of the red sequence of present-day galaxies"
    author: "human:van-den-bosch-frank-c"
    last_modified: 2008-01-01T00:00:00Z
  - id: "weinmann-2006a"
    resource: "../sources/weinmann-2006a.md"
    title: "Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass"
    author: "human:weinmann-simone-m"
    last_modified: 2006-01-01T00:00:00Z
  - id: "yang-2007"
    resource: "../sources/yang-2007.md"
    title: "Galaxy Groups in the SDSS DR4. I. The Catalog and Basic Properties"
    author: "human:yang-xiaohu"
    last_modified: 2007-01-01T00:00:00Z
---

# New York University Value-Added Galaxy Catalog (NYU-VAGC)

## Overview
The New York University Value-Added Galaxy Catalog (NYU-VAGC) is a widely used value-added galaxy catalog built upon the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Main Galaxy Sample across multiple data releases, including DR2[^weinmann-2006a], DR4[^yang-2007][^skibba-2011], and DR7[^kauffmann-2013][^roberts-2017]. It supplies improved photometric reductions, galactic extinctions, angular completeness masks, stellar masses, and $K$-corrected (and evolution-corrected) absolute magnitudes computed with **kcorrect** (`entities/kcorrect`, candidate)[^mandelbaum-2005][^blanton-2007][^yang-2007][^van-den-bosch-2008][^mahajan-2011][^roberts-2017].

In addition to optical photometry and spectroscopy from [SDSS](../entities/sdss.md), NYU-VAGC provides sample selection and multi-wavelength cross-matching with [2MASS](../entities/2mass.md) and [GALEX](../entities/galex.md)[^blanton-2007][^schawinski-2014]. Across the low-redshift galaxy-evolution and large-scale-structure literature, it serves as the standard parent dataset for volume-limited galaxy samples, halo-based galaxy group catalogs, weak-lensing lens catalogs, and baryon acoustic oscillation clustering samples[^mandelbaum-2005][^yang-2007][^kauffmann-2013][^ross-2015].

## Key Facts
- **Subtype:** catalog
- **Domain:** Galaxy evolution, galaxy groups, large-scale structure, and weak lensing[^mandelbaum-2005][^yang-2007][^ross-2015][^man-2019]
- **Key Specifications:** Spans SDSS DR2 ($0.01 \le z \le 0.20$, $r < 18$)[^weinmann-2006a], DR4 ($\sim 4514\,\mathrm{deg}^2$, $0.01 \le z \le 0.20$, $m_r < 17.77$)[^yang-2007][^van-den-bosch-2008], and DR7 ($\sim 700\,000$ galaxies, including the `dr72` parent sample over $0.01 < z < 0.5$ with $r < 17.6$ and $-24 < M_r < -16$, as well as the `safe0` large-scale structure catalog)[^kauffmann-2013][^ross-2015][^roberts-2017]; provides $z=0.0$ and $z=0.1$ $K$-corrections, angular masks, and cross-matches to [2MASS](../entities/2mass.md) and [GALEX](../entities/galex.md)[^blanton-2007][^van-den-bosch-2008][^schawinski-2014][^smethurst-2015].

## Relevance
NYU-VAGC serves as the primary parent catalog for halo-based galaxy group finding with the Yang et al. (2005a, 2007) algorithms across SDSS DR2, DR4 (301,237 systems), and DR7[^weinmann-2006a][^yang-2007][^man-2019]. These NYU-VAGC-derived group and volume-limited catalogs underpin studies of [Galaxy Quenching](../concepts/galaxy-quenching.md) in central and satellite galaxies[^weinmann-2006a][^van-den-bosch-2008], cluster backsplash quenching and dynamical pre-processing[^mahajan-2011][^roberts-2017], AGN environmental dependence[^man-2019], [Miscentering](../concepts/miscentering.md) and the central galaxy paradigm[^skibba-2011], and 1-halo and 2-halo galactic conformity as a probe of [Halo Assembly Bias](../concepts/assembly-bias.md)[^kauffmann-2013][^hearin-2015][^calderon-2018].

Beyond group and environmental catalogs, NYU-VAGC supports SED template construction for **kcorrect** (`entities/kcorrect`, candidate) (`v1_11` and `v4_1_4`)[^mandelbaum-2005][^blanton-2007], green-valley star-formation-history modeling with **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) and **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate)[^schawinski-2014][^smethurst-2015], [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) distance measurements at $z_{\mathrm{eff}} = 0.15$ from 63,163 galaxies over $6813\,\mathrm{deg}^2$[^ross-2015], and [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) systematic calibration tests with 259,609 spectroscopic lenses[^mandelbaum-2005].

## Related
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary spectroscopic and optical imaging survey underlying NYU-VAGC[^yang-2007][^roberts-2017]
- [2MASS](../entities/2mass.md) — near-infrared survey cross-matched within NYU-VAGC for $JHK_s$ photometry[^blanton-2007][^schawinski-2014]
- [GALEX](../entities/galex.md) — ultraviolet survey cross-matched with NYU-VAGC galaxies for SED modeling and quenching studies[^blanton-2007][^smethurst-2015]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — supplementary external redshift source combined with NYU-VAGC in SDSS DR4 group catalogs[^yang-2007][^skibba-2011]
- **kcorrect** (`entities/kcorrect`, candidate) — software package used with and calibrated on NYU-VAGC for $K$-corrections and stellar masses[^mandelbaum-2005][^blanton-2007]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — physical process extensively studied using NYU-VAGC group and multi-wavelength catalogs[^van-den-bosch-2008][^schawinski-2014][^roberts-2017]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — tested via 1-halo and 2-halo galactic conformity in NYU-VAGC samples[^kauffmann-2013][^hearin-2015][^calderon-2018]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — measured at $z_{\mathrm{eff}} = 0.15$ using NYU-VAGC angular masks and $K$-corrected magnitudes[^ross-2015]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — calibrated against systematic errors using NYU-VAGC spectroscopic lens samples[^mandelbaum-2005]

## Source History
- [man-2019](../sources/man-2019.md) — used NYU-VAGC as the parent SDSS DR7 Main Galaxy Sample for an updated Yang et al. (2007) group catalog in AGN environment studies.[^man-2019]
- [calderon-2018](../sources/calderon-2018.md) — used NYU-VAGC for the SDSS DR7 large-scale structure sample and $k$-corrected absolute magnitudes in 1-halo and 2-halo conformity tests.[^calderon-2018]
- [roberts-2017](../sources/roberts-2017.md) — used NYU-VAGC ($\sim 700\,000$ SDSS DR7 galaxies) for stellar masses and $k$-corrected absolute magnitudes in satellite pre-processing analysis.[^roberts-2017]
- [hearin-2015](../sources/hearin-2015.md) — used NYU-VAGC isolated-primary conformity measurements from SDSS DR7 as an empirical benchmark for Bolshoi mock catalogs.[^hearin-2015]
- [ross-2015](../sources/ross-2015.md) — used NYU-VAGC $K$-corrected absolute magnitudes and angular masks (`safe0` catalog) to build a 63,163-galaxy SDSS DR7 BAO sample at $z_{\mathrm{eff}} = 0.15$.[^ross-2015]
- [smethurst-2015](../sources/smethurst-2015.md) — used NYU-VAGC for $z=0.0$ $k$-corrections and absolute magnitudes in Galaxy Zoo 2 green-valley SFH modeling.[^smethurst-2015]
- [schawinski-2014](../sources/schawinski-2014.md) — used NYU-VAGC for $z=0.0$ $K$-corrections and matched 2MASS $J$-band photometry in $ugJ$ quenching diagnostics.[^schawinski-2014]
- [kauffmann-2013](../sources/kauffmann-2013.md) — used the NYU-VAGC `dr72` parent catalog ($r < 17.6$, $0.01 < z < 0.5$) to build a volume-limited SDSS DR7 sample for galactic conformity analysis.[^kauffmann-2013]
- [mahajan-2011](../sources/mahajan-2011.md) — used NYU-VAGC for $g$- and $r$-band magnitudes, galactic extinctions, and $z=0.1$ $k$-corrections around 268 SDSS DR4 clusters.[^mahajan-2011]
- [skibba-2011](../sources/skibba-2011.md) — used NYU-VAGC SDSS DR4 data ($m_r < 17.77$, $\mathcal{C}_z > 0.7$) underlying the Yang et al. (2007) group catalog to test the central galaxy paradigm.[^skibba-2011]
- [van-den-bosch-2008](../sources/van-den-bosch-2008.md) — used NYU-VAGC $K$- and evolution-corrected ($z=0.1$) SDSS DR4 photometry for 344,348 galaxies in satellite quenching comparisons.[^van-den-bosch-2008]
- [blanton-2007](../sources/blanton-2007.md) — used NYU-VAGC for sample selection and cross-matching of SDSS, 2MASS, and GALEX galaxies in `kcorrect v4_1_4`.[^blanton-2007]
- [yang-2007](../sources/yang-2007.md) — applied an adaptive halo-based group finder to NYU-VAGC SDSS DR4 ($\sim 4514\,\mathrm{deg}^2$, $0.01 \le z \le 0.20$) to construct a catalog of 301,237 galaxy groups.[^yang-2007]
- [weinmann-2006a](../sources/weinmann-2006a.md) — used NYU-VAGC SDSS DR2 ($0.01 \le z \le 0.20$, $r < 18$) for $^{0.1}M_r$ and $^{0.1}r$ magnitudes in halo-based group studies.[^weinmann-2006a]
- [mandelbaum-2005](../sources/mandelbaum-2005.md) — used NYU-VAGC calibrated magnitudes and `kcorrect v1_11` $k$-corrections for 259,609 SDSS spectroscopic lens galaxies in galaxy-galaxy weak lensing.[^mandelbaum-2005]

[^blanton-2007]: K-Corrections and Filter Transformations in the Ultraviolet, Optical, and Near-Infrared. human:blanton-michael-r. 2007.
[^calderon-2018]: Small- and large-scale galactic conformity in SDSS DR7. human:calderon-victor-f. 2018.
[^hearin-2015]: Beyond halo mass: galactic conformity as a smoking gun of central galaxy assembly bias. human:hearin-andrew-p. 2015.
[^kauffmann-2013]: A re-examination of galactic conformity and a comparison with semi-analytic models of galaxy formation. human:kauffmann-guinevere. 2013.
[^mahajan-2011]: The velocity modulation of galaxy properties in and near clusters: quantifying the decrease in star formation in backsplash galaxies. human:mahajan-smriti. 2011.
[^man-2019]: The dependence of AGN activity on environment in SDSS. human:man-zhong-yi. 2019.
[^mandelbaum-2005]: Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing. human:mandelbaum-rachel. 2005.
[^roberts-2017]: Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies. human:roberts-ian-d. 2017.
[^ross-2015]: The clustering of the SDSS DR7 main Galaxy sample - I. A 4 per cent distance measure at z = 0.15. human:ross-ashley-j. 2015.
[^schawinski-2014]: The green valley is a red herring: Galaxy Zoo reveals two evolutionary pathways towards quenching of star formation in early- and late-type galaxies. human:schawinski-kevin. 2014.
[^skibba-2011]: Are Brightest Halo Galaxies Central Galaxies?. human:ramin-a-skibba. 2011.
[^smethurst-2015]: Galaxy Zoo: evidence for diverse star formation histories through the green valley. human:smethurst-r-j. 2015.
[^van-den-bosch-2008]: The importance of satellite quenching for the build-up of the red sequence of present-day galaxies. human:van-den-bosch-frank-c. 2008.
[^weinmann-2006a]: Properties of galaxy groups in the Sloan Digital Sky Survey - I. The dependence of colour, star formation and morphology on halo mass. human:weinmann-simone-m. 2006.
[^yang-2007]: Galaxy Groups in the SDSS DR4. I. The Catalog and Basic Properties. human:yang-xiaohu. 2007.
