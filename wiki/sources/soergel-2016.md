---
type: Source
title: "Detection of the kinematic Sunyaev-Zel'dovich effect with DES Year 1 and SPT"
description: "First detection of the pairwise kinematic Sunyaev-Zel'dovich effect using photometric cluster redshifts, combining DES Year 1 redMaPPer clusters with SPT-SZ 150 GHz CMB maps at 4.2 sigma significance."
tags: ["cluster-cosmology", "ksz-effect", "sunyaev-zeldovich"]
aliases: ["2016MNRAS.461.3172S", "1603.03904"]
bibcode: "2016MNRAS.461.3172S"
arxiv: "1603.03904"
doi: "10.1093/mnras/stw1455"
year: 2016
first_author: "Soergel, B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.461.3172S"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.461.3172S"
    title: "Detection of the kinematic Sunyaev-Zel'dovich effect with DES Year 1 and SPT"
    author: "human:soergel"
    last_modified: "2016-01-01T00:00:00Z"
---

# Soergel (2016): Detection of the kinematic Sunyaev-Zel'dovich effect with DES Year 1 and SPT

## Summary
This paper reports a $4.2\sigma$ detection of the pairwise kinematic Sunyaev-Zel'dovich (kSZ) effect by cross-correlating a photometric galaxy cluster catalogue from Dark Energy Survey (DES) Year 1 data with 150 GHz cosmic microwave background (CMB) temperature maps from the South Pole Telescope Sunyaev-Zel'dovich (SPT-SZ) survey.[^raw] It represents the first detection of the large-scale pairwise motion of galaxy clusters using photometric redshifts rather than spectroscopic redshifts.[^raw] The analysis uses [redMaPPer](../entities/redmapper.md) clusters in the richness range $20 < \tilde{\lambda} < 60$ and redshift range $0.1 < z < 0.8$ across an effective overlapping sky area of $\sim 1,200\text{ deg}^2$ (reduced by $10\text{--}15\%$ from $\sim 1,400\text{ deg}^2$ due to boundary effects and bright star masking).[^raw]

To isolate the weak kSZ signal from dominant contaminants—thermal Sunyaev-Zel'dovich (tSZ) emission, primary CMB fluctuations, foregrounds, and instrumental noise—the authors apply a matched filter to the 150 GHz SPT-SZ maps at the cluster positions and compute a differential pairwise estimator as a function of comoving pair separation $r$.[^raw] They construct an analytic theoretical template for the mean pairwise cluster velocity $v_{12}(r)$ on linear and mildly non-linear scales, incorporating a Gaussian smoothing factor to model the small-scale signal dilution caused by photometric redshift uncertainties ($\sigma_{d_c} \simeq 50\text{ Mpc}$).[^raw]

The methodology is validated against mock cluster catalogues and CMB maps from the high-resolution kSZ simulations of Flender et al. (2015), demonstrating unbiased recovery of the true mean optical depth within statistical uncertainties.[^raw] Fitting the observed pairwise kSZ signal to the analytic template yields an average central Thomson optical depth of $\bar{\tau}_e = (3.75 \pm 0.89) \times 10^{-3}$, which translates at the fiducial filtering scale ($\theta_c = 0.5'$) to a cluster gas fraction within $R_{500}$ of $f_{\mathrm{gas}}^{500} = 0.080 \pm 0.019~(\mathrm{stat.})$, consistent with X-ray observations and simulations.[^raw]

## Key Claims & Measurements
- **Pairwise kSZ detection significance:** Detected at $4.2\sigma$ statistical significance combining [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($20 < \tilde{\lambda} < 60$, $0.1 < z < 0.8$) with [SPT-SZ](../entities/spt-sz.md) 150 GHz maps over $\sim 1,200\text{ deg}^2$.[^raw]
- **Average central optical depth:** $\bar{\tau}_e = (3.75 \pm 0.89) \times 10^{-3}$ at the fiducial matched-filter scale $\theta_c = 0.5'$ (assuming fixed Planck 2015 cosmology and Tinker halo bias).[^raw]
- **Cluster gas fraction:** Translating $\bar{\tau}_e$ at $\theta_c = 0.5'$ gives a gas mass fraction within $R_{500}$ of $f_{\mathrm{gas}}^{500} = 0.080 \pm 0.019~(\mathrm{stat.})$, in agreement with X-ray measurements and hydrodynamic/kSZ simulations.[^raw]
- **Photo-$z$ dilution scale:** Photometric redshift uncertainties in the DES Y1 sample correspond to an rms comoving distance uncertainty of $\sigma_{d_c} \simeq 50\text{ Mpc}$, diluting the pairwise signal at $r \lesssim 50\text{ Mpc}$.[^raw]
- **Robustness and redshift splits:** The kSZ signal is detected at comparable significance across a broad range of filtering scales, two different gas profile assumptions, and two independent redshift bins, with no evidence for redshift evolution of the kSZ amplitude.[^raw]
- **Low-richness extension:** Extending the sample down to $10 < \tilde{\lambda} < 60$ yields a slightly lower detection significance despite the larger cluster count, attributed to higher catalogue impurity/incompleteness, centring uncertainties, and larger photo-$z$ errors.[^raw]
- **Future forecasts:** Replacing photo-$z$ with spectroscopic redshifts for the $10 < \tilde{\lambda} < 60$ sample would yield a $\sim 9\sigma$ detection with current CMB data; combining AdvACTPol with [DESI](../entities/desi.md) is forecast to reach $20\sigma$ ($27\text{--}57\sigma$ optimistically).[^raw]

## Key Equations & Formalism
- **Single-cluster kSZ temperature shift:**
  $$\frac{\Delta T}{T_{\mathrm{CMB}}}(\hat{\mathbf{n}}_i) = -\tau_{e,i}\,\frac{\hat{\mathbf{r}}_i \cdot \mathbf{v}_i}{c}$$
  where $\tau_{e,i} = \int \mathrm{d}l\,n_{e,i}(\mathbf{r})\,\sigma_T$ is the Thomson optical depth, $\hat{\mathbf{r}}_i \cdot \mathbf{v}_i$ is the line-of-sight cluster velocity, and $c$ is the speed of light.[^raw]
- **Density-velocity correlation function:**
  $$\xi^{\delta v}(r,a) \equiv \langle \delta(\mathbf{x})\,\hat{\mathbf{r}}\cdot\mathbf{v}(\mathbf{x}+\mathbf{r})\rangle = -\frac{aHf}{2\pi^2}\int_0^\infty \mathrm{d}k\,k\,P(k,a)\,j_1(kr)$$
  where $a$ is the scale factor, $H$ is the Hubble rate, $f \equiv \mathrm{d}\ln D / \mathrm{d}\ln a$ is the linear growth rate, $P(k,a)$ is the matter power spectrum, and $j_1$ is the spherical Bessel function of order one.[^raw]
- **Mean pairwise halo velocity:**
  $$v_{12}(r,a) \simeq \frac{2\,b\,\xi^{\delta v}(r,a)}{1 + b^2\,\xi(r,a)}$$
  where $b$ is the mass-averaged linear halo bias and $\xi(r,a)$ is the matter two-point correlation function.[^raw]
- **Pairwise kSZ template with photo-$z$ dilution:**
  $$T_{\mathrm{pkSZ}}(r,a) = \bar{\tau}_e\,\frac{T_{\mathrm{CMB}}}{c}\,\frac{2\,b\,\xi^{\delta v}(r,a)}{1 + b^2\,\xi(r,a)}\times\left[1 - \exp\left(-\frac{r^2}{2\,\sigma_r^2}\right)\right]$$
  where $\bar{\tau}_e$ is the average optical depth of the cluster sample and $\sigma_r = \sqrt{2}\,\sigma_{d_c}$ is the rms pair-separation smoothing scale from photo-$z$ errors.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta T / T_{\mathrm{CMB}}$ | Fractional CMB temperature shift from kSZ | dimensionless |
| $\tau_{e,i}$ | Line-of-sight Thomson optical depth of cluster $i$ | dimensionless |
| $\bar{\tau}_e$ | Average central optical depth of the cluster sample | dimensionless |
| $v_{12}(r)$ | Mean pairwise relative velocity of cluster pairs | $\mathrm{km\,s^{-1}}$ ($v_{12} < 0$ for infall) |
| $T_{\mathrm{pkSZ}}(r)$ | Pairwise kSZ temperature amplitude template | $\mu\mathrm{K}$ (or dimensionless $\times T_{\mathrm{CMB}}$) |
| $b$ | Mass-averaged linear halo bias | dimensionless |
| $f$ | Linear growth rate $\mathrm{d}\ln D / \mathrm{d}\ln a$ | dimensionless |
| $\xi(r, a)$ | Matter two-point correlation function | dimensionless |
| $\xi^{\delta v}(r, a)$ | Matter density-velocity correlation function | $\mathrm{km\,s^{-1}}$ |
| $\sigma_{d_c}$ | RMS comoving distance uncertainty from photo-$z$ | $\mathrm{Mpc}$ |
| $\sigma_r$ | Pair separation smoothing scale ($\sqrt{2}\,\sigma_{d_c}$) | $\mathrm{Mpc}$ |
| $\tilde{\lambda}$ | [redMaPPer](../entities/redmapper.md) optical richness | dimensionless |
| $\theta_c$ | Matched-filter angular core scale | $\mathrm{arcmin}$ |
| $f_{\mathrm{gas}}^{500}$ | Cluster gas mass fraction within $R_{500}$ | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 1](../entities/des-y1.md) — [redMaPPer](../entities/redmapper.md) photometric galaxy cluster catalogue ($20 < \tilde{\lambda} < 60$, $0.1 < z < 0.8$) over $\sim 1,200\text{ deg}^2$ effective overlap area.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — 150 GHz matched-filtered CMB temperature maps covering the DES overlap region.[^raw]
- [CAMB](../entities/camb.md) — Linear matter power spectrum $P(k)$ computed via `pycamb` with a $3~h^{-1}\text{Mpc}$ spherical top-hat smoothing filter.[^raw]
- **hmf** (`entities/hmf`, candidate) — Evaluation of the Tinker et al. (2008) halo mass function for mass-averaged halo bias.[^raw]
- **Flender et al. (2015) kSZ simulations** — High-resolution mock cluster catalogues and CMB maps used to validate the pairwise template, photo-$z$ dilution model, and systematic error budget.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the cluster sample via [Dark Energy Camera (DECam)](../entities/decam.md) on the Blanco Telescope.
- [DES Year 1](../entities/des-y1.md) — Primary cluster catalogue dataset used in this measurement.
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — CMB experiment providing the 150 GHz temperature maps.
- [redMaPPer](../entities/redmapper.md) — Optical red-sequence cluster finder used to construct the DES Y1 cluster catalogue.
- [Planck Collaboration](../entities/planck.md) — Source of the fiducial 2015 cosmological parameters (TT+TE+EE+lowP) and prior pairwise kSZ evidence.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Prior first kSZ detection (Hand et al. 2012) and future AdvACTPol forecasts.
- [BOSS](../entities/boss.md) — Spectroscopic galaxy/cluster catalogue used in the Hand et al. (2012) kSZ detection.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Central Galaxy Catalog used in Planck kSZ analyses.
- [SPT-3G](../entities/spt-3g.md) — Next-generation CMB experiment forecast for high-precision pairwise kSZ measurements.
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Future spectroscopic survey forecast for $20\text{--}57\sigma$ kSZ detections with AdvACTPol.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future deep optical survey expected to improve photometric redshift performance for kSZ studies.

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Use of cluster peculiar velocities and kSZ amplitude ($b\,\bar{\tau}_e\,f\,\sigma_8^2$) to probe growth and cluster astrophysics.
- [Optical richness estimator ($\lambda$)](../concepts/cluster-richness.md) — Richness selection ($20 < \tilde{\lambda} < 60$ and $10 < \tilde{\lambda} < 60$ extension) and impurity/incompleteness effects at low richness.
- [Photometric redshift estimation and calibration](../concepts/photometric-redshifts.md) — Modelling comoving distance errors ($\sigma_{d_c} \simeq 50\text{ Mpc}$) and small-scale pairwise signal dilution.
- [Halo mass function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used to compute mass-averaged halo bias.
- [Halo model](../concepts/halo-model.md) — Linear halo bias and two-point correlation formalism for pairwise streaming velocities.
- [Cluster miscentering](../concepts/miscentering.md) — Investigation of centring uncertainties on the recovered kSZ amplitude in simulations and low-richness samples.
- [Redshift-space distortions](../concepts/redshift-space-distortions.md) — Comparison of kSZ $f\sigma_8^2$ sensitivity with RSD $f\sigma_8$ constraints to break growth-amplitude degeneracies.
- [Baryonic feedback](../concepts/baryonic-feedback.md) — Connection of $\bar{\tau}_e$ and $f_{\mathrm{gas}}^{500}$ to missing baryons and intra-cluster gas physics.

## Limitations & Caveats
- **Photometric redshift dilution:** Photo-$z$ errors ($\sigma_{d_c} \simeq 50\text{ Mpc}$) severely suppress the pairwise kSZ signal on separations $r \lesssim 50\text{ Mpc}$, where the intrinsic pairwise velocity is largest, limiting the overall signal-to-noise.[^raw]
- **Unbiased velocity & linearity assumptions:** The analytic template neglects three-point correlations, approximates $\xi_h \approx b^2\xi$, and assumes haloes have unbiased velocities—an assumption that breaks down at $r \lesssim 50\text{ Mpc}$ (though those scales are already suppressed by photo-$z$ errors).[^raw]
- **Factorization ansatz:** Writing $T_{\mathrm{pkSZ}} \propto \bar{\tau}_e v_{12}$ implicitly assumes $\langle \tau_e v \rangle \simeq \langle \tau_e \rangle \langle v \rangle$.[^raw]
- **Astrophysics-cosmology degeneracy:** A single-frequency pairwise kSZ measurement constrains only the product $b\,\bar{\tau}_e\,f\,\sigma_8^2$, requiring external cosmological priors (here Planck 2015) and a bias prescription to infer $\bar{\tau}_e$, or external $\bar{\tau}_e$ and $b$ constraints to measure cosmology.[^raw]
- **Low-richness systematics:** Extending the catalogue to $10 < \tilde{\lambda} < 60$ degrades detection significance due to increased optical impurity, incompleteness, centring offsets, and larger photo-$z$ uncertainties.[^raw]

## Key Figures
- `y1a1_v6_4_moll_spt_footprint2.pdf` — Sky footprint showing the $\sim 1,200\text{ deg}^2$ effective overlap between DES Y1 and SPT-SZ.[^raw]
- `redmapper_lambda_gold_final.pdf` — Richness distribution of the DES Y1 redMaPPer cluster sample.
- `redmapper_z_gold_final.pdf` — Redshift distribution of the DES Y1 redMaPPer cluster sample.
- `veltheory_pairwise_band.pdf` — Theoretical prediction for the pairwise velocity signal.
- `ksz_sim_kszonly_full_+zerr_final_notSZ.pdf` — Validation of the pairwise kSZ template on simulations with photo-$z$ errors and no tSZ contamination.
- `ksz3only_zerr_final.pdf` — Simulation test isolating the kSZ signal with redshift errors.
- `ksz_gold_lgt20_thetac0p5.pdf` — Main pairwise kSZ measurement for the $\tilde{\lambda} > 20$ sample at fiducial filter scale $\theta_c = 0.5'$.
- `ksz_gold_lgt20_thetac0p5_zsplit.pdf` — Pairwise kSZ measurement split into two redshift bins.
- `ksz_gold_lgt20_thetac0p5_nulltests.pdf` — Null tests for the fiducial $\tilde{\lambda} > 20$, $\theta_c = 0.5'$ measurement.
- `cov_JK_lgt20_gold.pdf` — Jackknife covariance matrix for the $\tilde{\lambda} > 20$ pairwise kSZ measurement.
- `ksz_gold_systchecks90.pdf` — Systematic checks (including Galactic dust extinction and DES observing conditions).
- `shuffletest_lgt20_gold.pdf` — Shuffle test assessing random/null signal expectations for the $\tilde{\lambda} > 20$ sample.
- `temp-evol_gold_twopanels.pdf` — Two-panel comparison of kSZ amplitude across redshift bins.
- `ksz_interpretation_photoz_2panels.pdf` — Two-panel astrophysical interpretation of the measured optical depth and gas fraction.
- `ksz_appendix_errtests.pdf` — Appendix error and covariance validation tests.

[^raw]: Soergel, B. (2016). "Detection of the kinematic Sunyaev-Zel'dovich effect with DES Year 1 and SPT." 2016MNRAS.461.3172S.
