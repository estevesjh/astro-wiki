---
type: Source
title: "The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs"
description: "Measurement of the large-scale radial velocity power spectrum at 10-sigma (11-sigma combined with the auto-spectrum) by cross-correlating 2D kSZ-reconstructed velocities from ACT DR6 and DESI DR9 LRGs with continuity-equation velocities from DESI DR10 LRGs, yielding constraints on velocity bias and local primordial non-Gaussianity."
tags: ["cosmology", "ksz", "primordial-non-gaussianity"]
aliases: ["2026JCAP...09..100M", "2511.15701"]
bibcode: "2026JCAP...09..100M"
arxiv: "2511.15701"
doi: "10.48550/arXiv.2511.15701"
year: 2026
first_author: "McCarthy, Fiona"
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026JCAP...09..100M"
sources:
  - id: "raw"
    resource: "../../raw/2026JCAP...09..100M"
    title: "The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs"
    author: "human:mccarthy"
    last_modified: "2026-01-01T00:00:00Z"
---

# McCarthy (2026): The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs

## Summary
This work performs a 2-dimensional tomographic kinematic Sunyaev–Zel'dovich (kSZ) velocity reconstruction using public ACT DR6+*Planck* component-separated temperature maps and small-scale photometric luminous red galaxies (LRGs) from DESI Legacy Survey DR9, cross-correlating the resulting velocity field $v^{\mathrm{kSZ}}$ with a continuity-equation radial velocity field $v^{\mathrm{cont}}$ reconstructed from DESI DR10 extended LRGs.[^raw] Working in the 2D formalism of $\left<T_{\mathrm{ACT-DR6}}^{S} g_{\mathrm{DESI-LRG}}^{S} g_{\mathrm{DESI-LRG}}^{L}\right>$, the analysis subdivides the $0.4 < z^{\mathrm{photo}} < 1.01$ galaxy sample into up to $N=16$ tomographic redshift bins to minimize line-of-sight velocity cancellation over the $\sim 200\,\mathrm{Mpc}$ velocity coherence length and validates the continuity-equation pipeline on $N$-body simulations.[^raw]

The cross-spectrum $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{cont}}}$ is detected at $\sim 10\sigma$ significance, and combining it with a $2.1\sigma$ measurement of the kSZ velocity auto-spectrum $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{kSZ}}}$ yields an $11\sigma$ constraint on the velocity bias $b_v = 0.33 \pm 0.03$ relative to an IllustrisTNG+HOD-calibrated theory model.[^raw] By fitting a scale-dependent galaxy bias model to the velocity cross-correlation, the authors constrain local primordial non-Gaussianity $f_{\mathrm{NL}}^{\mathrm{loc}}$ and carry out frequency-dependent foreground tests comparing minimum-variance NILC, tSZ-deprojected NILC, and Compton-$y$ null maps.[^raw]

## Key Claims & Measurements
- **Cross-spectrum detection:** The cross-correlation $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{cont}}}$ between the kSZ-reconstructed velocity and the DESI DR10 continuity-equation velocity is detected at $\sim 10\sigma$ significance, with a good fit to the scale-independent theory model.[^raw]
- **Auto-spectrum and combined velocity bias:** The kSZ velocity auto-spectrum $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{kSZ}}}$ is measured at $2.1\sigma$ significance, yielding $b_v = 0.26_{-0.05}^{+0.11}$; combining the cross- and auto-spectra gives $b_v = 0.33 \pm 0.03$ ($11\sigma$), indicating at high significance that the IllustrisTNG+HOD theory model is an incomplete description of the true astrophysics.[^raw]
- **Local primordial non-Gaussianity:** Fitting scale-dependent galaxy bias yields $f_{\mathrm{NL}}^{\mathrm{loc}} = -180^{+61}_{-86}$ (and $-264 < f_{\mathrm{NL}} < -109$) at 67% confidence, remaining consistent with zero at 95% ($2\sigma$) confidence; the broader uncertainty relative to 3D reconstructions on similar data is attributed to the use of a higher minimum wavenumber $k_{\mathrm{min}}$.[^raw]
- **Foreground contamination tests:** Using tSZ-deprojected NILC and blackbody-deprojected Compton-$y$ maps reveals no evidence for frequency-dependent foreground contamination in $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{cont}}}$, whereas $C_L^{v^{\mathrm{kSZ}}g}$ exhibits foreground bias concentrated on equal-redshift diagonal bins (dropping the diagonal shifts $b_v$ by $\sim 1\sigma$, a $2.2\sigma$ shift under the $\sigma_\Delta^2 \sim \sigma_a^2 - \sigma_b^2$ test).[^raw]
- **Small-scale sample statistics:** The DESI DR9 small-scale LRG sample over $0.4 < z^{\mathrm{photo}} < 1.01$ contains 27,253,833 objects in four calibrated tomographic bins (out of 33,735,219 total) across $44.1\%$ of the sky, with an overall number density of $0.22638\,\mathrm{arcmin}^{-2}$ ($0.22149\,\mathrm{arcmin}^{-2}$ in SGC, $0.23038\,\mathrm{arcmin}^{-2}$ in NGC) and photo-$z$ scatter $\sigma_z/(1+z) \sim 0.026$.[^raw]
- **CMB footprint and cluster masking:** The ACT DR6+*Planck* NILC map (Gaussian beam $\mathrm{FWHM} = 1.6^\prime$) covers $30.1\%$ of the sky, reduced to $29.7\%$ after masking 4,195 ACT DR5 tSZ clusters with $5^\prime$ radius circles (apodized at $5^\prime$, removing $0.46\%$ of the full sky / $1.4\%$ of the ACT footprint).[^raw]

## Key Equations & Formalism
- **Tomographic galaxy overdensity projection:** Number counts $g_\alpha(\hat{n})$ in HEALPix pixels ($N_{\mathrm{side}}=4096$) for redshift bin $\alpha$ are converted to overdensity via
  $$\delta^{g}_{\alpha}(\hat{n}) = \frac{g_\alpha(\hat{n}) - \bar{n}_\alpha}{\bar{n}_\alpha}$$
  where $\bar{n}_\alpha$ is the mean galaxy number density in the observed footprint of bin $\alpha$.[^raw]
- **kSZ velocity reconstruction bispectrum combination:** Large-scale radial velocities are reconstructed from small-scale mode-coupling between CMB temperature and galaxy overdensity, and correlated with a large-scale tracer:
  $$\left<T_{\mathrm{ACT-DR6}}^{S} g_{\mathrm{DESI-LRG}}^{S} g_{\mathrm{DESI-LRG}}^{L}\right>$$
  where superscripts $S$ and $L$ denote small-scale ($\ell \sim \mathcal{O}(1000)$, $k \sim \mathcal{O}(1)\,\mathrm{Mpc}^{-1}$) and large-scale ($L \sim \mathcal{O}(1\text{--}100)$, $k \sim \mathcal{O}(0.01)\,\mathrm{Mpc}^{-1}$) modes, respectively.[^raw]
- **Parameter-shift consistency test:** To test whether dropping equal-redshift diagonal bins from $C_L^{v^{\mathrm{kSZ}}g}$ exceeds expected statistical fluctuations, the variance of the parameter shift is evaluated as
  $$\sigma_\Delta^2 \sim \sigma_a^2 - \sigma_b^2$$
  where $\sigma_a$ and $\sigma_b$ are the parameter uncertainties on the subset and full dataset, respectively.[^raw]
- **Proposed foreground-immune $C_L^{vg}$ estimator:** To suppress equal-redshift foreground contamination in direct velocity–galaxy cross-correlations, the authors propose the anti-symmetric combination
  $$C_L^{v_\alpha g_\beta} - C_L^{v_\beta g_\alpha}$$
  across distinct tomographic redshift bins $\alpha$ and $\beta$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $v^{\mathrm{kSZ}}$ | kSZ-reconstructed large-scale radial velocity field | $\mathrm{km\,s^{-1}}$ or dimensionless ($v/c$) |
| $v^{\mathrm{cont}}$ | Continuity-equation radial velocity template from DESI DR10 LRGs | $\mathrm{km\,s^{-1}}$ or dimensionless ($v/c$) |
| $b_v$ | Velocity bias amplitude relative to the IllustrisTNG+HOD theory model | dimensionless |
| $f_{\mathrm{NL}}^{\mathrm{loc}}$ ($f_{\mathrm{NL}}$) | Local primordial non-Gaussianity amplitude | dimensionless |
| $\delta_\alpha^g(\hat{n})$ | Projected 2D galaxy overdensity in tomographic bin $\alpha$ | dimensionless |
| $\bar{n}_\alpha$ | Mean galaxy number density in redshift bin $\alpha$ | $\mathrm{arcmin}^{-2}$ or $\mathrm{sr}^{-1}$ |
| $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{cont}}}$ | Large-scale angular cross-power spectrum of $v^{\mathrm{kSZ}}$ and $v^{\mathrm{cont}}$ | angular power at multipole $L$ |
| $C_L^{v^{\mathrm{kSZ}}g}$ | Large-scale angular cross-power spectrum of $v^{\mathrm{kSZ}}$ and galaxy overdensity | angular power at multipole $L$ |
| $N_L^{(0)}$ | Analytical Gaussian reconstruction noise bias of the kSZ velocity estimator | angular power at multipole $L$ |
| $z^{\mathrm{photo}}, z^{\mathrm{true}}$ | Photometric and true galaxy redshifts | dimensionless |
| $L, \ell$ | Large-scale ($L \sim 1\text{--}100$) and small-scale ($\ell \sim 1000\text{--}4000+$) angular multipoles | dimensionless |

## Data, Mocks & Tools Used
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — DR6+*Planck* NILC and constrained ($y$-deprojected and blackbody-deprojected) temperature maps, plus DR5/DR6 tSZ cluster catalogs for masking.[^raw]
- [Planck](../entities/planck.md) — NPIPE multi-frequency data combined with ACT DR6 in the component-separated temperature maps.[^raw]
- [DESI](../entities/desi.md) — Legacy Imaging Survey DR9 extended photometric LRGs for small-scale kSZ reconstruction and DR10 extended photometric LRGs for large-scale continuity-equation velocity and overdensity fields.[^raw]
- [DECaLS](../entities/decals.md) — Imaging survey component contributing to the DESI Legacy Imaging Surveys.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation used (with an HOD prescription) to calibrate the baseline kSZ velocity theory model.[^raw]
- **Websky simulations** (`entities/websky`, candidate) — Reference kSZ power spectrum estimate shown against ACT temperature power spectra.[^raw]
- [CAMB](../entities/camb.md) and [CLASS](../entities/class.md) — Boltzmann codes used for cosmological theory calculations.[^raw]
- **pymaster / NaMaster** (`entities/pymaster`, candidate), [HEALPix / healpy](../entities/healpix.md), **pixell** (`entities/pixell`, candidate), [Cobaya](../entities/cobaya.md), and [GetDist](../entities/getdist.md) — Mask apodization (`C1`), CAR-to-HEALPix projection, pseudo-$C_\ell$ estimation, and parameter inference.[^raw]

## Entities Mentioned
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Primary high-resolution CMB temperature dataset (DR6) and cluster masks (DR5/DR6).
- [Planck](../entities/planck.md) — Combined with ACT DR6 in NILC maps and referenced for earlier kSZ velocity reconstructions.
- [DESI](../entities/desi.md) — Source of DR9 and DR10 photometric LRG samples.
- [SDSS](../entities/sdss.md) — Large-scale galaxy sample used in the predecessor ACT DR6 kSZ velocity analysis.
- [SPT-SZ](../entities/spt-sz.md) — Early SPT datasets referenced in the context of early kSZ detections.
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming Large Aperture Telescope (LAT) survey expected to turn kSZ into a precision cosmology probe.
- [IllustrisTNG](../entities/illustristng.md) — Simulation underpinning the baseline theoretical kSZ velocity model.
- [DECaLS](../entities/decals.md) — Component of the DESI Legacy Imaging Surveys.
- [CAMB](../entities/camb.md) — Cosmological Boltzmann solver used in the analysis.

## Concepts Covered
- **Kinematic Sunyaev–Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Secondary CMB anisotropy from Thomson scattering off moving ionized gas, dominating primary CMB at $\ell \gtrsim 4000$.
- **kSZ Velocity Reconstruction** (`concepts/ksz-velocity-reconstruction`, candidate) — Quadratic/anisotropic estimator recovering large-scale radial velocities from small-scale $\langle T^S g^S \rangle$ mode-coupling.
- **Continuity Equation Velocity Reconstruction** (`concepts/continuity-equation-velocity`, candidate) — Inference of large-scale radial velocity $v^{\mathrm{cont}}$ from the DESI DR10 LRG overdensity field.
- **Primordial Non-Gaussianity** (`concepts/primordial-non-gaussianity`, candidate) — Constraining $f_{\mathrm{NL}}^{\mathrm{loc}}$ via scale-dependent halo/galaxy bias on large scales.
- **Thermal Sunyaev–Zel'dovich (tSZ) Effect** (`concepts/tsz-effect`, candidate) — Spectral-$y$ foreground tested via cluster masking, $y$-deprojected NILC, and Compton-$y$ null maps.
- **Cosmic Infrared Background (CIB)** (`concepts/cosmic-infrared-background`, candidate) — Residual extragalactic foreground in NILC temperature maps.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Tomographic binning ($N=4, 8, 16$) of DESI LRGs with $\sigma_z/(1+z) \sim 0.026$ and Gaussian convolution for $dN/dz^{\mathrm{true}}$.
- [Halo Model](../concepts/halo-model.md) — Small-scale galaxy-electron correlation modeling (with HOD + IllustrisTNG) and velocity bias $b_v$.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mask-decoupled theoretical covariance incorporating inter-bin redshift overlap correlations and analytical $N_L^{(0)}$.

## Limitations & Caveats
- The inferred velocity bias $b_v = 0.33 \pm 0.03$ is significantly below unity, demonstrating that the IllustrisTNG+HOD theory model does not fully capture the true small-scale gas/astrophysics.[^raw]
- The $f_{\mathrm{NL}}^{\mathrm{loc}}$ constraint ($-180^{+61}_{-86}$ at 67% confidence) is weaker than recent 3D kSZ velocity analyses on comparable data, likely due to a higher minimum wavenumber $k_{\mathrm{min}}$ and suboptimal weighting.[^raw]
- The analysis is suboptimal relative to quadratic-maximum-likelihood (QML) estimation and redshift-error-dependent galaxy weighting.[^raw]
- Equal-redshift diagonal spectra in $C_L^{v^{\mathrm{kSZ}}g}$ show evidence of foreground contamination, and the $2.1\sigma$ auto-spectrum $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{kSZ}}}$ measurement remains potentially sensitive to foreground biases (partially mitigated by masking tSZ clusters).[^raw]
- Modeling $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{cont}}}$ required $N$-body simulations to calibrate the continuity-equation velocity reconstruction, making analytic modeling less direct than for $C_L^{v^{\mathrm{kSZ}}g}$.[^raw]

## Key Figures
- `ACTmask_clusters.pdf` — ACT DR6 survey mask combined with the $5^\prime$ cluster mask from the ACT DR5 tSZ cluster catalog.[^raw]
- `ACTpower.pdf` — Pseudo-$C_\ell$ power spectra of the minimum-variance NILC, $y$-deprojected NILC, and single-frequency ACT maps (with and without cluster masking) compared to a Websky kSZ estimate.[^raw]
- `DESImaskDR9.pdf` — Small-scale DESI DR9 LRG survey mask formed from the product of the four tomographic bin masks.[^raw]
- `DESImaskDR9ACT.pdf` — Product of the DESI DR9 mask and the ACT+cluster mask used for $N_{\mathrm{side}}=4096$ kSZ velocity reconstruction.[^raw]
- `DESIDR10mask.pdf` — Sky mask used for the large-scale DESI DR10 LRG sample.[^raw]
- `amplitude_auto.pdf` — Constraint/measurement summary for the kSZ velocity auto-power spectrum $C_L^{v^{\mathrm{kSZ}}v^{\mathrm{kSZ}}}$.[^raw]
- `EA6bgalphajoint16_nmttransfer_SGC_deltaell12.pdf`, `EA6bgalpharedshiftjoint_nmttransfer_SGC_deltaell12_sa2.pdf`, `EA6nowtest16_nodiag_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_1234_xg_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_1234_xv_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_1234inter_xg_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_1234interdropautos_xg_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_1234interneighbs_xv_nmttransfer_SGC_deltaell12.pdf`, `EA6nowtest_16bins_onlyneighbours_xg_nmttransfer_SGC_deltaell12.pdf` — Extracted 16-bin tomographic cross-correlation (`xv` / `xg`) and parameter/foreground test plots in the raw figure directory.[^raw]

[^raw]: McCarthy, Fiona (2026). "The Atacama Cosmology Telescope: Cross-correlation of kSZ and continuity equation velocity reconstruction with photometric DESI LRGs." 2026JCAP...09..100M.
