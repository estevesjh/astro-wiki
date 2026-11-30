---
type: Source
title: "The Galaxy-Mass Correlation Function Measured from Weak Lensing in the Sloan Digital Sky Survey"
description: "Measures the galaxy-mass cross-correlation function and galaxy bias ratio b/r over 0.025–10 h^-1 Mpc in the SDSS using spectroscopic lenses and photometric-redshift sources."
tags: ["weak-lensing", "galaxy-galaxy-lensing", "galaxy-bias"]
aliases: ["2004AJ....127.2544S", "astro-ph/0312036"]
bibcode: "2004AJ....127.2544S"
arxiv: "astro-ph/0312036"
doi: "10.1086/383293"
year: 2004
first_author: "Sheldon, Erin S."
journal: "AJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004AJ....127.2544S"
sources:
  - id: "raw"
    resource: "../../raw/2004AJ....127.2544S"
    title: "The Galaxy-Mass Correlation Function Measured from Weak Lensing in the Sloan Digital Sky Survey"
    author: "human:sheldon"
    last_modified: "2004-01-01T00:00:00Z"
---

# Sheldon (2004): The Galaxy-Mass Correlation Function Measured from Weak Lensing in the Sloan Digital Sky Survey

## Summary
This paper presents a high signal-to-noise measurement of galaxy-galaxy weak lensing in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) over comoving scales from $0.025$ to $10\ h^{-1}\ \mathrm{Mpc}$ using a flux-limited sample of lens galaxies with spectroscopic redshifts and background source galaxies with photometric redshifts ($\sim 4$ million sources covering $\sim 1000\ \mathrm{deg}^2$ out to $z \sim 0.6$).[^raw] By combining spectroscopic lens distances with source photometric redshift probability distributions $P(z_s)$, the authors estimate the excess projected surface mass density $\Delta\Sigma(R)$ via an inverse-variance-weighted maximum-likelihood estimator and invert it using an Abel-type integral to obtain the three-dimensional galaxy-mass cross-correlation function $\xi_{gm}(r)$.[^raw]

Comparing $\xi_{gm}(r)$ against the SDSS galaxy auto-correlation function $\xi_{gg}(r)$ yields a direct constraint on the galaxy bias-to-correlation-coefficient ratio $b/r = \xi_{gg}/\xi_{gm}$ across $0.2\text{--}6.7\ h^{-1}\ \mathrm{Mpc}$ for both the full flux-limited sample ($\langle L \rangle \sim L_*$) and a volume-limited luminous subsample.[^raw] Splitting the lenses by luminosity, color, spectral type, and velocity dispersion reveals that $\xi_{gm}$ depends strongly on galaxy properties on intermediate scales ($0.1\text{--}1\ h^{-1}\ \mathrm{Mpc}$) while becoming nearly independent of luminosity beyond $1\ h^{-1}\ \mathrm{Mpc}$.[^raw]

## Key Claims & Measurements
- Over $0.025\text{--}10\ h^{-1}\ \mathrm{Mpc}$, the inverted galaxy-mass correlation function for the flux-limited sample ($\langle L \rangle \sim L_*$) is consistent with a power law $\xi_{gm}(r) = (r/r_0)^{-\gamma}$ with $\gamma = 1.79 \pm 0.06$ and $r_0 = (5.4 \pm 0.7)(0.27/\Omega_m)^{1/\gamma}\ h^{-1}\ \mathrm{Mpc}$.[^raw]
- Comparing $\xi_{gm}$ with $\xi_{gg}$ from a similarly selected SDSS sample shows that $b/r$ is approximately scale-independent over $0.2\text{--}6.7\ h^{-1}\ \mathrm{Mpc}$, with mean $\langle b/r \rangle = (1.3 \pm 0.2)(\Omega_m/0.27)$.[^raw]
- For a volume-limited sample of luminous galaxies ($0.1 < z < 0.174$, $-23.0 < M_r - 5\log h < -21.5$), $b/r$ shows no detected scale dependence over $0.4\text{--}6.7\ h^{-1}\ \mathrm{Mpc}$ and has a mean value $\langle b/r \rangle_{\mathrm{Vlim}} = (2.0 \pm 0.7)(\Omega_m/0.27)$.[^raw]
- Assuming $L_*$ galaxies satisfy $b/r = b_{\mathrm{lin}} < 2$ on these scales implies an upper limit $\Omega_m < 0.6$ at 95% confidence.[^raw]
- The amplitude and logarithmic slope of $\xi_{gm}$ increase with lens luminosity on intermediate scales ($0.1\text{--}1\ h^{-1}\ \mathrm{Mpc}$), whereas $\xi_{gm}$ is nearly independent of luminosity at $r > 1\ h^{-1}\ \mathrm{Mpc}$; in the highest luminosity bin ($L \sim 5L_*$), $\xi_{gm}$ deviates significantly from a power law and flattens at $r < 0.1\ h^{-1}\ \mathrm{Mpc}$.[^raw]
- Red/early-type galaxies exhibit a higher $\xi_{gm}$ amplitude than blue/late-type galaxies with consistent slopes within uncertainties; within the red subsample, $\xi_{gm}$ slope increases with luminosity and velocity dispersion $\sigma_v$, and the high-$\sigma_v$ subsample deviates significantly from a power law.[^raw]
- The mean shear responsivity of the source sample is $\mathcal{R} = 0.86$, with intrinsic shape noise $\sigma_{SN} \approx 0.32$ and ellipticity measurement errors $\sigma(e_+)$ ranging from $\sim 0.05$ at $r = 18$ to $\sim 0.4$ at $r = 21.5$.[^raw]
- Intrinsic alignments of physically associated source galaxies contribute $< 20\%$ of the lensing signal on $500\ h^{-1}\ \mathrm{kpc}$ scales at 95% confidence using 2dF limits ($\langle e_+^{\mathrm{int}} \rangle < 3.6 \times 10^{-4}$ compared to a mean distortion of $1.5 \pm 0.1 \times 10^{-3}$), and $< 8.5\%$ using SDSS limits ($\langle e_+^{\mathrm{int}} \rangle < 0.007$).[^raw]

## Key Equations & Formalism
- **Galaxy bias and correlation coefficient**:
  $$b^2 = \frac{\xi_{gg}}{\xi_{mm}}, \qquad r = \frac{\xi_{gm}}{(\xi_{mm}\xi_{gg})^{1/2}}, \qquad \frac{\xi_{gg}}{\xi_{gm}} = \frac{b}{r}$$
  where $\xi_{gg}$, $\xi_{mm}$, and $\xi_{gm}$ are the galaxy auto-correlation, mass auto-correlation, and galaxy-mass cross-correlation functions at fixed separation.[^raw]
- **Tangential shear and excess surface mass density**:
  $$\gamma_T \times \Sigma_{\mathrm{crit}} = \overline{\Sigma}(<R) - \overline{\Sigma}(R) \equiv \Delta\Sigma, \qquad \Sigma_{\mathrm{crit}}^{-1} = \frac{4\pi G D_{LS} D_L}{c^2 D_S}$$
  where $D_L$, $D_S$, and $D_{LS}$ are angular diameter distances to the lens, to the source, and between lens and source.[^raw]
- **Relation between $\Delta\Sigma(R)$ and projected correlation $w_{gm}(R)$**:
  $$\langle \Delta\Sigma(R) \rangle = \overline{\rho} \left[ \frac{2}{R^2}\int_0^R R'\,dR'\,w_{gm}(R') - w_{gm}(R) \right]$$
  where $\overline{\rho} = \Omega_m \rho_{\mathrm{crit}}$ is the mean matter density and $w_{gm}(R) = \int \xi_{gm}(x,y,z)\,dz$.[^raw]
- **Abel inversion to 3D $\xi_{gm}(r)$**:
  $$\xi_{gm}(r) = \frac{1}{\pi}\int_r^\infty dR \frac{-dw_{gm}/dR}{(R^2 - r^2)^{1/2}}, \qquad -\overline{\rho}\frac{dw_{gm}}{dR} = \frac{d\Delta\Sigma}{dR} + 2\frac{\Delta\Sigma}{R}$$
  which linearly propagates the $\Delta\Sigma(R)$ covariance matrix to $\xi_{gm}(r)$.[^raw]
- **Inverse-variance $\Delta\Sigma$ estimator with photo-$z$ marginalization**:
  $$\Delta\Sigma = \frac{\sum_{j=1}^{N_{\mathrm{Lens}}}\sum_{i=1}^{N_{\mathrm{Source}}} \Delta\Sigma_{j,i} w_{j,i}}{\sum_{j=1}^{N_{\mathrm{Lens}}}\sum_{i=1}^{N_{\mathrm{Source}}} w_{j,i}}, \qquad \Delta\Sigma_{j,i} = \frac{\gamma_T^i}{\langle \Sigma_{\mathrm{crit}}^{-1}\rangle_{j,i}}, \qquad w_{j,i} = \sigma_{j,i}^{-2}$$
  where $\gamma_T^i = e_+^i / (2\mathcal{R})$, $\sigma_{j,i} = \sigma(\gamma_T^i)/\langle \Sigma_{\mathrm{crit}}^{-1}\rangle_{j,i}$, and $\langle \Sigma_{\mathrm{crit}}^{-1}\rangle_{j,i} = \int dz_s^i\, P(z_s^i)\,\Sigma_{\mathrm{crit}}^{-1}(z_s^i, z_L^j)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi_{gm}(r)$ | 3D galaxy-mass cross-correlation function | dimensionless, comoving $r$ in $h^{-1}\ \mathrm{Mpc}$ |
| $\xi_{gg}(r)$ | 3D galaxy auto-correlation function | dimensionless |
| $\xi_{mm}(r)$ | 3D matter auto-correlation function | dimensionless |
| $b$ | Galaxy bias parameter $(\xi_{gg}/\xi_{mm})^{1/2}$ | dimensionless |
| $r$ | Galaxy-mass cross-correlation coefficient $\xi_{gm}/(\xi_{mm}\xi_{gg})^{1/2}$ | dimensionless |
| $w_{gm}(R)$ | Projected galaxy-mass correlation function | $h^{-1}\ \mathrm{Mpc}$ (comoving) |
| $\Delta\Sigma(R)$ | Excess projected surface mass density | $h\ M_\odot\ \mathrm{pc}^{-2}$ (comoving) |
| $\Sigma_{\mathrm{crit}}$ | Critical surface mass density for lensing | $h\ M_\odot\ \mathrm{pc}^{-2}$ |
| $\gamma_T$ | Tangential gravitational shear | dimensionless |
| $e_+, e_\times$ | Tangential (E-mode) and $45^\circ$ (B-mode) ellipticity components | dimensionless |
| $\mathcal{R}$ | Shear responsivity | dimensionless |
| $\sigma_{SN}$ | Intrinsic source galaxy shape noise dispersion | dimensionless |
| $r_0, \gamma$ | Power-law correlation length and slope of $\xi_{gm}$ | $r_0$ in $h^{-1}\ \mathrm{Mpc}$; $\gamma$ dimensionless |
| $\sigma_v$ | Galaxy stellar velocity dispersion | $\mathrm{km\ s^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — source of the spectroscopic lens galaxy sample and the $\sim 1000\ \mathrm{deg}^2$ photometric-redshift background source catalog ($\sim 4$ million galaxies out to $z \sim 0.6$).[^raw]
- Monte Carlo simulations — used to validate that the non-Gaussian intrinsic shape distribution and Gaussian likelihood approximation for $\Delta\Sigma$ remain unbiased after stacking a few hundred lenses.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary imaging and spectroscopic survey analyzed in this work.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — referenced for galaxy clustering, redshift-space distortion constraints on $\beta$, and 2dF intrinsic alignment upper limits.[^raw]
- [WMAP](../entities/wmap.md) — referenced for CMB temperature power spectrum constraints on linear bias $b_{\mathrm{lin}}$.[^raw]

## Concepts Covered
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — measured via stacked tangential shear around spectroscopic lenses and inverted to $\xi_{gm}(r)$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — used via $P(z_s^i)$ marginalization in $\langle \Sigma_{\mathrm{crit}}^{-1}\rangle_{j,i}$ and tested for type-redshift degeneracy biases.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — bounded as a potential contaminant from physically associated lens-source pairs on $\sim 500\ h^{-1}\ \mathrm{kpc}$ scales.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — residual PSF smearing tested with B-mode ($e_\times$) shear and corrected using random points.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — cited for independent constraints on linear bias and scale-dependent $b$ and $r$.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — cited for independent $\beta = \Omega_m^{0.6}/b_{\mathrm{lin}}$ constraints.[^raw]
- [Halo Model](../concepts/halo-model.md) — noted as a framework for future comparison with the small-scale galaxy-galaxy lensing signal.[^raw]

## Limitations & Caveats
- The Abel inversion integrates $\Delta\Sigma$ only up to a finite maximum projected radius $R_{\mathrm{max}}$, introducing a truncation bias $-\frac{1}{\pi}\int_{R_{\mathrm{max}}}^\infty dR\,(-dw_{gm}/dR)(R^2-r^2)^{-1/2}$ that is negligible only at scales well below $R_{\mathrm{max}}$.[^raw]
- The $\Delta\Sigma$ likelihood assumes a Gaussian intrinsic ellipticity distribution and approximates $P(z_s)$ integration via $\langle \Sigma_{\mathrm{crit}}^{-1}\rangle$, though Monte Carlo tests indicate no significant bias within measurement errors.[^raw]
- Photometric redshift type-redshift degeneracies produce pile-up peaks in the photo-$z$ distribution, though tests using only the global redshift prior or $r$-band magnitude-inferred redshift distributions yield consistent results within statistical noise.[^raw]
- Residual PSF systematics and clustering of physically associated faint sources around lenses are present in the raw signal and must be estimated and corrected using random points and source-lens clustering measurements.[^raw]
- Constraining $\Omega_m$ from $b/r$ alone is degenerate with galaxy bias; interpreting $\langle b/r \rangle$ in terms of $\Omega_m$ or $b_{\mathrm{lin}}$ requires additional model assumptions.[^raw]

## Key Figures
- `absmag_hist_color.eps` — absolute magnitude distribution of lens galaxy subsamples.[^raw]
- `cluster_corr.eps` — relative contribution of physically associated source galaxies to the lensing signal as a function of projected radius.[^raw]
- `concentration.eps` — source/lens concentration or profile diagnostic.[^raw]
- `corr_matrix_deltasig.eps` — covariance/correlation matrix of the $\Delta\Sigma(R)$ measurement.[^raw]
- `corr_matrix_xi.eps` — covariance/correlation matrix of the inverted $\xi_{gm}(r)$ measurement.[^raw]
- `deltasig.eps` — stacked $\Delta\Sigma(R)$ measurement for the full lens sample.[^raw]
- `deltasig_all_allband_bylum_color.eps` — $\Delta\Sigma(R)$ split by luminosity across all bands for the full sample.[^raw]
- `deltasig_redthree_allband_bylum_color.eps` — $\Delta\Sigma(R)$ split by luminosity for red galaxies.[^raw]
- `deltasig_xi_early_late_color.eps` — $\Delta\Sigma(R)$ and $\xi_{gm}(r)$ split by early/red and late/blue galaxy types.[^raw]
- `deltasig_xi_vdis_color.eps` — $\Delta\Sigma(R)$ and $\xi_{gm}(r)$ split by velocity dispersion $\sigma_v$.[^raw]
- `eclass_gmr_hist.eps` — distribution of spectral classification (`eclass`) and $g-r$ color.[^raw]
- `photoz_stripe09_10_11_12_13_14_15.eps` — photometric redshift distribution across SDSS stripes 09–15.[^raw]
- `rand_and_ortho.eps` — systematic checks using random lens points and B-mode ($e_\times$) shear.[^raw]
- `redshift_hist.eps` — redshift distribution of the lens/source samples.[^raw]
- `spec_source_aitoff2_color.eps` — Aitoff sky projection of the SDSS spectroscopic lens and photometric source footprints.[^raw]

[^raw]: Sheldon, Erin S. (2004). "The Galaxy-Mass Correlation Function Measured from Weak Lensing in the Sloan Digital Sky Survey." 2004AJ....127.2544S.
