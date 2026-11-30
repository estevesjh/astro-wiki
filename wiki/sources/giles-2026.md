---
type: Source
title: "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region"
description: "Cross-matches 57 high-richness (lambda_RM > 50, 0.2 < z < 0.65) DES Y3 redMaPPer clusters with eRASS1 in a ~180 deg^2 high-exposure region, finding 45 catalogued X-ray matches and 12 unmatched systems analysed via forced photometry and external X-ray/SZ data."
tags: ["cluster-cosmology", "multiwavelength-calibration", "erosita", "author-selection"]
author_selection: true
aliases: ["2026arXiv261016742G", "2610.16742"]
bibcode: "2026arXiv261016742G"
arxiv: "2610.16742"
doi: "10.48550/arXiv.2610.16742"
year: 2026
first_author: "Giles, P. A."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:25:34Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv261016742G"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv261016742G"
    title: "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region"
    author: "human:giles"
    last_modified: "2026-01-01T00:00:00Z"
---

# Giles (2026): A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region

## Summary
This paper presents an X-ray census of optically selected galaxy clusters from the [Dark Energy Survey](../entities/des.md) Year 3 ([DES Year 3](../entities/des-y3.md)) [redMaPPer](../entities/redmapper.md) catalogue within a $\sim 180~\mathrm{deg}^2$ high-exposure footprint ($60^{\circ} < \mathrm{R.A.} < 90^{\circ}$, $-58^{\circ} < \mathrm{Dec} < -48^{\circ}$) of the first [SRG/eROSITA (eRASS1)](../entities/erosita.md) All Sky Survey.[^raw] Because the eRASS scanning strategy yields $\mathrm{Exp}_{eRASS} \approx 500~\mathrm{s}$ in this southern galactic pole region—approximately 2.5 times longer than the $\sim 190~\mathrm{s}$ mean exposure across the full $\approx 4,200~\mathrm{deg}^2$ DES–eRASS1 overlap—the authors construct a complete richness-selected sample of 57 clusters with $\lambda_{\rm RM} > 50$ and $0.2 < z < 0.65$ to investigate whether optically selected clusters without eRASS1 extended-source detections are physically X-ray under-luminous or simply fall below the survey flux sensitivity.[^raw]

Cross-matching the 57 `DESY3RM` clusters against the 572 `eRASS1-high-exp` optically confirmed extended clusters within 2 Mpc and visually inspecting cutouts with OCTAVIUS yields 45 confirmed matches (`DESY3RM-eRASS-match`) and 12 unmatched clusters (`DESY3RM-eRASS-unmatched`), including one rejected line-of-sight projection (RMID 3834 at $z = 0.61$ aligned with an eRASS cluster at $z = 0.19$) and one corrected mis-percolation pair (RMID 596/591).[^raw] Seven of the 12 unmatched clusters coincide within $30^{\prime\prime}$ with eRASS1 point sources, and external [XMM-Newton](../entities/xmm-newton.md), ACT, and SPT data confirm virialised gas in 5 of the 12 unmatched systems.[^raw] Estimating X-ray luminosities for the unmatched systems via forced photometry, the authors find that the luminosity–richness relation of the full 57-cluster sample is statistically consistent with that of the 45 matched clusters, and conclude that the 12 unmatched clusters lack eRASS1 extended detections because they occupy higher redshifts and lower richnesses rather than due to an underlying physical deficit in X-ray emission.[^raw]

## Key Claims & Measurements
- **High-exposure footprint:** Within $60^{\circ} < \mathrm{R.A.} < 90^{\circ}$ and $-58^{\circ} < \mathrm{Dec} < -48^{\circ}$ ($\sim 180~\mathrm{deg}^2$), the mean eRASS1 exposure time for DES Y3 redMaPPer clusters is $\mathrm{Exp}_{eRASS} \approx 500~\mathrm{s}$, $\sim 2.5$ times higher than the $\sim 190~\mathrm{s}$ average over the full $\approx 4,200~\mathrm{deg}^2$ DES–eRASS1 overlap.[^raw]
- **Sample selection and match rate:** From the parent volume-limited DES Y3 redMaPPer v6.4.22+2 catalogue (21,092 clusters with $\lambda > 20$ and $0.1 < z_{\rm RM} < 0.93$), cutting to $\lambda_{\rm RM} > 50$ and $0.2 < z < 0.65$ yields 57 clusters, of which 45 (79%) match eRASS1 extended clusters and 12 (21%) are unmatched.[^raw]
- **Chance associations and offsets:** All 45 matched clusters have optical–X-ray center separations $< 0.5~\mathrm{Mpc}$; random-catalogue tests (178 samples of 57 clusters) predict $5.77 \pm 2.14$ chance associations within 2 Mpc, dropping to 0 matches in $\sim 65\%$ of samples, 1 in $\sim 25\%$, and 2 in $\sim 5\%$ within 0.5 Mpc (consistent with the single rejected projection RMID 3834).[^raw]
- **Point-source associations:** Seven of the 12 unmatched clusters have an eRASS1 point source within $30^{\prime\prime}$ of the redMaPPer position (all appearing in the eRASS1 point-source cluster catalogue), whereas random-catalogue tests (801 samples of 12) yield 0 matches in 74% of cases, 1 in 22%, 2 in 3.5%, and 3 in 0.5%, ruling out chance coincidence for all 7.[^raw]
- **External X-ray and SZ confirmation:** Combining additional X-ray data ([XMM-Newton](../entities/xmm-newton.md)) with ACT and SPT SZ observations reveals detections of virialised gas in 5 of the 12 unmatched clusters, 3 of which are also detected as eRASS1 point sources (including RMID 2096).[^raw]
- **Luminosity–richness scaling and selection bias:** Including the 12 unmatched clusters via forced photometry produces a luminosity–richness relation statistically consistent with the 45 matched clusters alone (with a weak steepening).[^raw] Extending to $\lambda_{\rm RM} > 20$ matched-only clusters (179 of 597, or 30% overall; dropping to 14% for $20 < \lambda_{\rm RM} < 25$) yields a shallower slope $B_{L\lambda} = 1.18 \pm 0.12$ ($2.4\sigma$ from the combined $\lambda_{\rm RM} > 50$ relation) due to X-ray selection bias.[^raw]
- **Nature of unmatched clusters and eRASS5 outlook:** The 12 unmatched clusters lie at higher redshift and lower richness than the matched sample with no evidence for an intrinsic lack of X-ray emission, though several clusters are still expected to fall below the approximate eFEDS flux limit even at eRASS5 depth.[^raw]

## Key Equations & Formalism
- **redMaPPer richness scale radius:**
  $$R_{\lambda} = 1.0\,h^{-1}\,\mathrm{Mpc}\,\left(\frac{\lambda}{100}\right)^{0.2}$$
  where $\lambda$ (denoted $\lambda_{\rm RM}$) is the sum of membership probabilities over galaxies within $R_{\lambda}$.[^raw]
- **Fiducial flat $\Lambda$CDM cosmology:**
  $$\Omega_{M} = 0.3, \quad \Omega_{\Lambda} = 0.7, \quad H_{0} = 70~\mathrm{km~s^{-1}~Mpc^{-1}}$$
  assumed throughout the X-ray and cluster matching analysis.[^raw]
- **Luminosity–richness scaling slope (matched $\lambda_{\rm RM} > 20$ sample):**
  $$B_{L\lambda} = 1.18 \pm 0.12$$
  measuring the power-law slope between soft-band X-ray luminosity ($L_{X,0520}^{300\mathrm{kpc}}$, $L_{X,0520}^{500}$) and optical richness $\lambda_{\rm RM}$ for the 179 eRASS1-matched clusters at $\lambda_{\rm RM} > 20$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda_{\rm RM}$ | redMaPPer optical richness | dimensionless |
| $z_{\rm RM}$ | redMaPPer photometric cluster redshift | dimensionless |
| $R_{\lambda}$ | redMaPPer richness-dependent cluster aperture radius | $h^{-1}~\mathrm{Mpc}$ |
| $\mathrm{Exp}_{eRASS}$ | Mean eRASS1 X-ray exposure time | $\mathrm{s}$ |
| $L_{X,0520}^{300\mathrm{kpc}}$ | Soft-band ($0.5\text{--}2.0~\mathrm{keV}$) X-ray luminosity within 300 kpc | $\mathrm{erg~s^{-1}}$ |
| $L_{X,0520}^{500}$ | Soft-band ($0.5\text{--}2.0~\mathrm{keV}$) X-ray luminosity within $r_{500}$ | $\mathrm{erg~s^{-1}}$ |
| $r_{500}$ | Overdensity radius enclosing $500\times$ critical density | $\mathrm{Mpc}$ |
| $B_{L\lambda}$ | Slope of the X-ray luminosity–richness scaling relation | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — Y3A2 Gold 2.2.1 optical imaging and volume-limited redMaPPer cluster and random catalogues ($\lambda > 20$, $0.1 < z_{\rm RM} < 0.93$).[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Version v6.4.22+2 used to construct the parent DES Y3 optical cluster catalogue and membership probabilities.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — First six-month All-Sky Survey X-ray extended-source cluster catalogue (12,247 optically confirmed clusters) and full source catalogue in the $0.2\text{--}2.3~\mathrm{keV}$ band.[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Optical cluster confirmation and redshift estimation for the eRASS1 X-ray cluster catalogue using Legacy Survey DR9-North and DR10.[^raw]
- [eSASS](../entities/esass.md) — X-ray data processing software system used by the German eROSITA consortium.[^raw]
- **MBProj2D** (`entities/mbproj2d`, candidate) — Forward-modelling 2D X-ray surface-brightness tool used to derive eRASS1 cluster luminosities.[^raw]
- **OCTAVIUS** (`entities/octavius`, candidate) — Web-based visual inspection tool used to classify DES optical and eRASS1 X-ray $2 \times 2~\mathrm{Mpc}$ cutouts.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — External archival X-ray observations confirming virialised gas in unmatched clusters such as RMID 2096.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) and [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Millimetre-wave SZ surveys providing external detections of unmatched clusters.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Parent wide-field optical survey ($\approx 4,200~\mathrm{deg}^2$ overlap with eRASS1).[^raw]
- [DES Year 1](../entities/des-y1.md) — Reference cosmology redshift range ($0.2 < z < 0.65$) adopted in this work.[^raw]
- [DES Year 3](../entities/des-y3.md) — Source of the primary `DESY3RM` cluster sample.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Primary X-ray survey providing extended-source, point-source, and forced-photometry measurements.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical red-sequence cluster finder.[^raw]
- **eROMaPPer** (`entities/erompper`, candidate) — Optical counterpart finder for eRASS1 X-ray clusters.[^raw]
- [eSASS](../entities/esass.md) — eROSITA data reduction pipeline.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Deep X-ray follow-up/survey comparison (including XMM-XXL and XMM-SERVS).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Archival X-ray benchmark for earlier DES miscentering studies.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster survey used for external confirmation of unmatched clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Earlier optical survey where redMaPPer was applied.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming Stage IV optical survey motivated in the introduction.[^raw]

## Concepts Covered
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining optical richness with eRASS1 X-ray luminosities and external SZ/X-ray detections to test cluster completeness.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer richness $\lambda_{\rm RM}$ definition, aperture $R_\lambda$, and richness-selection cuts ($\lambda_{\rm RM} > 50$ and $> 20$).[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — X-ray luminosity–richness scaling relation ($L_X$–$\lambda_{\rm RM}$) and its sensitivity to X-ray and optical selection cuts.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Malmquist-like optical selection effects introduced by a hard $\lambda_{\rm RM} > 50$ cutoff, contrasted with X-ray selection bias when requiring eRASS1 matches down to $\lambda_{\rm RM} > 20$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight contamination motivating the $\lambda_{\rm RM} > 50$ threshold and illustrated by the rejected projection RMID 3834 ($z = 0.61$ vs. $z = 0.19$).[^raw]
- [Cluster Percolation](../concepts/percolation.md) — Mis-percolation splitting of a single massive halo into two redMaPPer entries (RMID 596 and 591), corrected by swapping richness values.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Optical-to-X-ray center offsets ($< 0.5~\mathrm{Mpc}$ for all 45 matched clusters) and motivation for contiguous multi-wavelength overlap over archival X-ray samples.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Stage IV cosmological motivation for complete, well-calibrated multi-wavelength cluster samples.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Steep high-mass slope driving the need for wide-area multi-wavelength overlap rather than $\sim 10~\mathrm{deg}^2$ fields.[^raw]

## Limitations & Caveats
- **Shallow eRASS1 exposure:** Even in the $\sim 2.5\times$ deeper high-exposure region ($\approx 500~\mathrm{s}$), eRASS1 depth limits the precision of scaling-relation comparisons between matched and unmatched samples, and some clusters remain below the approximate eFEDS flux limit even at projected eRASS5 depth.[^raw]
- **Optical selection effects:** Imposing a hard richness cutoff ($\lambda_{\rm RM} > 50$) removes X-ray selection bias (via complete forced photometry) but introduces optical Malmquist/selection bias into the derived luminosity–richness relation because richness is not equivalent to a strict mass limit.[^raw]
- **Small sample size:** Restricting to $\lambda_{\rm RM} > 50$ and $0.2 < z < 0.65$ within $\sim 180~\mathrm{deg}^2$ yields only 57 clusters (12 unmatched), limiting statistical power to detect subtle differences in scaling-relation slopes.[^raw]
- **X-ray selection bias at lower richness:** Requiring an eRASS1 catalogue match down to $\lambda_{\rm RM} > 20$ recovers only 30% of DESY3RM clusters (and 14% in $20 < \lambda_{\rm RM} < 25$), biasing the sample toward the X-ray brightest systems at fixed richness.[^raw]

## Key Figures
- `1812_DES_Y6.png`, `1812_DES_Y6-eRASS.png`, `1812_DES_Y6-with_members.png` — DES optical image, soft-band ($0.2\text{--}2.3~\mathrm{keV}$) eRASS1 X-ray cutout, and DES image overlaid with redMaPPer member galaxies for cluster RMID 1812.[^raw]
- `2096_DES_Y6.png`, `2096_DES_Y6-eRASS.png`, `2096_DES_Y6-with_members.png`, `2096_DES_Y6-xmm_regions.png` — Multi-panel optical, eRASS1 X-ray, redMaPPer member-galaxy, and XMM-Newton region cutouts for unmatched cluster RMID 2096 (detected as an eRASS1 point source and in XMM data).[^raw]
- `2326_DES_Y6.png`, `2326_DES_Y6-eRASS.png`, `2326_DES_Y6-with_members.png` — DES optical, eRASS1 X-ray, and member-galaxy cutouts for cluster RMID 2326.[^raw]
- `2442_DES_Y6.png`, `2442_DES_Y6-eRASS.png`, `2442_DES_Y6-with_members.png` — DES optical, eRASS1 X-ray, and member-galaxy cutouts for cluster RMID 2442.[^raw]
- `2451_DES_Y6-eRASS.png`, `2451_DES_Y6-with_members.png` — eRASS1 X-ray and DES member-galaxy cutouts for cluster RMID 2451.[^raw]

[^raw]: Giles, P. A. (2026). "A census of Dark Energy Survey Year 3 redMaPPer galaxy clusters in a high exposure eROSITA All Sky Survey region." 2026arXiv261016742G.
