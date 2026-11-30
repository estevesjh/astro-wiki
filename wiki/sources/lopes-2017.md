---
type: Source
title: "NoSOCS in SDSS - VI. The environmental dependence of AGN in clusters and  field in the local Universe"
description: "Investigates how the optical AGN fraction in local ($z \\le 0.1$) massive galaxies varies with stellar mass, local stellar mass density, clustercentric radius, cluster velocity dispersion, substructure, host morphology, and cluster phase-space."
tags: ["galaxy-clusters", "agn", "galaxy-evolution"]
aliases: ["2017MNRAS.472..409L", "1708.02242"]
bibcode: "2017MNRAS.472..409L"
arxiv: "1708.02242"
doi: "10.48550/arXiv.1708.02242"
year: 2017
first_author: "Lopes, P. A. A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.472..409L"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.472..409L"
    title: "NoSOCS in SDSS - VI. The environmental dependence of AGN in clusters and  field in the local Universe"
    author: "human:lopes"
    last_modified: "2017-01-01T00:00:00Z"
---

# Lopes (2017): NoSOCS in SDSS - VI. The environmental dependence of AGN in clusters and  field in the local Universe

## Summary
This paper investigates the dependence of the optical active galactic nucleus (AGN) fraction ($F_{\rm AGN}$) on stellar mass, local environment, and global cluster environment in the local Universe ($z \le 0.1$).[^raw] The analysis combines 6,415 member galaxies across 152 groups and clusters ($150 \lesssim \sigma_P \lesssim 950\ \mathrm{km\ s^{-1}}$, $10^{13} \lesssim M_{200} \lesssim 10^{15}\ M_{\odot}$) from NoSOCS and CIRS with an independent sample of 4,676 field galaxies drawn from SDSS DR7, using MPA-JHU `galSpec` DR8 BPT classifications, stellar masses, and star formation rates.[^raw] To isolate strong nuclear activity, the AGN sample excludes LINERs and "Composite" objects.[^raw]

Because $F_{\rm AGN}$ rises strongly with stellar mass and the separation between field and cluster populations becomes pronounced at $\log M_* > 10.6$, the main environmental analysis is restricted to massive galaxies above this mass cut.[^raw] For these massive galaxies, $F_{\rm AGN}$ decreases smoothly with increasing local stellar mass density ($\Sigma_{5*}$) and exhibits a steep decline inward of $R_{200}$, while remaining roughly constant at $R > R_{200}$ and reaching a higher plateau in the field.[^raw] Globally, $F_{\rm AGN}$ is roughly constant in low-mass systems ($\sigma_P \lesssim 650$--$700\ \mathrm{km\ s^{-1}}$) but drops sharply in massive clusters ($\sigma_P > 700\ \mathrm{km\ s^{-1}}$).[^raw]

Splitting galaxies by $r$-band concentration index ($C = R_{90}/R_{50}$) shows that the radial decline of $F_{\rm AGN}$ persists for both early-type (ETG) and late-type (LTG) hosts, ruling out the morphology-density relation as the sole driver.[^raw] Furthermore, a two-sample kernel density test in cluster phase-space demonstrates that AGN occupy a significantly different distribution ($p < 0.05$) from composite, star-forming, and passive galaxies, appearing as a mix of recent and early infalls preferentially located at $R_{200} < R < 1.5\,R_{200}$ with low normalized relative velocities ($|\Delta_v/\sigma_v|$).[^raw] These results support a scenario in which optical AGN are triggered by galaxy-galaxy interactions favored in low-velocity-dispersion environments such as the field, low-mass groups, and cluster outskirts.[^raw]

## Key Claims & Measurements
- **Sample size and cosmology:** The full sample comprises 6,415 cluster/group members in 152 systems and 4,676 field galaxies at $z \le 0.100$, assuming $\Omega_{\rm m} = 0.3$, $\Omega_{\lambda} = 0.7$, and $H_0 = 100\,h\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ with $h = 0.7$.[^raw]
- **MPA-JHU cross-match:** Matching to the MPA-JHU `galSpec` DR8 catalog yields 4,953 bright ($M_r \le M^*+1$) and 1,297 faint ($M^*+1 < M_r \le M^*+3$) cluster members, plus 2,864 bright and 1,672 faint field galaxies ($97\%$ of the original sample).[^raw]
- **Massive sample ($\log M_* > 10.6$) and global AGN fractions:** Applying $\log M_* > 10.6$ retains 3,118 cluster members ($\sim 50\%$ of the matched cluster sample; $>99\%$ in $M_r \le M^*+1$) and 1,561 field galaxies ($\sim 34\%$ of the matched field sample).[^raw] Among these massive galaxies, 133 cluster members ($\sim 4.3\%$) and 139 field galaxies ($\sim 8.9\%$) host strong optical AGN.[^raw]
- **Dependence on clustercentric radius and local density:** $F_{\rm AGN}$ is roughly constant at $R > R_{200}$ and declines steeply inward of $R_{200}$, while varying smoothly with local stellar mass density $\Sigma_{5*}$ toward a higher plateau in the field.[^raw]
- **Dependence on cluster velocity dispersion:** $F_{\rm AGN}$ remains nearly constant for low-mass systems ($\sigma_P \lesssim 650$--$700\ \mathrm{km\ s^{-1}}$) and declines strongly for massive clusters with $\sigma_P > 700\ \mathrm{km\ s^{-1}}$.[^raw]
- **Cluster substructure:** Comparing systems with and without substructure (via the DS/$\Delta$ test for clusters with $\ge 5$ members within $R_{200}$ and the Hellinger Distance for $\ge 20$ members within $R_{200}$) reveals no significant difference in $F_{\rm AGN}$ within $R_{200}$, and only a slight excess in disturbed clusters at $R \sim 1.5\,R_{200}$.[^raw]
- **Host morphology:** Splitting at concentration $C = 2.6$ shows that environmental variation persists for both ETGs ($C \ge 2.6$) and LTGs ($C < 2.6$), with $F_{\rm AGN}$ higher in LTGs than ETGs within $R_{200}$, and the field $F_{\rm AGN}$ exceeding cluster outskirts for ETGs while matching cluster outskirts ($R \sim R_{200}$) for LTGs.[^raw]
- **Phase-space distribution:** Two-sample `kde` tests in `R` (`ks` library) yield $p < 0.05$ for all pairwise comparisons between AGN and composite, star-forming, and passive ("Unclassifiable", $\gtrsim 99\%$ consistent with passive colors in $(u-r)_0 \times (r-z)_0$) populations.[^raw]

## Key Equations & Formalism
- **Absolute magnitude with $k$- and evolutionary corrections:**
  $$M_x = m_x - DM - kcorr - Qz$$
  where $m_x$ is the de-reddened SDSS model magnitude in band $x \in \{u,g,r,i,z\}$, $DM$ is the distance modulus, $kcorr$ is the SDSS $k$-correction, and $Q = -1.4$ is the evolutionary correction coefficient.[^raw]
- **Local galaxy number density ($\Sigma_5$):**
  $$\Sigma_5 = \frac{5}{\pi d_5^2}$$
  where $d_5$ is the projected distance to the 5th nearest neighbor within a velocity offset of $\pm 1000\ \mathrm{km\ s^{-1}}$ and luminosity limit $M_r \le M^* + 1.0$, corrected for fiber collisions.[^raw]
- **Local galaxy stellar mass density ($\Sigma_{5*}$):**
  $$\Sigma_{5*} = \frac{S_5^*}{\pi d_5^2}$$
  where $S_5^*$ is the sum of the stellar masses of the five nearest neighbors within the same projected radius $d_5$.[^raw]
- **Galaxy concentration index:**
  $$C = \frac{R_{90}}{R_{50}}$$
  where $R_{90}$ and $R_{50}$ are the radii enclosing $90\%$ and $50\%$ of the $r$-band galaxy light, used to separate ETGs ($C \ge 2.6$) and LTGs ($C < 2.6$).[^raw]
- **Phase-space infall-time boundary (following Oman et al. 2013):**
  $$\left|\frac{\Delta_v}{\sigma_v}\right| = -\frac{4}{3}\frac{R}{R_{\rm vir}} + 2$$
  used to separate recent ($\tau < 1\ \mathrm{Gyr}$) from early ($\tau > 1\ \mathrm{Gyr}$) cluster infalls in projected phase-space.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $F_{\rm AGN}$ | Fraction of galaxies hosting strong optical AGN | dimensionless |
| $M_*$ | Galaxy stellar mass | $M_{\odot}$ ($\log M_*$ in dex) |
| $\sigma_P$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\ s^{-1}}$ |
| $\sigma_v$ | Cluster velocity dispersion in phase-space normalization | $\mathrm{km\ s^{-1}}$ |
| $\Delta_v$ | Galaxy line-of-sight velocity offset from cluster mean | $\mathrm{km\ s^{-1}}$ |
| $R_{200}$, $R_{\rm vir}$ | Cluster radius enclosing 200$\times$ critical density / virial radius | $\mathrm{Mpc}$ ($h = 0.7$) |
| $M_{200}$, $M_{500}$ | Cluster mass within $R_{200}$, $R_{500}$ | $M_{\odot}$ |
| $\Sigma_5$ | Projected 5th-nearest-neighbor galaxy number density | $\mathrm{galaxies\ Mpc^{-2}}$ |
| $\Sigma_{5*}$ | Projected 5th-nearest-neighbor stellar mass density | $M_{\odot}\ \mathrm{Mpc^{-2}}$ |
| $d_5$ | Projected distance to the 5th nearest neighbor | $\mathrm{Mpc}$ |
| $M^*$ | Characteristic magnitude of the $r$-band luminosity function | mag |
| $C$ | $r$-band concentration index ($R_{90}/R_{50}$) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 spectroscopy and photometry for redshifts, local density estimates, and absolute magnitudes, plus SDSS DR8 MPA-JHU `galSpec` stellar populations and BPT classifications.[^raw]
- [ROSAT](../entities/rosat.md) — ROSAT All Sky Survey data used to estimate cluster X-ray luminosities ($L_X$).[^raw]
- **NoSOCS** (`entities/nosocs`, candidate) — Northern Sky Optical Cluster Survey supplemental low-$z$ cluster catalog.[^raw]
- **DPOSS** (`entities/dposs`, candidate) — Digitized Second Palomar Observatory Sky Survey (POSS-II) from which NoSOCS was originally selected.[^raw]
- **CIRS** (`entities/cirs`, candidate) — Cluster Infall Regions in SDSS catalog used to complement NoSOCS with more massive clusters.[^raw]
- **MPA-JHU galSpec** (`entities/mpa-jhu`, candidate) — Source of DR8 BPT emission-line classifications, stellar masses, and star formation rates.[^raw]
- **R ks library** (`entities/r-ks`, candidate) — Used for the nonparametric multivariate two-sample `kde` test comparing phase-space distributions.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging and spectroscopic dataset (DR7 and DR8).[^raw]
- [ROSAT](../entities/rosat.md) — X-ray survey providing $L_X$ estimates for cluster characterization.[^raw]
- **NoSOCS** (`entities/nosocs`, candidate) — Optical cluster survey providing the core $z \le 0.1$ cluster sample.[^raw]
- **CIRS** (`entities/cirs`, candidate) — Massive cluster sample supplementing NoSOCS.[^raw]
- **DPOSS** (`entities/dposs`, candidate) — Parent digitized photographic sky survey for NoSOCS.[^raw]

## Concepts Covered
- **AGN Environmental Dependence** (`concepts/agn-environmental-dependence`, candidate) — Variation of $F_{\rm AGN}$ with stellar mass, $\Sigma_{5*}$, clustercentric radius, $\sigma_P$, and dynamical state.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Role of AGN feedback triggered by outskirts interactions in quenching star formation in groups and clusters.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Tested by splitting hosts at $C = 2.6$ into ETGs and LTGs to confirm the AGN trend is independent of morphological mix.[^raw]
- **Cluster Phase-Space** (`concepts/cluster-phase-space`, candidate) — Projected $(R/R_{\rm vir}, |\Delta_v/\sigma_v|)$ plane used to separate early and recent infalls.[^raw]
- **Cluster Substructure** (`concepts/cluster-substructure`, candidate) — Dynamical state assessed via DS ($\Delta$) and Hellinger Distance tests.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Used in the parent NoSOCS cluster catalog and field-exclusion reference catalog.[^raw]

## Limitations & Caveats
- **Incompleteness at $z > 0.1$ and low stellar mass:** The sample is restricted to $z \le 0.100$ to avoid SDSS spectroscopic incompleteness below $M^*+1$, and the main analysis is limited to $\log M_* > 10.6$ due to potential AGN selection incompleteness and weak environmental dependence at lower masses.[^raw]
- **Exclusion of LINERs and Composites:** Excluding "Composite" objects and LINERs reduces non-AGN contamination but yields lower overall AGN fractions than studies that include composite spectra.[^raw]
- **Field sample contamination by small groups:** Because the field isolation ($> 4.0\ \mathrm{Mpc}$ and $|\Delta z| \ge 0.06$ from Gal et al. 2009 clusters) relies on a single catalog that is incomplete for low-mass groups, a small fraction of field galaxies may reside in uncataloged poor groups.[^raw]
- **Coarse morphological split:** Due to the modest massive AGN sample size (133 cluster and 139 field AGN), morphology is split into only two bins ($C = 2.6$) rather than finer Hubble types.[^raw]
- **Truncated text notice:** Middle sections of the source LaTeX (between Section 3 and the end of Section 5) were truncated in the provided extract; quantitative details from those intermediate figures are summarized from the paper's abstract and Section 7 conclusions.[^raw]

## Key Figures
- `fig01.eps` — Comparison between local galaxy stellar mass density ($\Sigma_{5*}$) and galaxy number density ($\Sigma_5$) for cluster and field galaxies, with $1\sigma$ biweight location error bars.[^raw]
- `fig02.eps` — AGN fraction ($F_{\rm AGN}$) as a function of galaxy stellar mass for cluster and field galaxies.[^raw]
- `fig03.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ vs. local stellar mass density / environmental trends).[^raw]
- `fig04.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ environmental trends).[^raw]
- `fig05.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ environmental trends).[^raw]
- `fig06.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ vs. cluster velocity dispersion / radial trends).[^raw]
- `fig07.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ radial/velocity-dispersion or substructure trends).[^raw]
- `fig08.eps` — Intermediate analysis figure in the raw directory (corresponding to the truncated middle sections covering $F_{\rm AGN}$ substructure or velocity-offset trends).[^raw]
- `fig09.eps` — Relation between $F_{\rm AGN}$ and clustercentric distance at fixed morphology for ETGs (top panel) and LTGs (bottom panel), compared to the field value.[^raw]

[^raw]: Lopes, P. A. A. (2017). "NoSOCS in SDSS - VI. The environmental dependence of AGN in clusters and  field in the local Universe." 2017MNRAS.472..409L.
