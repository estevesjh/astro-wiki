---
type: Source
title: "The XMM Cluster Survey: optical analysis methodology and the first data release"
description: "Presents the optical follow-up, photometric and spectroscopic redshift methodology, visual quality control, and first data release (XCS-DR1) of serendipitously detected X-ray galaxy clusters from the XMM Cluster Survey."
tags: ["x-ray-astronomy", "galaxy-clusters", "data-release"]
aliases: ["2012MNRAS.423.1024M", "1106.3056"]
bibcode: "2012MNRAS.423.1024M"
arxiv: "1106.3056"
doi: "10.48550/arXiv.1106.3056"
year: 2012
first_author: "Mehrtens, Nicola"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012MNRAS.423.1024M"
sources:
  - id: "raw"
    resource: "../../raw/2012MNRAS.423.1024M"
    title: "The XMM Cluster Survey: optical analysis methodology and the first data release"
    author: "human:mehrtens"
    last_modified: "2012-01-01T00:00:00Z"
---

# Mehrtens (2012): The XMM Cluster Survey: optical analysis methodology and the first data release

## Summary

The *XMM* Cluster Survey (XCS) is a serendipitous search for galaxy clusters across publicly available data in the *XMM-Newton* Science Archive, using X-ray spatial extent as the primary detection signature.[^raw] Building on the X-ray pipeline (`Xapa`) and selection methodology presented in the companion paper (LD10), this paper details the optical follow-up, redshift estimation, and visual confirmation (`XCS-Zoo`) procedures used to construct the first XCS data release (XCS-DR1).[^raw] Its overarching scientific goals are to measure cosmological parameters, trace the evolution of X-ray scaling relations (such as $L_{\rm X} - T_{\rm X}$), study cluster galaxy evolution to high redshift, and deliver a homogeneously selected X-ray cluster catalogue.[^raw]

Optical confirmation in XCS-DR1 is established through multi-object spectroscopy, cross-matching with literature catalogues (NED and BAX), or visual inspection of optical CCD imaging (`XCS-Zoo`).[^raw] Redshifts are compiled from spectroscopic observations, public archives, and a single-colour ($r - z$) red-sequence / colour--magnitude relation (CMR) photometric redshift method applied to archival SDSS (DR7 and Stripe 82) data and new optical imaging from the NOAO-*XMM* Cluster Survey (NXS).[^raw] For clusters detected with sufficient X-ray signal-to-noise, automated pipelines measure X-ray temperatures ($T_{\rm X}$) and luminosities ($L_{\rm X}$), yielding a dataset that probes lower temperatures and higher redshifts than previous $T_{\rm X}$ cluster samples and includes a preliminary statistical subsample suitable for cosmological and scaling-relation analyses when paired with the XCS selection function.[^raw]

## Key Claims & Measurements

- **Concordance cosmology assumed:** $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, and $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$, with uncertainties quoted at $1\sigma$ limits.[^raw]
- **X-ray candidate count thresholds:** XCS candidates are `Xapa`-detected extended sources with $\ge 50$ background-subtracted (0.5--2.0 keV) photon counts; a high-priority subset (`candidates^{300}` / `clusters^{300}`) has $\ge 300$ counts, enabling $T_{\rm X}$ measurements for $T_{\rm X} > 2\text{ keV}$ clusters and $> 70$ per cent detection completeness in selection-function simulations.[^raw]
- **NOAO-*XMM* Cluster Survey (NXS) imaging:** Conducted over 38 nights (November 2005 -- April 2008) at KPNO and CTIO 4-m telescopes using MOSAIC I ($0.26\text{ arcsec/pixel}$, $0.36\text{ deg}^2$ FoV) and MOSAIC II ($0.27\text{ arcsec/pixel}$, $0.38\text{ deg}^2$ FoV) in SDSS $r$ and $z$ bands to $r \simeq 24$, totaling 1589 science exposures ($> 500\text{ GB}$ uncompressed) in typical $2 \times 600\text{ s}$ ($r$) and $3 \times 750\text{ s}$ ($z$) sequences.[^raw]
- **Photometric CMR-redshift performance:** Single-colour red-sequence redshift accuracy and catastrophic failure rates are $\sigma_z = 0.08$ ($\simeq 5$ per cent) for NXS, $\sigma_z = 0.03$ ($\simeq 3$ per cent) for SDSS DR7, and $\sigma_z = 0.03$ ($\simeq 7$ per cent) for SDSS Stripe 82.[^raw]
- **High-redshift spectroscopic confirmation:** Ten XCS-DR1 clusters exceed the high-redshift threshold (macro-encoded in the source text), including a newly spectroscopically confirmed cluster at $z = 1.01$ (alongside prior XCS follow-up of XMMXCS J2215.9$-$1738 at $z = 1.46$).[^raw]
- **Preliminary statistical subsample completeness:** Including 40 *bronze* `clusters^{300}` and 9 *other* `candidates^{300}` with CMR-redshifts in the relevant range, the preliminary statistical subsample is estimated to be 68 per cent complete; extrapolating from `Zoo^{S82}` results, completeness in the Dark Energy Survey (DES) region is expected to be at least 80 per cent and to double the statistical subsample size.[^raw]
- *(Note: Exact integer sample totals in the abstract and conclusions are stored as unresolved LaTeX macros such as `\nABSa`--`\nABSs` in the provided source excerpt.)*[^raw]

## Key Equations & Formalism

*(Note: The provided source excerpt omits the middle methodology sections; the formal relations below reflect the explicit mathematical definitions and selection criteria stated in the available text.)*

- **Assumed flat $\Lambda$CDM cosmological parameters:**
  $$\Omega_m = 0.3, \qquad \Omega_\Lambda = 0.7, \qquad H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$$
  used for all distance, luminosity, and physical scale calculations.[^raw]
- **X-ray photon-count selection thresholds:**
  $$C_{0.5-2.0\,\mathrm{keV}} \ge 50 \quad (\text{candidate}), \qquad C_{0.5-2.0\,\mathrm{keV}} \ge 300 \quad (\text{candidate}^{300}\text{ / cluster}^{300})$$
  where $C_{0.5-2.0\,\mathrm{keV}}$ is the highest single-ObsID background-subtracted `Xapa` aperture count in the 0.5--2.0 keV band, with the 300-count threshold ensuring reliable $T_{\rm X}$ estimation for $T_{\rm X} > 2\text{ keV}$ clusters.[^raw]
- **Single-colour red-sequence redshift tracking:**
  $$c_{rz} \equiv r - z$$
  where the SDSS $r$ and $z$ filters straddle the $4000\,\text{\AA}$ break over $0.3 < z < 0.6$, enabling CMR-redshift estimation to $z > 1$ with measured dispersion $\sigma_z$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift (spectroscopic or CMR photometric) | dimensionless |
| $\sigma_z$ | Photometric CMR-redshift accuracy (dispersion) | dimensionless |
| $T_{\rm X}$ | X-ray gas temperature | keV |
| $L_{\rm X}$ | X-ray luminosity | $\text{erg s}^{-1}$ (standard X-ray convention) |
| $r, z$ | SDSS optical and near-IR passband magnitudes | mag (Kron `MAGAUTO` / `MAGISO` colours) |
| $\Omega_m$ | Present-day matter density parameter | dimensionless ($0.3$ assumed) |
| $\Omega_\Lambda$ | Dark energy density parameter | dimensionless ($0.7$ assumed) |
| $H_0$ | Hubble constant | $\text{km s}^{-1}\text{ Mpc}^{-1}$ ($70$ assumed) |

## Data, Mocks & Tools Used

- [XMM-Newton](../entities/xmm-newton.md) — Archival X-ray imaging observations (`ObsID`s) forming the parent dataset for serendipitous cluster detection.[^raw]
- [XCS](../entities/xcs.md) — Parent survey (`XCS-DR1`) and automated X-ray detection/analysis pipeline (`Xapa`, LD10).[^raw]
- **NOAO-XMM Cluster Survey (NXS)** (`entities/nxs`, candidate) — Dedicated 38-night KPNO/CTIO 4-m MOSAIC I/II $r, z$ optical imaging follow-up (NOAO Program ID 2005B-0045).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR6 photometry for NXS calibration; DR7 and Stripe 82 co-add imaging for optical confirmation and CMR redshifts.[^raw]
- [SExtractor](../entities/sextractor.md) — Dual-image mode source detection ($z$-band detection, matched $r/z$ aperture photometry) and bright-star masking.[^raw]
- **IRAF / MSCRED** (`entities/iraf-mscred`, candidate) — Optical CCD reduction (cross-talk, overscan, bias, dome/sky flats, fringe and pupil-ghost removal, `msccmatch`, `FITPARAMS`).[^raw]
- **USNO-A2.0** (`entities/usno-a2`, candidate) — Astrometric reference catalogue for MOSAIC image rebinning.[^raw]
- [NASA/IPAC Extragalactic Database (NED)](../entities/ned.md) and **X-Ray Clusters Database (BAX)** (`entities/bax`, candidate) — Literature cross-matching to identify newly discovered clusters and new $T_{\rm X}$ measurements.[^raw]
- **Montage** (`entities/montage`, candidate) — Image mosaicking tool acknowledged for data processing.[^raw]

## Entities Mentioned

- [XCS](../entities/xcs.md) — XMM Cluster Survey and XCS-DR1 catalogue.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — ESA X-ray observatory providing archival ObsIDs.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey (DR6, DR7, Stripe 82) used for calibration, confirmation, and redshifts.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Future survey footprint overlapping XCS-DR1 clusters, expected to double the statistical subsample.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Planned wide-field optical survey (`Pan-STARRS4`) noted for future XCS follow-up.[^raw]
- [Chandra](../entities/chandra.md) — Chandra Data Archive acknowledged for archival support.[^raw]
- [SExtractor](../entities/sextractor.md) — Photometric catalogue extraction software.[^raw]
- **NOAO-XMM Cluster Survey (NXS)** (`entities/nxs`, candidate) — Dedicated KPNO/CTIO optical imaging follow-up survey.[^raw]
- **Xapa** (`entities/xapa`, candidate) — XCS Automated Pipeline Algorithm for extended X-ray source detection.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Primary scientific motivation of XCS using homogeneously selected X-ray cluster counts and the XCS selection function.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Single-colour ($r - z$) red-sequence / colour--magnitude relation (CMR) redshift estimation and $\sigma_z$ calibration.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Planned XCS scaling-relation studies between optical richness and $T_{\rm X}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Planned scaling-relation study between halo occupation number and $T_{\rm X}$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Mass measurements derived from X-ray temperature profiles under the assumption of hydrostatic equilibrium for cosmology mass calibration.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — High-$T_{\rm X}$ XCS-DR1 subsample highlighted as particularly useful for SZ studies.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Low-$T_{\rm X}$ clusters/groups highlighted for studies of cluster physics and BCG evolution.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — X-ray source extent classification relative to the instrument PSF, plus optical MOSAIC CCD cross-talk, fringing, and pupil-ghost corrections.[^raw]
- **X-ray Luminosity-Temperature Relation** (`concepts/lx-tx-scaling-relation`, candidate) — Core $L_{\rm X} - T_{\rm X}$ scaling relation and its redshift evolution targeted by XCS.[^raw]
- **Red-Sequence / Colour-Magnitude Relation** (`concepts/red-sequence`, candidate) — Passive elliptical E/S0 ridgeline used to track the $4000\,\text{\AA}$ break.[^raw]
- **X-ray Cluster Selection Function** (`concepts/xray-selection-function`, candidate) — Required for volume-density and cosmological parameter inference from the statistical subsample.[^raw]

## Limitations & Caveats

- **Aperture count definition:** Raw `Xapa` counts are not corrected for photons falling outside the `Xapa` aperture; spatial fitting corrections are applied only after cluster redshifts are known.[^raw]
- **Statistical subsample incompleteness:** The preliminary statistical subsample is estimated to be only 68 per cent complete (assuming the 40 *bronze* `clusters^{300}` and 9 *other* `candidates^{300}` are real clusters) and cannot be used for volume-density science without applying the LD10 XCS selection function.[^raw]
- **Photometric redshift scatter and outliers:** Single-colour ($r - z$) CMR redshifts exhibit non-negligible catastrophic failure rates ($\simeq 3$--$7$ per cent across SDSS DR7, NXS, and Stripe 82) and larger scatter in NXS ($\sigma_z = 0.08$) than in SDSS DR7/Stripe 82 ($\sigma_z = 0.03$).[^raw]
- **Low-count $T_{\rm X}$ regime:** Reliable $T_{\rm X}$ measurements for $T_{\rm X} > 2\text{ keV}$ clusters generally require the 300-count threshold, though cooler systems can yield $T_{\rm X}$ with fewer counts.[^raw]
- **Hydrostatic mass assumption:** Mass estimates for the high-signal-to-noise subset with temperature profiles rely on the assumption of hydrostatic equilibrium.[^raw]

## Key Figures

- `NXSvsSpec.pdf` — Comparison of NXS photometric CMR redshifts against spectroscopic redshifts ($\sigma_z = 0.08$, $\simeq 5$ per cent catastrophic failures).[^raw]
- `SDSSvsSpec.pdf` — Comparison of SDSS DR7 photometric CMR redshifts against spectroscopic redshifts ($\sigma_z = 0.03$, $\simeq 3$ per cent catastrophic failures).[^raw]
- `Stripe82vsSpec.pdf` — Comparison of SDSS Stripe 82 photometric CMR redshifts against spectroscopic redshifts ($\sigma_z = 0.03$, $\simeq 7$ per cent catastrophic failures).[^raw]
- `J0918.pdf` — Figure for individual cluster XMMXCS J091821.9+211446.0.[^raw]
- `XMMXCSJ001737_4-005235_4_3by3_sdss_contours2.jpg` — $3'\times 3'$ SDSS DR7 false-colour composite image with blue X-ray contours for *gold* `Zoo^{DR7}` cluster XMMXCS J001737.4$-$005235.4 at $z = 0.21$.[^raw]
- `XMMXCSJ010858_7+132557_7_3by3_sdss_contours.jpg` — $3'\times 3'$ SDSS DR7 false-colour composite image with blue X-ray contours for *gold* `Zoo^{DR7}` cluster XMMXCS J010858.7$+$132557.7 at $z = 0.15$.[^raw]
- `XMMXCSJ004231_6+005119_9_3by3_sdss_contours.jpg`, `XMMXCSJ004252_6+004303_1_3by3_sdss_contours.jpg`, `XMMXCSJ004333_7+010109_6_3by3_sdss_contours.jpg`, `XMMXCSJ023234_4-073104_0_3by3_sdss_contours.jpg`, `XMMXCSJ030205_1-000003_6_3by3_sdss_contours.jpg`, `XMMXCSJ030317_4+001238_4_3by3_sdss_contours.jpg`, `XMMXCSJ083025_9+524128_4_3by3_sdss_contours.jpg` — $3'\times 3'$ SDSS optical cutouts with overlaid X-ray contours for XCS-DR1 clusters.[^raw]
- `XMMXCSJ030205_1-000003_6_stripe82_3by3_contours.jpg`, `XMMXCSJ030317_4+001238_4_stripe82_3by3_contours.jpg` — $3'\times 3'$ SDSS Stripe 82 co-add optical cutouts with overlaid X-ray contours.[^raw]

[^raw]: Mehrtens, Nicola (2012). "The XMM Cluster Survey: optical analysis methodology and the first data release." 2012MNRAS.423.1024M.
