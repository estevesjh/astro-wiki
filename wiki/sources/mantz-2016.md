---
type: Source
title: "Weighing the Giants V: Galaxy Cluster Scaling Relations"
description: "Jointly constrains galaxy cluster X-ray luminosity, temperature, and gas mass scaling relations—alongside empirical Planck Compton Y and SDSS redMaPPer richness relations—using weak-lensing mass calibration while accounting for selection effects and the halo mass function."
tags: ["cluster-cosmology", "scaling-relations", "weak-lensing"]
aliases: ["2016MNRAS.463.3582M", "1606.03407"]
bibcode: "2016MNRAS.463.3582M"
arxiv: "1606.03407"
doi: ""
year: 2016
first_author: "Adam B. Mantz"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:04:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.463.3582M"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.463.3582M"
    title: "Weighing the Giants V: Galaxy Cluster Scaling Relations"
    author: "human:mantz"
    last_modified: "2016-01-01T00:00:00Z"
---

# Adam B. Mantz (2016): Weighing the Giants V: Galaxy Cluster Scaling Relations

## Summary

This paper presents constraints on the scaling relations of galaxy cluster X-ray luminosity, core-excised temperature, and gas mass with total cluster mass and redshift, using weak gravitational lensing measurements from the Weighing the Giants (WtG) program for absolute mass calibration.[^raw] The analysis uses an X-ray flux-limited catalog of 224 clusters from the ROSAT All-Sky Survey (RASS), of which 139 have follow-up Chandra and/or ROSAT X-ray observations (9.1 Ms of clean Chandra exposure) and 27 at $z > 0.15$ have weak-lensing mass constraints.[^raw] Crucially, the scaling relations are fitted simultaneously with the underlying halo mass function and survey selection function, making these the first lensing-calibrated X-ray scaling relations derived from a complete population model.[^raw]

The authors find that the slopes of the core-excised temperature–mass and gas mass–mass relations are consistent with self-similar predictions, whereas the soft-band X-ray luminosity–mass slope departs significantly from self-similarity, reinforcing the picture that non-gravitational heating and cooling processes primarily affect cluster cores.[^raw] With over 100 clusters spanning $0.0 < z < 0.5$, the data reveal a positive correlation between the intrinsic scatters of luminosity and temperature at fixed mass—driven by cluster dynamical state and cool cores—and tentative ($\sim 2\sigma$) evidence for redshift evolution in the luminosity and temperature scatters.[^raw]

In addition, the paper examines empirical scaling relations for two non-X-ray observables: SDSS redMaPPer optical richness and Planck spherically integrated Compton $Y_{500}$.[^raw] While the richness–mass relation agrees well with stacked weak-lensing studies, the measured $Y_{500}$–$M_{\rm gas}$ and $Y_{500}$–$Y_X$ slopes depart strongly from linearity and self-similarity, implying a mass-dependent offset relative to the $Y$–mass relation assumed in Planck cluster cosmology analyses.[^raw]

## Key Claims & Measurements

- **Sample size:** The full X-ray flux-limited RASS catalog comprises 224 clusters with spectroscopic redshifts; 139 have follow-up Chandra/ROSAT X-ray data (9.1 Ms clean Chandra exposure), and 27 of those (at $z > 0.15$) have weak-lensing mass data.[^raw]
- **X-ray scaling slopes with total mass:** The power-law slopes of soft-band X-ray luminosity, center-excised temperature, and gas mass with total mass are $\beta_{1,\ell} = 1.34 \pm 0.05$, $\beta_{1,t} = 0.62 \pm 0.04$, and $\beta_{1,M_{\rm gas}} = 1.007 \pm 0.012$, respectively.[^raw]
- **Comparison to self-similarity:** The temperature ($\beta_{1,t}$) and gas mass ($\beta_{1,M_{\rm gas}}$) slopes agree with self-similar predictions ($2/3$ and $1$, respectively), whereas the soft-band luminosity slope ($\beta_{1,\ell} = 1.34 \pm 0.05$) significantly exceeds the self-similar expectation ($\sim 0.9$ for hot clusters).[^raw]
- **Correlated intrinsic scatter:** The intrinsic scatters of X-ray luminosity and temperature at fixed mass are positively correlated with $\rho_{\ell t} = 0.56 \pm 0.10$, linked to dynamical relaxation and the presence of bright, dense cores.[^raw]
- **Evolution over $0 < z < 0.5$:** Mean scaling relations are consistent with self-similar evolution, while the intrinsic scatters show tentative ($\sim 2\sigma$) evidence for negative evolution (decreasing with $z$) in luminosity and positive evolution (increasing with $z$) in temperature.[^raw]
- **Planck $Y_{500}$–$M_{\rm gas}$ relation:** Fitting Planck Compton $Y_{500}$ against $M_{\rm gas,500}$ yields a power-law slope of $1.31 \pm 0.03$ and normalization $e^{-0.299 \pm 0.018}$, with a log-normal intrinsic scatter of $0.117 \pm 0.018$.[^raw]
- **Mass-dependent Planck offset:** Combined with the nearly linear $M_{\rm gas}$–$M$ relation, the $Y_{500}$–$M_{\rm gas}$ slope implies $M_{\rm Pl} \propto M^{0.730 \pm 0.019}$, in tension with $Y d_A^2 \propto M_{\rm Pl}^{1.79}$ assumed by Planck and consistent with $M_{\rm Pl} \propto M^{0.68^{+0.15}_{-0.11}}$ from direct WtG–Planck mass comparisons.[^raw]
- **Planck $Y_{500}$–$Y_X$ departure from linearity:** The $Y_{500}$–$Y_X$ relation has a sub-linear slope of $0.84 \pm 0.03$, normalization $e^{-0.338 \pm 0.019}$, and log-normal intrinsic scatter $0.13 \pm 0.02$.[^raw]
- **Evolution and relativistic corrections in $Y_{500}$:** Fitting $Y_{500}\,d_A(z)^2 \propto M_{\rm gas}^{\alpha_1}\,E(z)^{\alpha_2}$ gives $\alpha_2 - (\alpha_1 - 1) = 0.02 \pm 0.39$ (consistent with self-similar evolution); relativistic corrections at 143 GHz increase the $Y$–$Y_X$ slope by only $\sim 0.03$.[^raw]
- **SDSS redMaPPer richness:** The normalization and slope of the SDSS redMaPPer richness–mass relation agree well with stacked weak-lensing studies, and the intrinsic scatter is consistent with prior estimates for X-ray clusters.[^raw]

## Key Equations & Formalism

- **Spherical overdensity mass definition** (with respect to the critical density $\rho_{\rm cr}(z)$ at cluster redshift $z$):
  $$M_\Delta = \frac{4}{3} \pi \Delta \rho_{\rm cr}(z) r_\Delta^3$$
  where $\Delta$ is the overdensity threshold and $r_\Delta$ is the corresponding cluster radius (e.g., $\Delta = 500$ or $2500$).[^raw]

- **Planck Compton $Y_{500}$–$M_{\rm gas,500}$ scaling relation**:
  $$\frac{E(z)\,Y_{500}\,d_A(z)^2}{10^{-4}\,\mathrm{Mpc}^2} = e^{-0.299 \pm 0.018} \left[\frac{E(z)\,M_{\mathrm{gas},500}}{10^{14}\,M_\odot}\right]^{1.31 \pm 0.03}$$
  where $E(z) = H(z)/H_0$, $d_A(z)$ is the angular diameter distance, and $Y_{500}$ is the spherically integrated Compton parameter within $r_{500}$ (with log-normal intrinsic scatter $0.117 \pm 0.018$).[^raw]

- **Planck $Y_{500}$–$Y_X$ scaling relation**:
  $$\frac{Y_{500}\,d_A(z)^2}{10^{-4}\,\mathrm{Mpc}^2} = e^{-0.338 \pm 0.019} \left[\frac{Y_X}{8 \times 10^{14}\,M_\odot\,\mathrm{keV}}\right]^{0.84 \pm 0.03}$$
  where $Y_X = M_{\mathrm{gas},500} kT$ is the X-ray analog of the integrated Compton parameter (with log-normal intrinsic scatter $0.13 \pm 0.02$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\Delta$ | Spherical overdensity mass within $r_\Delta$ | $M_\odot$, relative to $\Delta \rho_{\rm cr}(z)$ |
| $r_\Delta$ | Cluster radius enclosing mean density $\Delta \rho_{\rm cr}(z)$ | $\mathrm{Mpc}$ |
| $M_{\mathrm{gas},500}$ | Gas mass enclosed within $r_{500}$ | $M_\odot$ |
| $M_{\rm lens}$ | Weak-lensing total cluster mass | $M_\odot$ |
| $M_{\rm Pl}$ | Planck mass estimate from SZ scaling relation | $M_\odot$ |
| $Y_{500}$ | Spherically integrated Compton $Y$ within $r_{500}$ | $\mathrm{Mpc}^2 / d_A^2$ (dimensionless angular) |
| $Y_X$ | X-ray Compton-$Y$ analog ($M_{\mathrm{gas},500} kT$) | $M_\odot\,\mathrm{keV}$ |
| $kT$ | Core-excised ($> 0.15\,r_{500}$) ICM temperature | $\mathrm{keV}$ |
| $\beta_{1,\ell}$ | Power-law slope of soft-band X-ray luminosity–mass relation | dimensionless |
| $\beta_{1,t}$ | Power-law slope of core-excised temperature–mass relation | dimensionless |
| $\beta_{1,M_{\rm gas}}$ | Power-law slope of gas mass–mass relation | dimensionless |
| $\rho_{\ell t}$ | Correlation of intrinsic luminosity and temperature scatters at fixed mass | dimensionless |
| $d_A(z)$ | Angular diameter distance at redshift $z$ | $\mathrm{Mpc}$ |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |

## Data, Mocks & Tools Used

- [RASS](../entities/rass.md) — Source of the 224-cluster X-ray flux-limited catalog (from BCS, REFLEX, and bright MACS samples) with spectroscopic redshifts.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Provided 9.1 Ms of clean follow-up X-ray observations across 139 clusters for gas mass, temperature, and luminosity measurements.[^raw]
- [ROSAT](../entities/rosat.md) — Provided survey fluxes and follow-up X-ray imaging for the cluster sample.[^raw]
- [CIAO](../entities/ciao.md) — Used (v4.6.1, with CALDB v4.6.2) to reprocess Chandra event files, filter high-background periods, and generate blank-sky backgrounds.[^raw]
- [XSPEC](../entities/xspec.md) — Used (v12.8.2) for MCMC X-ray spectral fitting with the APEC plasma model (ATOMDB v2.0.1) and `phabs` Galactic absorption.[^raw]
- [Planck](../entities/planck.md) — Source of spherically integrated Compton $Y_{500}$ measurements compared against $M_{\rm gas}$, $M_{\rm lens}$, and $Y_X$.[^raw]
- [SDSS](../entities/sdss.md) and [redMaPPer](../entities/redmapper.md) — Provided optical richness ($\lambda$) measurements for empirical richness–mass scaling comparisons.[^raw]

## Entities Mentioned

- [RASS](../entities/rass.md) — All-sky X-ray survey defining the parent 224-cluster flux-limited sample.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray observatory for the parent catalog and follow-up observations.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray follow-up observatory for 139 clusters.[^raw]
- [CIAO](../entities/ciao.md) — Chandra X-ray data reduction pipeline.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package.[^raw]
- [Planck](../entities/planck.md) — CMB/SZ mission providing Compton $Y_{500}$ measurements and reference $Y$–$M$ scaling.[^raw]
- [SDSS](../entities/sdss.md) — Optical imaging survey underlying the redMaPPer cluster richness sample.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder whose richness–mass relation is evaluated.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Ground-based SZ survey compared for $Y$–$Y_X$ slope ($0.90 \pm 0.17$).[^raw]
- **APEX-SZ** (`entities/apex-sz`, candidate) — Ground-based SZ experiment compared for $Y$–$Y_X$ slope ($0.88^{+0.16}_{-0.11}$).[^raw]
- **Bolocam** (`entities/bolocam`, candidate) — Ground-based SZ experiment compared for $Y$–$Y_X$ slope within $r_{2500}$ ($0.84 \pm 0.07$).[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint modeling of scaling relations, selection functions, and the halo mass function for cosmological inference.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Weak-lensing mass calibration of X-ray ($L_X$, $kT$, $M_{\rm gas}$, $Y_X$), SZ ($Y_{500}$), and optical ($\lambda$) observables.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlying mass distribution accounted for simultaneously when fitting X-ray scaling relations.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness estimator from SDSS redMaPPer evaluated against X-ray/lensing proxies.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Empirical scaling of redMaPPer richness with cluster mass.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak-lensing mass calibration framework (WtG lensing masses $M_{\rm lens}$) used as the absolute mass anchor.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC spectral fitting and hierarchical population likelihood modeling.[^raw]

## Limitations & Caveats

- **Empirical fits for $Y_{500}$ and richness:** Unlike the X-ray scaling relations, the Planck Compton $Y_{500}$ and SDSS redMaPPer richness relations are fitted using simpler empirical methods that do not account for selection effects or cosmological degeneracies.[^raw]
- **Lensing redshift restriction:** Field-of-view restrictions limit the 27-cluster weak-lensing subsample to redshifts $z > 0.15$, excluding the lowest-luminosity systems at those redshifts.[^raw]
- **Unresolved Planck clusters and pressure profile assumptions:** Planck does not resolve the clusters in this sample, and the catalog $Y_{500}$ values omit relativistic SZ corrections (though assuming 143 GHz dominance shifts the $Y$–$Y_X$ slope by only $\sim 0.03$); mass-dependent variations in pressure profile shapes remain a possible driver of the non-linear $Y$–$Y_X$ slope.[^raw]
- **Fixed fiducial cosmology for plots:** Plotted quantities assume a flat $\Lambda$CDM cosmology with $h = 0.7$ and $\Omega_{\rm m} = 0.3$.[^raw]

## Key Figures

- `a2104.pdf` — Chandra X-ray image/analysis figure for Abell 2104.[^raw]
- `a521.pdf` — Chandra X-ray image/analysis figure for Abell 521.[^raw]
- `fig_compare_Lx.pdf` — Comparison of X-ray luminosity measurements.[^raw]
- `fig_L-kT.pdf` — X-ray luminosity vs. core-excised temperature scaling relation.[^raw]
- `fig_L-Mlens.pdf` — X-ray luminosity vs. weak-lensing mass scaling relation.[^raw]
- `fig_LT_resid.pdf` — Correlation between luminosity and temperature residuals from the nominal scaling relations.[^raw]
- `fig_Mgas-kT.pdf` — Gas mass vs. core-excised temperature scaling relation.[^raw]
- `fig_Mgas-L.pdf` — Gas mass vs. X-ray luminosity scaling relation.[^raw]
- `fig_Mgas-lambda.pdf` — Gas mass vs. SDSS redMaPPer richness ($\lambda$) scaling relation.[^raw]
- `fig_Mgas-Mlens.pdf` — Gas mass vs. weak-lensing mass scaling relation.[^raw]
- `fig_Mgas_slope.pdf` — Constraints on the slope of the gas mass scaling relation.[^raw]
- `fig_Mgas-Ysz.pdf` — Gas mass vs. Planck Compton $Y_{500}$ scaling relation.[^raw]
- `fig_Ysz-Mlens.pdf` — Planck Compton $Y_{500}$ vs. weak-lensing mass scaling relation compared against the Planck cosmology relation.[^raw]
- `fig_Yx-Mlens.pdf` — X-ray $Y_X$ vs. weak-lensing mass scaling relation.[^raw]
- `fig_Yx-Ysz.pdf` — X-ray $Y_X$ vs. Planck Compton $Y_{500}$ scaling relation.[^raw]

[^raw]: Adam B. Mantz (2016). "Weighing the Giants V: Galaxy Cluster Scaling Relations." 2016MNRAS.463.3582M.
