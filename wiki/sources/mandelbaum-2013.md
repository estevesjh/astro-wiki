---
type: Source
title: "Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7"
description: "Combines large-scale galaxy-galaxy weak lensing and galaxy clustering via the annular differential surface density in SDSS DR7 to constrain matter clustering amplitude and break CMB parameter degeneracies."
tags: ["weak-lensing", "galaxy-clustering", "cosmological-parameters", "sdss"]
aliases: ["2013MNRAS.432.1544M", "1207.1120"]
bibcode: "2013MNRAS.432.1544M"
arxiv: "1207.1120"
doi: "10.1093/mnras/stt572"
year: 2013
first_author: "Mandelbaum, Rachel"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:25Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.432.1544M"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.432.1544M"
    title: "Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7"
    author: "human:mandelbaum"
    last_modified: "2013-01-01T00:00:00Z"
---

# Mandelbaum (2013): Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7

## Summary

This paper presents a proof-of-concept cosmological analysis combining large-scale galaxy-galaxy weak lensing and galaxy clustering measurements from spectroscopic galaxy samples in the Sloan Digital Sky Survey Data Release 7 ([SDSS](../entities/sdss.md) DR7).[^raw] Rather than using cosmic shear auto-correlations—which are susceptible to additive shape systematics and intrinsic alignments—the method cross-correlates foreground lens galaxy positions with background galaxy shears and combines the result with the galaxy auto-correlation to recover the underlying matter clustering while marginalizing over galaxy bias.[^raw]

To eliminate sensitivity to poorly understood small-scale halo occupation physics and baryonic feedback within halo virial radii, the analysis generalizes the annular differential surface density (ADSD) statistic $\Upsilon(R; R_0)$ introduced by Baldauf et al. (2010), explicitly removing information below $R_0 = 2\,h^{-1}\mathrm{Mpc}$ for lensing and $R_0 = 4\,h^{-1}\mathrm{Mpc}$ for clustering.[^raw] On these larger scales, the galaxy-matter cross-correlation coefficient $r_{\mathrm{cc}}$ approaches unity, with small residual deviations modeled via perturbation theory and a non-linear galaxy bias parameter $b_2$ constrained by the galaxy clustering data.[^raw]

Applying this framework to three non-overlapping spectroscopic samples over $7131\,\mathrm{deg}^2$ at $z < 0.47$, the authors constrain the low-redshift amplitude of matter fluctuations to $\sim 6$ per cent precision and demonstrate that combining these measurements with [WMAP](../entities/wmap.md) 7-year CMB data breaks major degeneracies in $\sigma_8$, $\Omega_m$, $H_0$, $w_{\mathrm{de}}$, and $\sum m_\nu$.[^raw]

## Key Claims & Measurements

- **Survey footprint and lens samples:** The analysis uses three non-overlapping SDSS DR7 spectroscopic samples covering $7131\,\mathrm{deg}^2$: a lower-luminosity Main galaxy sample ($z < 0.155$, $69150$ galaxies, mean redshift $0.11$), an intermediate-redshift Luminous Red Galaxy (LRG) sample ($0.16 < z < 0.36$, $62150$ galaxies, mean redshift $0.28$), and a high-redshift LRG sample ($0.36 < z < 0.47$, $35088$ galaxies, mean redshift $0.40$).[^raw]
- **Scale cuts:** Small-scale information is strictly removed below $R_0 = 2\,h^{-1}\mathrm{Mpc}$ for galaxy-galaxy lensing and $R_0 = 4\,h^{-1}\mathrm{Mpc}$ for galaxy clustering, corresponding to scales $> 3 r_{\mathrm{vir}}$ for the halo masses in the sample.[^raw]
- **Scale-dependent galaxy bias:** Luminous LRG samples with large-scale bias $\approx 2$ exhibit a clear detection of scale-dependent galaxy bias consistent with theoretical expectations, whereas the lower-luminosity sample with large-scale bias $\approx 1.25$ shows no evidence for scale-dependent bias.[^raw]
- **Lensing + clustering cosmological constraint:** In a flat $\Lambda$CDM model with fixed $n_s = 0.96$ and $h = 0.7$ and marginalizing over non-linear galaxy bias and lensing calibration nuisance parameters, the best-constrained combination is $\sigma_8 (\Omega_m / 0.25)^{0.57} = 0.80 \pm 0.05$ ($1\sigma$, statistical $+$ systematic), with comparable statistical and systematic (photometric redshift and shear calibration) error contributions.[^raw]
- **Joint constraint with WMAP7 (flat $\Lambda$CDM):** Combining SDSS DR7 lensing and clustering with WMAP7 CMB data yields $\Omega_m = 0.270^{+0.030}_{-0.027}$ and $\sigma_8 = 0.810 \pm 0.029$, tightening constraints on $\sigma_8$, $\Omega_m$, $H_0$, $w_{\mathrm{de}}$, and $\sum m_\nu$ by $30\text{--}80$ per cent relative to CMB data alone (while providing little additional constraint on $n_s$).[^raw]
- **Consistency with CFHTLS cosmic shear:** The $\sigma_8(\Omega_m/0.25)^{0.57} = 0.80 \pm 0.05$ constraint is consistent with [CFHTLS](../entities/cfhtls.md) tomographic cosmic shear ($\sigma_8(\Omega_m/0.27)^{0.46 \pm 0.02} = 0.774^{+0.032}_{-0.041}$).[^raw]
- **Comparison with small-scale HOD analyses:** The result is consistent with small-scale SDSS Main sample lensing+clustering (Cacciato et al. 2012; $\Omega_m = 0.278^{+0.023}_{-0.026}$, $\sigma_8 = 0.763^{+0.064}_{-0.049}$ at 95\% CL), but shows a $\sim 2.5\sigma$ tension with the cluster mass-to-number and clustering analysis of Tinker et al. (2012) ($\sigma_8(\Omega_m/0.25)^{0.5} = 0.93 \pm 0.05$), which diminishes when both are combined with CMB data.[^raw]

## Key Equations & Formalism

- **Galaxy-galaxy lensing excess surface mass density ($\Delta\Sigma$):**
  $$\Delta\Sigma(R) = \gamma_t(R)\Sigma_c = \overline{\Sigma}(<R) - \Sigma(R)$$
  where $\gamma_t(R)$ is the tangential shear of background source galaxies, $\Sigma(R)$ is the projected surface mass density around lenses, $\overline{\Sigma}(<R)$ is the mean surface density within radius $R$, and $\Sigma_c$ is the comoving critical surface density.[^raw]
- **Comoving critical surface density:**
  $$\Sigma_c = \frac{c^2}{4\pi G} \frac{D_A(z_s)}{D_A(z_l) D_A(z_l, z_s) (1+z_L)^2}$$
  where $D_A(z_l)$, $D_A(z_s)$, and $D_A(z_l, z_s)$ are angular diameter distances to the lens, to the source, and between lens and source, respectively.[^raw]
- **Two-point galaxy-matter and galaxy-galaxy relations:**
  $$\zeta_{\mathrm{gm}} = b^{(\zeta)} r_{\mathrm{cc}}^{(\zeta)} \zeta_{\mathrm{mm}}, \qquad \zeta_{\mathrm{gg}} = b^{(\zeta)2} \zeta_{\mathrm{mm}} = \frac{b^{(\zeta)}}{r_{\mathrm{cc}}^{(\zeta)}} \zeta_{\mathrm{gm}}$$
  where $\zeta$ denotes a 2-point statistic, $b^{(\zeta)}$ is the scale-dependent galaxy bias, and $r_{\mathrm{cc}}^{(\zeta)} = \zeta_{\mathrm{gm}} / \sqrt{\zeta_{\mathrm{mm}}\zeta_{\mathrm{gg}}}$ is the galaxy-matter cross-correlation coefficient.[^raw]
- **Matter clustering recovery from combined observables:**
  $$\bar{\rho}_{\mathrm{m}}^2 \frac{\zeta_{\mathrm{gm}}^2}{\zeta_{\mathrm{gg}}} = \bar{\rho}_{\mathrm{m}}^2 [r_{\mathrm{cc}}^{(\zeta)}]^2 \zeta_{\mathrm{mm}}$$
  showing that combining lensing (proportional to $\bar{\rho}_{\mathrm{m}}\zeta_{\mathrm{gm}}$) and clustering eliminates linear galaxy bias and isolates $\bar{\rho}_{\mathrm{m}}^2 \zeta_{\mathrm{mm}}$ when $r_{\mathrm{cc}}^{(\zeta)} \approx 1$.[^raw]
- **Annular differential surface density (ADSD):**
  $$\Upsilon(R; R_0) = \Delta\Sigma(R) - \left(\frac{R_0}{R}\right)^2 \Delta\Sigma(R_0) = \frac{2}{R^2}\int_{R_0}^{R} \mathrm{d}R'\, R'\Sigma(R') - \frac{1}{R^2}\left[R^2\Sigma(R) - R_0^2\Sigma(R_0)\right]$$
  which explicitly removes all projected surface density information from scales $R < R_0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_{\mathrm{mm}}(\mathbf{r})$ | 3D matter auto-correlation function | dimensionless |
| $\xi_{\mathrm{gg}}(r)$ | 3D galaxy auto-correlation function | dimensionless |
| $\xi_{\mathrm{gm}}(\mathbf{r})$ | 3D galaxy-matter cross-correlation function | dimensionless |
| $b^{(\zeta)}$ | Scale-dependent galaxy bias for statistic $\zeta$ | dimensionless |
| $b_2$ | Non-linear galaxy bias parameter | dimensionless |
| $r_{\mathrm{cc}}^{(\zeta)}$ | Galaxy-matter cross-correlation coefficient | dimensionless |
| $\Sigma(R)$ | Projected surface mass density | comoving |
| $\Delta\Sigma(R)$ | Excess surface mass density | comoving |
| $\Sigma_c$ | Critical surface mass density | comoving |
| $\gamma_t(R)$ | Tangential shear distortion | dimensionless |
| $\Upsilon(R; R_0)$ | Annular differential surface density (ADSD) | comoving |
| $R_0$ | Minimum transverse separation cutoff | $h^{-1}\mathrm{Mpc}$ (comoving) |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\mathrm{Mpc}$ spheres | dimensionless |
| $\Omega_m$ | Present-day matter density parameter | dimensionless (fiducial $0.25$) |

## Data, Mocks & Tools Used

- [SDSS](../entities/sdss.md) — SDSS DR7 spectroscopic Main and LRG lens samples and background source galaxy shape/photo-$z$ catalogs over $7131\,\mathrm{deg}^2$.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 CMB data combined with SDSS DR7 lensing and clustering to break parameter degeneracies.[^raw]
- [GADGET-2](../entities/gadget-2.md) — $N$-body simulation code acknowledged for simulation tests.[^raw]

## Entities Mentioned

- [SDSS](../entities/sdss.md) — Primary source of DR7 spectroscopic lens samples and weak-lensing background catalogs.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 CMB dataset combined in joint cosmological parameter fits.[^raw]
- [CFHTLS](../entities/cfhtls.md) — External cosmic shear survey compared against the SDSS DR7 $\sigma_8$–$\Omega_m$ constraint.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Cited for classification of geometric vs. structure-growth cosmological probes.[^raw]
- [HSC](../entities/hsc.md) — Future wide-field weak lensing survey noted as a target application for this method.[^raw]
- [DES](../entities/des.md) — Future wide-field weak lensing survey noted as a target application.[^raw]
- [KiDS](../entities/kids.md) — Future wide-field weak lensing survey noted as a target application.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Future wide-field survey noted as a target application.[^raw]
- [Rubin/LSST](../entities/rubin-lsst.md) — Next-generation lensing survey noted as a target application.[^raw]
- [Euclid](../entities/euclid.md) — Next-generation space lensing survey noted as a target application.[^raw]
- [WFIRST](../entities/wfirst.md) — Next-generation space lensing survey noted as a target application.[^raw]

## Concepts Covered

- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Core lensing observable $\Delta\Sigma(R)$ from which $\Upsilon(R; R_0)$ is constructed.[^raw]
- **Annular Differential Surface Density** (`concepts/annular-differential-surface-density`, candidate) — Compensated statistic $\Upsilon(R; R_0)$ that removes small-scale halo information below $R_0$.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md) — Linear and scale-dependent ($b_2$) bias relating galaxy and matter clustering, marginalized over in cosmology fits.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Contrasted with galaxy-galaxy lensing regarding additive shear systematics and intrinsic alignments.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Systematic affecting cosmic shear that is suppressed in galaxy-galaxy lensing when lens-source photo-$z$ separation is effective.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN/gas-physics effects at $k \sim 1\,h\,\mathrm{Mpc}^{-1}$ avoided by choosing $R_0 > 3 r_{\mathrm{vir}}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Small-scale modeling approach avoided by the $\Upsilon(R; R_0)$ scale cut, and compared via external SDSS/cluster studies.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source of systematic uncertainty in lensing calibration and lens-source separation.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameter $w_{\mathrm{de}}$ constrained when combining SDSS DR7 with WMAP7.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Geometric probe noted for future combination with lensing+clustering growth constraints.[^raw]

## Limitations & Caveats

- **Increased statistical uncertainty from scale cuts:** Removing small-scale information below $R_0 = 2\,h^{-1}\mathrm{Mpc}$ (lensing) and $4\,h^{-1}\mathrm{Mpc}$ (clustering) trades higher statistical errors for reduced theoretical/baryonic systematics.[^raw]
- **Lensing calibration systematics:** Photometric redshift errors and shear calibration uncertainties contribute comparably to statistical errors in the $\sim 6$ per cent $\sigma_8(\Omega_m/0.25)^{0.57}$ error budget.[^raw]
- **Fixed cosmological parameters in lensing-only fits:** The standalone $\sigma_8(\Omega_m/0.25)^{0.57}$ constraint fixes $n_s = 0.96$ and $h = 0.7$ in a flat $\Lambda$CDM model (and assumes fiducial $\Omega_m = 0.25, \Omega_\Lambda = 0.75$ for distance-dependent observables).[^raw]
- **Residual baryonic effects:** Although $\sim 1$ per cent baryonic contamination at $k \sim 0.3\,h\,\mathrm{Mpc}^{-1}$ is subdominant to current observational errors, future surveys with higher precision may need to model baryonic effects on the correlation function directly.[^raw]
- **Photo-$z$ lens-source separation requirement:** Intrinsic alignment contamination is absent from galaxy-galaxy lensing only insofar as photometric redshifts cleanly separate background sources from foreground lenses.[^raw]

## Key Figures

- `areacoverage.eps` — Survey sky area coverage of the SDSS DR7 sample.[^raw]
- `bplots.eps` — Galaxy bias constraints across the lens samples.[^raw]
- `corrcovgg.eps` — Correlation matrix of the galaxy clustering covariance.[^raw]
- `corrcovgg.smooth.eps` — Smoothed correlation matrix of the galaxy clustering covariance.[^raw]
- `corrcovgm.eps` — Correlation matrix of the galaxy-galaxy lensing covariance.[^raw]
- `corrcovgm.smooth.eps` — Smoothed correlation matrix of the galaxy-galaxy lensing covariance.[^raw]
- `mixed_s8_om.eps` — Cosmological parameter constraints in the $\sigma_8$–$\Omega_m$ plane.[^raw]
- `r_cc_xi.eps` — Behavior of the galaxy-matter cross-correlation coefficient $r_{\mathrm{cc}}$ as a function of scale.[^raw]
- `ups_gg_model.eps` — Measured galaxy clustering $\Upsilon_{\mathrm{gg}}$ compared with model predictions.[^raw]
- `ups_gm_model.eps` — Measured galaxy-galaxy lensing $\Upsilon_{\mathrm{gm}}$ compared with model predictions.[^raw]
- `wkwot31c_fig1.eps` — Cosmological parameter constraint contours (figure 1 of WMAP/external comparison).[^raw]
- `wkwot31c_fig2.eps` — Cosmological parameter constraint contours (figure 2 of WMAP/external comparison).[^raw]
- `wkwot31c_fig3.eps` — Cosmological parameter constraint contours (figure 3 of WMAP/external comparison).[^raw]
- `wkwot31c_fig4.eps` — Cosmological parameter constraint contours (figure 4 of WMAP/external comparison).[^raw]
- `wot31c_fig1.eps` — Additional cosmological parameter constraint contours.[^raw]

[^raw]: Mandelbaum, Rachel (2013). "Cosmological parameter constraints from galaxy-galaxy lensing and galaxy clustering with the SDSS DR7." 2013MNRAS.432.1544M.
