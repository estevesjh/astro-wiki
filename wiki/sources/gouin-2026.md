---
type: Source
title: "Cluster connectivity in DES Y3 data: impact on galaxy properties"
description: "Extracts 2D cosmic web filaments in 15 tomographic slices from DES Y3 MagLim photometric data using DisPerSE to measure cluster connectivity and its correlation with member galaxy quenching and morphology up to z < 0.9."
tags: ["large-scale-structure", "cluster-connectivity", "galaxy-evolution"]
aliases: ["2026arXiv261031800G", "2610.31800"]
bibcode: "2026arXiv261031800G"
arxiv: "2610.31800"
doi: "10.48550/arXiv.2610.31800"
year: 2026
first_author: "Gouin, C."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv261031800G"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv261031800G"
    title: "Cluster connectivity in DES Y3 data: impact on galaxy properties"
    author: "human:gouin"
    last_modified: "2026-01-01T00:00:00Z"
---

# Gouin (2026): Cluster connectivity in DES Y3 data: impact on galaxy properties

## Summary

This paper measures the cosmic web connectivity $K$—the number of cosmic filaments connected to a galaxy cluster—using Dark Energy Survey Year 3 (DES Y3) photometric data and a combined X-ray and thermal Sunyaev-Zel'dovich (SZ) cluster compilation up to $z < 0.9$[^raw]. Because photometric redshift uncertainties ($\sigma_z \sim 0.016\text{--}0.035$) prevent a full 3D reconstruction, the authors extract 2D cosmic filaments with `DisPerSE` across 15 overlapping tomographic slices of fixed comoving thickness ($\sim 222\text{ cMpc}$, overlapping by $\sim 74\text{ cMpc}$) using the DES Y3 `MagLim` galaxy catalog sub-sampled to a constant surface density of $\sim 0.1\text{ gal Mpc}^{-2}$[^raw]. Redshift uncertainties are propagated via 50 Monte Carlo realizations drawn from each galaxy's redshift posterior[^raw].

Across four redshift bins, the authors recover the expected positive correlation between cluster mass and connectivity with no significant redshift evolution within their statistical uncertainties[^raw]. At fixed cluster mass, they find a statistically significant positive partial correlation between cluster connectivity and the fraction of red and elliptical member galaxies within $2\,R_{500c}$[^raw]. Furthermore, comparing isotropic radial profiles of red and elliptical galaxy fractions to anisotropic profiles restricted within $d_{\rm fil} = 0.1\text{ Mpc}$ of filament spines (out to $4\,R_{500}$) reveals an excess of red—and, to a lesser extent, elliptical—galaxies along filaments, pointing toward filament-driven pre-processing prior to cluster infall[^raw].

## Key Claims & Measurements

- **Tomographic cosmic web reconstruction:** 2D filaments are extracted across 15 slices spanning $0.2000 < z < 0.8965$ over the DES Y3 `MagLim` footprint ($4132\text{ deg}^2$ mask; effective density computed over $4143\text{ deg}^2$), with slice thickness $\sim 222\text{ cMpc}$ calibrated to the maximum line-of-sight confusion length at $z \sim 0.9$ ($\sigma_z \sim 0.03$) and central measurement zones of $\sim 74\text{ cMpc}$[^raw].
- **Constant tracer sampling:** `MagLim` galaxies (with $z_{\rm DNF}$ replaced by `redMaGiC` redshifts for the $\sim 14\%$ overlap) are sub-sampled by magnitude in each of 50 Monte Carlo realizations to maintain a constant density of $\sim 0.1\text{ gal Mpc}^{-2}$ across redshift; the last three slices above $z > 0.9$ are discarded due to declining density and larger confusion length[^raw].
- **Mass–connectivity relation:** Cluster connectivity increases with cluster mass in all four redshift bins, showing no statistically significant redshift evolution within current uncertainties[^raw].
- **Connectivity vs. elliptical fraction at fixed mass:** Partial Pearson correlation coefficients between connectivity $K$ and elliptical fraction $f_{\rm ell}$ (for clusters with $\ge 5$ members within $2\,R_{500c}$ and `confidence_flag` $> 0$) are $\rho = 0.21$ ($p = 2.3 \times 10^{-10}$) in $0.2 < z < 0.3$ and $\rho = 0.22$ ($p = 2.1 \times 10^{-9}$) in $0.3 < z < 0.4$[^raw].
- **Morphological confidence dependence:** In $0.4 < z < 0.6$, the correlation between $K$ and $f_{\rm ell}$ weakens under `confidence_flag` $> 0$, but strengthens to $\rho = 0.14$ ($p = 2.4 \times 10^{-5}$) when applying the stricter selection `confidence_flag` $> 1$[^raw].
- **Filament pre-processing signal:** Radial profiles out to $4\,R_{500}$ show that galaxies within $d_{\rm fil} = 0.1\text{ Mpc}$ of filament spines have systematically higher red and elliptical fractions than the isotropic average at the same cluster-centric radius, whereas at $d_{\rm fil} = 0.5\text{ Mpc}$ the anisotropic and isotropic profiles are nearly indistinguishable[^raw].
- **Quenching vs. morphological transformation:** The filament-associated excess is substantially stronger for the red galaxy fraction $f_{\rm red}$ than for the elliptical fraction $f_{\rm elliptic}$, suggesting that pre-processing around clusters more efficiently quenches star formation than it transforms galaxy morphology[^raw].

## Key Equations & Formalism

- **MagLim sample magnitude selection:**
  $$i < a\,z_{\rm phot} + b \quad (a = 4.0,\; b = 18,\; i > 17.5)$$
  where $i$ is the $i$-band apparent magnitude, $z_{\rm phot}$ is the photometric redshift estimate, and the $i > 17.5$ lower cut removes stellar contamination[^raw].

- **Probabilistic cluster membership:**
  $$P_{{\rm mem},i} \equiv P(i \in C \mid {\rm PDF}_{i}(z), {\rm PDF}_{C}(z))$$
  where ${\rm PDF}_{i}(z)$ is the Gaussian redshift probability distribution of galaxy $i$ (centered on $z_g$ with width $\sigma_{z_g}$) and ${\rm PDF}_{C}(z)$ is the Gaussian redshift distribution of cluster $C$ (centered on $z_c$ with $\sigma_{z_c} = 0.01$), rescaled to a maximum value of $1$; members are selected with $P_{\rm mem} > 0.5$ and $d_{\rm proj} < 2\,R_{500c}$[^raw].

- **Uniform rest-frame magnitude cut for member galaxies:**
  $$m_{\rm lim} = -19.6 + 5\log_{10} \left[D_{c}(z)/(10 \, {\rm pc}) \right]$$
  where $D_c(z)$ is the distance modulus distance corresponding to `MAG_AUTO_I` $< 23$ at $z = 1$, ensuring a rest-frame luminosity-limited sample across redshift[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $K$ | Cluster connectivity (number of connected cosmic filaments) | dimensionless |
| $z_{\rm DNF}$ | DNF photometric redshift estimate | dimensionless |
| $\sigma_z$ | Median $1\sigma$ photometric redshift uncertainty per slice | dimensionless |
| $N_{\rm gal}$ | Number of `MagLim` galaxies in a tomographic slice | count |
| $n_{\rm gal}$ | Effective galaxy surface number density per slice | $\mathrm{gal\,Mpc^{-2}}$ |
| $P_{{\rm mem},i}$ | Posterior membership probability of galaxy $i$ in cluster $C$ | dimensionless ($0\text{--}1$) |
| $R_{500c}$ | Cluster radius enclosing $500\times$ the critical density | $\mathrm{Mpc}$ |
| $d_{\rm proj}$ | Projected distance from galaxy to cluster center | $\mathrm{Mpc}$ |
| $d_{\rm fil}$ | Maximum projected distance from filament spine | $\mathrm{Mpc}$ |
| $f_{\rm ell}$ / $f_{\rm elliptic}$ | Fraction of elliptical member galaxies | dimensionless |
| $f_{\rm red}$ | Fraction of red member galaxies | dimensionless |
| $\rho$ | Partial Pearson correlation coefficient (at fixed cluster mass) | dimensionless |

## Data, Mocks & Tools Used

- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) — source of the `MagLim` lens galaxy sample and DES Y3 Gold imaging catalog[^raw].
- [MagLim](../entities/maglim.md) — magnitude-limited lens galaxy sample ($4132\text{ deg}^2$ footprint) used to trace the 2D cosmic web[^raw].
- [DNF](../entities/dnf.md) — Directional Neighbourhood Fitting photometric redshift code providing $z_{\rm DNF}$[^raw].
- [redMaGiC](../entities/redmagic.md) — luminous red galaxy catalog providing high-precision photo-$z$ replacements for $\sim 14\%$ of `MagLim` galaxies[^raw].
- [SRG/eROSITA (eRASS1)](../entities/erosita.md), [ROSAT](../entities/rosat.md), [Atacama Cosmology Telescope (ACT)](../entities/act.md), [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md), and [MCMF](../entities/mcmf.md) — source catalogs combined into the deduplicated `XRAY_SZ` cluster sample (eRASS1, RASS MCMF, ACT-DR5 MCMF, SPT-SZ MCMF)[^raw].
- [DESI](../entities/desi.md) — DESI Legacy Imaging Survey DR10 used for optical confirmation of the RASS MCMF cluster catalog[^raw].
- [COSMOS](../entities/cosmos.md) — COSMOS2020 catalog used to empirically calibrate the $r - Y$ blue/red galaxy color separation[^raw].
- **DisPerSE** (`entities/disperse`, candidate) — Discrete Persistent Structure Extractor used to identify 2D cosmic web filaments across 50 Monte Carlo realizations[^raw].

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — parent photometric survey ($5000\text{ deg}^2$, $grizY$)[^raw].
- [DES Year 3](../entities/des-y3.md) — primary dataset analyzed in this work[^raw].
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray cluster catalog included in the `XRAY_SZ` sample[^raw].
- [ROSAT](../entities/rosat.md) — RASS X-ray survey underlying the RASS MCMF cluster catalog[^raw].
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT-DR5 thermal SZ cluster catalog[^raw].
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SPT-SZ thermal SZ cluster catalog[^raw].
- [MCMF](../entities/mcmf.md) — optical confirmation algorithm applied to RASS, ACT-DR5, and SPT-SZ[^raw].
- [redMaGiC](../entities/redmagic.md) — high-precision LRG photometric redshift catalog[^raw].
- [DNF](../entities/dnf.md) — photometric redshift estimator for `MagLim`[^raw].
- [DESI](../entities/desi.md) — Legacy Imaging Survey DR10 optical data for RASS MCMF[^raw].
- [COSMOS](../entities/cosmos.md) — COSMOS2020 reference catalog for $r - Y$ color calibration[^raw].
- [Buzzard mock galaxy catalogs](../entities/buzzard.md) — `MagLim` selection on Buzzard acknowledged for simulation support[^raw].
- [IllustrisTNG simulations](../entities/illustristng.md) — TNG100 referenced in discussion of filament-induced mergers and quenching[^raw].
- [Euclid Mission](../entities/euclid.md) — Euclid Q1 consistency noted and future releases highlighted for improved photo-$z$ and volume[^raw].
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — upcoming wide-field photometric survey expected to tighten connectivity constraints[^raw].
- [Roman Space Telescope](../entities/roman.md) — upcoming High-Latitude Wide-Area Survey noted as future application[^raw].
- **DisPerSE** (`entities/disperse`, candidate) — topological filament finder[^raw].
- [MagLim](../entities/maglim.md) — DES Y3 magnitude-limited galaxy sample[^raw].
- **Galaxy Zoo 1** (`entities/galaxy-zoo`, candidate) — visual morphology training set for the DES Y3 CNN classifications[^raw].
- **TheThreeHundred** (`entities/thethreehundred`, candidate) — simulation suite cited for group pre-processing along filaments[^raw].

## Concepts Covered

- **Cluster Connectivity** (`concepts/cluster-connectivity`, candidate) — primary environmental metric ($K$, number of filaments intersecting a cluster)[^raw].
- **Cosmic Web Filaments** (`concepts/cosmic-web-filaments`, candidate) — 2D filamentary structures extracted in tomographic slices[^raw].
- **Galaxy Pre-processing** (`concepts/galaxy-pre-processing`, candidate) — environmental quenching and morphological evolution occurring in filaments/groups prior to cluster infall[^raw].
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — blue-to-red transformation measured via $f_{\rm red}$ in clusters and along filaments[^raw].
- [Galaxy Morphology-Density Relation](../concepts/morphology-density-relation.md) — variation of elliptical vs. spiral fractions ($f_{\rm ell}$) with connectivity and filament proximity[^raw].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — $z_{\rm DNF}$ and `redMaGiC` uncertainties motivating $222\text{ cMpc}$ tomographic slicing and 50 Monte Carlo realizations[^raw].
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight blurring from photo-$z$ uncertainties identified as the dominant source of uncertainty[^raw].
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — tSZE cluster detections from ACT-DR5 and SPT-SZ[^raw].
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — proposed future application using DES Y3 and DECADE mass maps around extracted filaments[^raw].

## Limitations & Caveats

- **Photometric redshift blurring and projection effects:** Line-of-sight confusion ($\sim 220\text{ cMpc}$ at $z \sim 0.9$) precludes 3D filament reconstruction, requiring 2D tomographic slicing that dilutes small-scale structures and introduces projection noise[^raw].
- **Tracer density drop at high redshift:** The `MagLim` number density drops rapidly above $z > 0.9$, forcing the authors to discard the final three tomographic slices and restrict the analysis to $z < 0.9$[^raw].
- **Morphological classification reliability:** The partial correlation between connectivity and $f_{\rm ell}$ in $0.4 < z < 0.6$ is sensitive to the CNN `confidence_flag` threshold, while stricter cuts (`confidence_flag` $> 1$) reduce member counts and weaken constraints at lower redshifts[^raw].
- **Inconclusive connectivity dependence of pre-processing:** Testing whether the strength of filament-driven pre-processing varies with cluster connectivity yielded inconclusive results[^raw].
- **Degeneracy of physical mechanisms:** The observations alone cannot disentangle whether filamentary pre-processing is driven by embedded galaxy groups, enhanced filament merger rates, or hydrodynamical gas stripping/cosmic web detachment[^raw].

## Key Figures

- `Afinal_cluster_sample.pdf` — Redshift and mass distributions of the four external cluster catalogs (ACT-DR5 MCMF, SPT-SZ MCMF, eRASS1, and RASS) within the DES footprint[^raw].
- `confusion_length_nohinv.pdf` — Photometric redshift uncertainty, corresponding line-of-sight confusion length, and original vs. sub-sampled galaxy surface density per tomographic slice for DES Y3 `MagLim`[^raw].
- `Slice_Vis_20rand_061825.png` — Visualization of 20 random `DisPerSE` skeleton realizations in the DES footprint for slice 1 ($0.2 < z < 0.2562$), with zoom-ins on four clusters showing $R_{500}$, $2\,R_{500}$, and elliptical/spiral galaxies[^raw].
- `Afinal_fraction_Red_elliptic.pdf` — Mean radial profiles of elliptical and red galaxy fractions around clusters comparing isotropic averages with anisotropic filament selections ($d_{\rm fil} = 0.1, 0.2, 0.5\text{ Mpc}$) across four redshift bins[^raw].
- Additional extracted figures in the raw directory: `Afinal_connectivity.pdf`, `Afinal_connectivity_ERR.pdf`, `Afinal_connectivity_flag1_fell.png`, `Matching2.png`, `Matchnig1.png`, `cluster_distrib_v2.pdf`, `connect_pers.pdf`, `cross_correl.pdf`, `matchingTREX1.png`, `matchingTREX2.png`, `matchingTREX3.png`[^raw].

[^raw]: Gouin, C. (2026). "Cluster connectivity in DES Y3 data: impact on galaxy properties." 2026arXiv261031800G.
