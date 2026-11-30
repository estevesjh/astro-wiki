---
type: Source
title: "Host Galaxies, Clustering, Eddington Ratios, and Evolution of Radio, X-Ray, and Infrared-Selected AGNs"
description: "Compares host galaxy colors and luminosities, AGN-galaxy cross-correlation halo masses, and Eddington ratios for 585 radio-, X-ray-, and mid-IR-selected AGNs at 0.25 < z < 0.8 in the Bootes field."
tags: ["agn", "clustering", "host-galaxies"]
aliases: ["2009ApJ...696..891H", "0901.4121"]
bibcode: "2009ApJ...696..891H"
arxiv: "0901.4121"
doi: "10.48550/arXiv.0901.4121"
year: 2009
first_author: "Hickox, Ryan C."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...696..891H"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...696..891H"
    title: "Host Galaxies, Clustering, Eddington Ratios, and Evolution of Radio, X-Ray, and Infrared-Selected AGNs"
    author: "human:hickox"
    last_modified: "2009-01-01T00:00:00Z"
---

# Hickox (2009): Host Galaxies, Clustering, Eddington Ratios, and Evolution of Radio, X-Ray, and Infrared-Selected AGNs

## Summary
This paper investigates the connection between active galactic nuclei (AGNs) and the evolution of their host galaxies by comparing host galaxy properties, spatial clustering, and Eddington ratios across AGNs selected in the radio, X-ray, and mid-infrared (IR) wavebands.[^raw] The study analyzes 585 AGNs at redshifts $0.25 < z < 0.8$ in the Boötes field using spectroscopic redshifts from the AGN and Galaxy Evolution Survey (AGES) DR2, 1.4 GHz radio observations from the Westerbork Synthesis Radio Telescope (WSRT), X-ray data from the *Chandra* XBoötes survey, mid-IR photometry from the *Spitzer* IRAC Shallow Survey, and optical $B_W R I$ imaging from the NOAO Deep Wide-Field Survey (NDWFS).[^raw]

The radio, X-ray, and IR AGN samples exhibit only modest overlap, demonstrating that to the survey flux limits they trace largely distinct AGN populations.[^raw] By measuring two-point AGN–galaxy cross-correlations on scales of $0.3$–$10\,h^{-1}\,\mathrm{Mpc}$, correcting host galaxy colors for nuclear contamination, and estimating black hole masses from host bulge luminosities for obscured or optically faint AGNs, the authors link each waveband-selected class to a distinct dark matter halo mass, host color-magnitude regime, and Eddington ratio.[^raw] They interpret these differences in an evolutionary picture in which a radiatively efficient "quasar" phase and stellar bulge growth occur when a galaxy's dark matter halo reaches a critical mass between $\sim 10^{12}$ and $10^{13}\,M_{\odot}$, after which star formation ceases and accretion transitions to a radiatively inefficient, radio-bright mode.[^raw]

## Key Claims & Measurements
- The sample comprises 585 AGNs at $0.25 < z < 0.8$ with AGES spectroscopic redshifts, compared against a main statistical sample of 6262 AGES galaxies at $0.25 < z < 0.8$ with $I_{\rm tot} < 19.95$ over $7.9\,\mathrm{deg}^2$.[^raw]
- Radio-selected AGNs reside primarily in luminous red-sequence galaxies, are strongly clustered with typical dark matter halo mass $M_{\rm halo} \sim 3 \times 10^{13}\,h^{-1}\,M_{\odot}$, and have very low Eddington ratios ($\lambda \lesssim 10^{-3}$).[^raw]
- X-ray-selected AGNs preferentially inhabit galaxies in the "green valley" of color-magnitude space, cluster similarly to typical AGES galaxies ($M_{\rm halo} \sim 10^{13}\,h^{-1}\,M_{\odot}$), and span Eddington ratios $10^{-3} \lesssim \lambda \lesssim 1$.[^raw]
- Mid-IR-selected AGNs reside in slightly bluer and slightly less luminous galaxies than X-ray AGNs, are weakly clustered ($M_{\rm halo} \lesssim 10^{12}\,h^{-1}\,M_{\odot}$), and have high Eddington ratios ($\lambda > 10^{-2}$).[^raw]
- Nuclear contamination corrections to rest-frame $^{0.1}(u-r)$ host colors are small, varying from $\simeq 0.3\ \mathrm{mag}$ for the bluest AGNs to $< 0.05\ \mathrm{mag}$ for the reddest AGNs.[^raw]
- X-ray stacking of the 82 X-ray-undetected, optically extended IRAC AGNs within the XBoötes footprint yields an average luminosity $\langle L_X \rangle \sim 10^{42}\,\mathrm{erg\,s^{-1}}$ and a hard X-ray spectrum with ${\rm HR} = 0.21 \pm 0.21$ ($\Gamma \simeq 0.2$), consistent with absorbed AGNs and limiting starburst contamination in the full IRAC AGN sample to $< 20\%$ (and likely $\lesssim 10\%$).[^raw]

## Key Equations & Formalism
- Nuclear contamination correction to the observed $4\arcsec$ aperture $B_W - I$ color ($C_4$) to recover the host galaxy color ($C_{\rm gal}$):
  $$C_{\rm gal} = C_4 + (\Delta C)_{\rm corr}$$
  where $(\Delta C)_{\rm corr}$ is the difference in mean radial color gradient $\Delta C$ (between the $3\arcsec$–$7\arcsec$ annulus and the central $4\arcsec$ aperture) between AGNs and normal galaxies.[^raw]
- Linear fit to the average nuclear color contamination across all radio, X-ray, and IR AGNs as a function of rest-frame color $^{0.1}(u-r)$:
  $$(\Delta C)_{\rm corr} = 0.58 + 0.20\,[^{0.1}(u-r)]$$
  where $^{0.1}(u-r)$ is the $K$-corrected SDSS $u-r$ color shifted to $z = 0.1$.[^raw]
- Broken power-law conversion between corrected $4\arcsec$ observed $B_W - I$ color ($C_4$) and rest-frame $^{0.1}(u-r)$ as a function of redshift:
  $$\frac{\Delta ^{0.1}(u-r)}{\Delta C_4} = \begin{cases} 0.73 + 1.27(z-0.70)^2 & (C_4 < 3.3) \\ 0.33 + 3.17(z-0.72)^2 & (C_4 \geq 3.3) \end{cases}$$
  derived by fitting AGES main-sample galaxies across seven redshift bins in $0.25 < z < 0.8$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless ($0.25 < z < 0.8$) |
| $M_{\rm halo}$ | Typical dark matter halo mass | $h^{-1}\,M_{\odot}$ |
| $\lambda$ | Eddington ratio | dimensionless |
| $B_W, R, I$ | NDWFS optical passband magnitudes | Vega mag |
| $I_{\rm tot}$ | Combined $I$-band magnitude correcting bright-star halos | Vega mag |
| $^{0.1}(u-r)$ | $K$-corrected rest-frame SDSS $u-r$ color at $z = 0.1$ | AB mag |
| $C_4$ | Observed $B_W - I$ color inside a $4\arcsec$ aperture | Vega mag |
| $C_{\rm gal}$ | Nuclear-corrected host galaxy $B_W - I$ color | Vega mag |
| $(\Delta C)_{\rm corr}$ | Nuclear contamination correction applied to $C_4$ | Vega mag |
| $\langle L_X \rangle$ | Mean X-ray luminosity from stacking | $\mathrm{erg\,s^{-1}}$ |
| ${\rm HR}$ | X-ray hardness ratio | dimensionless |
| $\Gamma$ | X-ray power-law photon index | dimensionless |
| $W$ | Total AGES statistical sampling weight | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — XBoötes survey (126 5 ks ACIS-I exposures; 3293 X-ray point sources, 2724 in the AGES region).[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC Shallow Survey (3.6, 4.5, 5.8, and $8.0\,\mu\mathrm{m}$; 14,069 four-band sources in the AGES region) and MIPS $24\,\mu\mathrm{m}$ target selection.[^raw]
- [SExtractor](../entities/sextractor.md) — Optical source detection and photometry on NDWFS imaging.[^raw]
- [SDSS](../entities/sdss.md) — Template-fitting redshift and spectral classification pipeline procedures and AB $u, r$ magnitude conventions.[^raw]
- **AGN and Galaxy Evolution Survey (AGES)** (`entities/ages`, candidate) — MMT Hectospec spectroscopy (DR2, $7.9\,\mathrm{deg}^2$ main survey region, $0.25 < z < 0.8$).[^raw]
- **NOAO Deep Wide-Field Survey (NDWFS)** (`entities/ndwfs`, candidate) — Optical $B_W, R, I$ imaging from the 4-m Mayall Telescope Mosaic-1 camera.[^raw]
- **Westerbork Synthesis Radio Telescope (WSRT)** (`entities/wsrt`, candidate) — 1.4 GHz radio survey ($\approx 7\,\mathrm{deg}^2$, $\approx 0.1\,\mathrm{mJy}$ limit, 3035 sources in the AGES region).[^raw]
- **VLA FIRST Survey** (`entities/first`, candidate) — Radio counterpart targeting in AGES.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — XBoötes X-ray AGN sample and stacking analysis.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC Shallow Survey mid-IR AGN selection.[^raw]
- [SDSS](../entities/sdss.md) — Optical quasar/Seyfert clustering benchmarks and spectroscopic pipeline.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Cited for previous X-ray AGN autocorrelation clustering measurements.[^raw]
- [SExtractor](../entities/sextractor.md) — NDWFS photometry and quality flags (`FLAGS < 8`).[^raw]
- [2dF QSO Redshift Survey](../entities/2df.md) — Cited for optical quasar clustering halo masses ($\sim 3 \times 10^{12}\,M_{\odot}$).[^raw]
- [DEEP2 Survey](../entities/deep2.md) — Cited for quasar and X-ray AGN clustering at $z \sim 1$.[^raw]
- **AGES** (`entities/ages`, candidate) — Primary spectroscopic galaxy and AGN redshift sample.[^raw]
- **NDWFS** (`entities/ndwfs`, candidate) — Optical imaging and color measurements.[^raw]
- **WSRT** (`entities/wsrt`, candidate) — 1.4 GHz radio AGN selection.[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Transition of star-forming blue-cloud galaxies through the green valley to the red sequence linked to AGN feedback and halo mass.[^raw]
- **AGN Clustering** (`concepts/agn-clustering`, candidate) — Two-point AGN–galaxy cross-correlation on $0.3$–$10\,h^{-1}\,\mathrm{Mpc}$ scales to infer dark matter halo masses $M_{\rm halo}$.[^raw]
- **Eddington Ratio** (`concepts/eddington-ratio`, candidate) — Accretion efficiency $\lambda$ separating radiatively efficient IR/X-ray AGNs from radiatively inefficient radio AGNs.[^raw]
- **Color-Magnitude Bimodality** (`concepts/color-magnitude-bimodality`, candidate) — Separation of blue cloud, green valley, and red sequence in $^{0.1}(u-r)$ host galaxy color.[^raw]
- **X-Ray Stacking** (`concepts/x-ray-stacking`, candidate) — Stacking analysis of X-ray-undetected IRAC AGNs to constrain average $L_X$, hardness ratio, and starburst contamination.[^raw]

## Limitations & Caveats
- Optical spectroscopic AGN selection is excluded to avoid selection biases introduced by low-resolution fiber spectroscopy for subsets of the sample.[^raw]
- AGES sparse sampling ($20\%$–$30\%$ for $18.5 < I < 20$) requires statistical sparse-sampling, fiber-assignment (mean 1.05), and redshift-success weights $W$ for the main galaxy sample.[^raw]
- Bright-star low-surface-brightness halos bias $I$-band Kron magnitudes in parts of NDWFS, requiring replacement with $I_{\rm tot}$ (cutting $I_{\rm tot} < 19.95$ excludes $2\%$ of $I < 20$ galaxies).[^raw]
- Nuclear emission contaminates host $B_W - I$ colors in optically extended AGNs; the empirical correction $(\Delta C)_{\rm corr}$ uses a single fit across all three AGN classes and $0.25 < z < 0.8$ for simplicity.[^raw]
- For the 82 X-ray-undetected optically extended IRAC AGNs in the XBoötes footprint, X-ray counts-distribution modeling bounds starburst contamination to $< 60\%$ at $95\%$ confidence ($< 40\%$ for all optically extended IRAC AGNs, and likely $\lesssim 10\%$ for the full IRAC AGN sample).[^raw]

## Key Figures
- `f1.eps` — Map of the Boötes survey region showing the footprints of the AGES, WSRT (radio), XBoötes (X-ray), and IRAC Shallow Survey (mid-IR) observations.[^raw]
- `f2.eps` — Sky positions of the 6262 AGES main statistical sample galaxies at $0.25 < z < 0.8$, color-coded by redshift, within the 15 main AGES pointings.[^raw]
- `f3.eps` — Redshift distribution for galaxies in the main AGES sample ($0.25 < z < 0.8$) and for the AGES random catalog.[^raw]
- `f4a.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f4b.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f5.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f10.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f11.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f12.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f13.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f14a.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f14b.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f14c.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f15.eps` — Available in raw archive (caption in truncated middle section of source text).
- `f16.eps` — Available in raw archive (caption in truncated middle section of source text).

[^raw]: Hickox, Ryan C. (2009). "Host Galaxies, Clustering, Eddington Ratios, and Evolution of Radio, X-Ray, and Infrared-Selected AGNs." 2009ApJ...696..891H.
