---
type: Source
title: "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey"
description: "HST/ACS weak gravitational lensing mass calibration of 13 high-redshift (z_median = 0.88) SPT-SZ galaxy clusters using CANDELS/HUDF source redshift distributions and Chandra X-ray temperatures."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration", "author-selection"]
author_selection: true
aliases: ["2018MNRAS.474.2635S", "1611.03866"]
bibcode: "2018MNRAS.474.2635S"
arxiv: "1611.03866"
doi: "10.48550/arXiv.1611.03866"
year: 2018
first_author: "Schrabback, T."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:16:20Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.474.2635S"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.474.2635S"
    title: "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey"
    author: "human:schrabback"
    last_modified: "2018-01-01T00:00:00Z"
---

# Schrabback (2018): Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey

## Summary
This paper presents a weak gravitational lensing analysis of 13 massive, high-redshift ($0.57 \le z \le 1.13$, $z_\mathrm{median} = 0.88$) galaxy clusters discovered in the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey via their Sunyaev-Zel'dovich (SZ) signature, using high-resolution [Hubble Space Telescope (HST)](../entities/hst.md)/ACS imaging combined with **VLT/FORS2** (`entities/vlt-fors2`, candidate) colour measurements.[^raw] It is the first high-redshift HST weak lensing sample drawn from a single, well-characterised survey selection function, aimed at calibrating mass–observable scaling relations over a wide redshift baseline to enable improved cosmological constraints.[^raw]

To control systematic uncertainties at high redshift, the authors select very blue background galaxies in $V_{606}-I_{814}$ colour to remove cluster members while retaining source galaxies predominantly at $1.4 \lesssim z \lesssim 3$.[^raw] The source redshift distribution is estimated from **CANDELS** (`entities/candels`, candidate) data by mimicking the cluster-field selection criteria, with a statistical correction for systematic photometric redshift outliers calibrated against **Hubble Ultra Deep Field (HUDF)** (`entities/hudf`, candidate) data and verified via spatial cross-correlations.[^raw] The analysis further incorporates the impact of weak lensing magnification on the source redshift distribution, introduces a test for residual charge-transfer inefficiency (CTI) in pointed cluster observations, and calibrates mass-modelling biases from miscentring and the concentration–mass relation using simulations.[^raw]

Combining the weak lensing mass measurements with [Chandra X-ray Observatory](../entities/chandra.md) temperatures constrains the normalisation of the $M_\mathrm{500c}$–$T_\mathrm{X}$ scaling relation to be consistent with self-similar redshift evolution relative to lower-redshift samples at the current $\sim 20\%$ precision.[^raw] The total systematic uncertainty on the high-$z$ cluster mass scale is $\sim 9\%$, dominated by shear calibration and mass modelling, with a clear path identified to reduce this to $\sim 4\%$ for larger upcoming HST programmes.[^raw]

## Key Claims & Measurements
- **Cluster sample:** 13 massive SPT-SZ clusters in the redshift range $0.57 \le z \le 1.13$ with $z_\mathrm{median} = 0.88$, observed in HST Cycles 18 and 19 (9 from the first $178\,\mathrm{deg}^2$ SPT-SZ sample, 3 additional from the 26 most significant detections in $2500\,\mathrm{deg}^2$, and 1 from the $720\,\mathrm{deg}^2$ sample).[^raw]
- **Mass–temperature scaling relation:** Combined with *Chandra* temperatures, the normalisation of $\ln\left(E(z) M_\mathrm{500c}/10^{14}\mathrm{M}_\odot \right) = A + 1.5\ln\left(kT/7.2\,\mathrm{keV}\right)$ is constrained to $A = 1.81^{+0.24}_{-0.14}(\mathrm{stat.}) \pm 0.09(\mathrm{sys.})$, showing no significant deviation from self-similar evolution at $\sim 20\%$ precision.[^raw]
- **Cluster concentration:** Using X-ray centroids and including inner scales ($300\,\mathrm{kpc} < r < 500\,\mathrm{kpc}$, i.e., $>300\,\mathrm{kpc}$), the stacked lensing data constrain the average concentration to $c_\mathrm{200c} = 5.6^{+3.7}_{-1.8}$, consistent with simulation-based concentration–mass relations.[^raw]
- **Systematic error budget:** Current total systematic uncertainty on the high-$z$ cluster mass scale is $\sim 9\%$ (largest contributions from shear calibration and mass modelling), reducible to $\sim 4\%$ using existing calibration data and improved simulations.[^raw]
- **Cluster centring:** Among different centre proxies compared against weak lensing mass reconstructions, X-ray centres yield the smallest average offsets.[^raw]
- **Background selection:** Blue colour selection in $V_{606}-I_{814}$ achieves nearly complete removal of cluster members while retaining source galaxies at $1.4 \lesssim z \lesssim 3$.[^raw]

## Key Equations & Formalism
- **Critical surface mass density and geometric lensing efficiency:**
  $$\Sigma_{\mathrm{crit}} = \frac{c^2}{4\pi G}\frac{1}{D_{\mathrm{l}} \beta}, \qquad \beta = \mathrm{max}\left[0,\frac{D_\mathrm{ls}}{D_\mathrm{s}}\right]$$
  where $D_\mathrm{s}$, $D_\mathrm{l}$, and $D_\mathrm{ls}$ are the angular diameter distances to the source, to the lens, and between lens and source, respectively.[^raw]
- **Reduced shear and second-order redshift-distribution approximation:**
  $$g(\vec{\theta}) = \frac{\gamma(\vec{\theta})}{1-\kappa(\vec{\theta})}, \qquad g^\mathrm{model} \simeq \left[ 1 + \left(\frac{\langle\beta_s^2\rangle}{\langle\beta_s\rangle^2} - 1\right)\langle\beta_s\rangle\kappa_\infty^\mathrm{model} \right] \frac{\langle\beta_s\rangle\gamma_\infty^\mathrm{model}}{1 - \langle\beta_s\rangle\kappa_\infty^\mathrm{model}}$$
  where $\beta_s(z_i) = \beta(z_i)/\beta_\infty$, $\kappa_\infty$ and $\gamma_\infty$ are the convergence and shear for a source at infinite redshift, and $\langle \beta_s \rangle$, $\langle \beta_s^2 \rangle$ are shape-weighted averages over the source redshift distribution.[^raw]
- **Differential surface mass density estimator:**
  $$\Delta \Sigma(r) = \frac{\sum_{i} w_i \left(\epsilon_\mathrm{t}\Sigma_\mathrm{crit}\right)_i}{\sum_i w_i}$$
  where $\epsilon_\mathrm{t}$ is the tangential ellipticity and $w_i = 1/\sigma_{\epsilon,i}^2$ are the shape weights.[^raw]
- **Weak lensing magnification:**
  $$\mu = \frac{1}{(1-\kappa)^2 - |\gamma|^2}$$
  which alters both observed fluxes and solid angles, thereby shifting the observed source density and redshift distribution.[^raw]
- **Mass–temperature scaling relation:**
  $$\ln\left(E(z) M_\mathrm{500c}/10^{14}\mathrm{M}_\odot \right) = A + 1.5\ln\left(kT/7.2\,\mathrm{keV}\right)$$
  with $E(z) = H(z)/H_0$ and normalisation $A$ calibrated against the weak lensing masses.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma_\mathrm{crit}$ | Critical surface mass density | $\mathrm{M}_\odot\,\mathrm{Mpc}^{-2}$ |
| $\beta$ | Geometric lensing efficiency $D_\mathrm{ls}/D_\mathrm{s}$ (clamped at 0) | dimensionless |
| $\beta_s$ | Lensing efficiency normalised to infinite source redshift ($\beta/\beta_\infty$) | dimensionless |
| $\kappa$ | Weak lensing convergence ($\Sigma/\Sigma_\mathrm{crit}$) | dimensionless |
| $\gamma$ | Complex weak lensing shear | dimensionless |
| $g$ | Complex reduced shear $\gamma/(1-\kappa)$ | dimensionless |
| $\Delta\Sigma(r)$ | Differential (excess) surface mass density | $\mathrm{M}_\odot\,\mathrm{Mpc}^{-2}$ |
| $\mu$ | Gravitational lensing magnification | dimensionless |
| $w_i$ | Inverse-variance galaxy shape weight ($1/\sigma_{\epsilon,i}^2$) | dimensionless |
| $\xi$ | SPT-SZ cluster detection significance | dimensionless |
| $M_\mathrm{500c}$ | Cluster mass within $r_\mathrm{500c}$ (mean density $500\rho_\mathrm{c}$) | $\mathrm{M}_\odot$ |
| $kT$ / $T_\mathrm{X}$ | X-ray cluster temperature | $\mathrm{keV}$ |
| $c_\mathrm{200c}$ | Halo concentration with respect to $200\rho_\mathrm{c}$ | dimensionless |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster discovery catalogue providing the 13 high-redshift targets and detection significances $\xi$.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — HST/ACS high-resolution imaging (Cycles 18 and 19, GO 12246 and 12477, plus archival programmes) for galaxy shape and colour measurements.[^raw]
- **VLT/FORS2** (`entities/vlt-fors2`, candidate) — ground-based optical imaging complementing HST/ACS for $V-I$ colour selection.[^raw]
- **CANDELS** (`entities/candels`, candidate) and **3D-HST** (`entities/3d-hst`, candidate) — reference deep-field photometric and grism redshift catalogues used to model the source redshift distribution.[^raw]
- **Hubble Ultra Deep Field (HUDF)** (`entities/hudf`, candidate) — UVUDF and spectroscopic/photometric data used to derive the statistical correction for photo-$z$ outliers.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observations providing cluster centroids and $T_\mathrm{X}$ measurements for the $M_\mathrm{500c}$–$T_\mathrm{X}$ relation.[^raw]
- [Magneticum](../entities/magneticum.md) — hydrodynamical simulations (alongside Becker & Kravtsov N-body and Millennium XXL simulations) used to calibrate mass-modelling biases from miscentring and concentration.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — primary SZ cluster survey.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — primary space-based weak lensing imaging facility.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray temperatures and centroids.[^raw]
- [Magneticum](../entities/magneticum.md) — hydrodynamical simulation suite for mass-modelling calibration.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — wide-field optical survey providing complementary lower-redshift weak lensing calibration.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — upcoming X-ray cluster survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV wide-field weak lensing survey.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB cosmology and SZ cluster reference.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Stage III / Stage IV dark energy classification context.[^raw]
- **CANDELS** (`entities/candels`, candidate) — reference deep fields for source $n(z)$.[^raw]
- **3D-HST** (`entities/3d-hst`, candidate) — photometric and grism redshift catalogues.[^raw]
- **Hubble Ultra Deep Field (HUDF)** (`entities/hudf`, candidate) — deep calibration field for photo-$z$ outlier correction.[^raw]
- **VLT/FORS2** (`entities/vlt-fors2`, candidate) — ground-based colour imaging.[^raw]
- [SPT-3G](../entities/spt-3g.md) — next-generation SPT SZ survey.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — deep ground-based weak lensing survey.[^raw]
- [Euclid](../entities/euclid.md) — Stage IV space-based weak lensing mission.[^raw]
- [WFIRST](../entities/wfirst.md) — future space-based weak lensing mission.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — motivating framework for high-$z$ cluster mass calibration.[^raw]
- [Multiwavelength calibration](../concepts/multiwavelength-calibration.md) — joint SZ, *Chandra* X-ray temperature, and HST weak lensing calibration of $M_\mathrm{500c}$–$T_\mathrm{X}$.[^raw]
- [Stacked cluster weak lensing excess surface mass density](../concepts/weak-lensing-deltasigma.md) — reduced shear and $\Delta\Sigma(r)$ formalism.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — impact of centre offsets on mass modelling and comparison of centre proxies against weak lensing mass maps.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — redshift evolution of cluster counts sensitive to dark energy.[^raw]
- **Weak lensing magnification** (`concepts/weak-lensing-magnification`, candidate) — impact of $\mu$ on source density and redshift distribution.[^raw]
- [Concentration-mass relation](../concepts/concentration-mass-relation.md) — impact of $c(M)$ priors and direct stacked constraint $c_\mathrm{200c} = 5.6^{+3.7}_{-1.8}$.[^raw]
- **Charge-transfer inefficiency (CTI)** (`concepts/charge-transfer-inefficiency`, candidate) — new diagnostic test for residual CTI in pointed cluster shear catalogues.[^raw]
- **Photometric redshift calibration** (`concepts/photometric-redshift-calibration`, candidate) — CANDELS selection-matched $n(z)$ with HUDF outlier correction and cross-correlation validation.[^raw]

## Limitations & Caveats
- **Statistical precision:** Mass constraints are currently limited by statistical uncertainties due to the small sample size (13 clusters) and limited imaging depth for colour selection in cluster outskirts.[^raw]
- **Systematic floor ($\sim 9\%$):** Dominated by shear calibration (including extension to stronger shear regimes) and mass-modelling uncertainties from triaxiality, miscentring, and the $c(M)$ relation (including baryonic effects).[^raw]
- **Inner-profile assumptions:** The $c_\mathrm{200c}$ constraint includes $300\,\mathrm{kpc} < r < 500\,\mathrm{kpc}$ where miscentring and stronger shears are neglected given current statistical errors, whereas conservative mass estimates exclude $r < 500\,\mathrm{kpc}$.[^raw]
- **Assumed cosmology:** Analysis assumes a fixed flat $\Lambda$CDM cosmology ($\Omega_\mathrm{m}=0.3$, $\Omega_\Lambda=0.7$, $h_{70}=1$, $\sigma_8=0.8$).[^raw]

## Key Figures
- `cluster_zdist.png` — Redshift distribution of the 13 SPT-SZ clusters compared to other weak lensing cluster samples (CCCP, WtG, CLASH, LoCuSS, and Jee et al. 2011).[^raw]
- `SPT-CLJ0000-5748_coldiff_p.png` — Colour difference diagnostic plot for SPT-CLJ0000-5748 prior to correction.[^raw]
- `SPT-CLJ0000-5748_coldiff_p_fix.png` — Colour difference diagnostic plot for SPT-CLJ0000-5748 after correction.[^raw]
- `SPT-CLJ0000-5748_mag_beta_w.png` — Magnitude-dependent weighted geometric lensing efficiency $\langle \beta \rangle$ for SPT-CLJ0000-5748.[^raw]
- `SPT-CLJ0000-5748_zf_histo.png` — Estimated source redshift distribution histogram for SPT-CLJ0000-5748.[^raw]
- `SPT-CLJ0546-5345_coldiff_p.png` — Colour difference diagnostic plot for SPT-CLJ0546-5345 prior to correction.[^raw]
- `SPT-CLJ0546-5345_coldiff_p_fix.png` — Colour difference diagnostic plot for SPT-CLJ0546-5345 after correction.[^raw]
- `erms_mag_cc.png` — RMS ellipticity versus magnitude for colour-cut source galaxies.[^raw]
- `erms_mag_nocc.png` — RMS ellipticity versus magnitude without colour cuts.[^raw]
- `erms_magauto_cc.png` — RMS ellipticity versus `MAG_AUTO` for colour-cut source galaxies.[^raw]
- `erms_magauto_nocc.png` — RMS ellipticity versus `MAG_AUTO` without colour cuts.[^raw]
- `erms_redshift_bright.png` — RMS ellipticity as a function of redshift for the bright galaxy subsample.[^raw]
- `erms_redshift_faint.png` — RMS ellipticity as a function of redshift for the faint galaxy subsample.[^raw]
- `erms_sn_cc.png` — RMS ellipticity versus signal-to-noise ratio for colour-cut galaxies.[^raw]
- `erms_sn_nocc.png` — RMS ellipticity versus signal-to-noise ratio without colour cuts.[^raw]

[^raw]: Schrabback, T. (2018). "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey." 2018MNRAS.474.2635S.
