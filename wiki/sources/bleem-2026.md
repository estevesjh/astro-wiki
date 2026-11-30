---
type: Source
title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in 5 year data from the SPT-3G Main Survey"
description: "Presents a thermal Sunyaev-Zel'dovich (SZ) galaxy cluster catalog from 5 years of SPT-3G Main Survey observations at 95, 150, and 220 GHz, with optical/IR confirmation, eRASS1 cross-matching, and multi-band systematic checks."
tags: ["cluster-cosmology", "sz-effect", "spt-3g"]
aliases: ["2026arXiv260701175B", "2607.01175"]
bibcode: "2026arXiv260701175B"
arxiv: "2607.01175"
doi: "10.48550/arXiv.2607.01175"
year: 2026
first_author: "Bleem, L. E."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:40Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260701175B"
sources:
  - id: "raw"
    resource: "https://arxiv.org/abs/2607.01175"
    title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in 5 year data from the SPT-3G Main Survey"
    author: "human:bleem"
    last_modified: "2026-01-01T00:00:00Z"
---

# Bleem (2026): Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in 5 year data from the SPT-3G Main Survey

## Summary
This paper presents a new galaxy cluster catalog selected via the thermal Sunyaev-Zel'dovich (SZ) effect using five years of observations of the [SPT-3G](../entities/spt-3g.md) Main field.[^raw] Drawn from arcminute-resolution maps at 95, 150, and 220 GHz, candidates are identified in two stages via multi-scale matched filtering across 16 filter scales down to a primary detection significance threshold of $\xi = 4$, after subtracting templates of $\xi > 20$ clusters and masking bright emissive sources and low-redshift extended galaxies.[^raw]

Optical and infrared follow-up using [MCMF](../entities/mcmf.md) on DESI Legacy Surveys DR10 (LS-DR10, primarily [DES](../entities/des.md) imaging) and [WISE](../entities/wise.md) (unWISE), supplemented by pointed [Spitzer](../entities/spitzer.md)/IRAC and Magellan/FourStar observations, confirms cluster counterparts and assigns redshifts from $0.037 < z \lesssim 2$.[^raw] The resulting confirmed sample reaches a surface density of 4.5 confirmed clusters per square degree—approaching optical survey densities—with per-cluster detection signal-to-noise 2–4 times higher than previous [SPT-SZ](../entities/spt-sz.md) and [ACT](../entities/act.md) catalogs in the same footprint.[^raw]

Extensive external cross-matches and internal band-split tests validate the catalog's mass scale, redshift accuracy, and selection robustness.[^raw] Cross-matching against [SRG/eROSITA](../entities/erosita.md) eRASS1 yields 1,279 cluster matches and 1,319 point-source matches with generally consistent mass estimates, while comparisons to wide-field optical/IR catalogs show 50–78% recovery of SPT-3G clusters and internal band splits reveal increasing correlated dusty emission with redshift without compromising three-band SZ selection.[^raw]

## Key Claims & Measurements
- Map white noise levels in the 5-year [SPT-3G](../entities/spt-3g.md) Main field are 3.2, 2.5, and 8.9 $\mu\mathrm{K}$-arcmin at 95, 150, and 220 GHz, respectively.[^raw]
- The candidate catalog down to $\xi = 4$ has an expected purity of $>82\%$, with 4,480 candidates at $\xi \ge 5$ having an expected purity of $>99\%$; the optically/IR-confirmed sample has an expected purity exceeding $96\%$.[^raw]
- Confirmed clusters span $0.037 < z \lesssim 2$ ($0.03 < z \lesssim 2$ in the conclusion summary), with $25\%$ of the sample at $z > 1$ and $\sim 4\%$ at $z > 1.5$, reaching a confirmed sky density of 4.5 clusters per square degree.[^raw]
- At $z = 0.25$, the sample is expected to be $>90\%$ complete for masses $M_{500\mathrm{c}} > 2.1 \times 10^{14}\, M_\odot / h_{70}$, with cluster masses estimated via abundance-matching scaling relations to a fiducial $\Lambda$CDM model.[^raw]
- For clusters in common with prior [SPT-SZ](../entities/spt-sz.md) and [ACT](../entities/act.md) catalogs in the Main field, the SPT-3G detection significance is typically 2–4$\times$ higher.[^raw]
- Cross-matching with eRASS1 yields 1,279 cluster matches ($62\%$ of the eRASS1 cluster sample in the footprint, rising to $87\%$ for the $z > 0.25$ eRASS1 cosmology sample) and 1,319 eRASS1 point-source matches.[^raw]
- Among 35 unmatched clusters in the 320-cluster $z > 0.25$ eRASS1 cosmology subset, $40\%$ (14/35) have nearby potentially flat-spectrum low-frequency radio sources and $40\%$ have higher likelihoods of X-ray AGN contamination.[^raw]
- Wide-field optical/IR catalogs ([DES](../entities/des.md) [redMaPPer](../entities/redmapper.md) Y3, Wen & Han 2024, and MaDCoWS2) recover 50–78% ($\sim 52\text{--}72\%$ in the conclusion) of confirmed SPT-3G clusters, and an optical-richness–SZ comparison identifies 5 clusters where foreground low-$z$ systems were mistakenly assigned to higher-$z$ systems.[^raw]
- Internal multi-band data splits show a $\sim 17\times$ larger correlated 220 GHz temperature increment at cluster locations at $z \sim 1.5\text{--}1.6$ compared to $z \sim 0.25$, with only weak evidence for correlated synchrotron/AGN emission.[^raw]

## Key Equations & Formalism
- **MCMF Contamination Fraction ($f_{\mathrm{cont}}$):** Used to reject coincidental line-of-sight optical/IR overdensities by comparing the cumulative richness distribution of random-position mocks ($f_{\mathrm{rand}}$) to observed SPT-3G candidates ($f_{\mathrm{obs}}$) at redshift $z_i$ and richness $\lambda_i$ (baseline confirmation threshold $f_{\mathrm{cont}}^{\mathrm{max}} = 0.2$):
  $$f_{\mathrm{cont}}(\lambda_i,z_i)=\frac{\int_{\lambda_i}^{\infty} f_\mathrm{rand}(\lambda,z_i) d\lambda}{\int_{\lambda_i}^{\infty} f_\mathrm{obs}(\lambda,z_i) d\lambda}$$
  where $f_{\mathrm{rand}}(\lambda, z_i)$ and $f_{\mathrm{obs}}(\lambda, z_i)$ are the richness distributions along random lines of sight and observed candidate locations, respectively.[^raw]

- **High-Redshift Combined Optical/IR Richness ($\lambda_{\mathrm{HZ}}$):** Accounts for varying multi-band coverage across LS-DR10 and unWISE ($W1, W2$) at $0.63 < z < 2.0$ by summing richness contributions from mutually exclusive photometry subsets:
  $$\lambda_\mathrm{HZ}(z) = \lambda_\mathrm{ALL}(z) + \lambda_\mathrm{LS-DR10+W1}(z) + \lambda_\mathrm{W1+W2}(z) + \lambda_\mathrm{W1}(z)$$
  where $\lambda_{\mathrm{ALL}}$ uses $i, z, W1, W2$ color weights, $\lambda_{\mathrm{LS-DR10+W1}}$ uses $i, z, W1$, $\lambda_{\mathrm{W1+W2}}$ uses $W1, W2$, and $\lambda_{\mathrm{W1}}$ has no color weight.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | Maximum SZ detection significance across 16 filter scales | dimensionless |
| $\theta_{\mathrm{c}}$ | Cluster $\beta$-profile core radius / matched-filter scale | arcmin |
| $z$ | Cluster redshift | dimensionless |
| $z_{\mathrm{med}}$ | Median redshift of the confirmed cluster sample | dimensionless |
| $M_{500\mathrm{c}}$ | Cluster mass within $R_{500\mathrm{c}}$ | $M_\odot / h_{70}$ |
| $R_{500\mathrm{c}}$ | Radius enclosing mean density $500\times$ critical density | Mpc |
| $\lambda(z)$ | Color- and NFW-radially weighted, background-subtracted richness within $R_{500\mathrm{c}}$ | dimensionless |
| $\Delta z$ | Redshift grid spacing for MCMF richness evaluation ($\Delta z = 0.005$) | dimensionless |
| $\lambda_{\mathrm{HZ}}(z)$ | Combined LS-DR10 + unWISE high-redshift richness | dimensionless |
| $f_{\mathrm{cont}}(\lambda_i, z_i)$ | Contamination fraction of an optical/IR counterpart | dimensionless |
| $f_{\mathrm{cont}}^{\mathrm{max}}$ | Maximum contamination threshold for confirmation ($0.2$ baseline) | dimensionless |

## Data, Mocks & Tools Used
- [SPT-3G](../entities/spt-3g.md) — 5-year Main Survey maps at 95, 150, and 220 GHz used for SZ cluster detection and internal band-split checks.[^raw]
- [DES](../entities/des.md), [DELVE](../entities/delve.md), and **DeROSITAS** (`entities/derositas`, candidate) via LS-DR10 ([DECam](../entities/decam.md)) — optical photometry ($g, r, i, z$) for MCMF confirmation and redshifts out to $z \sim 1.4$.[^raw]
- [WISE](../entities/wise.md) (**unWISE** (`entities/unwise`, candidate)) — 8-year $W1, W2$ imaging combined with LS-DR10 for $z > 1$ MCMF confirmation.[^raw]
- [Spitzer](../entities/spitzer.md)/IRAC and **Magellan/FourStar** (`entities/fourstar`, candidate) — targeted IR/near-IR imaging for high-$z$ cluster confirmation via the $1.6\,\mu\mathrm{m}$ stellar bump and red-sequence methods.[^raw]
- [MCMF](../entities/mcmf.md) — multi-component matched filter pipeline applied to LS-DR10 and unWISE catalogs alongside random-line-of-sight mock catalogs.[^raw]

## Entities Mentioned
- [SPT-3G](../entities/spt-3g.md) — primary SZ survey providing the 5-year Main field catalog.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — earlier SPT survey compared for mass, centroid, and signal-to-noise consistency.[^raw]
- [ACT](../entities/act.md) — external SZ survey (ACT-DR5) compared for SZ properties and MCMF methodology.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey (eRASS1) cross-matched for cluster mass comparison, AGN contamination, and point-source matches.[^raw]
- [DES](../entities/des.md) — primary optical survey in the SPT-3G Main footprint; [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalog used in optical completeness comparisons.[^raw]
- [DELVE](../entities/delve.md) — optical DECam program contributing southernmost LS-DR10 coverage.[^raw]
- [DECam](../entities/decam.md) — imager on the Blanco 4m telescope acquiring the LS-DR10 optical data.[^raw]
- [WISE](../entities/wise.md) — all-sky mid-IR survey (via unWISE) used for $z > 1$ cluster confirmation.[^raw]
- [Spitzer](../entities/spitzer.md) — space telescope providing targeted IRAC [3.6$\mu$m] and [4.5$\mu$m] follow-up.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — facility used in follow-up observations acknowledged in the work.[^raw]
- [Euclid](../entities/euclid.md) — upcoming/ongoing optical weak-lensing survey noted for future joint mass calibration.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — future CMB/SZ experiment noted in the outlook.[^raw]
- [MCMF](../entities/mcmf.md) — optical/IR cluster confirmation and redshift estimation algorithm.[^raw]
- [redMaPPer](../entities/redmapper.md) — DES Y3 red-sequence optical cluster catalog compared against SPT-3G.[^raw]

## Concepts Covered
- **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich-effect`, candidate) — primary ICM selection observable via multi-frequency matched filtering at 95, 150, and 220 GHz.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — abundance-matching mass estimation in $\Lambda$CDM and planned cosmological constraints.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — cross-calibration and completeness/scatter comparisons across SZ (SPT-3G, ACT), X-ray (eRASS1), and optical/IR (LS-DR10, WISE, redMaPPer, MaDCoWS2) catalogs.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — color- and NFW-weighted MCMF richness $\lambda(z)$ and combined $\lambda_{\mathrm{HZ}}(z)$ used for confirmation and SZ-richness checks.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — comparison of optical richness proxies against SZ-derived $M_{500\mathrm{c}}$ across external catalogs.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — red-sequence, $z - W1$ color, and $1.6\,\mu\mathrm{m}$ stellar-bump redshift estimation.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — projected NFW radial weighting used inside MCMF richness calculations.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight contamination quantified via $f_{\mathrm{cont}}$ and foreground-system misassignments flagged via richness-SZ comparison.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — noted as an internal mass-calibration probe underway with SPT-3G data.[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — flagging of SPT-3G clusters with visual optical arcs or nearby bright DSFGs.[^raw]

## Limitations & Caveats
- Amplitude-size degeneracy in arcminute-resolution cluster profile recovery affects template subtraction, requiring manual flagging and removal of spurious detections within $8\arcmin$ of extreme $\xi \gtrsim 100$ clusters such as El Gordo and Phoenix.[^raw]
- Emissive sources ($>6\,$mJy at 150 GHz) and extended low-redshift NGC galaxies require post-filtering $4\arcmin$ masks, and bright-source/cluster masking removes a fraction of the survey footprint.[^raw]
- The $\sim 6\arcsec$ point-spread function of [WISE](../entities/wise.md) causes source blending in dense high-$z$ cluster cores, reducing richness counts and contrast and motivating targeted [Spitzer](../entities/spitzer.md)/FourStar follow-up.[^raw]
- Color-redshift degeneracies in IR data lead to a pile-up of lower-limit redshifts assigned at $z = 1.6$ for some high-$z$ candidates, while faint low-$z$ ($z \lesssim 0.2$) cluster members can produce spurious signals in WISE-based MCMF runs.[^raw]
- Radio AGN and X-ray AGN contamination remain open systematics for unmatched eRASS1/SPT-3G systems, particularly at lower cluster masses and higher redshifts beyond current eROSITA reach.[^raw]

## Key Figures
- `1500d_sigs_histogram_annotated.pdf` — distribution of detection significance $\xi$ for the full candidate sample and optically confirmed clusters, with massive well-known clusters annotated.[^raw]
- `1500d_theta_core_histogram.pdf` — distribution of matched-filter core radii $\theta_{\mathrm{c}}$ for the full and confirmed samples.[^raw]
- `fcont_lambda_v_z.pdf` — MCMF richness $\lambda$ vs. redshift for $\xi > 4$ candidates with $f_{\mathrm{cont}}^{\mathrm{max}} = 0.2$ thresholds for LS-DR10 and WISE overlaid.[^raw]
- Additional extracted figures in raw directory: `1500d_redshift_histogram.pdf`, `GTC.pdf`, `Purity_1500d.pdf`, `SPT-CLJ2128.4-5658.0_fourstar.pdf`, `SPT3G_RichnessMass_allcats2.pdf`, `cluster_grid_LSDR10.pdf`, `completeness.pdf`, `erosita_comparison.pdf`, `map_sn_side_by_side_figure.pdf`, `richnessSZ.pdf`, `scatter_GTC.pdf`, `spt3g_1500d_erosita_marked_square.pdf`.[^raw]

[^raw]: Bleem, L. E. (2026). "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in 5 year data from the SPT-3G Main Survey." 2026arXiv260701175B.
