---
type: Source
title: "Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies"
description: "Uses SDSS DR7 groups to show that low-mass satellite galaxies experience pre-processing in both star formation and morphology prior to infall, while inner-halo star formation—but not morphology—depends on host group dynamical state."
tags: ["galaxy-evolution", "galaxy-quenching", "pre-processing"]
aliases: ["2017MNRAS.467.3268R", "1702.01782"]
bibcode: "2017MNRAS.467.3268R"
arxiv: "1702.01782"
doi: "10.1093/mnras/stx317"
year: 2017
first_author: "Roberts, Ian D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.467.3268R"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.467.3268R"
    title: "Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies"
    author: "human:roberts"
    last_modified: "2017-01-01T00:00:00Z"
---

# Roberts (2017): Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies

## Summary
This paper investigates how the star-forming fraction and disc morphology fraction of satellite galaxies depend on host group dynamical state and group-centric radius in the local Universe.[^raw] Using the Yang et al. (2007) group catalogue constructed from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR7, the authors classify groups with at least eight members into dynamically relaxed Gaussian (G) and unrelaxed non-Gaussian (NG) systems via the Anderson-Darling normality test and the Hartigan Dip test on member line-of-sight velocity distributions.[^raw]

To isolate dynamical effects from mass and selection biases, the G and NG group samples—alongside matched infalling ($1 < R/R_{200} < 3$) and isolated field samples—are matched in galaxy stellar mass, redshift, and (for group and infalling samples) host halo mass.[^raw] Satellite properties are measured using fibre-corrected specific star formation rates ($SSFR$) from MPA-JHU DR7 and single-component Sérsic indices ($n$) from Simard et al. (2011), weighted by $1/V_{\text{max}}$.[^raw]

At large group-centric radii, neither star-forming nor disc fractions differ between G and NG groups, whereas comparing infalling galaxies to the field reveals significant pre-processing in both star formation and morphology that strengthens with host halo mass and is strongest for low-mass galaxies.[^raw] In the inner halo, low-mass satellites in NG groups exhibit enhanced star-forming fractions relative to G groups at fixed stellar mass, while disc fractions show no significant dynamical dependence—suggesting that inner-halo quenching is either more efficient in relaxed systems or operates over longer exposure times than in recently assembled NG groups.[^raw]

## Key Claims & Measurements
- **Sample sizes:** Selecting groups with $\ge 8$ members within $R_{200}$ yields $47\,961$ galaxies in $2\,662$ groups, split into $42\,655$ galaxies in $2\,447$ G groups ($p_{\text{ad}} \ge 0.05$ and $p_{\text{dip}} \ge 0.05$) and $5\,306$ galaxies in $215$ NG groups ($p_{\text{ad}} < 0.05$ or $p_{\text{dip}} < 0.05$).[^raw]
- **Dynamical discriminator breakdown:** Within the NG sample, $90$ per cent of galaxies failed only the Anderson-Darling test, $8$ per cent failed only the Dip test, and $2$ per cent failed both.[^raw]
- **Infalling and field samples:** The infalling sample comprises $19\,598$ galaxies around $2\,396$ groups ($1 < R/R_{200} < 3$, $|\Delta v_{\text{LOS}}| < 1.5\sigma$), and the isolated field sample comprises $352\,262$ galaxies separated from bright neighbours ($M_{r,\mathrm{lim}} = -21.3$) by $\ge 1\,\mathrm{Mpc}$ and $\ge 1\,000\,\mathrm{km}\,\mathrm{s^{-1}}$.[^raw]
- **Outer-halo dynamical invariance:** At large group-centric radii, star-forming ($\log SSFR \ge -11$) and disc ($n \le 1.5$) fractions show no statistically significant difference between G and NG groups.[^raw]
- **Pre-processing of low-mass galaxies:** Measuring the field excess relative to infalling galaxies, the pre-processed fraction for low-mass galaxies ($M_\star \lesssim 10^{10.2}\,M_\odot$) spans $4$–$11$ per cent for star-forming fraction and $4$–$7$ per cent for disc fraction across three halo mass bins, increasing with host halo mass.[^raw]
- **Pre-processing of high-mass galaxies:** For high-mass galaxies ($M_\star \gtrsim 10^{10.2}\,M_\odot$), the pre-processed fraction is smaller and generally marginally significant, reaching at most $7 \pm 2$ per cent in high-mass clusters.[^raw]
- **Star formation vs. morphology pre-processing:** Across the full dataset without halo-mass subdivision, pre-processing of star formation rate is marginally stronger than pre-processing of morphology at the $\sim 2\sigma$ level.[^raw]
- **Inner-halo dynamical dependence:** At small group-centric radii, low-mass satellites in NG groups show enhanced star-forming fractions compared to G groups at the same stellar mass, whereas disc fractions show no significant dependence on group dynamical state.[^raw]
- **Central galaxy control:** Passive central fractions are $94$ per cent in both G and NG groups, mitigating halo-mass estimation biases between red- and blue-central systems.[^raw]

## Key Equations & Formalism
- **Characteristic group stellar mass** used to infer host halo mass $M_H$:
  $$M_{\star,\text{grp}} = \frac{1}{g(L_{19.5},\,L_{\text{lim}})} \sum_i \frac{M_{\star,i}}{\mathcal{C}_i}$$
  where $M_{\star,i}$ is the stellar mass of the $i$th member, $\mathcal{C}_i$ is survey completeness at that galaxy's position, and $g(L_{19.5},\,L_{\text{lim}})$ corrects for galaxies below the magnitude limit.[^raw]
- **Group virial radius** ($R_{200}$) definition:
  $$R_{200} = \left[\frac{M_H}{200(4/3)\pi \Omega_{m,0} \rho_{c,0} (1+z)^3}\right]^{1/3}$$
  where $M_H$ is halo mass, $\Omega_{m,0} = 0.3$ is the present matter density parameter, and $\rho_{c,0}$ is the present critical density.[^raw]
- **Cosmology-specific virial radius scaling** for $\Omega_\mathrm{M} = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 70\,\mathrm{km}\,\mathrm{s^{-1}}\,\mathrm{Mpc^{-1}}$:
  $$R_{200} = 1.13\,h^{-1}\,\mathrm{Mpc}\,\left(\frac{M_H}{10^{14}\,h^{-1}M_\odot}\right)^{1/3}\,(1 + z_{\mathrm{group}})^{-1}$$
  where $z_{\mathrm{group}}$ is the group redshift.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_H$ | Group or cluster host halo mass | $M_\odot$ or $h^{-1}\,M_\odot$ |
| $M_\star$ | Galaxy stellar mass | $M_\odot$ |
| $M_{\star,\text{grp}}$ | Characteristic group total stellar mass | $M_\odot$ |
| $R_{200}$ | Group virial radius enclosing $200\rho_c$ | $h^{-1}\,\mathrm{Mpc}$ |
| $L_{19.5}$ | Combined luminosity of members with $^{0.1}M_r - 5\log h \le -19.5$ | $L_\odot$ |
| $\mathcal{C}_i$ | Survey spectroscopic completeness for galaxy $i$ | dimensionless |
| $SSFR$ | Specific star formation rate ($SFR / M_\star$) | $\mathrm{yr}^{-1}$; star-forming if $\log SSFR \ge -11$ |
| $n$ | Single-component global Sérsic index | dimensionless; disc if $n \le 1.5$ |
| $p_{\text{ad}}$ | Anderson-Darling normality test $p$-value on member velocities | dimensionless; Gaussian if $p_{\text{ad}} \ge 0.05$ |
| $p_{\text{dip}}$ | Hartigan Dip test $p$-value for unimodality | dimensionless; unimodal if $p_{\text{dip}} \ge 0.05$ |
| $\sigma$ | Group line-of-sight velocity dispersion | $\mathrm{km}\,\mathrm{s^{-1}}$ |
| $1/V_{\text{max}}$ | Maximum-volume completeness weight | $\mathrm{Mpc}^{-3}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS Data Release 7 spectroscopic galaxy sample providing the parent galaxy catalogue.[^raw]
- [NYU-VAGC](../entities/nyu-vagc.md) — New York University Value-Added Galaxy Catalogue ($\sim\!700\,000$ galaxies) supplying stellar masses and $k$-corrected absolute magnitudes.[^raw]
- **Yang et al. (2007) Group Catalogue** (`entities/yang-2007-group-catalog`, candidate) — Halo-based group finder catalogue providing group memberships, luminosity-weighted centres, and stellar-mass-derived halo masses $M_H$.[^raw]
- **MPA-JHU DR7 Catalogue** (`entities/mpa-jhu-dr7`, candidate) — Fibre-corrected specific star formation rates derived from emission lines and the $4000\,\text{\AA}$ break.[^raw]
- **Simard et al. (2011) Morphology Catalogue** (`entities/simard-2011-morphology`, candidate) — Single-component Sérsic indices $n$ and $1/V_{\text{max}}$ weights.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary survey dataset (SDSS-DR7) for group, infalling, and field samples.[^raw]
- **GIMIC Simulations** (`entities/gimic`, candidate) — Hydrodynamical zoom-in simulations cited in the pre-processing comparison.[^raw]
- **GEEC** (`entities/geec`, candidate) — Group Environment and Evolution Collaboration survey referenced in comparison with Hou et al. (2013).[^raw]

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Environmental suppression of satellite star formation ($\log SSFR < -11$) as a function of stellar mass, halo mass, radius, and group dynamical state.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Environmental dependence of galaxy disc fraction ($n \le 1.5$) in groups, infalling regions, and the field.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Intra-group medium stripping mechanism discussed as potentially less efficient in dynamically unrelaxed, X-ray underluminous NG groups.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Assumed spherical dark matter phase-space profile in the Yang et al. (2007) halo-based group finder.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Most-massive group galaxies (MMGs) identified as centrals and excluded from the satellite sample (with robustness checks against misidentification).[^raw]
- **Pre-processing** (`concepts/pre-processing`, candidate) — Quenching and morphological transformation of galaxies in smaller haloes prior to infall into larger groups or clusters, quantified via the field excess.[^raw]

## Limitations & Caveats
- **Stellar-mass incompleteness:** The analysis does not use a strictly stellar-mass-complete sample because doing so would severely shrink the NG group sample; $1/V_{\text{max}}$ weighting and redshift matching are used instead, which do not explicitly correct for colour-dependent completeness at high redshift.[^raw]
- **Group-finder misidentification:** Non-Gaussian velocity distributions in NG groups may partially reflect group-finder "fusing" (merging two distinct haloes) or "fracturing" (splitting one halo) rather than genuinely young dynamical states, which could bias colour-dependent statistics.[^raw]
- **Central galaxy misidentification:** Defining the central as the most-massive galaxy (MMG) can misidentify the true potential-minimum central in $\sim 25$–$40$ per cent of haloes, though repeating the analysis without MMG removal or removing the second-MMG leaves trends unchanged.[^raw]
- **Sample size for NG groups:** Only $215$ groups ($5\,306$ galaxies) are classified as NG, limiting statistical power when subdividing by both stellar mass and halo mass.[^raw]
- **Field excess vs. subhalo fraction:** The field excess measures galaxies actually pre-processed prior to infall rather than the total fraction of galaxies accreted inside subhaloes, making it a lower bound relative to simulation subhalo-infall fractions.[^raw]

## Key Figures
- `mhdist_um.pdf` — Gaussian-kernel-smoothed host halo mass distributions for galaxies in the unmatched G and NG samples, showing the skew of NG groups toward higher halo masses.[^raw]
- `dist_m2.pdf` — Matched distributions of stellar mass, redshift, and host halo mass across the galaxy samples.[^raw]
- `pp_mh_2panel_3bin.pdf` — Two-panel comparison across three halo mass bins showing the field excess (pre-processed fraction) of star-forming and disc galaxies for low-mass and high-mass infalling galaxies.[^raw]
- `disk_sfFrac95_w2_rmed0_boot_excess.pdf` — Bootstrapped excess in star-forming and disc fractions for galaxies in the inner radial bin.[^raw]
- `disk_sfFrac95_w2_rmed0_boot_p_sig.pdf` — Statistical significance ($p$-value) of the bootstrapped differences in star-forming and disc fractions in the inner radial bin.[^raw]
- `disk_sfFrac95_w2_rmed1_boot_excess.pdf` — Bootstrapped excess in star-forming and disc fractions for galaxies in the outer radial bin.[^raw]
- `disk_sfFrac95_w2_rmed1_boot_p_sig.pdf` — Statistical significance ($p$-value) of the bootstrapped differences in star-forming and disc fractions in the outer radial bin.[^raw]

[^raw]: Roberts, Ian D. (2017). "Evidence of pre-processing and a dependence on dynamical state for low-mass satellite galaxies." 2017MNRAS.467.3268R.
