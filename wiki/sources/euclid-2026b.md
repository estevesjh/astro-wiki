---
type: Source
title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
description: "First validation of the Euclid galaxy cluster detection workflow on real Q1 data, yielding a joint AMICO and PZWav catalogue of 426 high-S/N clusters at 0.2 <= z_p <= 1.5 plus 15 high-redshift candidates at z >= 1.5."
tags: ["cluster-cosmology", "euclid", "cluster-finding", "author-selection"]
author_selection: true
aliases: ["2026A&A...711A..34E", "2503.19196"]
bibcode: "2026A&A...711A..34E"
arxiv: "2503.19196"
doi: "10.1051/0004-6361/202554937"
year: 2026
first_author: "Euclid Collaboration"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...711A..34E"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...711A..34E"
    title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
    author: "human:euclid"
    last_modified: "2026-01-01T00:00:00Z"
---

# Euclid Collaboration (2026): Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow

## Summary
This paper presents the first validation of the Euclid galaxy cluster detection workflow on real Euclid observations using the Quick Data Release (Q1) across three fields: the Euclid Deep Field Fornax (EDFF), Euclid Deep Field South (EDFS), and Euclid Deep Field North (EDFN), following prior testing on Flagship mock catalogues.[^raw] After applying galaxy selection and photometric quality validation to the Euclid source catalogues, the workflow runs both the AMICO and PZWav cluster-finding algorithms to construct a joint, purity-focused catalogue of 426 high signal-to-noise ($\mathrm{S/N}$) cluster detections over $0.2 \leq z_p \leq 1.5$.[^raw]

The detections are characterised using richness estimates, colour-magnitude diagrams, centring offsets, and visual inspection, and are cross-checked against external multi-wavelength photometric and spectroscopic datasets.[^raw] Of the 426 detections, 349 match at least one known counterpart in external catalogues, while 77 are new candidate clusters (with 8 spectroscopically confirmed via $> 5$ members within $2\,\mathrm{Mpc}$); an additional 20 of the 426 systems are flagged as likely spurious after final checks.[^raw] The workflow is also applied up to $z = 2$, identifying 58 detections at $1.5 \leq z \leq 2$ of which 15 show clear visual overdensities, while highlighting current Q1 limitations from low-redshift bright-galaxy incompleteness and $z > 1.5$ photometric redshift scatter expected to improve by Data Release 1 (DR1).[^raw]

## Key Claims & Measurements
- **Joint Q1 cluster catalogue:** Running AMICO and PZWav on the three Q1 fields (EDFF, EDFS, EDFN) yields 426 joint high-$\mathrm{S/N}$ cluster detections in the redshift range $0.2 \leq z_p \leq 1.5$, heavily favouring purity over completeness.[^raw]
- **Multi-wavelength counterparts and new candidates:** Out of the 426 reliable detections, 349 have at least one known counterpart in external multi-wavelength catalogues and 77 are plausible new candidates verified by Euclid visual inspection and photometric redshift distributions, of which 8 have spectroscopic redshifts estimated from $> 5$ members within $2\,\mathrm{Mpc}$.[^raw]
- **Spurious fraction:** Final validation checks combining coherent redshift peaks and external spectroscopic redshifts indicate that 20 out of the 426 clusters in the total sample are likely spurious.[^raw]
- **High-redshift detections ($1.5 \leq z \leq 2$):** Extending the detection algorithms and richness estimation to the nominal Euclid limit of $z = 2$ yields 58 joint detections (4 in EDFF, 10 in EDFS, and 44 in EDFN, with the north-south asymmetry partly driven by higher stellar density in EDFN), of which 15 display clear visual overdensities in Euclid and external imaging.[^raw]
- **External spectroscopic validation ($z < 1.5$):** Out of 98 (137) cluster candidates at $z < 1.5$ in EDFF (EDFN), external spectroscopic redshifts are measured for 39 (51) systems with $> 3$ members: 30 (39) with $\geq 5$ members and 9 (12) with 3 or 4 members; EDFS lacks sufficient external spectroscopic coverage for this analysis.[^raw]
- **Photometric-spectroscopic redshift bias:** A systematic bias between cluster photometric and spectroscopic redshifts is observed in EDFF particularly over $z \in [0.5, 0.9]$, and to a lesser extent below $z = 0.7$ in EDFN, mirroring the trend in the underlying galaxy sample.[^raw]
- **Internal OU-SPE check:** Supplementary validation with the internal Euclid OU-SPE spectroscopic framework yields $< 5$ concordant galaxies per cluster in all cases, which is insufficient for standalone confirmation though largely consistent with the Euclid photometry.[^raw]
- **Mass-proxy scaling:** For systems matched to external datasets, Euclid richness correlates positively with external mass proxies including Sunyaev-Zel'dovich (SZ) total mass and X-ray luminosity and temperature, alongside strong internal agreement between AMICO and PZWav redshifts and centring.[^raw]

## Key Equations & Formalism
- **Initial spectroscopic peak-search cylinder:** Galaxies with external spectroscopic redshifts are selected within a projected radius of $1\,\mathrm{Mpc}$ centred on the PZWav cluster coordinates and an initial redshift-space window around the PZWav photometric redshift $z_{\mathrm{DET}}$:
  $$|z_s - z_{\mathrm{DET}}| \leq 0.1(1 + z_{\mathrm{DET}})$$
  combined with a narrower photometric redshift filter $|z_p - z_{\mathrm{DET}}| \leq 0.04(1 + z_{\mathrm{DET}})$ to isolate the detection peak from line-of-sight structures.[^raw]
- **Biweight cluster redshift & velocity membership cut:** After locating the redshift peak, the photometric filter is relaxed and the aperture is expanded to $2\,\mathrm{Mpc}$, rejecting galaxies with rest-frame radial velocity offsets exceeding:
  $$|v_r| > 3000\,\mathrm{km\,s^{-1}}$$
  before computing the cluster spectroscopic redshift via the biweight estimator for clusters with $> 3$ remaining members.[^raw]
- **Joint catalogue and high-redshift selection intervals:** The primary Q1 joint cluster catalogue spans:
  $$0.2 \leq z_p \leq 1.5$$
  while the exploratory high-redshift candidate subsample covers $1.5 \leq z \leq 2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_p$ | Photometric redshift of cluster or galaxy | dimensionless |
| $z_{\mathrm{DET}}$ | Photometric redshift measured by PZWav at detection | dimensionless |
| $z_s$ | External spectroscopic redshift | dimensionless |
| $v_r$ | Galaxy radial velocity offset in cluster rest frame | $\mathrm{km\,s^{-1}}$ |
| $\lambda$ | Euclid optical cluster richness | dimensionless |
| $L_{500}$ | X-ray luminosity within $R_{500}$ | erg s$^{-1}$ |
| $kT$ | X-ray intracluster medium temperature | keV |
| $Y_{500}$ | Integrated SZ Compton-$y$ parameter within $R_{500}$ | arcmin$^2$ / Mpc$^2$ |
| $\mathrm{S/N}$ | Cluster detection signal-to-noise ratio | dimensionless |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Provides the Q1 imaging and photometric/spectroscopic (OU-PHZ, OU-SPE) catalogues across EDFF, EDFS, and EDFN.[^raw]
- [AMICO](../entities/amico.md) — Optical cluster detection algorithm run jointly with PZWav on Q1 galaxy catalogues.[^raw]
- [PZWav](../entities/pzwav.md) — Optical cluster detection algorithm whose coordinates and $z_{\mathrm{DET}}$ anchor the spectroscopic validation cylinders.[^raw]
- **Flagship** (`entities/flagship`, candidate) — Mock galaxy catalogues used to extensively test the Euclid cluster workflow prior to Q1.[^raw]
- [HEALPix](../entities/healpix.md) — Sky pixelisation software package used in the workflow.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — Primary space mission and Q1 dataset analysed.
- [AMICO](../entities/amico.md) — Cluster finder used for the joint Q1 catalogue.
- [PZWav](../entities/pzwav.md) — Cluster finder used for the joint Q1 catalogue.
- **Flagship** (`entities/flagship`, candidate) — Simulation/mock catalogue used for pre-Q1 workflow validation.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — External X-ray cluster catalogue used for counterpart distance and mass-proxy comparisons (`distance_from_erosita_edfs_kpc_v5.pdf`).
- [HEALPix](../entities/healpix.md) — Software tool acknowledged for sky mapping.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivates high-redshift ($1 \leq z \leq 2$) cluster detection for Euclid cosmological constraints.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Euclid richness $\lambda$ used to characterise cluster detections and correlate with external mass proxies.
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — Centring offsets between AMICO, PZWav, and external X-ray/SZ counterparts are evaluated.
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Cross-matching Q1 detections with SZ total mass and X-ray luminosity and temperature.
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Positive correlation demonstrated between Euclid richness $\lambda$ and external SZ/X-ray mass proxies.
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Mitigated during spectroscopic peak identification using core $1\,\mathrm{Mpc}$ cylinders and photometric redshift filtering.

## Limitations & Caveats
- **Low-redshift galaxy incompleteness:** Residual incompleteness in the Q1 input galaxy catalogue—particularly for bright, low-redshift galaxies—impacts the derived cluster richness estimates.[^raw]
- **High-redshift photometric scatter ($z > 1.5$):** Large photometric redshift uncertainties and galaxy catalogue contamination beyond $z \geq 1.5$ cause strong incompleteness and impurity, restricting the primary joint catalogue to $0.2 \leq z_p \leq 1.5$.[^raw]
- **Purity-over-completeness tuning:** The Q1 joint catalogue is deliberately tuned to heavily favour purity over completeness for initial workflow validation, and 20 of the 426 detections are still likely spurious.[^raw]
- **Limited spectroscopic coverage:** External spectroscopic validation is unavailable in EDFS due to poor coverage, and internal Euclid OU-SPE spectroscopy provides $< 5$ concordant galaxies per cluster in all tested cases.[^raw]
- **Field contamination asymmetry:** Higher stellar density in EDFN contributes to elevated contamination and an asymmetric number of $z \geq 1.5$ detections (44 in EDFN vs. 4 in EDFF and 10 in EDFS).[^raw]

## Key Figures
- `EDFF_zpzs_v2.png` — Spectroscopic redshift versus photometric redshift for high-$\mathrm{S/N}$ cluster detections in EDFF, showing empirical fit and $1\sigma$ residual envelope.[^raw]
- `EDFN_zpzs_v2.png` — Spectroscopic redshift versus photometric redshift for high-$\mathrm{S/N}$ cluster detections in EDFN, showing empirical fit and $1\sigma$ residual envelope.[^raw]
- `EDFF_zp_metrics_sigmad24.0_20250630.png` — Photometric redshift validation metrics for EDFF.[^raw]
- `EDFN_zp_metrics_sigmad24.0_20250630.png` — Photometric redshift validation metrics for EDFN.[^raw]
- `Q1_match_snr_snr.png` — Signal-to-noise comparison for matched detections in Q1.[^raw]
- `Q1_pdz_metrics_zph_70_24.png` — Photometric redshift probability distribution metrics in Q1.[^raw]
- `EDFS_rich_LAMBDA_ref_snr8.33_20250320.png` — Euclid richness comparison in EDFS at $\mathrm{S/N}$ threshold.[^raw]
- `EDFS_rich_L500_sigpoly_rescaled_15det_20250320.png` — Euclid richness versus X-ray luminosity $L_{500}$ in EDFS.[^raw]
- `EDFS_rich_kT_sigpoly_15det_20250320.png` — Euclid richness versus X-ray temperature $kT$ in EDFS.[^raw]
- `cy500_vs_lambda_uppnstd_v5.pdf` — Integrated SZ signal $Y_{500}$ versus Euclid richness $\lambda$.[^raw]
- `distance_from_erosita_edfs_kpc_v5.pdf` — Centring offset distribution between Euclid detections and eROSITA counterparts in EDFS (in kpc).[^raw]
- `distance_from_mcsz_edfs_kpc_v5.pdf` — Centring offset distribution between Euclid detections and SZ counterparts in EDFS (in kpc).[^raw]
- `color_magnitude_diagram_vis_y_cluster_0.png` — VIS$-Y$ colour-magnitude diagram for an example Q1 cluster.[^raw]
- `color_magnitude_diagram_y_h_cluster_0.png` — $Y-H$ colour-magnitude diagram for an example Q1 cluster.[^raw]
- `J034919.5-485733_102020530_modified_rgb_image_cropped.jpg` — RGB image cutout of cluster `J034919.5-485733`.[^raw]

[^raw]: Euclid Collaboration (2026). "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow." 2026A&A...711A..34E.
