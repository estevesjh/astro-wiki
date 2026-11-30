---
type: Source
title: "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere"
description: "Optical and near-infrared identification, photometric and spectroscopic redshift characterization, richness measurements, and purity/completeness assessment of 12,247 eRASS1 galaxy clusters and groups over 13,116 deg^2 using eROMaPPer and DESI Legacy Imaging Surveys."
tags: ["cluster-cosmology", "x-ray-clusters", "optical-identification", "author-selection"]
author_selection: true
aliases: ["2024A&A...688A.210K", "2402.08453"]
bibcode: "2024A&A...688A.210K"
arxiv: "2402.08453"
doi: "10.1051/0004-6361/202349031"
year: 2024
first_author: "Kluge, M."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T13:29:11Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024A&A...688A.210K"
sources:
  - id: "raw"
    resource: "../../raw/2024A&A...688A.210K"
    title: "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere"
    author: "human:kluge"
    last_modified: "2024-01-01T00:00:00Z"
---

# Kluge (2024): The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere

## Summary

The first SRG/eROSITA All-Sky Survey (eRASS1) provides the largest intracluster medium (ICM)-selected catalog of galaxy clusters and groups in the western Galactic hemisphere ($179.9442^\circ < l < 359.9442^\circ$).[^raw] Starting from 14,818 cleaned extended X-ray sources (`SPLIT_CLEANED`) across the 13,116 deg$^2$ overlap between the German eROSITA sky and the DESI Legacy Imaging Surveys (LS) DR9 North and DR10 South (after masking 62 deg$^2$ of known non-cluster extended sources), the authors run the red-sequence-based cluster finder eROMaPPer to identify optical counterparts and measure photometric redshifts ($z_\lambda$), optical richnesses ($\lambda$), optical centers, and brightest cluster galaxy (BCG) positions.[^raw]

In total, 12,247 eRASS1 candidates are identified: 12,000 via eROMaPPer red-sequence overdensities and 247 via cross-matching with known literature clusters.[^raw] Using a compilation of 4,882,137 spectroscopic galaxy redshifts from the literature and dedicated follow-up observations, the authors also measure spectroscopic cluster redshifts ($z_{\rm spec}$) for 3,210 clusters and velocity dispersions ($\sigma$) for 1,906 clusters (1,499 robust).[^raw] To benchmark completeness, depth dependence, and scaling relations, the same pipeline is applied to known literature cluster catalogs and blindly across the full 24,069 deg$^2$ Legacy Surveys footprint.[^raw]

## Key Claims & Measurements

- **Primary identified eRASS1 sample:** 12,247 galaxy clusters and groups identified over 13,116 deg$^2$ (12,000 via eROMaPPer plus 247 matched to known literature clusters) out of 14,818 cleaned X-ray candidates.[^raw]
- **Redshift distribution and photometric accuracy:** The identified sample has a median redshift of $z = 0.31$, with 10% of clusters at $z > 0.72$ and detections extending up to $z = 1.32$.[^raw] Photometric redshifts achieve an accuracy of $\delta z / (1+z) \lesssim 0.005$ (also stated as $\Delta z / (1+z) \lesssim 0.005$) over $0.05 < z < 0.9$, dominated by statistical uncertainties for individual clusters.[^raw]
- **Purity and optical completeness:** Using a mixture model after discarding candidates without optical identification, the primary eRASS1 sample has an inferred purity of 86% and an optical completeness $>95\%$ for $z > 0.05$ (recovering consistent redshifts over $0.05 \lesssim z \lesssim 1.1$ for $>95\%$ of known SZ- and optically selected clusters).[^raw]
- **Spectroscopic redshifts and velocity dispersions:** Spectroscopic cluster redshifts are measured for 3,210 eRASS1 clusters (1,759 with $\ge 3$ spectroscopic members), improving redshift accuracy by factors of $\sim 1$–$7$ ($<5$ members) to $\sim 5$–$15$ ($>20$ members) relative to photometric redshifts.[^raw] Velocity dispersions are measured for 1,906 clusters, with 1,499 robust and 358 high-quality measurements ($\delta\sigma / \sigma \approx 20\%$).[^raw]
- **Survey depth and blind LS detections:** Running eROMaPPer without positional priors across 24,069 deg$^2$ of LS DR9+DR10 yields cluster number densities independent of optical depth below the local limiting redshift $z_{\rm vlim}$.[^raw] The high-quality subsample reaches $z_{\rm vlim} \approx 0.7$ for a luminosity threshold $L > 0.2\,L_*$ ($grz$/$griz$) and extends to $z_{\rm vlim} \approx 1.0$ for $L > 0.4\,L_*$ when including the $i$ and NEOWISE $W1$ ($3.4\,\mu\mathrm{m}$) bands.[^raw]
- **Richness–velocity dispersion relation:** Combining 1,699 clusters with high-quality velocity dispersions across all analyzed catalogs over $300 \lesssim \sigma \lesssim 1000\,\mathrm{km\,s^{-1}}$ and $10 \lesssim \lambda \lesssim 200$, the authors measure $\log(\lambda_{\rm norm}) = 2.401(\pm 0.055)\times\log(\sigma\,[\mathrm{km\,s^{-1}}]) - 5.074(\pm 0.156)$, with intrinsic scatter $\delta_{\rm in} = 0.10 \pm 0.01\,\mathrm{dex}$ (increasing slightly from $0.092 \pm 0.008\,\mathrm{dex}$ to $0.102 \pm 0.012\,\mathrm{dex}$ toward lower $\sigma$ and $\lambda$).[^raw]

## Key Equations & Formalism

- **Richness–velocity dispersion scaling relation** (fitted across 1,699 clusters with high-quality velocity dispersions):
  $$\log(\lambda_{\rm norm}) = 2.401(\pm 0.055) \times \log(\sigma\,[\mathrm{km\,s^{-1}}]) - 5.074(\pm 0.156)$$
  where $\lambda_{\rm norm}$ is the normalized optical richness, $\sigma$ is the cluster line-of-sight velocity dispersion in $\mathrm{km\,s^{-1}}$, and the relation exhibits an intrinsic scatter of $\delta_{\rm in} = 0.10 \pm 0.01\,\mathrm{dex}$.[^raw]
- **Photometric redshift accuracy** over $0.05 < z < 0.9$:
  $$\frac{\delta z}{1+z} \lesssim 0.005$$
  where $\delta z$ denotes the photometric redshift offset relative to spectroscopic redshifts.[^raw]
- **Baseline flat $\Lambda$CDM cosmology** assumed throughout the analysis:
  $$H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}, \quad \Omega_{\rm m} = 0.3, \quad \sigma_8 = 0.8$$
  with all redshifts reported in the heliocentric reference frame without Virgo infall or CMB dipole corrections.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_\lambda$ | Cluster photometric redshift from eROMaPPer | dimensionless, heliocentric |
| $\lambda$ | Cluster optical richness | dimensionless |
| $\lambda_{\rm norm}$ | Normalized cluster optical richness | dimensionless |
| $z_{\rm spec}$ | Cluster spectroscopic redshift | dimensionless, heliocentric |
| $\sigma$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s^{-1}}$ |
| $\delta_{\rm in}$ | Intrinsic scatter in the richness–velocity dispersion relation | dex |
| $z_{\rm vlim}$ | Limiting redshift for $10\sigma$ $z$-band detection of faintest member | dimensionless |
| $\delta z/(1+z)$ | Photometric redshift accuracy | dimensionless |
| $L_*$ | Characteristic galaxy luminosity threshold ($0.2\,L_*$ or $0.4\,L_*$) | $L_*$ |
| $H_0, \Omega_{\rm m}, \sigma_8$ | Flat cosmological parameters ($70$, $0.3$, $0.8$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Provides the parent X-ray extended-source cluster candidate catalog (14,818 cleaned sources in the LS overlap) in the $0.2$–$2.3\,\mathrm{keV}$ soft X-ray band, processed with [eSASS](../entities/esass.md).[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Red-sequence-based matched-filter probabilistic percolation cluster finder (following the `redMaPPer` methodology) used to identify optical counterparts, $z_\lambda$, $\lambda$, optical centers, and BCG positions.[^raw]
- **DESI Legacy Imaging Surveys (LS DR9 & DR10)** (`entities/desi-legacy-surveys`, candidate) — Optical ($g, r, i, z$) and forced-photometry infrared (**NEOWISE / unWISE** `entities/neowise`, candidate, $3.4\,\mu\mathrm{m}$ $W1$ band) catalogs modeled with **The Tractor** (`entities/the-tractor`, candidate), combining DECaLS, [Dark Energy Survey (DES)](../entities/des.md), DeROSITAs, BASS, and MzLS over 24,069 deg$^2$.[^raw]
- **Spectroscopic compilation & HET/VIRUS** (`entities/het-virus`, candidate) — 4,882,137 literature galaxy redshifts plus 154 unpublished redshifts from VIRUS on the Hobby-Eberly Telescope, used for red-sequence calibration ($\sim 90,000$ redshifts), $z_{\rm spec}$, and $\sigma$.[^raw]

## Entities Mentioned

- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Primary X-ray cluster survey providing the candidate catalog.[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Optical cluster finder applied to eRASS1 candidates, literature catalogs, and blind LS runs.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Underlying red-sequence percolation algorithm methodology followed by eROMaPPer.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Contributes deeper ($\sim 5000\,\mathrm{deg}^2$) DECam imaging within LS DR10 South.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Ongoing SDSS-V spectroscopic follow-up of eROSITA clusters ($\sim 10,000$ clusters).[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep optical survey noted for next-generation eROSITA cluster follow-up.[^raw]

## Concepts Covered

- [Cluster cosmology](../concepts/cluster-cosmology.md) — Provides the high-purity, well-defined X-ray-selected cluster catalog enabling percent-level cosmological constraints in companion eRASS1 papers.[^raw]
- [Cluster richness](../concepts/cluster-richness.md) — Optical richness $\lambda$ measured via eROMaPPer for eRASS1 and blind LS clusters.[^raw]
- [Mass-richness / scaling relation](../concepts/mass-richness-relation.md) — Investigated via the richness–velocity dispersion relation $\log(\lambda_{\rm norm})$ vs. $\log(\sigma)$ and its intrinsic scatter $\delta_{\rm in}$.[^raw]
- [Percolation](../concepts/percolation.md) — Core algorithmic class of eROMaPPer (matched-filter probabilistic percolation).[^raw]
- [Miscentering](../concepts/miscentering.md) — Reports optical centers and BCG positions alongside X-ray candidate positions.[^raw]
- [Projection effects](../concepts/projection-effects.md) — Multiple structures coinciding along the line of sight explain the $<5\%$ redshift outliers against literature SZ and optical catalogs.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Referenced as the theoretical link between cluster number counts and cosmological parameters.[^raw]

## Limitations & Caveats

- **Residual X-ray contamination:** Even after optical identification, the primary eRASS1 catalog has an inferred purity of 86% (estimated via a mixture model), leaving $\sim 14\%$ residual non-cluster contamination.[^raw]
- **Footprint exclusions:** The Legacy Surveys exclude the Galactic plane ($|b| \lesssim 20^\circ$) and Magellanic Clouds, and 62 deg$^2$ of known non-cluster extended X-ray sources (`IN_XGOOD=False`) are masked, reducing the eROSITA half-sky from 20,626 deg$^2$ to 13,116 deg$^2$.[^raw]
- **Survey depth limits:** Optical completeness of the blind LS cluster sample is limited to $z_{\rm vlim} \approx 0.7$ for $L > 0.2\,L_*$, requiring $L > 0.4\,L_*$ with $i$ and $W1$ bands to reach $z_{\rm vlim} \approx 1.0$.[^raw]
- **Line-of-sight projections:** Multiple overlapping structures along the line of sight cause redshift outliers ($<5\%$) when matching against literature SZ and optical cluster catalogs.[^raw]
- **Incomplete spectroscopic coverage & reference frame:** Spectroscopic redshifts (3,210 clusters) and robust velocity dispersions (1,499 clusters) are available only for subsamples with archival/follow-up spectra; all redshifts are heliocentric without Virgo infall or CMB dipole corrections.[^raw]

## Key Figures

- `erass1_candidate_density.pdf` — Pixelized HEALPix (`NSIDE=16`) number density map of 22,718 cleaned eRASS1 extended sources in the German eROSITA sky, showing higher density near the southern ecliptic pole and the Vela supernova remnant outside the LS footprint.[^raw]
- `J010123.5-764801.jpg`, `J041610.3-240351_members.jpg`, `J041610.3-240351_xraycontours.jpg`, `J041610.3-240351_zoom2.jpg` — Optical cutout, member galaxy, and X-ray contour visualizations for example eRASS1 clusters.[^raw]
- `bestztype_hist.pdf` — Distribution of best assigned redshift types across the catalog.[^raw]
- `cludens.pdf` — Cluster number density as a function of redshift/survey depth.[^raw]
- `completeness_sz.pdf` — Optical completeness evaluation against Sunyaev-Zeldovich-selected cluster samples.[^raw]
- `footprint_ACO.pdf`, `footprint_ACT.pdf`, `footprint_CODEX.pdf`, `footprint_DESY1.pdf`, `footprint_LSDR9+10.pdf`, `footprint_MCXC.pdf`, `footprint_NORAS.pdf` — Sky footprint comparisons between eRASS1/LS DR9+10 and literature cluster catalogs.[^raw]

[^raw]: Kluge, M. (2024). "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere." 2024A&A...688A.210K.
