---
type: Source
title: "redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision"
description: "Validates and calibrates redMaPPer photometric membership probabilities against SDSS and GAMA spectroscopy, correcting for blue galaxies, photometric noise bias in chi-squared, and line-of-sight projection effects."
tags: ["cluster-cosmology", "redmapper", "projection-effects", "author-selection"]
author_selection: true
aliases: ["2015MNRAS.453...38R", "1410.1193"]
bibcode: "2015MNRAS.453...38R"
arxiv: "1410.1193"
doi: "10.1093/mnras/stv1560"
year: 2015
first_author: "Rozo, E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:14:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.453...38R"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.453...38R"
    title: "redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision"
    author: "human:rozo"
    last_modified: "2015-01-01T00:00:00Z"
---

# Rozo (2015): redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision

## Summary
This paper tests the photometric red-galaxy membership probabilities $p_{\rm RM}$ assigned by the redMaPPer (v5.10) cluster finder against empirical spectroscopic membership rates for clusters at $z \in [0.1, 0.3]$ with at least 20 galaxy counts over $\approx 10{,}000\,\mathrm{deg}^2$ of SDSS DR8 imaging.[^raw] Using spectroscopic redshifts from SDSS DR10 and GAMA DR2, the authors calibrate the cluster velocity dispersion–richness relation $\sigma_v(\lambda, z_{\rm cen})$ and measure the completeness-corrected fraction of red galaxies that are spectroscopic cluster members.[^raw]

Raw redMaPPer membership probabilities exhibit small but systematic biases driven by three effects: (1) the presence of blue cluster galaxies (ignored by redMaPPer), (2) correlated large-scale structure projected along the line of sight, and (3) a previously unrecognized photometric noise bias in the redMaPPer template-fitting $\chi^2$ values (demonstrated using deeper SDSS Stripe 82 coadd data).[^raw] After simultaneously correcting for all three systematics and self-consistently rescaling cluster richness $\lambda = \sum p_{\rm mem}$, the calibrated photometric probabilities agree with spectroscopic membership rates at the $\approx 1\%$ level (with an overall systematic uncertainty of $2.4\%$), and yield a direct observational constraint on the average contribution of correlated projection effects to redMaPPer richness ($c = 6.2\% \pm 2.2\%$).[^raw] This work also accompanies the public release of the SDSS redMaPPer v5.10 cluster catalog.[^raw]

## Key Claims & Measurements
- **Sample & public catalog release:** The SDSS DR8 redMaPPer v5.10 catalog covers $\approx 10{,}000\,\mathrm{deg}^2$ (within the BOSS mask, $i < 21.0$) and contains $\approx 7000$ clusters in $z \in [0.1, 0.3]$ with $\ge 20$ galaxy counts; a companion SDSS Stripe 82 coadd catalog ($275\,\mathrm{deg}^2$, $griz$, $\sim 2\,\mathrm{mag}$ deeper) contains nearly 2000 clusters over $z \in [0.1, 0.7]$.[^raw]
- **Spectroscopic redshift failure rate:** Cross-matching SDSS DR10 and GAMA DR2 within a $1''$ aperture yields a catastrophic redshift failure rate ($\Delta z = |z_{\rm SDSS} - z_{\rm GAMA}| > 0.0025$) of $0.9\%$.[^raw]
- **Velocity dispersion–richness calibration:** Fitting central–satellite velocity offsets with a Gaussian plus uniform background model (with $|v| \le 5.0\sigma_v$ and $10^3$ bootstrap resamplings) yields $\sigma_p = 618.1 \pm 6.0\,\mathrm{km\,s}^{-1}$ at pivot richness $\lambda_p = 33.336$ and pivot redshift $z_p = 0.171$, richness slope $\alpha = 0.435 \pm 0.020$, redshift slope $\beta = 0.54 \pm 0.19$, and membership amplitude $p = 0.9163 \pm 0.0042$.[^raw]
- **Photometric noise bias in $\chi^2$:** In SDSS DR8 data, redMaPPer $\chi^2$ values suffer from a typical $\approx 25\%$ noise bias, corresponding to a $12\%$ bias in red-sequence scatter ($\approx 0.006\,\mathrm{mag}$).[^raw]
- **Projection effects on richness:** Fitting the rescaled membership probabilities to SDSS+GAMA spectroscopic membership rates constrains the mean fraction of red photometric members contributed by correlated line-of-sight structure to $c = 6.2\% \pm 0.8\%$ (statistical) and $c = 6.2\% \pm 2.2\%$ (including $\approx \pm 2.1\%$ systematic uncertainty), with a corresponding richness rescaling $\delta = -0.094$.[^raw]
- **Calibrated membership accuracy:** The rescaled photometric probabilities $p_{\rm mem}$ match spectroscopic membership rates with $\chi^2/\mathrm{dof} = 15.1/29$ ($p \approx 98\%$), achieving $\approx 1\%$ agreement with an overall systematic uncertainty of $2.4\%$ (above a $0.9\%$ spectroscopic redshift failure floor).[^raw]

## Key Equations & Formalism
- **Cluster richness definition:**
  $$\lambda = \sum p_{\rm RM}$$
  where $p_{\rm RM}$ is the raw redMaPPer probability that a galaxy is a red cluster member within aperture $R_\lambda = 1.0\,h^{-1}\,\mathrm{Mpc}\,(\lambda/100)^{0.2}$.[^raw]
- **Completeness-corrected red spectroscopic membership rate:**
  $$r_{\rm spec} = \frac{1}{\mathrm{erf}(N_{\rm mem}/\sqrt{2})} \frac{1}{N} \sum_{|v| \le N_{\rm mem}\sigma_v} p_{\rm red}$$
  where $N$ is the total number of spectroscopic galaxies in a probability bin, $N_{\rm mem} = 2.0$ is the fiducial velocity-cut threshold, and $p_{\rm red}$ is the probability that a galaxy is red.[^raw]
- **Velocity dispersion scaling relation:**
  $$\sigma_v(\lambda, z_{\rm cen}) = \sigma_p \left(\frac{1 + z_{\rm cen}}{1 + z_p}\right)^\beta \left(\frac{\lambda}{\lambda_p}\right)^\alpha$$
  parameterizing the satellite velocity dispersion around central redshift $z_{\rm cen}$ and richness $\lambda$ relative to pivot values $\lambda_p = 33.336$ and $z_p = 0.171$.[^raw]
- **Combined rescaled membership probability:**
  $$p_{\rm mem} = p_{\rm RM} \frac{1 + \nu}{1 + p_{\rm RM}(\mu + \nu + \mu\nu)}$$
  where $\mu = \epsilon_B + c$, $\nu = \delta + \epsilon_\chi + \delta\epsilon_\chi$, $\epsilon_B = f_{\rm blue}(\chi^2)/[1 - f_{\rm blue}(\chi^2)]$ accounts for blue cluster galaxies, $c$ is the correlated projection fraction, $\epsilon_\chi = \rho(\chi_{\rm obs}^2)/\rho_0(\chi_{\rm obs}^2) - 1$ corrects the $\chi^2$ noise bias, and $\delta$ enforces richness conservation $\lambda = \lambda_0(1 + \delta)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness ($\sum p_{\rm RM}$) | dimensionless |
| $R_\lambda$ | Richness-dependent cluster aperture radius | $h^{-1}\,\mathrm{Mpc}$ |
| $p_{\rm RM}$ | Raw redMaPPer red-galaxy membership probability | dimensionless |
| $p_{\rm mem}$ | Corrected red-galaxy membership probability | dimensionless |
| $p_{\rm red}$ | Probability that a galaxy is red ($1 - f_{\rm blue}$) | dimensionless |
| $r_{\rm spec}$ | Completeness-corrected red spectroscopic membership rate | dimensionless |
| $\sigma_v$ | Cluster line-of-sight velocity dispersion | $\mathrm{km\,s}^{-1}$ |
| $N_{\rm mem}$ | Fiducial velocity-cut threshold ($|v| \le N_{\rm mem}\sigma_v$) | dimensionless |
| $c$ | Mean fraction of richness from correlated LSS projections | dimensionless |
| $\delta$ | Fractional richness shift ($\lambda = \lambda_0(1+\delta)$) | dimensionless |
| $\epsilon_\chi$ | Fractional density bias from photometric noise in $\chi^2$ | dimensionless |
| $\epsilon_B$ | Blue-galaxy contamination factor $f_{\rm blue}/(1-f_{\rm blue})$ | dimensionless |

## Data, Mocks & Tools Used
- [redMaPPer cluster finder](../entities/redmapper.md) — v5.10 matched-filter red-sequence cluster finder used to generate the SDSS DR8 ($z \in [0.1, 0.3]$) and Stripe 82 ($z \in [0.1, 0.7]$) cluster and member catalogs.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 $ugriz$ photometry ($\approx 10{,}000\,\mathrm{deg}^2$ with BOSS mask), Stripe 82 $griz$ coadds ($275\,\mathrm{deg}^2$), and DR10 spectroscopy (927,844 galaxy spectra).[^raw]
- [Galaxy and Mass Assembly (GAMA) survey](../entities/gama.md) — DR2 magnitude-limited ($r < 19.8$) spectroscopy ($\approx 70{,}000$ quality-flagged redshifts over $\approx 48\,\mathrm{deg}^2$ overlapping redMaPPer).[^raw]

## Entities Mentioned
- [redMaPPer cluster finder](../entities/redmapper.md) — Primary cluster-finding algorithm and v5.10 catalog released in this work.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of DR8 imaging, Stripe 82 coadds, and DR10/BOSS spectroscopy.[^raw]
- [Galaxy and Mass Assembly (GAMA) survey](../entities/gama.md) — Independent spectroscopic survey used to validate membership rates and guard against SDSS color-selection biases.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Target wide-field photometric survey motivating redMaPPer membership and projection calibration.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep photometric survey noted as a key application context for redMaPPer and projection constraints.[^raw]

## Concepts Covered
- [Optical richness estimator](../concepts/cluster-richness.md) — Defines $\lambda = \sum p_{\rm RM}$ within $R_\lambda$, calibrates $\sigma_v$–$\lambda$, and tracks richness shifts $\delta = -0.094$ under probability rescaling.[^raw]
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Directly constrains the mean contribution of correlated line-of-sight structure to redMaPPer richness at $c = 6.2\% \pm 2.2\%$.[^raw]
- [Halo model](../concepts/halo-model.md) — Discussed as the theoretical framework required to translate empirical spectroscopic membership rates into physical halo membership definitions.[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Motivates accurate cluster membership and projection calibration for photometric cluster samples in SDSS, DES, and LSST.[^raw]

## Limitations & Caveats
- **Spectroscopic vs. halo membership:** Spectroscopic membership rates (defined within $|v| \le 2\sigma_v$, or $\approx 10\,h^{-1}\,\mathrm{Mpc}$ at the pivot) are not equivalent to 3D halo membership and depend on the adopted halo definition when interpreted in a halo model.[^raw]
- **Non-Gaussian velocity distribution:** The stacked normalized velocity distribution $v/\sigma_v$ is more sharply peaked at $v \approx 0$ than a unit Gaussian ($\chi^2/\mathrm{dof} = 96.0/26$ for $v/\sigma_v \in [-3, 3]$), requiring bootstrap errors for the $\sigma_v$–$\lambda$ fit and introducing a $\sim 1\%$ systematic uncertainty in completeness corrections.[^raw]
- **Dominant systematic uncertainties:** The $2.4\%$ total systematic uncertainty on calibrated membership is dominated by uncertainty in classifying red vs. blue galaxies ($p_{\rm red}$) and non-Gaussianity of cluster velocity distributions.[^raw]
- **Non-independent probability bins:** The low goodness-of-fit $\chi^2/\mathrm{dof} = 15.1/29$ ($p \approx 98\%$) indicates residual correlations between adjacent membership probability bins.[^raw]
- **Unexplained origin of $\chi^2$ noise bias:** While the $\approx 25\%$ noise bias in DR8 $\chi^2$ values is empirically characterized and corrected using Stripe 82, its physical origin is not determined.[^raw]

## Key Figures
- `zcomp.eps` — Distribution of spectroscopic redshift differences $\Delta z = |z_{\rm SDSS} - z_{\rm GAMA}|$, showing the $0.9\%$ catastrophic failure tail above $\Delta z = 0.0025$.[^raw]
- `vlos.eps` — Line-of-sight velocity offsets $v$ of spectroscopic central–satellite pairs versus cluster richness $\lambda$, with the initial membership selection curve.[^raw]
- `vhist.eps` — Distribution of normalized line-of-sight velocities $v/\sigma_v$ compared to the best-fit unit Gaussian plus flat background model.[^raw]
- `correlated.eps` — Posterior probability distribution for the mean fraction $c$ of red photometric members contributed by correlated line-of-sight structure.[^raw]
- `ptest_red_prob.eps` — Comparison of raw redMaPPer membership probabilities $p_{\rm RM}$ to red spectroscopic membership rates prior to systematic corrections.[^raw]
- `ptest_red_prob_rescaled.eps` — Comparison of corrected membership probabilities $p_{\rm mem}$ to red spectroscopic membership rates after accounting for $\chi^2$ noise bias, blue galaxies, and correlated projections.[^raw]

[^raw]: Rozo, E. (2015). "redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision." 2015MNRAS.453...38R.
