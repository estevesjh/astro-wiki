---
type: Source
title: "Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap"
description: "Uses 511 volume-complete DES-ACT clusters over 0.20 < z < 0.80 to measure the evolution, stellar mass-halo mass relation, radial colour gradient, and IllustrisTNG 300-1 comparison of the BCG+ICL system."
tags: ["cluster-astrophysics", "intracluster-light", "stellar-mass-halo-mass"]
aliases: ["2023MNRAS.521..478G", "2209.05519"]
bibcode: "2023MNRAS.521..478G"
arxiv: "2209.05519"
doi: "10.1093/mnras/stad469"
year: 2023
first_author: "Golden-Marx, Jesse B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.521..478G"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.521..478G"
    title: "Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap"
    author: "human:golden-marx"
    last_modified: "2023-01-01T00:00:00Z"
---

# Golden-Marx (2023): Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap

## Summary
This paper investigates the stellar mass content, halo-mass connection, and radial colour structure of Bright Central Galaxies (BCGs) and their surrounding intracluster light (ICL) over $0.20 < z < 0.80$ using galaxy clusters in the overlap of the [Dark Energy Survey (DES)](../entities/des.md) and the [Atacama Cosmology Telescope (ACT)](../entities/act.md) survey.[^raw] Starting from 1455 clusters in the $4566\,\mathrm{deg}^2$ [DES Year 3](../entities/des-y3.md) [redMaPPer cluster finder](../entities/redmapper.md)–ACT DR5 overlap, the authors apply redshift cuts ($0.2 < z < 0.8$), remove bright-star/foreground-contaminated systems, and impose a fixed-number-density selection across six redshift bins to construct a volume-complete sample of 511 clusters with $\log_{10}(M_{\rm 200m,SZ}/M_\odot) > 14.4$.[^raw] Deep [DES Year 6](../entities/des-y6.md) (DR2) coadd cutouts ($0.15\,\mathrm{deg} \times 0.15\,\mathrm{deg}$) without local sky subtraction are masked to an $M_*+2$ $i$-band threshold and background-subtracted beyond $500\,\mathrm{kpc}$ to measure surface brightness profiles and EzGal-derived stellar masses for the BCG+ICL system.[^raw]

The authors find no redshift evolution in the ICL stellar content between $50$ and $300\,\mathrm{kpc}$ over $0.20 < z < 0.80$ for clusters with $\log_{10}(M_{\rm 200m,SZ}/M_\odot) > 14.4$.[^raw] Measuring the Stellar Mass–Halo Mass (SMHM) relation across radial apertures, they show that the slope $\beta$ characterizing the dependence of $M_{\rm 200m,SZ}$ on BCG+ICL stellar mass increases with radius, demonstrating that the outskirts trace the host halo more strongly than the core and supporting a two-phase growth scenario ($z < 2$ accretion outside the BCG core).[^raw] Comparison with [IllustrisTNG simulations](../entities/illustristng.md) (TNG300-1) shows moderate qualitative agreement in diffuse light content, though TNG300-1 yields a steeper SMHM slope and lower intrinsic scatter, likely because [Projection Effects](../concepts/projection-effects.md) are absent in the simulation.[^raw] Finally, the ICL exhibits a negative radial colour gradient (bluer outskirts than core), with lower-mass clusters ($\log_{10}(M_{\rm 200m,SZ}/M_\odot) < 14.59$) showing a modest evolution in the colour-gradient slope with lookback time.[^raw]

## Key Claims & Measurements
- **Sample construction:** From 4195 ACT DR5 SZ-detected clusters ($0.04 < z < 1.91$; $>90\%$ complete above $3.8\times 10^{14}\,M_\odot$, $\log_{10}(M_{500c,\mathrm{SZ}}/M_\odot) > 14.58$), 1455 lie in the $4566\,\mathrm{deg}^2$ DES Y3–ACT overlap; cutting to $z < 0.8$ leaves 1199, removing bright star/foreground contamination leaves 1137, cutting to $z > 0.2$ leaves 1069, and fixed-density volume-completeness selection yields 511 clusters.[^raw]
- **No ICL stellar mass evolution:** Over $0.20 < z < 0.80$, no change is measured in the ICL stellar content within $50\text{--}300\,\mathrm{kpc}$ for clusters with $\log_{10}(M_{\rm 200m,SZ}/M_\odot) > 14.4$.[^raw]
- **Radially increasing SMHM slope:** The SMHM slope $\beta$ (dependence of $M_{\rm 200m,SZ}$ on BCG+ICL stellar mass) increases with radial aperture, showing that the outer envelope is more strongly correlated with the dark matter halo than the BCG core.[^raw]
- **TNG300-1 comparison:** TNG300-1 reproduces the amount of diffuse light with moderate qualitative agreement, but exhibits a steeper SMHM slope and lower intrinsic scatter $\sigma_{\rm int}$ than the DES-ACT observations, attributed to the absence of projection effects in TNG300-1.[^raw]
- **Radial colour gradient and mass-dependent evolution:** The ICL exhibits a colour gradient such that the outskirts are bluer than the core; for lower halo mass clusters ($\log_{10}(M_{\rm 200m,SZ}/M_\odot) < 14.59$), a modest change in the colour gradient's slope with lookback time is detected, suggesting more recent tidal stripping or merger accretion in lower-mass haloes.[^raw]
- **Stellar mass systematics:** BCG+ICL stellar masses are estimated in the DES $i$-band using EzGal with a $0.06\,\mathrm{dex}$ uncertainty, a $z=4.9$ formation redshift, and subsolar metallicity $Z=0.008$ ($66\%\,Z_\odot$); adopting a Chabrier (2003) IMF instead of Salpeter (1955) shifts stellar masses down uniformly by $\approx 0.25\,\mathrm{dex}$.[^raw]

## Key Equations & Formalism
- **ICL radial definition:** Following Pillepich et al. (2018), Zhang et al. (2019), and Sampaio-Santos et al. (2021), the ICL is defined operationally as all diffuse light outside a fixed physical core aperture:
  $$R_{\rm ICL} > 50\,\mathrm{kpc}$$
  measured in individual clusters out to $300\,\mathrm{kpc}$, with background estimated from the annular region beyond $500\,\mathrm{kpc}$.[^raw]
- **Masking aperture and magnitude threshold:** Non-BCG objects brighter than an $i$-band threshold $M_* + 2$ (ranging from $i = 20.191$ at $0.05 < z < 0.29$ to $i = 22.975$ at $0.66 < z < 0.80$) are masked using elliptical apertures of semi-major axis:
  $$a_{\rm mask} = 3.5\,R_{\rm Kron}$$
  where $R_{\rm Kron}$ is the object's Kron radius.[^raw]
- **Cosmological conventions:** Observational measurements assume a flat $\Lambda$CDM cosmology with $\Omega_M = 0.30$, $\Omega_\Lambda = 0.70$, and $h = 0.7$, whereas TNG300-1 uses $\Omega_M = 0.3089$, $\Omega_\Lambda = 0.6911$, and $h = 0.6774$.[^raw] *(Note: explicit regression equations from the middle sections are omitted in the truncated source excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm 200m,SZ}$ | SZ-estimated cluster halo mass (200 times mean matter density) | $M_\odot$ |
| $M_{500c,\mathrm{SZ}}$ | SZ-estimated cluster halo mass (500 times critical density) | $M_\odot$ |
| $\beta$ | Slope of the BCG+ICL stellar mass–halo mass (SMHM) relation | dimensionless |
| $\sigma_{\rm int}$ | Intrinsic scatter in stellar mass at fixed halo mass | dex |
| $z$ | Cluster photometric redshift from redMaPPer | dimensionless |
| $R_{\rm Kron}$ | Kron radius used for elliptical object masking ($3.5\,R_{\rm Kron}$) | arcsec / kpc |
| $Z$ | Assumed stellar population metallicity ($0.008$, or $66\%\,Z_\odot$) | mass fraction |
| $\Omega_M, \Omega_\Lambda, h$ | Flat $\Lambda$CDM cosmological parameters ($0.30, 0.70, 0.7$ for data) | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR5 SZ-selected cluster catalog (4195 clusters; 98 and 150 GHz) providing $M_{\rm 200m,SZ}$ estimates.[^raw]
- [DES Year 3](../entities/des-y3.md) — v6.4.22 [redMaPPer cluster finder](../entities/redmapper.md) catalog overlapping ACT DR5 across $4566\,\mathrm{deg}^2$ (1455 clusters), providing photometric redshifts and BCG centers.[^raw]
- [DES Year 6](../entities/des-y6.md) — DR2 deep coadd images and $riz$ detection catalogs ($5\sigma$ threshold) used to measure BCG+ICL surface brightness profiles.[^raw]
- [IllustrisTNG simulations](../entities/illustristng.md) — TNG300-1 cosmological hydrodynamic simulation compared against observed SMHM slopes and intrinsic scatter.[^raw]
- **EzGal** (`entities/ezgal`, candidate) — SED modeling software used with Bruzual & Charlot (2003) models and a Salpeter (1955) IMF to convert DES $i$-band magnitudes to stellar masses.[^raw]
- [Source Extractor](../entities/sextractor.md) & **SWarp** (`entities/swarp`, candidate) — Referenced as local sky-subtraction tools intentionally avoided in single-epoch coadd background processing.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-area optical imaging survey ($g, r, i, z, Y$) using [DECam](../entities/decam.md) on the Blanco 4-m telescope.
- [DES Year 3](../entities/des-y3.md) — Cluster confirmation and redMaPPer catalog source.
- [DES Year 6](../entities/des-y6.md) — DR2 imaging and source catalog release for ICL profile extraction.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — SZ cluster catalog (DR5).
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster finder providing photometric redshifts and BCG identifications.
- [IllustrisTNG simulations](../entities/illustristng.md) — TNG300-1 simulation benchmark for the BCG+ICL SMHM relation.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Referenced for prior intermediate-redshift ICL evolution studies.
- [Source Extractor](../entities/sextractor.md) — Referenced regarding sky background subtraction.
- **EzGal** (`entities/ezgal`, candidate) — SED modeling package for stellar mass estimation.

## Concepts Covered
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — Diffuse stellar component beyond $50\,\mathrm{kpc}$, measured out to $300\,\mathrm{kpc}$ in mass and colour.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cluster galaxies analyzed jointly with the ICL via two-phase growth.
- **Stellar Mass-Halo Mass (SMHM) Relation** (`concepts/stellar-mass-halo-mass-relation`, candidate) — Radial dependence of SMHM slope $\beta$ and intrinsic scatter $\sigma_{\rm int}$.
- [Cluster Miscentering](../concepts/miscentering.md) — Acknowledged as unmodeled noise from redMaPPer BCG centering.
- [Projection Effects](../concepts/projection-effects.md) — Invoked to explain higher observed SMHM intrinsic scatter relative to TNG300-1.

## Limitations & Caveats
- **BCG–ICL entanglement at small radii:** Because BCG and ICL light cannot be cleanly separated observationally at small radii, the analysis treats the combined BCG+ICL system and adopts a fixed $50\,\mathrm{kpc}$ physical inner boundary for the ICL.[^raw]
- **Unmodeled miscentering:** redMaPPer BCG miscentering is not corrected for and is assumed to contribute additional noise to the measurements.[^raw]
- **Individual-cluster outer radial limit:** Unlike stacked analyses reaching $\sim 1\,\mathrm{Mpc}$, individual-cluster measurements in this work cannot reliably measure the ICL beyond $300\,\mathrm{kpc}$.[^raw]
- **Stellar mass modeling assumptions:** Passively evolving SED models with fixed formation redshift ($z=4.9$), subsolar metallicity ($0.008$), and a Salpeter IMF are assumed; the $0.06\,\mathrm{dex}$ stellar mass uncertainty may be a lower limit, which would affect $\sigma_{\rm int}$.[^raw]
- **Projection effects in observations vs. TNG300-1:** Line-of-sight projection effects are present in the DES-ACT data but absent in the TNG300-1 comparison.[^raw]

## Key Figures
- `ACT_DESY3_overlap_v2.pdf` — Spatial distribution of the 1455 clusters in the DES Y3–ACT DR5 overlap region.[^raw]
- `Mhalo_redshift_Mhalocut.pdf` — Distribution of $M_{\rm 200m,SZ}$ versus redshift illustrating the fixed-density volume-completeness mass cut.[^raw]
- `Background_differences.pdf` — Median difference and $1\sigma$ scatter in background flux between $500\,\mathrm{kpc}$ and inner limits from $500$ to $1500\,\mathrm{kpc}$.[^raw]
- `ICL_Mstar_Mhalo_2Mask_ICL_June2_50_300_MhaloSZ_limit.pdf` — ICL stellar mass ($50\text{--}300\,\mathrm{kpc}$) versus $M_{\rm 200m,SZ}$ across the SZ-selected sample.[^raw]
- `ICL_Mstar_Mhalo_2Mask_ICL_lambda_limit_Radialbins_Aug25.pdf` — BCG+ICL stellar mass versus halo mass across radial bins.[^raw]
- `ICL_Slope_scatter_mask_nomask_final_v2_June2.pdf` — Comparison of SMHM slope and intrinsic scatter with and without masking.[^raw]
- `ICL_Slope_scatter_overplot_core_nocore_v2_June2.pdf` — Comparison of SMHM slope and scatter between core-included and core-excluded apertures.[^raw]
- `SMHM_ApertureMstar0base_fit_Aug25.pdf` — SMHM relation fits across physical radial apertures (masked).[^raw]
- `SMHM_ApertureMstar0base_Nomask_fit_Aug25.pdf` — SMHM relation fits across physical radial apertures (unmasked total light).[^raw]
- `TNG_comp_ICL_snap64_v3_obsrange_Aug26.pdf` — Comparison of the observed BCG+ICL SMHM relation with IllustrisTNG 300-1.[^raw]
- `color_2mask_Jan10_time_bin_connected_Kcorr_riz_median_color_bins_M200_bins_3_overplot.pdf` — Median $K$-corrected colour profiles across lookback-time and $M_{\rm 200m,SZ}$ bins.[^raw]
- `Slope_time_color_SZMhalo_evolution_3bin_Mhalo_Jan10.pdf` — Evolution of the ICL colour-gradient slope with lookback time in three $M_{\rm 200m,SZ}$ bins.[^raw]

[^raw]: Golden-Marx, Jesse B. (2023). "Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap." 2023MNRAS.521..478G.
