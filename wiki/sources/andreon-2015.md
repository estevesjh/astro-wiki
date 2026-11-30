---
type: Source
title: "Making the observational parsimonious richness a working mass proxy"
description: "Calibrates the optical richness-mass scaling relation using 39 HECS clusters with caustic masses and introduces an iterative aperture estimation method achieving 0.16 dex total mass scatter."
tags: ["cluster-cosmology", "mass-richness-relation", "cluster-richness", "author-selection"]
author_selection: true
aliases: ["2015A&A...582A.100A", "1509.00589"]
bibcode: "2015A&A...582A.100A"
arxiv: "1509.00589"
doi: ""
year: 2015
first_author: "S. Andreon"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:28:28Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015A&A...582A.100A"
sources:
  - id: "raw"
    resource: "../../raw/2015A&A...582A.100A"
    title: "Making the observational parsimonious richness a working mass proxy"
    author: "human:andreon"
    last_modified: "2015-01-01T00:00:00Z"
---

# S. Andreon (2015): Making the observational parsimonious richness a working mass proxy

## Summary
Optical richness—the number of bright red-sequence cluster galaxies within a physical aperture—is an observationally parsimonious mass proxy that does not require hydrostatic or dynamical equilibrium assumptions, making it well-suited for large photometric surveys.[^raw] However, using richness as a standalone mass proxy requires estimating the cluster radius $r_{200}$ without prior knowledge of the cluster mass; previously, inferring $r_{200}$ from fixed-aperture richness degraded the mass-richness scatter from $0.18$ dex to $0.29$ dex.[^raw] Using an X-ray flux-selected sample of 39 clusters at $0.10 < z \lesssim 0.22$ from the Hectospec Cluster Survey (HECS) with spectroscopic caustic masses and SDSS DR12 photometry, this paper recalibrates the $M_{200}$–$n_{200}$ relation while accounting for noisy caustic mass errors ($\sim 20\%$) and raw Poisson galaxy counts.[^raw]

The Bayesian regression reveals an almost scatterless mass-richness scaling relation with a 90% upper limit on intrinsic scatter of $\sigma_{\log M_{200}|n_{200}} < 0.05$ dex (posterior mean $0.02$ dex).[^raw] Exploiting this negligible intrinsic scatter, the author adapts the iterative self-consistent aperture method (previously used for $Y_X$ and $Y_{SZ}$) to solve simultaneously for $r_{200}$ and $n_{200}$ from photometry alone, starting from an initial $1.4\text{ Mpc}$ radius.[^raw] The resulting richness-predicted masses achieve a total scatter of $0.16 \pm 0.02$ dex against caustic masses—roughly half of which ($0.08$ dex) comes from caustic measurement noise—outperforming maxBCG richness ($0.26$ dex, $\sim 40\%$ unmatched) and competing favorably with Planck $Y_{SZ}$ ($0.18$ dex, 8/39 unmatched) on the same cluster sample.[^raw]

## Key Claims & Measurements
- **Tight intrinsic mass-richness scatter:** For the 38 fitted HECS clusters at $0.10 < z \lesssim 0.22$ (excluding the outlier Abell 1068), the observed data scatter is $0.12$ dex against $\sim 0.08$ dex measurement errors on both axes, yielding a Bayesian intrinsic scatter posterior mean of $0.02$ dex and a 90% upper limit of $\sigma_{\log M_{200}|n_{200}} < 0.05$ dex.[^raw]
- **Calibrated scaling parameters:** Fitting $\log M_{200}$ against $\log n_{200}$ and $\log(1+z)$ yields an intercept $\alpha = 14.86 \pm 0.03$, a slope $\beta = 1.30 \pm 0.10$, and a redshift evolution slope $\gamma = -0.1 \pm 1.0$.[^raw]
- **Broad-redshift consistency:** Combining the 39 clusters in this study with 76 clusters from prior work (53 low-$z$ clusters from Andreon & Hurn 2010 and 23 massive clusters at $0.15 < z < 0.55$ from Andreon & Congdon 2014) supports a nearly scatterless, minimally evolving mass-richness relation across $0.03 < z < 0.55$.[^raw]
- **Iterative mass-proxy performance (unknown $r_{200}$):** Solving simultaneously for $r_{200}$ and $n_{200}$ (converging within 2–3 iterations; 5th iteration adopted) yields richness-predicted masses with a total scatter of $0.16 \pm 0.02$ dex relative to caustic masses, where $0.08$ dex is attributable to caustic mass errors.[^raw]
- **Insensitivity to miscentering:** Iteratively recomputing cluster centers within a $1.0\text{ Mpc}$ aperture (10 iterations starting $3\text{ arcmin}$, or $\sim 0.5\text{ Mpc}$, off-center) produces an identical $0.16$ dex mass scatter.[^raw]
- **Low catastrophic failure rate:** Only one close line-of-sight pair (MS0906.5+1110/Abell 750, $\Delta v \sim 3000\text{ km s}^{-1}$) out of $\sim 40$ starting clusters was removed for richness contamination, implying $\sim 2\%$ catastrophic projection failures for richness-based masses.[^raw]
- **Benchmark against maxBCG and Planck $Y_{SZ}$:** On the same HECS sample, maxBCG (Rozo et al. 2009 calibration) leaves $\sim 40\%$ of clusters unmatched within $2\text{ arcmin}$ and shows $0.26$ dex scatter on the remaining 60%; Planck $Y_{SZ}$ (Planck Collaboration 2015a) leaves 8 of 39 clusters unmatched within $3\text{ arcmin}$ and shows $0.18$ dex scatter ($\sigma \sim 0.14$ dex core with $15\%$ outliers) on the remaining 31.[^raw]
- **Cosmological information gain:** Reducing the mass-proxy scatter by a factor of $\sim 2$ relative to Andreon & Hurn (2010) ($0.29$ dex) and maxBCG ($0.26$ dex) reduces the dilution of cosmological information in cluster number counts by a factor of $\sim 4$.[^raw]

## Key Equations & Formalism
- **Mass-richness-redshift scaling model:**
  $$\log M_{200} = \alpha + \beta (\log n_{200} - 2.0) + \gamma \log\frac{1+z}{1.15}$$
  where $M_{200}$ is the spherical caustic mass within $r_{200}$, $n_{200}$ is the background-subtracted red-galaxy richness within a projected cylinder of radius $r_{200}$, $\alpha$ is the normalization at pivot richness $10^{2.0}$ and pivot redshift $z=0.15$, $\beta$ is the richness slope, and $\gamma$ is the redshift evolution exponent (all logarithms base 10).[^raw]
- **Best-fit mass-richness relation:**
  $$\log M_{200} = (14.86 \pm 0.03) + (1.30 \pm 0.10)(\log n_{200} - 2.0) + (-0.1 \pm 1.0)\log\frac{1+z}{1.15}$$
  fitted using raw cluster and control-field galaxy counts (avoiding Gaussian approximations on $n_{200}$ errors) and Student-$t$ ($\nu=6$) uncertainty modeling on the $\sim 20\%$ caustic mass errors.[^raw]
- **Iterative aperture update:**
  $$r_{200} \propto M_{200}^{1/3}$$
  used to update the counting aperture $r$ from $n(<r)$ via the scatterless best-fit relation, starting from $r = 1.4\text{ Mpc}$ and iterating to convergence.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Spherical cluster mass within $r_{200}$ | $\text{M}_\odot$ ($\log_{10}$ in fits) |
| $r_{200}$ | Radius enclosing mean density $200\rho_c(z)$ | $\text{Mpc}$ |
| $n_{200}$ | Background-subtracted red-galaxy richness within projected $r_{200}$ | dimensionless |
| $\alpha$ | Normalization of $\log M_{200}$ at $n_{200}=100, z=0.15$ | $\text{dex}$ |
| $\beta$ | Slope of $\log M_{200}$ with $\log n_{200}$ | dimensionless |
| $\gamma$ | Redshift evolution slope with $\log[(1+z)/1.15]$ | dimensionless |
| $\sigma_{\text{intr}}$ | Intrinsic log-mass scatter at fixed richness ($\sigma_{\log M_{200}|n_{200}}$) | $\text{dex}$ |
| $\nu$ | Degrees-of-freedom parameter for noisy mass-error prior ($\nu=6$) | dimensionless |
| $M_{V,z=0}$ | Passively evolved rest-frame $V$-band limiting magnitude ($-20\text{ mag}$) | $\text{AB mag}$ |
| $Y_{SZ}$ | Integrated Compton parameter / pseudo-pressure SZ mass proxy | $\text{Mpc}^2$ (or mass proxy) |
| $Y_X$ | X-ray pseudo-pressure ($M_{\text{gas}} T_X$) mass proxy | $\text{M}_\odot\,\text{keV}$ |
| $\Delta v$ | Line-of-sight velocity separation | $\text{km s}^{-1}$ |

## Data, Mocks & Tools Used
- **HECS (Hectospec Cluster Survey)** (`entities/hecs`, candidate) — X-ray flux-selected cluster catalog (Rines et al. 2013) providing cluster centers, $r_{200}$, and spectroscopic caustic masses $M_{200}$ (average 177 members per cluster) for 39 clusters at $0.10 < z \lesssim 0.22$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR6 footprint for HECS selection and DR12 `cmodel`/`model` photometry used to measure red-sequence galaxy counts and local background in a $3\text{ Mpc}$–$1^\circ$ annulus.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster catalog used as a richness mass-proxy benchmark (Rozo et al. 2009, 2014; Rykoff et al. 2012).[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Planck 2015 $Y_{SZ}$ cluster catalog used as a low-scatter SZ mass-proxy benchmark.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric dataset (DR12) for richness measurements and completeness limit ($r < 20\text{ mag}$).[^raw]
- **HECS (Hectospec Cluster Survey)** (`entities/hecs`, candidate) — Source of the 39-cluster X-ray selected caustic mass sample.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of $Y_{SZ}$ masses compared against richness-predicted masses.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Upcoming wide-field optical survey motivating low-scatter richness proxies.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming deep wide-field survey motivating photometric mass proxies.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Cited as an example where mass-proxy calibration limits cosmological constraints.[^raw]
- [Euclid](../entities/euclid.md) — Future space-based optical/NIR survey motivating cluster mass proxies to $z \sim 2$.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Upcoming optical survey cited in the introduction.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Optical survey cited in the introduction.[^raw]
- [maxBCG](../entities/maxbcg.md) — Optical cluster catalog benchmarked against the paper's richness estimator.[^raw]

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Defines red-sequence richness $n_{200}$ within projected $r_{200}$ and introduces an iterative photometric $r_{200}$ estimator.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibrates $\log M_{200}$ vs. $\log n_{200}$ and $z$, finding $<0.05$ dex intrinsic scatter (90% upper limit).[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates minimizing mass-observable scatter to avoid diluting cosmological constraints from cluster abundance.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Tests iterative galaxy-count centering starting $3\text{ arcmin}$ off-center, finding no increase in the $0.16$ dex mass scatter.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discusses line-of-sight contamination (e.g., MS0906.5+1110/Abell 750 at $\Delta v \sim 3000\text{ km s}^{-1}$) and argues that negligible intrinsic scatter implies minimal LSS impact on $n_{200}$.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Compares optical richness scatter and completeness against $Y_{SZ}$, $Y_X$, $M_{\text{gas}}$, and caustic masses.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Contrasts weak-lensing mass calibration (sensitive to line-of-sight LSS within $\sim 1000\text{ Mpc}$ and cluster asphericity) with spectroscopic caustic masses.[^raw]
- **Caustic Mass Estimation** (`concepts/caustic-mass`, candidate) — Uses escape-velocity caustics for 3D $M_{200}$ calibration without hydrostatic equilibrium assumptions.[^raw]

## Limitations & Caveats
- **Selection-function omission:** The fit does not model the halo mass function or Malmquist-Eddington bias, so the authors note that the calibration is strictly derived for an X-ray flux-selected sample in $0.10 < z \lesssim 0.22$ (though a proof note references Andreon 2015b for broader validity).[^raw]
- **Weak redshift leverage:** Because the HECS subsample spans a narrow baseline ($\Delta z \approx 0.1$), the evolution parameter $\gamma = -0.1 \pm 1.0$ is poorly constrained by these 38 clusters alone.[^raw]
- **Outlier and blend exclusions:** Three clusters were removed from the starting HECS subset—MS0906.5+1110/Abell 750 (projected pair, $\Delta v \sim 3000\text{ km s}^{-1}$) and Abell 2055 (bimodal, violating spherical caustic symmetry)—and Abell 1068 was excluded from the fit as a known $L_X$-mass and caustic-X-ray mass outlier.[^raw]
- **Caustic error uncertainty:** Individual caustic mass errors in Rines et al. (2013) were deemed too small and noisy, requiring an assumed $\sim 20\%$ baseline error marginalized over a factor-of-two uncertainty ($\nu=6$).[^raw]
- **Fixed overdensity target:** The study fixes the target mass definition to $M_{200}$ rather than optimizing the overdensity $\Delta$ to minimize scatter.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: S. Andreon (2015). "Making the observational parsimonious richness a working mass proxy." 2015A&A...582A.100A.
