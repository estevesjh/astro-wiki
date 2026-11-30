---
type: Source
title: "Environmental dependence of active galactic nuclei activity in the supercluster A901/2"
description: "Multiwavelength XMM-Newton, COMBO-17, 2dF, and Spitzer 24 micron study of the z~0.17 supercluster A901/2 showing that X-ray AGN preferentially reside in moderate-density, bluer group and cluster-outskirt environments."
tags: ["cluster-galaxies", "active-galactic-nuclei", "xray-astronomy"]
aliases: ["2007MNRAS.380.1467G", "0707.1517"]
bibcode: "2007MNRAS.380.1467G"
arxiv: "0707.1517"
doi: "10.48550/arXiv.0707.1517"
year: 2007
first_author: "Gilmour, R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007MNRAS.380.1467G"
sources:
  - id: "raw"
    resource: "../../raw/2007MNRAS.380.1467G"
    title: "Environmental dependence of active galactic nuclei activity in the supercluster A901/2"
    author: "human:gilmour"
    last_modified: "2007-01-01T00:00:00Z"
---

# Gilmour (2007): Environmental dependence of active galactic nuclei activity in the supercluster A901/2

## Summary

This paper investigates the relationship between active galactic nuclei (AGN) activity and galaxy environment across the $z \sim 0.17$ supercluster A901/2 by combining a 90 ksec XMM-Newton observation with 17-band optical imaging and photometric redshifts from COMBO-17, 2dF spectroscopy, and early-release Spitzer 24 $\mu$m MIPS data.[^raw] Using `WAVDETECT` across the MOS1, MOS2, and PN cameras, the authors construct a catalogue of 139 significant ($>3\sigma$) X-ray point sources after removing extended intracluster medium (ICM) emission, and match them via a maximum-likelihood technique to the COMBO-17 optical catalogue of 63,776 objects.[^raw] Eleven X-ray point sources are identified as supercluster AGN with $L_{X(0.5\text{--}7.5\,\mathrm{keV})} > 1.7 \times 10^{41}\,\mathrm{erg\,s^{-1}}$ (hosted by luminous galaxies with $M_{\rm R} < -20$), of which only two out of eight with 2dF spectra would have been identified as AGN from optical emission lines alone.[^raw]

Comparing the 10 supercluster AGN outside the bright cluster cores (excluding one bright Type I AGN, source #135, near the centre of A901a) against luminosity-matched control samples drawn from 795 supercluster galaxies ($0.155 < z_{\rm phot} < 0.185$, $M_V < -17$), the authors find that AGN environments differ from the control population at $\gtrsim 98$ per cent significance.[^raw] AGN host galaxies preferentially occupy regions of moderate projected galaxy density and bluer local mean $B-R$ colour—characteristic of cluster outskirts and blue groups—while avoiding both the lowest-density field and the highest-density non-core regions ($\gtrsim 35$ galaxies within $1.5\arcmin$).[^raw] The authors conclude that AGN activity in superclusters is triggered or enhanced when galaxies enter intermediate-density environments and is subsequently suppressed (or returns to field levels) in the densest cluster regions, mirroring the environmental transformation of field galaxies into cluster members.[^raw]

## Key Claims & Measurements

- **X-ray point-source catalogue:** The 90 ksec XMM-Newton observation (filtered to $\sim 67$ ksec for MOS1/MOS2 and $\sim 61$ ksec for PN) yields 150 raw unique detections (102 in MOS1, 96 in MOS2, 128 in PN), of which 139 point sources pass the $>3\sigma$ significance cut ($C/\sigma_B > 3$) after removing eight regions of extended supercluster emission.[^raw]
- **Supercluster AGN sample:** Eleven X-ray point sources are identified as supercluster AGN with $L_{X(0.5\text{--}7.5\,\mathrm{keV})} > 1.7 \times 10^{41}\,\mathrm{erg\,s^{-1}}$ (reported as $L_{X(0.5\text{--}8\,\mathrm{keV})} \gtrsim 10^{41.2}\,\mathrm{erg\,s^{-1}}$ in the conclusions); all host galaxies are luminous with $M_{\rm R} < -20$.[^raw]
- **Optical spectroscopic completeness:** Only 2 of 8 supercluster AGN with 2dF spectra (covering 3900–6000 Å) could have been identified as AGN from optical emission lines alone.[^raw]
- **Host galaxy luminosity & morphology:** More luminous galaxies are more likely to host an X-ray AGN above the flux limit, though no positive correlation is found between $L_X$ and host $M_{\rm R}$ (the formal best-fit correlation is negative at low significance, with the brightest AGN in $M_{\rm R} \sim -20$ hosts), and AGN hosts show no preference for a particular morphology or dusty star-forming class.[^raw]
- **Environmental segregation ($\Sigma_{10}$ and local colour–density):** The $\Sigma_{10}$ density distribution of AGN hosts differs from luminosity-matched control samples at $\sim 99$ per cent significance; in the local number density vs. local mean $B-R$ colour plane (within $1.5\arcmin$, corresponding to $\sim 250$ kpc), a Kuiper's test on deviations perpendicular to the local colour–density sequence yields $p = 0.009$ (compared to $p = 0.3$ for density alone), establishing environmental dependence at $>98$ per cent confidence.[^raw]
- **Group vs. other environments:** Treating red and blue group-like environments separately, the probability that AGN are drawn from the control sample is $0.27$, compared to $<0.001$ for other environments.[^raw]
- **Scale dependence & cluster-centric radius:** No significant differences ($\sim 95$ per cent) between AGN and control samples are found on smaller ($0.5\arcmin$) or larger ($3.0\arcmin$) scales, nor with nearest-neighbour distance or cluster-centric distance alone (consistent with Martini et al. radial distributions), indicating the signal is driven by $\sim 250$ kpc local density and colour rather than cluster-centric radius or immediate mergers.[^raw]
- **Excluded core AGN (#135):** One very bright Type I AGN (#135, optically variable at $>3\sigma$ and detected in NVSS radio) lies near the centre of A901a (at local density $x=47$, mean colour $y=1.74$) and is excluded from the environmental comparison because ICM emission in the three cluster cores (radii 90, 190, and 240 kpc) prevents detection of moderate-luminosity AGN.[^raw]

## Key Equations & Formalism

- **X-ray point-source significance threshold:**
  $$\frac{C}{\sigma_B} > 3$$
  where $C$ is the source counts and $\sigma_B$ is the background count uncertainty associated with background counts $B$.[^raw]
- **Supercluster photometric redshift selection and accuracy:**
  $$0.155 < z_{\rm phot} < 0.185, \qquad \frac{\sigma_z}{1+z} < 0.01 \text{ (at } m_{\rm R} < 20\text{)}$$
  where $z_{\rm phot}$ is the 17-band COMBO-17 photometric redshift and $\sigma_z$ is its error ($\sigma_z/(1+z) < 0.02$ for $m_{\rm R} < 23$), yielding 795 supercluster galaxies with total absolute $V$-band magnitude $M_V < -17$.[^raw]
- **AGN X-ray luminosity and host magnitude thresholds:**
  $$L_{X(0.5\text{--}7.5\,\mathrm{keV})} > 1.7 \times 10^{41}\,\mathrm{erg\,s^{-1}}, \qquad M_{\rm R} < -20$$
  defining the supercluster X-ray AGN sample and its luminous host galaxies (with $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm phot}$ | COMBO-17 photometric redshift | dimensionless |
| $\sigma_z$ | Photometric redshift uncertainty | dimensionless |
| $m_{\rm R}$ | Apparent $R$-band magnitude | mag |
| $M_{\rm R}$ | Absolute $R$-band magnitude | mag ($H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $L_X$ | X-ray luminosity ($0.5\text{--}7.5\,\mathrm{keV}$ or $0.5\text{--}8\,\mathrm{keV}$) | $\mathrm{erg\,s^{-1}}$ |
| $C$ | X-ray source counts | counts |
| $B$ | X-ray background counts | counts |
| $\sigma_B$ | Uncertainty on X-ray background counts | counts |
| $LR_{i,j}$ | Maximum-likelihood association ratio between X-ray source $i$ and optical source $j$ | dimensionless |
| $\Sigma_{10}$ | Local projected galaxy surface density (10th nearest-neighbour) | projected density |
| $\Omega_m, \Omega_\Lambda$ | Matter and dark energy density parameters | dimensionless ($\Omega_m=0.3, \Omega_\Lambda=0.7$) |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($70$) |

## Data, Mocks & Tools Used

- [XMM-Newton](../entities/xmm-newton.md) — Primary 90 ksec X-ray imaging (EPIC MOS1, MOS2, PN with thin filter) reduced to $\sim 67$ ksec (MOS) and $\sim 61$ ksec (PN) for point-source detection.[^raw]
- **SAS v5.4** (`entities/sas`, candidate) — XMM-Newton pipeline data reduction, flare filtering, and calibration.[^raw]
- **WAVDETECT** (`entities/wavdetect`, candidate) — Wavelet-based X-ray source detection on $600 \times 600$ pixel ($4.1\arcsec/\mathrm{pixel}$) unvignetted images.[^raw]
- [XCS](../entities/xcs.md) — Wavelet reconstruction extended-source comparison used to separate extended ICM emission from point sources.[^raw]
- [COMBO-17](../entities/combo-17.md) — 17-band (5 broad, 12 narrow) optical imaging from the WFI at the MPG/ESO 2.2 m telescope providing $R$-band photometry and $z_{\rm phot}$ for $\sim 18,000$ objects ($m_{\rm R} < 24$) and 795 supercluster galaxies.[^raw]
- [SExtractor](../entities/sextractor.md) — Optical source detection on the COMBO-17 $R$-band image (63,776 objects).[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — 2dF spectrograph on the Anglo-Australian Telescope providing 3900–6000 Å spectra for 282 bright supercluster galaxies.[^raw]
- [Spitzer](../entities/spitzer.md) — Early-release MIPS 24 $\mu$m catalogue (1/7 of final data) aiding AGN identification.[^raw]
- **NVSS** (`entities/nvss`, candidate) — Radio continuum detection confirming the central A901a point source (#135) is an AGN.[^raw]

## Entities Mentioned

- [XMM-Newton](../entities/xmm-newton.md) — Deep X-ray imaging of A901/2.
- [ROSAT](../entities/rosat.md) — Prior X-ray observations of A901/2 (HRI 12 ksec) and [RASS](../entities/rass.md) ($\sim 0.4$ ksec).
- [XCS](../entities/xcs.md) — Extended X-ray source classification cross-check.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Optical spectroscopy of 282 supercluster galaxies and prior cluster star-formation studies.
- [Spitzer](../entities/spitzer.md) — MIPS 24 $\mu$m infrared source catalogue.
- [SExtractor](../entities/sextractor.md) — Optical catalogue generation on COMBO-17 $R$-band imaging.
- [COMBO-17](../entities/combo-17.md) — 17-band photometric redshift survey of A901/2.
- **NVSS** (`entities/nvss`, candidate) — Radio counterpart confirmation for source #135.
- **SAS** (`entities/sas`, candidate) — XMM-Newton data reduction software.
- **WAVDETECT** (`entities/wavdetect`, candidate) — X-ray source detection algorithm.

## Concepts Covered

- **Active Galactic Nuclei** (`concepts/active-galactic-nuclei`, candidate) — X-ray selection, optical obscuration, and environmental triggering/suppression of AGN in A901/2.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Background context for environmental galaxy transformation and comparison with AGN host morphologies.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Star-formation suppression in dense cluster environments and dusty star-forming populations at intermediate densities.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Physical ICM mechanism capable of stripping gas and altering central black hole fuelling.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 17-band COMBO-17 $z_{\rm phot}$ selection ($0.155 < z_{\rm phot} < 0.185$) of the 795-galaxy supercluster sample.
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Distinction between central cluster galaxies in massive potential wells and normal cluster/supercluster members.

## Limitations & Caveats

- **Small AGN sample size:** The supercluster sample comprises 11 X-ray AGN (10 outside the cluster cores), limiting statistical power for multi-dimensional splits (such as adding local mean $M_{\rm R}$ as a third environmental dimension) and luminosity-to-black-hole-mass correlations.[^raw]
- **Cluster core masking by ICM:** High diffuse X-ray emission in the three cluster cores (radii 90, 190, and 240 kpc) prevents detection of moderate-luminosity AGN there, requiring exclusion of those regions from both the AGN and control samples.[^raw]
- **Possible contamination:** Individual candidates classed as supercluster AGN could potentially be highly obscured massive starbursts or chance alignments with background quasars, though the authors note these scenarios are unlikely and removing a single source does not alter the conclusions.[^raw]
- **Incomplete XCS coverage in NE quarter:** Due to raw dataset issues, the XCS extended-emission check could only use MOS data in the north-east quarter of the XMM image, making extended-emission classification less accurate in that quadrant.[^raw]
- **Conservative $3\sigma$ cut:** Requiring $C/\sigma_B > 3$ in at least one detector removes 11 marginal detections, including at least one likely real $z_{\rm phot} = 2.2$ quasar with large positional error.[^raw]

## Key Figures

- `fig1.eps` — Galaxy number density in A901/2 ($0.155 < z_{\rm phot} < 0.185$, grey-scale) overlaid with 2D weak-lensing dark matter density contours across the $\sim 30\arcmin$ field, marking A901a, A901b, A902, and the SW group.[^raw]
- `fig2.eps` — Combined vignetting-weighted XMM-Newton image ($\sim 30\arcmin$ diameter) showing eight extended-emission regions (rectangles) and 139 point sources with $C/\sigma_B > 3$ (ellipses, bold for possible supercluster members).[^raw]
- `fig4.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).
- `fig6.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).
- `fig8.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).
- `fig9.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).
- `fig11.eps` — Local galaxy number density versus local mean $B-R$ colour for the supercluster AGN, one possible supercluster AGN, and a typical 65-galaxy control sample (excluding A901a/b cores), with AGN symbol size increasing with $\log(L_X)$.[^raw]
- `fig13.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).
- `fig15.eps` — Extracted figure in raw directory (caption not present in provided text excerpt).

[^raw]: Gilmour, R. (2007). "Environmental dependence of active galactic nuclei activity in the supercluster A901/2." 2007MNRAS.380.1467G.
