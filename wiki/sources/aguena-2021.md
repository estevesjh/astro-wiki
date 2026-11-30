---
type: Source
title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
description: "Presents the full (2+1)D Wavelet Z-Photometric (WaZP) galaxy cluster finder and its application to 1,511.13 deg^2 of DES Y1A1 data, detecting 60,547 clusters and cross-checking against SPT-SZ and redMaPPer."
tags: ["cluster-finding", "optical-clusters", "photometric-redshifts", "author-selection"]
author_selection: true
aliases: ["Aguena2021", "2021MNRAS.502.4435A", "2008.08711"]
bibcode: "2021MNRAS.502.4435A"
arxiv: "2008.08711"
doi: "10.48550/arXiv.2008.08711"
year: 2021
first_author: "Aguena, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.502.4435A"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.502.4435A"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena"
    last_modified: "2021-01-01T00:00:00Z"
---

# Aguena (2021): The WaZP galaxy cluster sample of the dark energy survey year 1

## Summary

This paper provides the first full, citable algorithmic description of the Wavelet Z-Photometric (**WaZP**, `entities/wazp`, candidate) galaxy cluster finder and applies it to the [DES Year 1](../entities/des-y1.md) (Y1A1) coadd galaxy catalog.[^raw] Unlike red-sequence or parametric matched-filter finders such as [redMaPPer](../entities/redmapper.md), WaZP searches for galaxy overdensities in (2+1)D (RA, Dec, photometric redshift) space without assuming a cluster red sequence, luminosity function, or radial density profile.[^raw]

Operationally, WaZP integrates galaxy photometric redshift PDFs into overlapping redshift slices sized from empirical photo-$z$ scatter, pixelates the weighted galaxy counts at $1/16\ \mathrm{Mpc}$ physical resolution, and applies Poisson-noise-aware B-spline wavelet filtering (`MR_FILTER` from MR/1) to retain structures on $0.5\text{--}2\ \mathrm{Mpc}$ scales.[^raw] Peaks are extracted, merged along redshift, centered (allowing up to a $\sim 100\ \mathrm{kpc}$ shift to the brightest nearby galaxy), and assigned membership probabilities via a non-parametric local-to-background density ratio in (distance, magnitude, photo-$z$) space, with richness $N_{\mathrm{gals}}$ and radius jointly defined at $200\times$ the mean background density down to $m^*(z_{\mathrm{cluster}}) + 1.5\ \mathrm{mag}$.[^raw]

Applied to $49,927,783$ galaxies down to $m_i = 23\ \mathrm{mag}$ over $1,511.13\ \mathrm{deg}^2$ of DES Y1A1, WaZP detects $60,547$ clusters at $0.05 < z < 0.9$ with $N_{\mathrm{gals}} \ge 5$.[^raw] The catalog recovers all $293$ Sunyaev-Zel'dovich (SZ) clusters from the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey in the overlapping footprint and shows $95\%$ mutual recovery with [redMaPPer](../entities/redmapper.md) at high richness, while introducing an iterative angular-and-redshift cross-matching scheme to compare optical cluster catalogs and diagnose fragmentation and unmatched systems.[^raw]

## Key Claims & Measurements

- **DES Y1A1 galaxy Value Added Catalog (VAC):** Covers $1,511.13\ \mathrm{deg}^2$ down to $m_i = 23\ \mathrm{mag}$ ($98\%$ of the survey area) with $49,927,783$ galaxies across Y1-S82 ($143.66\ \mathrm{deg}^2$, $4,721,380$ galaxies, $9.13\ \mathrm{gal/arcmin}^2$, mean $z_{\mathrm{phot}} = 0.65$) and Y1-SPT ($1,387.47\ \mathrm{deg}^2$, $45,206,403$ galaxies, $9.05\ \mathrm{gal/arcmin}^2$, mean $z_{\mathrm{phot}} = 0.63$).[^raw]
- **Survey depth:** The $10\sigma$ $i$-band limiting magnitude ranges from $m_i = 22.27\ \mathrm{mag}$ to $23.25\ \mathrm{mag}$ across the footprint, with a median completeness limit of $m_i = 22.7\ \mathrm{mag}$.[^raw]
- **WaZP cluster catalog:** Detects $60,547$ galaxy clusters over $0.05 < z < 0.9$ with richness $N_{\mathrm{gals}} \ge 5$, with volume-complete richnesses up to $z = 0.60$.[^raw]
- **Recovery of SPT-SZ clusters:** In the overlapping footprint and redshift range ($0.05 < z < 0.76$), WaZP recovers $100\%$ ($293/293$) of SZ-selected SPT clusters; restricting to SPT clusters with spectroscopic redshifts lowers the redshift bias and scatter by $40\%$.[^raw]
- **Agreement with redMaPPer:** Using an iterative two-way matching algorithm over $0.1 < z < 0.6$ for rich systems ($N_{\mathrm{gals}} \ge 25$ and $\lambda \ge 20$), WaZP recovers $96\%$ of [redMaPPer](../entities/redmapper.md) clusters and redMaPPer recovers $94\%$ of WaZP clusters ($\sim 95\%$ mutual recovery).[^raw]
- **Centering consistency:** The centering offset between matched WaZP and redMaPPer clusters is $< 200\ \mathrm{kpc}$ in $97\%$ of cases.[^raw]
- **Fragmentation and unmatched systems:** WaZP tends to detect pairs of relatively rich clusters more frequently than redMaPPer; visual inspection of $60$ unmatched rich clusters ($N_{\mathrm{gals}} \ge 25$ or $\lambda \ge 20$) shows that $\sim 1/3$ are clear concentrations of red galaxies, while more than half are looser or filamentary structures characterized by lower WaZP $\mathrm{SNR}$ or lower redMaPPer likelihood relative to the local median at fixed $(z, \text{richness})$.[^raw]

## Key Equations & Formalism

- **Cluster detection signal-to-noise ratio ($\mathrm{SNR}$):** Computed in a cylinder of fixed physical aperture radius $R_S = 300\ \mathrm{kpc}$ and length equal to the redshift-slice width:
  $$\mathrm{SNR} = \frac{N - N_{\mathrm{bkg-global}}}{\sigma_{\mathrm{bkg}}}$$
  where $N$ is the galaxy count in the cluster cylinder, and $N_{\mathrm{bkg-global}}$ and $\sigma_{\mathrm{bkg}}$ are the mean and standard deviation of background galaxy counts measured by tiling the survey in cells of area $\pi R_S^2$.[^raw]
- **Photometric-redshift scatter and slice deblending:** Photo-$z$ quality is parameterized using the normalized residual $(z_{\mathrm{ph}} - z_{\mathrm{sp}}) / (1 + z_{\mathrm{sp}})$, and detections across overlapping redshift slices are deblended along the line of sight only if separated by:
  $$\Delta z > 2 \times \frac{3\sigma_{dz}}{1 + z}$$
  where $\sigma_{dz}$ is measured from the photo-$z$ scatter distribution.[^raw]
- **Richness magnitude threshold:** Membership probabilities are summed for galaxies brighter than:
  $$m < m^*(z_{\mathrm{cluster}}) + \delta\mathrm{mag}$$
  with $\delta\mathrm{mag} = 1.5\ \mathrm{mag}$ and $m^*(z)$ modeled via passive evolution of a single-burst stellar population (`PEGASE2`, $z_{\mathrm{form}} = 3$), within the radius where the enclosed galaxy overdensity equals $200\times$ the mean background density.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N_{\mathrm{gals}}$ | WaZP cluster optical richness | dimensionless |
| $\lambda$ | redMaPPer cluster optical richness | dimensionless |
| $z_{\mathrm{ph}}$ | Galaxy photometric redshift | dimensionless |
| $z_{\mathrm{sp}}$ | Galaxy spectroscopic redshift | dimensionless |
| $m_i$ | DES $i$-band apparent magnitude | mag |
| $m^*(z)$ | Characteristic cluster galaxy apparent magnitude | mag |
| $\delta\mathrm{mag}$ | Magnitude offset faintward of $m^*(z)$ for richness | mag ($\delta\mathrm{mag} = 1.5$) |
| $R_S$ | Physical aperture radius for $\mathrm{SNR}$ calculation | kpc ($R_S = 300\ \mathrm{kpc}$) |
| $\mathrm{SNR}$ | WaZP cluster detection signal-to-noise ratio | dimensionless |
| $N_{\mathrm{bkg-global}}$ | Mean background galaxy count in aperture $\pi R_S^2$ | dimensionless |
| $\sigma_{\mathrm{bkg}}$ | Standard deviation of background galaxy count in $\pi R_S^2$ | dimensionless |
| $\Omega_m$ | Present-day cosmic matter density parameter | dimensionless ($\Omega_m = 0.308$) |
| $H_0$ | Hubble constant | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ ($H_0 = 67.8$) |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — Y1A1 coadd imaging catalog ($grizY$, $1,511.13\ \mathrm{deg}^2$ across Y1-S82 and Y1-SPT) and `HEALPix` (`nside=4096`) coverage/systematic/depth maps.[^raw]
- [DECam](../entities/decam.md) — $520\ \mathrm{Mpix}$ mosaic camera on the CTIO $4\ \mathrm{m}$ Blanco telescope used to acquire DES Y1A1 imaging.[^raw]
- [DNF](../entities/dnf.md) — Machine-learning photometric redshift code run in Euclidean Neighborhood Fitting (ENF) mode, trained on $101,971$ spectroscopic galaxies from $29$ public surveys.[^raw]
- [WaZP](../entities/wazp.md) — (2+1)D wavelet-based photometric-redshift cluster finder introduced and applied in this work, utilizing `MR_FILTER` (MR/1) for Poisson-noise wavelet thresholding.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder run on the same DES Y1A1 photometric dataset, used as the primary optical comparison sample.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ-selected cluster catalog overlapping Y1-SPT, used to test WaZP recovery of massive clusters ($293$ clusters in $0.05 < z < 0.76$).[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — Parent $5,000\ \mathrm{deg}^2$ optical imaging survey.
- [DES Year 1](../entities/des-y1.md) — First-year annual release (Y1A1) providing the galaxy catalog and footprint maps.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stripe 82 footprint overlapped by the Y1-S82 region.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster survey overlapping Y1-SPT used for completeness validation.
- [redMaPPer](../entities/redmapper.md) — Red-sequence optical cluster finder compared against WaZP on DES Y1A1.
- [Planck Collaboration](../entities/planck.md) — Source of the adopted flat $\Lambda$CDM cosmology ($\Omega_m = 0.308$, $H_0 = 67.8\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$).
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide-field photometric survey motivating non-red-sequence cluster finding.
- [WaZP](../entities/wazp.md) — Wavelet Z-Photometric cluster finder developed in this paper.
- [Euclid](../entities/euclid.md) — Upcoming space-based photometric survey for which WaZP was developed.
- [KiDS](../entities/kids.md) — Kilo-Degree Survey referenced as a contemporary photometric cluster survey.
- [Pan-STARRS](../entities/pan-starrs.md) — Wide-field optical survey referenced in the introduction.
- [Balrog](../entities/balrog.md) — Synthetic-source injection pipeline in DES for forward-modeling image-level selection effects.
- [maxBCG](../entities/maxbcg.md) — Legacy red-sequence cluster finder.
- [AMICO](../entities/amico.md) — Matched-filter optical cluster finder contrasted with WaZP's non-parametric membership assignment.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates building large, well-characterized photometric cluster samples with understood selection functions.
- [Cluster Richness](../concepts/cluster-richness.md) — Defines WaZP richness $N_{\mathrm{gals}}$ via non-parametric membership probabilities within a $200\times$ background-overdensity radius and compares it against redMaPPer $\lambda$.
- [Projection Effects](../concepts/projection-effects.md) — Discussed as a primary systematic degrading cluster detection, centering, redshift, and richness in optical surveys.
- [Cluster Miscentering](../concepts/miscentering.md) — Quantified via the $< 200\ \mathrm{kpc}$ centering agreement ($97\%$) between WaZP and redMaPPer.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Investigated heuristically by cross-matching WaZP with SPT-SZ and redMaPPer and inspecting unmatched low-SNR / low-likelihood systems.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Referenced in the context of DES Y1 redMaPPer calibration studies and richness-ranking consistency.
- **Wavelet Cluster Detection** (`concepts/wavelet-cluster-detection`, candidate) — Core (2+1)D multiresolution B-spline wavelet filtering methodology of WaZP.
- **Photometric Redshift** (`concepts/photometric-redshift`, candidate) — Full photo-$z$ PDFs from `DNF` drive WaZP slicing, weighting, and membership probabilities, with low-$z$ ($z \lesssim 0.35$) bias identified as a key limitation.
- **Star-Galaxy Separation** (`concepts/star-galaxy-separation`, candidate) — Performed via the DES $i$-band `MODEST` morphological classifier.

## Limitations & Caveats

- **Spectroscopic training set bias at low redshift:** The `DNF` spectroscopic training sample poorly represents faint red galaxies at $z \le 0.35$ (and lacks $u$-band photometry in DES, causing a count drop near $z \sim 0.4$ and scatter around $z_{\mathrm{spec}} \sim 0.3$), inducing a redshift bias in a fraction of WaZP clusters.[^raw]
- **Richness incompleteness above $z = 0.60$:** Due to the $m_i = 23\ \mathrm{mag}$ survey cut and the $m^*(z) + 1.5\ \mathrm{mag}$ richness threshold, WaZP richnesses are complete only over $0.05 < z < 0.60$ and become increasingly incomplete at higher redshifts depending on local depth.[^raw]
- **Purity not yet quantified on mocks:** Cross-matching against SPT-SZ and redMaPPer characterizes relative completeness and fragmentation, but a quantitative assessment of WaZP sample purity requires mock galaxy catalogs (deferred to a companion paper).[^raw]

## Key Figures

- `depthmap_10sig.png` — Effective DES Y1A1 survey area coverage as a function of $10\sigma$ $i$-band limiting magnitude.[^raw]
- `nc_mag_i.png` — Galaxy number counts versus $i$-band magnitude for Y1-S82 and Y1-SPT compared against deeper external surveys.[^raw]
- `s82_dens_v2.png` — Projected spatial density map of $m_i \le 23$ galaxies in the Y1-S82 footprint (`NSIDE=1024`).[^raw]
- `spt_dens_v2.png` — Projected spatial density map of $m_i \le 23$ galaxies in the Y1-SPT footprint (`NSIDE=1024`).[^raw]
- `photoz_stats_zs.png` — Comparison of `DNF` photometric redshifts against spectroscopic redshifts for the $50,476$-galaxy validation sample, including bias and scatter of $(z_{\mathrm{ph}} - z_{\mathrm{sp}})/(1 + z_{\mathrm{sp}})$.[^raw]
- `photoz_bias_example.png` — Illustration of photometric-redshift bias behavior.[^raw]
- `photoz_zcalib_bias_zs.png` — Photometric-redshift calibration bias as a function of spectroscopic redshift.[^raw]
- `photoz_zs_zp_5042ma.png` — Spectroscopic versus photometric redshift distribution for the validation sample.[^raw]
- `photoz_zs_zwazp_new_with_bcgs_ngals5_10sig.png` — Comparison of WaZP cluster redshifts against spectroscopic redshifts ($N_{\mathrm{gals}} \ge 5$).[^raw]
- `norm_DESJ053541-480437_gri_frameda.png` — Optical $gri$ cutout of an unmatched WaZP cluster at $z = 0.44$, $N_{\mathrm{gals}} = 56$.[^raw]
- `DESJ040501dot8-463608dot7_gri_frameda.png` — Optical $gri$ cutout of an unmatched redMaPPer cluster at $z = 0.38$, $\lambda = 32$.[^raw]
- `DESJ055619-453158_gri_frameda.png` — Optical $gri$ cutout of an unmatched redMaPPer cluster ($\lambda = 30$, $z \approx 0.58\text{--}0.59$).[^raw]
- `DESJ235624-013049_gri_framed.png` — Optical $gri$ cutout of a matched redMaPPer/WaZP cluster ($\lambda = 30$, $N_{\mathrm{gals}} = 37$, $z \approx 0.6$).[^raw]
- `DESJ015230-405638_gri_framed.png` — Optical $gri$ cutout of a DES Y1 cluster field.[^raw]
- `DESJ021710-524408_gri_framed.png` — Optical $gri$ cutout of a DES Y1 cluster field.[^raw]

[^raw]: Aguena, M. (2021). "The WaZP galaxy cluster sample of the dark energy survey year 1." 2021MNRAS.502.4435A.
