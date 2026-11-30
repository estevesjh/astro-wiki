---
type: Entity
title: "COMBO-17"
description: "A 17-band optical broad- and medium-band imaging survey with the Wide Field Imager at the MPG/ESO 2.2 m telescope providing ~0.8% photometric redshifts, spectral energy distributions, and stellar masses."
tags: ["survey", "photometric-redshifts"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:55Z }
sources:
  - id: "aird-2010"
    resource: "../sources/aird-2010.md"
    title: "The evolution of the hard X-ray luminosity function of AGN"
    author: "human:aird-j"
    last_modified: 2010-01-01T00:00:00Z
  - id: "andreon-2006"
    resource: "../sources/andreon-2006.md"
    title: "The Butcher-Oemler effect at z~ 0.35: a change in perspective"
    author: "human:andreon-s"
    last_modified: 2006-01-01T00:00:00Z
  - id: "benitez-2014"
    resource: "../sources/benitez-2014.md"
    title: "J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey"
    author: "human:benitez-n"
    last_modified: 2014-01-01T00:00:00Z
  - id: "bridle-2007"
    resource: "../sources/bridle-2007.md"
    title: "Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements"
    author: "human:bridle-sarah"
    last_modified: 2007-01-01T00:00:00Z
  - id: "gilmour-2007"
    resource: "../sources/gilmour-2007.md"
    title: "Environmental dependence of active galactic nuclei activity in the supercluster A901/2"
    author: "human:gilmour-r"
    last_modified: 2007-01-01T00:00:00Z
  - id: "mandelbaum-2005"
    resource: "../sources/mandelbaum-2005.md"
    title: "Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing"
    author: "human:mandelbaum-rachel"
    last_modified: 2005-01-01T00:00:00Z
  - id: "wolf-2009"
    resource: "../sources/wolf-2009.md"
    title: "The STAGES view of red spirals and dusty red galaxies: mass-dependent quenching of star formation in cluster infall"
    author: "human:wolf-christian"
    last_modified: 2009-01-01T00:00:00Z
---

# COMBO-17

## Overview
**COMBO-17** is a 17-filter optical imaging survey carried out with the Wide Field Imager (WFI) at the MPG/ESO 2.2 m telescope, covering $350\text{--}930\,\mathrm{nm}$ across five broad-band ($UBVRI$) and twelve medium-band (also referred to as narrow-band) filters.[^wolf-2009][^gilmour-2007] By combining broad- and medium-band optical photometry, the survey achieves $\sim 0.8\%$ [Photometric Redshifts](../concepts/photometric-redshifts.md) precision and produces optical source catalogs, rest-frame UV/optical spectral energy distributions (SEDs), dust reddening estimates ($E_{B-V}$), and stellar masses.[^benitez-2014][^wolf-2009]

In deep extragalactic and cluster fields—including the Abell 901ab/902 supercluster complex ($z \approx 0.17$) and the **CDF-S** (`entities/cdf-s`, candidate)—COMBO-17 provides $R$-band catalogs and photometric redshift measurements used for galaxy evolution, AGN counterpart identification, weak-lensing redshift calibration, and intrinsic alignment studies.[^wolf-2009][^gilmour-2007][^aird-2010][^mandelbaum-2005][^bridle-2007]

## Key Facts
- **Subtype:** survey
- **Domain:** galaxy-evolution / photometric-redshifts[^wolf-2009][^benitez-2014]
- **Key Specifications:** 17 optical filters (5 broad-band $UBVRI$ + 12 medium/narrow-band over $350\text{--}930\,\mathrm{nm}$) on the WFI at the MPG/ESO 2.2 m telescope; $\sim 0.8\%$ photometric redshift precision; in the A901/2 supercluster field, [SExtractor](../entities/sextractor.md) $R$-band detection yields 63,776 objects, with $z_{\rm phot}$ for $\sim 18{,}000$ objects ($m_R < 24$) and 795 supercluster galaxies.[^wolf-2009][^gilmour-2007][^benitez-2014]

## Relevance
Across the literature compiled in this wiki, COMBO-17 serves as a foundational multi-band optical dataset in four areas:
- **Cluster and Supercluster Galaxy Evolution:** Paired with **STAGES** (`entities/stages`, candidate), [Hubble Space Telescope (HST)](../entities/hst.md) ACS V606W imaging, and [Spitzer Space Telescope](../entities/spitzer.md) MIPS $24\,\mu\mathrm{m}$ data in A901/2, COMBO-17 SEDs (including a $280\,\mathrm{nm}$ pseudo-continuum star-formation proxy), dust reddening, and stellar masses show that optically passive spirals and dusty red galaxies form a single obscured, semi-passive population undergoing mass-dependent [Galaxy Quenching](../concepts/galaxy-quenching.md).[^wolf-2009] Its $R$-band catalog and $z_{\rm phot}$ were likewise matched to [XMM-Newton](../entities/xmm-newton.md) X-ray point sources and [2dF Galaxy Redshift Survey](../entities/2df.md) spectroscopy in A901/2 to map the environmental dependence of AGN activity, and its field galaxy sample served as a reference for computing the field blue fraction in $z \sim 0.35$ Butcher–Oemler studies.[^gilmour-2007][^andreon-2006]
- **Multi-Band Photo-$z$ Benchmark:** COMBO-17 demonstrated $\sim 0.8\%$ photo-$z$ precision, serving as an earlier medium-band precursor to **ALHAMBRA** (`entities/alhambra`, candidate) and wide-field narrow-band surveys such as **J-PAS** (`entities/j-pas`, candidate).[^benitez-2014]
- **Weak Lensing Calibration and Intrinsic Alignments:** COMBO-17 provided reference redshift distributions for [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) source-redshift calibration comparisons, as well as prior HRH* model constraints on [Intrinsic Alignments](../concepts/intrinsic-alignments.md) used to evaluate systematic biases in tomographic [Cosmic Shear](../concepts/cosmic-shear.md) dark energy forecasts.[^mandelbaum-2005][^bridle-2007]
- **Deep X-ray AGN Counterparts:** In **CDF-S** (`entities/cdf-s`, candidate), 17-band COMBO-17 optical imaging and $R$-band source catalogs enabled likelihood-ratio counterpart matching to 2 Ms [Chandra X-ray Observatory](../entities/chandra.md) sources and [BPZ](../entities/bpz.md) $p(z)$ estimation for measuring the 2–10 keV AGN X-ray luminosity function.[^aird-2010]

## Related
- **STAGES** (`entities/stages`, candidate) — Multi-wavelength A901/2 survey combining COMBO-17 SEDs and photo-$z$ with HST morphologies and Spitzer $24\,\mu\mathrm{m}$ data.[^wolf-2009]
- [BPZ](../entities/bpz.md) — Template-fitting code applied to 17-band COMBO-17 photometry in CDF-S to derive $p(z)$ distributions.[^aird-2010]
- [SExtractor](../entities/sextractor.md) — Source-detection software used on the COMBO-17 $R$-band imaging in A901/2.[^gilmour-2007][^wolf-2009]
- **CDF-S** (`entities/cdf-s`, candidate) — Deep *Chandra* X-ray field where COMBO-17 optical imaging provides counterpart matching and photo-$z$s.[^aird-2010]
- **J-PAS** (`entities/j-pas`, candidate) — Later wide-field narrow-band survey building on medium-band photo-$z$ demonstrations from COMBO-17 and **ALHAMBRA** (`entities/alhambra`, candidate).[^benitez-2014]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Survey whose galaxy-galaxy lensing source redshift calibration and intrinsic alignment analyses are compared against COMBO-17.[^mandelbaum-2005][^bridle-2007]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Primary capability enabled by COMBO-17's 17-band filter set.[^benitez-2014][^wolf-2009]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Weak lensing systematic with prior HRH* constraints from COMBO-17.[^bridle-2007]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Cluster infall quenching studied in A901/2 using COMBO-17 SEDs and stellar masses.[^wolf-2009]

## Source History
- [benitez-2014](../sources/benitez-2014.md) — Cites COMBO-17 as an earlier medium-band imaging survey demonstrating $\sim 0.8\%$ photo-$z$ precision.[^benitez-2014]
- [aird-2010](../sources/aird-2010.md) — Uses 17-band COMBO-17 optical imaging and $R$-band catalogs in CDF-S for AGN likelihood-ratio counterpart matching and BPZ $p(z)$ estimation.[^aird-2010]
- [wolf-2009](../sources/wolf-2009.md) — Uses 17-filter COMBO-17 SEDs, photo-$z$s, $280\,\mathrm{nm}$ SF proxies, dust reddening $E_{B-V}$, and stellar masses alongside STAGES HST/ACS and Spitzer data in A901/2.[^wolf-2009]
- [bridle-2007](../sources/bridle-2007.md) — References COMBO-17 prior HRH* model constraints on intrinsic alignments in cosmic shear Fisher forecasts.[^bridle-2007]
- [gilmour-2007](../sources/gilmour-2007.md) — Matches *XMM-Newton* X-ray point sources in A901/2 to the COMBO-17 $R$-band catalog ($\sim 18{,}000$ objects with $m_R < 24$ and 795 supercluster members).[^gilmour-2007]
- [andreon-2006](../sources/andreon-2006.md) — Uses COMBO-17 as the field galaxy reference dataset to compute the field blue fraction under an evolving prescription.[^andreon-2006]
- [mandelbaum-2005](../sources/mandelbaum-2005.md) — Uses COMBO-17 redshift distributions as a reference in SDSS galaxy-galaxy weak lensing redshift calibration comparisons.[^mandelbaum-2005]

[^aird-2010]: The evolution of the hard X-ray luminosity function of AGN. human:aird-j. 2010.
[^andreon-2006]: The Butcher-Oemler effect at z~ 0.35: a change in perspective. human:andreon-s. 2006.
[^benitez-2014]: J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey. human:benitez-n. 2014.
[^bridle-2007]: Dark energy constraints from cosmic shear power spectra: impact of intrinsic alignments on photometric redshift requirements. human:bridle-sarah. 2007.
[^gilmour-2007]: Environmental dependence of active galactic nuclei activity in the supercluster A901/2. human:gilmour-r. 2007.
[^mandelbaum-2005]: Systematic errors in weak lensing: application to SDSS galaxy-galaxy weak lensing. human:mandelbaum-rachel. 2005.
[^wolf-2009]: The STAGES view of red spirals and dusty red galaxies: mass-dependent quenching of star formation in cluster infall. human:wolf-christian. 2009.
