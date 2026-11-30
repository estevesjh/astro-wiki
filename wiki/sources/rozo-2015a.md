---
type: Source
title: "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues"
description: "Compares the Planck 2013 Sunyaev-Zeldovich cluster catalog (PSZ) with the SDSS DR8 redMaPPer catalog, establishing a tight richness-SZ mass scaling relation and quantifying catalog failure rates and projection effects."
tags: ["cluster-cosmology", "multiwavelength-calibration", "optical-richness", "author-selection"]
author_selection: true
aliases: ["2015MNRAS.450..592R", "1401.7716"]
bibcode: "2015MNRAS.450..592R"
arxiv: "1401.7716"
doi: "10.48550/arXiv.1401.7716"
year: 2015
first_author: "Rozo, E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.450..592R"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.450..592R"
    title: "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues"
    author: "human:rozo"
    last_modified: "2015-01-01T00:00:00Z"
---

# Rozo (2015): redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues

## Summary
This paper compares the [Planck](../entities/planck.md) 2013 Sunyaev-Zeldovich (SZ) cluster catalog (PSZ) against the [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) photometric cluster catalog within the [redMaPPer](../entities/redmapper.md) angular mask and redshift range $z \in [0.08, 0.6]$.[^raw] Using a rank-ordered angular matching procedure within $10'$, all [Planck](../entities/planck.md) clusters in the overlapping footprint and redshift range are recovered in the private $\lambda \ge 5$ [redMaPPer](../entities/redmapper.md) catalog, with all good matches having $\lambda \ge 20$.[^raw]

For clusters with consistent redshifts at $z_\lambda \le 0.5$, the authors establish a tight [mass-richness relation](../concepts/mass-richness-relation.md) between optical richness $\lambda$ and the [Planck](../entities/planck.md) SZ mass proxy $M_{SZ}$.[^raw] Outliers from both the redshift comparison and the $\lambda$--$M_{SZ}$ scaling relation are used to diagnose systematic failures in both catalogs, demonstrating that photometric cluster catalogs can robustly validate and clean SZ-selected samples.[^raw]

## Key Claims & Measurements
- Out of 245 PSZ clusters in $z \in [0.08, 0.6]$ within the [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) mask, 35 are initial redshift outliers (33 at $3\sigma$ plus 2 additional outliers in the Planck XX cosmology sample).[^raw]
- Among 191 redshift-matched clusters with $z_\lambda \le 0.5$, the $\lambda$--$M_{SZ}$ scaling relation has amplitude $a = 4.572 \pm 0.021$, slope $\alpha = 0.965 \pm 0.067$, and intrinsic scatter $\sigma_{\ln \lambda|M_{SZ}} = 0.266 \pm 0.017$ (at pivot mass $5.23 \times 10^{14}\ M_\odot$).[^raw]
- Assuming zero intrinsic covariance between $\lambda$ and $Y_{SZ}$ at fixed halo mass and an intrinsic scatter of $15\%$ ($20\%$) in $M_{SZ}$, the inferred intrinsic scatter in true halo mass at fixed richness is $\sigma_{\ln M|\lambda} \approx 21\%$ ($17\%$).[^raw]
- Across the 245 common clusters, the authors identify 3 failures in [redMaPPer](../entities/redmapper.md) ($1.2\%$ failure rate) and 36 redshift/association failures in PSZ ($14.7\%$ failure rate).[^raw]
- At least 12 of the 36 PSZ failures stem from incorrect redshifts in external databases (e.g., NED, SIMBAD, or REFLEX) for correctly identified optical counterparts; subtracting these yields an internal PSZ failure rate of $9.8\%$.[^raw]
- Only one cluster in the [Planck](../entities/planck.md) XX cosmology sample within the [SDSS](../entities/sdss.md) area has an incorrect redshift, leaving the published [Planck](../entities/planck.md) cluster cosmology analysis unaffected.[^raw]
- Five PSZ detections suffer from line-of-sight [projection effects](../concepts/projection-effects.md) involving multiple rich clusters along the line of sight, and 17 new high-redshift ($z \gtrsim 0.6$) cluster candidates are identified, including Planck 299 at $z_{\rm spec} = 0.748$.[^raw]
- The angular offset distributions between [Planck](../entities/planck.md)--[redMaPPer](../entities/redmapper.md) and [Planck](../entities/planck.md)--MCXC are inconsistent under a KS test, which the authors attribute to optical [miscentering](../concepts/miscentering.md).[^raw]

## Key Equations & Formalism
- Mean richness--SZ mass scaling relation (in a flat $\Lambda$CDM cosmology with $\Omega_m = 0.3$, $h = 0.7$):
  $$\langle \ln \lambda | M_{SZ} \rangle = a + \alpha \ln \left( \frac{M_{SZ}}{5.23 \times 10^{14}\ M_\odot} \right)$$
  where $\lambda$ is the [redMaPPer](../entities/redmapper.md) optical richness, $M_{SZ}$ is the PSZ SZ mass proxy derived from $Y_{SZ}$ using the Arnaud et al. (2010) $M$--$Y_{SZ}$ prior, $a = 4.572 \pm 0.021$, and $\alpha = 0.965 \pm 0.067$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | [redMaPPer](../entities/redmapper.md) optical richness (number of red-sequence galaxies) | dimensionless |
| $M_{SZ}$ | [Planck](../entities/planck.md) SZ mass proxy (equivalent to $Y_{SZ}$ via $M$--$Y_{SZ}$ prior) | $M_\odot$ (pivot $5.23 \times 10^{14}\ M_\odot$) |
| $Y_{SZ}$ | Integrated Compton-$y$ parameter | $\mathrm{arcmin}^2$ or $\mathrm{Mpc}^2$ (per PXXIX) |
| $z_\lambda$ | [redMaPPer](../entities/redmapper.md) photometric cluster redshift | dimensionless |
| $z_{\rm spec}$ | Spectroscopic redshift | dimensionless |
| $a$ | Intercept of the $\langle \ln \lambda \| M_{SZ} \rangle$ relation | dimensionless |
| $\alpha$ | Slope of the $\langle \ln \lambda \| M_{SZ} \rangle$ relation | dimensionless |
| $\sigma_{\ln \lambda \| M_{SZ}}$ | Intrinsic scatter in $\ln \lambda$ at fixed $M_{SZ}$ | dimensionless |
| $\sigma_{\ln M \| \lambda}$ | Intrinsic scatter in $\ln M$ at fixed richness $\lambda$ | dimensionless |
| $L_X$ | X-ray luminosity in the $0.1$--$2.4\ \mathrm{keV}$ band within $R_{500c}$ | $\mathrm{erg\ s^{-1}}$ |
| $R_{500c}$ | Cluster radius enclosing 500 times critical density | $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — 2013 SZ cluster catalog (PSZ / PXXIX) from 15.5 months of observations across $100$--$857\ \mathrm{GHz}$ using MMF1, MMF3, and Powell-Snakes ($S/N > 4.5$).[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 optical imaging and seed spectroscopy used for cluster finding and visual follow-up.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — SDSS DR8 cluster catalog (public $\lambda \ge 20$ and private $\lambda \ge 5$ extensions).[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalogue of X-ray Clusters used as a baseline for the [Planck](../entities/planck.md) cluster centering offset distribution.[^raw]
- [WISE](../entities/wise.md) — Mid-infrared imaging inspected visually alongside SDSS to identify high-redshift ($z \ge 0.6$) cluster candidates.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md)
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md)
- [redMaPPer cluster finder](../entities/redmapper.md)
- [Dark Energy Survey (DES)](../entities/des.md)
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md)
- [SRG/eROSITA (eRASS1)](../entities/erosita.md)
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md)
- [Chandra X-ray Observatory](../entities/chandra.md)
- [XMM-Newton](../entities/xmm-newton.md)
- [Atacama Cosmology Telescope (ACT)](../entities/act.md)
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md)
- [Euclid](../entities/euclid.md)
- [WFIRST](../entities/wfirst.md)
- [MCXC](../entities/mcxc.md)

## Concepts Covered
- [Cluster richness](../concepts/cluster-richness.md) — Demonstrated as a low-scatter mass proxy ($\sigma_{\ln M|\lambda} \approx 21\%$) consistent with $M_{\rm gas}$ and $T_X$ calibrations.[^raw]
- [Mass-richness relation](../concepts/mass-richness-relation.md) — Calibrated in the $\lambda$--$M_{SZ}$ plane for 191 matched clusters at $z_\lambda \le 0.5$.[^raw]
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — Joint optical and SZ comparison used to identify catalog failures, database redshift errors, and high-$z$ candidates.[^raw]
- [Projection effects](../concepts/projection-effects.md) — Identified in 5 PSZ sources where multiple rich optical clusters align along the SZ line of sight.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — Probed via angular offset distributions between [Planck](../entities/planck.md)--[redMaPPer](../entities/redmapper.md) and [Planck](../entities/planck.md)--MCXC.[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Discusses implications of catalog purity, redshift failures, and $M$--$Y_{SZ}$ calibration for cluster abundance cosmology.[^raw]

## Limitations & Caveats
- The $\lambda$--$M_{SZ}$ scaling relation fit does not model selection effects and is therefore cautioned against for precision cosmological parameter inference.[^raw]
- Above $z = 0.5$, [redMaPPer](../entities/redmapper.md) richness measurements in SDSS DR8 become noisy due to survey depth, and automated cluster finding is not feasible above $z = 0.6$.[^raw]
- The $14.7\%$ PSZ failure rate measured in the SDSS footprint cannot be straightforwardly extrapolated to the full sky because many failures arose from matching to external SDSS optical catalogs and databases specific to the northern extragalactic sky.[^raw]
- Proposed high-redshift ($z \ge 0.6$) optical counterparts (e.g., Planck 299) require spectroscopic and scaling-relation confirmation.[^raw]

## Key Figures
- `repz_vs_matched_zlam.eps` — Comparison of PSZ redshifts against tentative [redMaPPer](../entities/redmapper.md) match redshifts, highlighting 35 outliers.[^raw]
- `msz_vs_matched_richness.eps` — $\lambda$--$M_{SZ}$ scaling relation for 191 redshift-matched clusters at $z_\lambda \le 0.5$, showing the best-fit power law, $1\sigma$ intrinsic scatter, $3\sigma$ outliers, and Planck 299.[^raw]
- `planck_299_figure_small.eps` — Optical image centered on the proposed $z_{\rm spec} = 0.748$ counterpart to Planck 299, $3'$ from the reported PSZ position.[^raw]
- `angular_offsets.eps` — Distribution of angular offsets between [Planck](../entities/planck.md)--[redMaPPer](../entities/redmapper.md) and [Planck](../entities/planck.md)--MCXC cluster centers.[^raw]
- `planck_510_figure_small.eps` — Diagnostic image for PSZ source Planck 510 (listed as an SZ projection system in Table 2).[^raw]
- `planck_513_figure_small.eps` — Diagnostic image for PSZ source Planck 513 (revised redshift in Table 1).[^raw]
- `planck_51_complex_small.eps` — Diagnostic image for Planck 51 complex.[^raw]
- `zout1.eps` — Redshift outlier diagnostic figure 1.[^raw]
- `zout2.eps` — Redshift outlier diagnostic figure 2.[^raw]

[^raw]: Rozo, E. (2015). "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues." 2015MNRAS.450..592R.
