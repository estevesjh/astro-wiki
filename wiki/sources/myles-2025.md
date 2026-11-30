---
type: Source
title: "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI"
description: "Uses DESI DR2 and SDSS DR17 spectroscopy of SDSS DR8 redMaPPer clusters to measure richness-, redshift-, and luminosity-dependent projection effects and the richness–velocity dispersion scaling relation."
tags: ["cluster-cosmology", "projection-effects", "spectroscopy", "author-selection"]
author_selection: true
aliases: ["2025MNRAS.544.2080M", "2506.06249"]
bibcode: "2025MNRAS.544.2080M"
arxiv: "2506.06249"
doi: "10.48550/arXiv.2506.06249"
year: 2025
first_author: "Myles, J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.544.2080M"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.544.2080M"
    title: "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI"
    author: "human:myles"
    last_modified: "2025-01-01T00:00:00Z"
---

# Myles (2025): Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI

## Summary
Optical galaxy cluster catalogues identified by algorithms such as [redMaPPer cluster finder](../entities/redmapper.md) rely on photometric redshifts ($\sigma_z \sim 0.01$) and therefore suffer from line-of-sight projection effects, in which foreground and background galaxies are mistakenly associated with cluster haloes.[^raw] Building on the earlier SDSS-only analysis of Myles et al. (2021) at $z \sim 0.1$ and $L \geq 0.55 L^*$, this work combines the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 redMaPPer cluster catalogue with follow-up spectroscopy from [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) DR2 and SDSS DR17 to characterize projection effects and cluster velocity dispersions down to fainter galaxy luminosities ($L \geq 0.20 L^*$ at $z \sim 0.1$) and higher redshift ($L \geq 0.40 L^*$ at $z \sim 0.2$).[^raw]

By matching putative redMaPPer member galaxies to spectroscopic redshifts within $1\farcs{5}$ and stacking clusters across six richness bins, the analysis isolates true cluster halo members from projected interlopers in line-of-sight velocity space.[^raw] The results confirm that the projected member fraction is richness-dependent (more than twice as large at low richness than at high richness), provide the first spectroscopic evidence that projection effects increase with redshift (by up to 25 per cent from $z \sim 0.1$ to $z \sim 0.2$), reveal qualitative luminosity dependence with fainter galaxies more frequently located far behind clusters, and measure a scaling between mean spectroscopic richness and velocity dispersion consistent with a linear scaling between spectroscopic richness and halo mass.[^raw]

## Key Claims & Measurements
- **Richness dependence of projection effects:** The fraction of redMaPPer putative member galaxies mistakenly associated with cluster haloes ($f_{\mathrm{proj}}$) is richness-dependent and is more than twice as large at low richness as at high richness.[^raw]
- **Redshift evolution of projection effects:** Projection effects increase with redshift by as much as 25 per cent between $z \sim 0.1$ ($0.08 \leq z_\lambda \leq 0.12$) and $z \sim 0.2$ ($0.18 \leq z_\lambda \leq 0.22$), providing the first spectroscopic evidence of redshift evolution in $f_{\mathrm{proj}}$.[^raw]
- **Luminosity dependence:** Qualitative evidence indicates that fainter galaxies are more commonly located far behind clusters in projection than brighter galaxies.[^raw]
- **Spectroscopic richness–velocity dispersion scaling:** Fitting the scaling relation between mean spectroscopic richness and cluster velocity dispersion implies a linear scaling between spectroscopic richness and halo mass.[^raw]
- **Spectroscopic sample expansion:** Adding DESI DR2 and SDSS DR17 (beyond SDSS DR9) increases the number of redMaPPer cluster galaxies with spectroscopic redshifts by factors of $\sim 1$ at $z \sim 0.1$ and $\sim 10$ at $z \sim 0.2$.[^raw]
- **DESI coverage uniformity at $z \sim 0.2$:** Above $L \geq 0.4 L^*$ at $z \sim 0.2$, spectroscopic completeness is $\gtrsim 60$ per cent, with small bin-to-bin variation over $0.4 \leq L/L^* \leq 1$ ($\sigma_f = 0.009$, or 1.5 per cent of the mean $\langle f \rangle = 0.60$).[^raw]
- **Sample sizes across richness bins:** Across the six richness bins ($5$--$20$, $20$--$27.9$, $27.9$--$37.6$, $37.6$--$50.3$, $50.3$--$69.3$, $69.3$--$140$), the fiducial $z \sim 0.1$ ($L/L^* \geq 0.20$) sample comprises 3,390 / 183 / 84 / 51 / 26 / 12 clusters (34,679 / 4,541 / 2,815 / 2,214 / 1,430 / 882 galaxies), and the fiducial $z \sim 0.2$ ($L/L^* \geq 0.40$) sample comprises 10,931 / 609 / 293 / 179 / 82 / 32 clusters (61,121 / 7,195 / 4,521 / 3,395 / 2,157 / 1,107 galaxies), representing roughly 85 per cent and 80 per cent of the 4,389 and 15,305 candidate redMaPPer clusters in those redshift bins.[^raw]
- **Implication for eROSITA optical confirmation:** Because over half of the galaxies associated with low-richness detections are projections, the $\lambda > 3$ optical confirmation threshold used in [SRG/eROSITA (eRASS1)](../entities/erosita.md) cosmology ($S_8 = 0.86 \pm 0.01$) may be insufficient to remove false-positive detections, potentially overestimating cluster number density and $S_8$.[^raw]

## Key Equations & Formalism
*(Note: The detailed velocity-distribution mixture model equations in Section 3 are omitted in the truncated source excerpt; only relations explicitly present in the provided text are listed below.)*

- **Extreme-velocity truncation cut** (applied to remove extreme line-of-sight projections with $v > 30{,}000\ \mathrm{km\ s^{-1}}$, removing 43 and 613 galaxies at $z \sim 0.1$ and 1,049 and 2,947 galaxies at $z \sim 0.2$ in the conservative and fiducial samples, respectively):
  $$\left|\frac{\Delta z}{1+z}\right| > 0.1$$
  where $\Delta z$ is the spectroscopic redshift offset between a putative member galaxy and the cluster central galaxy.[^raw]
- **Joint dynamical and weak-lensing mass–richness relation** (proposed for combining cluster velocity dispersion and weak lensing in future cosmological analyses):
  $$p(M|\lambda) \propto p(\lambda|v_{\mathrm{cl}}, \mathrm{WL})$$
  where $M$ is halo mass, $\lambda$ is optical richness, $v_{\mathrm{cl}}$ denotes the dynamical cluster velocity dispersion proxy, and $\mathrm{WL}$ denotes weak gravitational lensing.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $\lambda_{\mathrm{true}}$ | True 3D cluster richness without photo-$z$ projection | dimensionless |
| $\lambda_{\mathrm{obs}}$ | Observed optical richness | dimensionless |
| $f_{\mathrm{proj}}$ | Fraction of putative member galaxies in projection | dimensionless |
| $z_\lambda$ | redMaPPer cluster photometric redshift | dimensionless |
| $L / L^*$ | Galaxy luminosity relative to characteristic $L^*$ | dimensionless ($i$-band at $z_\lambda$) |
| $p_{\mathrm{mem}}$ | redMaPPer galaxy membership probability | dimensionless |
| $d_{\mathrm{proj}}$ | Line-of-sight distance scale for projected member confusion | length (e.g., $\mathrm{Mpc}$) |
| $v_{\mathrm{cl}}$ | Cluster velocity dispersion dynamical mass proxy | $\mathrm{km\ s^{-1}}$ |
| $\Delta z / (1+z)$ | Normalized line-of-sight redshift offset | dimensionless |
| $\Omega_{\mathrm{m}}$ | Cosmic mean matter density parameter | dimensionless (fiducial $0.3$) |
| $H_0$ | Hubble constant | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ (fiducial $70$) |
| $S_8$ | Matter clustering amplitude parameter | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 imaging (10,500 deg$^2$ after quality cuts from 14,000 deg$^2$ observed at Apache Point Observatory) and DR9 (1.3 million redshifts) + DR17 spectroscopy.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — DR2 spectroscopic redshifts from the 4-m Mayall Telescope at Kitt Peak National Observatory ($\sim 5{,}000$ fibres, $\sim 2\farcm{4}$ fibre collision scale), filtered to `SPECTYPE = GALAXY`, `ZWARN = 0`, and `DELTACHI2 > 40`.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster catalogue run on SDSS DR8 + DR9 inputs, matched within $1\farcs{5}$ to SDSS DR17 and DESI DR2 spectra.[^raw]
- Software stack cited: `numpy`, `scipy`, `scikit-learn`, `emcee`, `pandas`, and `jax`.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of DR8 imaging, DR9 training spectra, and DR17 follow-up spectra.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Primary new DR2 spectroscopic dataset enabling faint ($L \geq 0.2 L^*$) and $z \sim 0.2$ projection measurements.
- [redMaPPer cluster finder](../entities/redmapper.md) — Target optical cluster-finding algorithm under spectroscopic characterization.
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 1](../entities/des-y1.md) / [DES Year 3](../entities/des-y3.md) — Cited for optical cluster cosmology analyses impacted by richness-dependent projection and selection systematics.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray cluster survey whose $\lambda > 3$ optical confirmation threshold is evaluated against the measured low-richness $f_{\mathrm{proj}}$.
- [Planck Collaboration / CMB](../entities/planck.md) — CMB cosmology benchmark compared against cluster $S_8$ constraints.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future photometric survey for which spectroscopic calibration of redshift-dependent projection effects will be essential.
- [Prime Focus Spectrograph (PFS)](../entities/pfs.md) — Upcoming Stage-IV spectrograph noted for future cluster calibration.
- [4-meter Multi-Object Spectroscopic Telescope (4MOST)](../entities/4most.md) — Upcoming Stage-IV spectrograph noted for future cluster calibration.

## Concepts Covered
- [Line-of-sight projection effects](../concepts/projection-effects.md) — Primary systematic quantified as a function of richness, redshift, and galaxy luminosity.
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Probability-weighted red-sequence galaxy count calibrated via spectroscopic membership.
- [Optical cluster selection bias](../concepts/optical-selection-bias.md) — Preferential selection of line-of-sight filaments and triaxial haloes boosting clustering and lensing.
- [Mass-observable / richness-mass scaling relation](../concepts/mass-richness-relation.md) — Impact of projection scatter on $p(\lambda_{\mathrm{true}}|\lambda_{\mathrm{obs}})$ and $p(M|\lambda)$.
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Motivation for calibrating projection effects and combining dynamical and lensing mass proxies.
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Complementary mass proxy affected by projected galaxies and suggested for joint gravitational-slip tests with velocity dispersion.
- [Cluster miscentering](../concepts/miscentering.md) — Contributing component to the observed line-of-sight velocity distribution of putative cluster galaxies.
- [S_8 / sigma_8 cosmological tension](../concepts/s8-tension.md) — Context for evaluating eROSITA $S_8 = 0.86 \pm 0.01$ and DES Y1 $\Omega_{\mathrm{m}} = 0.179^{+0.031}_{-0.038}$.
- [Multiwavelength mass calibration](../concepts/multiwavelength-calibration.md) — Comparison of optical spectroscopy, X-ray imaging, and weak lensing for cluster confirmation and mass calibration.
- **Cluster Velocity Dispersion** (`concepts/cluster-velocity-dispersion`, candidate) — Dynamical mass proxy measured in stacks across richness bins and proposed for joint constraints with weak lensing.

## Limitations & Caveats
- **Fibre collisions and incomplete per-cluster sampling:** DESI coverage for individual clusters is limited by the $\sim 2\farcm{4}$ fibre collision scale, requiring clusters to be stacked in bins of richness and redshift rather than fitting individual clusters.[^raw]
- **Mean constraints rather than full scatter:** Stacking constrains the mean projected fraction and mean velocity dispersion per bin rather than the full scatter of $p(\lambda_{\mathrm{true}}|\lambda_{\mathrm{obs}})$.[^raw]
- **Extreme-velocity truncation:** Truncating galaxies with $|\Delta z / (1+z)| > 0.1$ ($v > 30{,}000\ \mathrm{km\ s^{-1}}$) avoids modeling non-Gaussian tails in the projection velocity distribution at faint luminosities ($L < 0.55 L^*$) and $z \sim 0.2$, rather than modeling all infalling, miscentered, and neighbouring-cluster components explicitly.[^raw]
- **Velocity bias:** Using cluster velocity dispersion as a cosmological mass proxy requires external constraints on galaxy velocity bias from simulations.[^raw]

## Key Figures
- `hist_lum_science.pdf` — Luminosity distribution ($L/L^*$) and spectroscopic completeness fraction of SDSS DR8 redMaPPer cluster galaxies across all redshifts, $0.08 \leq z_\lambda \leq 0.12$, and $0.18 \leq z_\lambda \leq 0.22$, comparing SDSS DR9 against SDSS DR17 + DESI DR2.[^raw]
- `fproj_lambda_proj_vs_richness__fiducial.pdf` — Projected galaxy fraction $f_{\mathrm{proj}}$ and projected richness $\lambda_{\mathrm{proj}}$ as a function of richness for the fiducial sample.[^raw]
- `fproj_lambda_proj_vs_richness__color.pdf` — Color-dependence test of $f_{\mathrm{proj}}$ and $\lambda_{\mathrm{proj}}$ versus richness.[^raw]
- `fproj_lambda_proj_vs_richness__fib.pdf` — Fibre-collision/observational test of $f_{\mathrm{proj}}$ and $\lambda_{\mathrm{proj}}$ versus richness.[^raw]
- `fproj_lambda_proj_vs_richness__lum.pdf` — Luminosity-dependence test of $f_{\mathrm{proj}}$ and $\lambda_{\mathrm{proj}}$ versus richness.[^raw]
- `SDSS_DESI_data_model_cdf______fiducial_multi.pdf` — Comparison of data and model cumulative distributions for the fiducial multi-component velocity fit.[^raw]
- `mean_pmem_vs_mean_lambda.pdf` — Mean redMaPPer membership probability $\langle p_{\mathrm{mem}} \rangle$ versus mean richness $\langle \lambda \rangle$.[^raw]
- `coverage_frac_acct_for_footprint_R_P_ARCMIN_fiducial.pdf` — Spectroscopic coverage fraction accounting for survey footprint as a function of projected radius in arcminutes.[^raw]
- `cluster_component_assumptions_mu_kde_0.pdf` — Sensitivity test of cluster velocity component mean assumptions ($\mu$ KDE, bin 0).[^raw]
- `cluster_component_assumptions_mu_kde_1.pdf` — Sensitivity test of cluster velocity component mean assumptions ($\mu$ KDE, bin 1).[^raw]
- `cluster_component_assumptions_sig_kde_0.pdf` — Sensitivity test of cluster velocity component dispersion assumptions ($\sigma$ KDE, bin 0).[^raw]
- `cluster_component_assumptions_sig_kde_1.pdf` — Sensitivity test of cluster velocity component dispersion assumptions ($\sigma$ KDE, bin 1).[^raw]
- `proj_component_assumptions_0.pdf` — Sensitivity test of projection velocity component assumptions.[^raw]
- `model_mag_or_color_vs_zred_fiducial_g_r.png` — Diagnostic plot of model $g-r$ color or magnitude versus redMaPPer photometric redshift.[^raw]
- `plot_model_color_vs_mag_colorby_zred_minus_zspec_mean_in_2dbins_fiducial_g_r.pdf` — Model $g-r$ color versus magnitude colored by mean $z_{\mathrm{red}} - z_{\mathrm{spec}}$ in 2D bins.[^raw]

[^raw]: Myles, J. (2025). "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI." 2025MNRAS.544.2080M.
