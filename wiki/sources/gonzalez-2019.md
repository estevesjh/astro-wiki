---
type: Source
title: "The Massive and Distant Clusters of WISE Survey. I. Survey Overview and a Catalog of &gt;2000 Galaxy Clusters at z ≃ 1"
description: "Survey overview and first catalog release of the Massive and Distant Clusters of WISE Survey (MaDCoWS), identifying >2000 massive galaxy cluster candidates at 0.7 ≲ z ≲ 1.5 across the extragalactic sky."
tags: ["cluster-cosmology", "infrared-surveys", "high-redshift-clusters"]
aliases: ["2019ApJS..240...33G", "1809.06820"]
bibcode: "2019ApJS..240...33G"
arxiv: "1809.06820"
doi: "10.3847/1538-4365/aafad2"
year: 2019
first_author: "Gonzalez, Anthony H."
journal: "ApJS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJS..240...33G"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJS..240...33G"
    title: "The Massive and Distant Clusters of WISE Survey. I. Survey Overview and a Catalog of &gt;2000 Galaxy Clusters at z ≃ 1"
    author: "human:gonzalez"
    last_modified: "2019-01-01T00:00:00Z"
---

# Gonzalez (2019): The Massive and Distant Clusters of WISE Survey. I. Survey Overview and a Catalog of &gt;2000 Galaxy Clusters at z ≃ 1

## Summary

The Massive and Distant Clusters of [WISE](../entities/wise.md) Survey (MaDCoWS) is the first galaxy cluster survey capable of discovering massive clusters at $0.7 \lesssim z \lesssim 1.5$ over the entire extragalactic sky.[^raw] By combining mid-infrared AllWISE W1 ($3.4\ \mu\mathrm{m}$) and W2 ($4.6\ \mu\mathrm{m}$) photometry with ground-based optical imaging to reject foreground galaxies, the survey isolates $3.4\ \mu\mathrm{m}$-selected galaxy overdensities on physical cluster scales at $z \simeq 1$.[^raw] The primary search covers the [Pan-STARRS](../entities/pan-starrs.md) $3\pi$ footprint at $\delta > -30^\circ$ using $i$-band optical rejection, complemented by a southern search at $\delta < -30^\circ$ using shallower $r$-band data from the **SuperCOSMOS Sky Survey** (`entities/supercosmos`, candidate), following an initial [SDSS](../entities/sdss.md) DR8 search over $10,290\ \mathrm{deg}^2$.[^raw]

Using [Spitzer](../entities/spitzer.md)/IRAC follow-up imaging alongside spectroscopic redshifts, the authors calibrate photometric redshifts to an accuracy of $\sigma_z/(1+z) \simeq 0.036$ and measure cluster richnesses.[^raw] Combining these richnesses with Sunyaev–Zel'dovich (SZ) mass measurements from **CARMA** (`entities/carma`, candidate) yields an initial mass–richness relation with an intrinsic scatter of $\sigma_{\log M|\lambda} = 0.06$ for the majority of the sample, establishing a median mass of $M_{500} = 1.6^{+0.7}_{-0.8} \times 10^{14}\ M_\odot$ for the WISE–Pan-STARRS catalog and confirming clusters up to $M_{500} \sim 5 \times 10^{14}\ M_\odot$ ($M_{200} \sim 10^{15}\ M_\odot$).[^raw]

## Key Claims & Measurements

- MaDCoWS targets galaxy clusters at $0.7 \lesssim z \lesssim 1.5$ over the full extragalactic sky, releasing catalogs of $>2000$ cluster candidates at $z \simeq 1$ divided between the WISE–Pan-STARRS ($\delta > -30^\circ$) and WISE–SuperCOSMOS ($\delta < -30^\circ$) regions.[^raw]
- The AllWISE data release provides $5\sigma$ sensitivities of $54\ \mu\mathrm{Jy}$ ($16.96\ \mathrm{mag}$ Vega) in W1 ($3.4\ \mu\mathrm{m}$) and $71\ \mu\mathrm{Jy}$ ($15.95\ \mathrm{mag}$ Vega) in W2 ($4.6\ \mu\mathrm{m}$) in low-coverage ecliptic plane regions (23 exposures), improving on the earlier WISE All-Sky release ($68\ \mu\mathrm{Jy}$ / $16.63\ \mathrm{mag}$ in W1 and $111\ \mu\mathrm{Jy}$ / $15.47\ \mathrm{mag}$ in W2).[^raw]
- WISE has an angular resolution of $6.1''$ in W1 and $6.4''$ in W2, which suppresses detections within $10''$ of another source due to blending; while individual $L^*$ galaxies at $z \gtrsim 1.1$ fall below the $5\sigma$ W1 limit, blends of two $L^*$ galaxies remain detectable across the targeted redshift range.[^raw]
- The initial WISE–SDSS DR8 search restricted to contiguous Galactic cap regions at $|b| > 25^\circ$ ($10,959\ \mathrm{deg}^2$) yielded a net effective area of $10,290\ \mathrm{deg}^2$ after masking bright stars and low-coverage WISE regions.[^raw]
- All candidates in the primary WISE–Pan-STARRS catalog have $\mathrm{SNR} > 8$ in the cluster detection maps; Spitzer/IRAC follow-up yields a median photometric redshift of $z = 1.06$ with all photometric redshifts at $z > 0.7$.[^raw]
- Spectroscopic redshifts for MaDCoWS clusters with IRAC photometry demonstrate a photometric redshift uncertainty of $\sigma_z/(1+z) \simeq 0.036$.[^raw]
- In the WISE–SuperCOSMOS region, 64 detections have photometric redshifts and richnesses, and follow-up Spitzer and [DES](../entities/des.md) observations yield a median redshift of $z = 0.98$, with $94\%$ of candidates at $z > 0.7$.[^raw]
- Combining Spitzer richnesses with CARMA SZ mass estimates yields a preliminary mass–richness relation with logarithmic mass scatter $\sigma_{\log M|\lambda} = 0.06$, with a subset of merging systems offset to higher richness (or lower mass).[^raw]
- The inferred median masses are $M_{500} = 1.6^{+0.7}_{-0.8} \times 10^{14}\ M_\odot$ (Abstract; $1.6^{+0.6}_{-0.7} \times 10^{14}\ M_\odot$ in Summary) for the WISE–Pan-STARRS catalog and $M_{500} = 1.4 \pm 0.7 \times 10^{14}\ M_\odot$ for the WISE–SuperCOSMOS catalog, with SZ observations confirming clusters up to $M_{500} \sim 5 \times 10^{14}\ M_\odot$ ($M_{200} \sim 10^{15}\ M_\odot$).[^raw]
- The analysis adopts a flat [Planck](../entities/planck.md) $\Lambda$CDM cosmology with $H_0 = 67.7\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ and $\Omega_0 = 0.307$.[^raw]

## Key Equations & Formalism

- Photometric redshift precision calibrated against spectroscopic redshifts:
  $$\frac{\sigma_z}{1+z} \simeq 0.036$$
  where $\sigma_z$ is the photometric redshift uncertainty derived from Spitzer/IRAC photometry.[^raw]
- Intrinsic scatter in the CARMA SZ-calibrated mass–richness relation:
  $$\sigma_{\log M|\lambda} = 0.06$$
  where $M_{500}$ ($M_{200}$) is the cluster mass enclosed within radius $R_{500}$ ($R_{200}$), within which the mean density is $500$ ($200$) times the critical density, and $\lambda$ is the Spitzer/IRAC-derived cluster richness (the full detection-map and scaling-relation equations appear in the middle sections of the paper).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $\sigma_z/(1+z)$ | Normalized photometric redshift uncertainty | dimensionless |
| $W1, W2$ | WISE $3.4\ \mu\mathrm{m}$ and $4.6\ \mu\mathrm{m}$ apparent magnitudes | mag (Vega) |
| $m^*$ | Apparent magnitude of a passively evolving $L^*$ galaxy | mag (Vega / AB) |
| $L^*$ | Characteristic galaxy luminosity | $L_\odot$ |
| $R_{500}, R_{200}$ | Radius enclosing $500$ or $200$ times critical density | Mpc |
| $M_{500}, M_{200}$ | Cluster mass enclosed within $R_{500}$ or $R_{200}$ | $M_\odot$ |
| $\lambda$ | Cluster richness from Spitzer/IRAC photometry | dimensionless |
| $\sigma_{\log M|\lambda}$ | Scatter in log cluster mass at fixed richness | dex |
| $\mathrm{SNR}$ | Peak signal-to-noise ratio in cluster detection maps | dimensionless |
| $H_0, \Omega_0$ | Hubble constant and present matter density parameter | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used

- [WISE](../entities/wise.md) — AllWISE W1 ($3.4\ \mu\mathrm{m}$) and W2 ($4.6\ \mu\mathrm{m}$) source catalogs provide the mid-infrared foundation for cluster detection.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — $3\pi$ $i$-band optical photometry ($\delta > -30^\circ$) used to reject foreground galaxies in the primary search.[^raw]
- **SuperCOSMOS Sky Survey** (`entities/supercosmos`, candidate) — Southern $r$-band optical photometry ($\delta < -30^\circ$) used for foreground rejection outside the Pan-STARRS footprint.[^raw]
- [SDSS](../entities/sdss.md) — DR8 $i$-band photometry ($10,290\ \mathrm{deg}^2$ effective area) used for the initial MaDCoWS search.[^raw]
- [Spitzer](../entities/spitzer.md) — IRAC follow-up imaging used to measure photometric redshifts and cluster richnesses.[^raw]
- **CARMA** (`entities/carma`, candidate) — Millimeter-wave Sunyaev–Zel'dovich observations used to measure cluster masses and calibrate the mass–richness relation.[^raw]
- [DES](../entities/des.md) — Optical imaging used alongside Spitzer to characterize WISE–SuperCOSMOS candidates.[^raw]
- [HST](../entities/hst.md), **Keck Observatory** (`entities/keck`, candidate), **Gemini Observatory** (`entities/gemini`, candidate), and **Gran Telescopio Canarias (GTC)** (`entities/gtc`, candidate) — Follow-up imaging and spectroscopic observations.[^raw]
- [Millennium Simulation](../entities/millennium.md) and **hmf** (`entities/hmf`, candidate) — Simulation databases and halo mass function calculations used in contextualizing high-$z$ massive cluster abundance.[^raw]

## Entities Mentioned

- [WISE](../entities/wise.md) — Primary mid-infrared all-sky survey; **NEOWISE** (`entities/neowise`, candidate) and **CatWISE** (`entities/catwise`, candidate) are discussed for future deeper searches.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Primary optical survey for $\delta > -30^\circ$.[^raw]
- [SDSS](../entities/sdss.md) — Optical survey used for the initial MaDCoWS pilot region.[^raw]
- [Spitzer](../entities/spitzer.md) — Infrared follow-up facility for photometric redshifts and richnesses.[^raw]
- [DES](../entities/des.md) — Southern optical survey used for follow-up characterization and compared in the $z \gtrsim 1$ cluster landscape.[^raw]
- [Planck](../entities/planck.md) — Provides cosmological parameters and all-sky SZ cluster comparisons.[^raw]
- [WMAP](../entities/wmap.md) — WMAP9 cosmology used in halo mass function abundance checks.[^raw]
- [SPT-SZ](../entities/spt-sz.md) and [ACT](../entities/act.md) — Sunyaev–Zel'dovich cluster surveys compared in the mass–redshift plane.[^raw]
- [ROSAT](../entities/rosat.md), [XMM-Newton](../entities/xmm-newton.md), and [eROSITA](../entities/erosita.md) — X-ray cluster surveys (BCS, MACS, XDCP, XCS) and future all-sky survey compared with MaDCoWS.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Abundance of extreme-mass clusters at $z > 1$ as a probe of structure growth, neutrino masses, and primordial non-Gaussianity.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Spitzer/IRAC richness $\lambda$ measured for follow-up clusters.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Preliminary SZ-calibrated scaling relation with scatter $\sigma_{\log M|\lambda} = 0.06$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Spitzer/IRAC photometric redshifts with $\sigma_z/(1+z) \simeq 0.036$.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining infrared/optical richness with CARMA SZ mass measurements.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Expected all-sky count of $\sim 15$ clusters at $z > 1$ with $M_{200} > 10^{15}\ M_\odot$ under Gaussian $\Lambda$CDM.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Chance projections and lower-redshift cluster contamination in the shallower WISE–SuperCOSMOS catalog.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) and [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Evolution of cluster galaxies and star formation at the $z \sim 1.3$–$1.5$ transition epoch.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Motivation for finding massive, relaxed $z > 1$ clusters for $f_{\mathrm{gas}}$ equation-of-state constraints.[^raw]

## Limitations & Caveats

- WISE's $6.1''$ (W1) and $6.4''$ (W2) angular resolution suppresses source detections within $10''$ due to blending, and individual $L^*$ galaxies at $z \gtrsim 1.1$ are not detected at $5\sigma$ in W1 at AllWISE depth (requiring blends or brighter galaxies).[^raw]
- The southern WISE–SuperCOSMOS catalog ($\delta < -30^\circ$) relies on shallower $r$-band optical photometry, making it more susceptible to contamination from lower-redshift clusters and chance projections due to less efficient foreground galaxy removal.[^raw]
- Merging clusters in the CARMA SZ calibration sample are offset toward higher richness (or lower mass at fixed richness) relative to the $\sigma_{\log M|\lambda} = 0.06$ scaling relation.[^raw]
- Low Galactic latitude regions ($|b| < 25^\circ$ in SDSS), bright-star neighborhoods, and low-coverage WISE strips are masked out due to confusion and extinction.[^raw]

## Key Figures

- `f1.pdf` — Apparent Vega magnitude of a passively evolving $L^*$ galaxy versus redshift in WISE W1/W2 and Pan-STARRS $rizy$ bands compared against Pan-STARRS 50% galaxy completeness limits and AllWISE $5\sigma$/$2\sigma$ sensitivity thresholds.[^raw]
- `f2.pdf`, `f3.pdf`, `f10.pdf`, `f11.pdf`, `f12.pdf`, `f13.pdf`, `f14.pdf`, `f15a.pdf`, `f15b.pdf`, `f16a.pdf`, `f16b.pdf`, `f17.pdf`, `f18.pdf`, `f19.pdf` — Additional survey characterization, redshift, richness, and mass–redshift distribution figures present in the raw archive (captions in truncated sections of the manuscript).[^raw]

[^raw]: Gonzalez, Anthony H. (2019). "The Massive and Distant Clusters of WISE Survey. I. Survey Overview and a Catalog of &gt;2000 Galaxy Clusters at z ≃ 1." 2019ApJS..240...33G.
