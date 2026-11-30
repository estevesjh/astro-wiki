---
type: Source
title: "The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature"
description: "Applies density-field reconstruction to the WiggleZ Dark Energy Survey ($0.2 < z < 1$) to sharpen the baryon acoustic feature and obtain model-independent distance constraints with $3.4\text{--}4.8\%$ precision."
tags: ["cosmology", "baryon-acoustic-oscillations", "large-scale-structure", "author-selection"]
author_selection: true
aliases: ["2014MNRAS.441.3524K", "1401.0358"]
bibcode: "2014MNRAS.441.3524K"
arxiv: "1401.0358"
doi: "10.48550/arXiv.1401.0358"
year: 2014
first_author: "Kazin, Eyal A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014MNRAS.441.3524K"
sources:
  - id: "raw"
    resource: "../../raw/2014MNRAS.441.3524K"
    title: "The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature"
    author: "human:kazin"
    last_modified: "2014-01-01T00:00:00Z"
---

# Kazin (2014): The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature

## Summary
This paper applies baryon acoustic feature reconstruction to $158{,}741$ emission-line galaxies across six regions of the WiggleZ Dark Energy Survey over $0.2 < z < 1$, divided into three overlapping redshift bins ($0.2 < z < 0.6$, $0.4 < z < 0.8$, and $0.6 < z < 1.0$) with effective redshifts $z_{\rm eff} = 0.44, 0.6, 0.73$.[^raw] By estimating large-scale Zel'dovich displacement fields from the smoothed galaxy overdensity field and shifting galaxies back toward their near-original linear positions, the authors sharpen the baryon acoustic peak and measure the model-independent distance ratio $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ by marginalizing over the broadband shape of the correlation function $\xi$.[^raw]

Because WiggleZ volumes are patchy ($\sim 500\,h^{-1}\mathrm{Mpc}$ per region), suffer from significant edge effects and incompleteness, and have high shot noise ($nP \sim 1$ at $k \sim 0.15\,h\,\mathrm{Mpc}^{-1}$), the authors validate reconstruction using $600$ realizations of the WiZ-COLA mock catalogs per region (plus $300$ stitched mocks to model covariance between overlapping redshift bins).[^raw] Combining the post-reconstruction WiggleZ distance posteriors with Planck CMB temperature, WMAP9 CMB polarization, and 6dFGS BAO measurements yields results fully consistent with flat $\Lambda$CDM, with no statistically preferred deviations in $w$CDM, $o\Lambda$CDM, or $ow$CDM models.[^raw]

## Key Claims & Measurements
- Post-reconstruction $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ measurements at $z_{\rm eff} = 0.44, 0.6, 0.73$ achieve $4.8\%$, $4.5\%$, and $3.4\%$ precision ($68\%$ CL), respectively, representing an improvement equivalent to surveys with up to $2.5$ times the volume of WiggleZ relative to pre-reconstruction full-shape $\xi$ analyses (or up to $4.7$ times the volume relative to BAO-only pre-reconstruction fits).[^raw]
- Analysis of $600$ WiZ-COLA mock realizations shows that reconstruction yields a sharpened baryon acoustic feature $65\%$ of the time, fails to improve detection significance in $\sim 30\%\text{--}40\%$ of cases depending on redshift, and fails to detect a baryon acoustic feature post-reconstruction in $3\%\text{--}6\%$ of realizations.[^raw]
- Combining post-reconstruction WiggleZ distances with Planck temperature, WMAP9 polarization, and 6dFGS BAO data under flat $\Lambda$CDM yields $H_0 = 67.15 \pm 0.98\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (a $2.6\sigma$ tension with the SH0ES measurement of $H_0 = 73.8 \pm 2.4\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) and $\Omega_{\rm m} = 0.317 \pm 0.014$.[^raw]
- Allowing the dark energy equation of state to vary (flat $w$CDM) yields $w_{\rm DE} = -1.080 \pm 0.135$ ($\sim 13\%$ precision); allowing spatial curvature (curved $o\Lambda$CDM) yields $\Omega_{\rm K} = -0.0043 \pm 0.0047$.[^raw]
- Varying both $w$ and $\Omega_{\rm K}$ ($ow$CDM) with CMB + WiggleZ (post-recon) + 6dFGS yields $w = -1.27^{+0.24}_{-0.18}$, while CMB + WiggleZ (post-recon) restricts the marginalized $68\%$ confidence region of curvature to $\Omega_{\rm K} \in [-0.0121, -0.0036]$.[^raw]
- Model selection via the Akaike Information Criterion gives $\Delta AIC \le 0$ for all tested extensions ($w$CDM, $o\Lambda$CDM, $ow$CDM) when BAO data are included (e.g., $\Delta AIC = -2.8$ for $w$CDM with CMB + WiggleZ post-recon, corresponding to a relative likelihood of $0.247$), indicating that flat $\Lambda$CDM remains the preferred model.[^raw]

## Key Equations & Formalism
- Constrained overdensity field in the embedded volume via the Hoffman-Ribak algorithm:
  $$\tilde{\delta} = \tilde{\delta}_U + \tilde{\mathbf{C}}\,\mathbf{C}^{-1} \left( \delta - \mathbf{P}\tilde{\delta}_U \right)$$
  where $\tilde{\delta}_U$ is an unconstrained Gaussian random field realization, $\mathbf{P}$ projects from the embedded volume to the observed volume, and $\mathbf{C}$ and $\tilde{\mathbf{C}}$ are the pixel covariance matrices in the observed and embedded volumes, respectively.[^raw]
- Pixel covariance matrix from the two-point correlation function:
  $$C_{ij} = \langle \delta(\mathbf{x}_i)\,\delta(\mathbf{x}_j) \rangle = \xi(|\mathbf{x}_i - \mathbf{x}_j|)$$
  which is applied in Fourier space using Fast Fourier Transforms and a preconditioned conjugate gradient solver, including the shot-noise contribution $1/n$ in $P(k)$.[^raw]
- Gridded smoothed galaxy overdensity field:
  $$G(\mathbf{x}) = e^{-(\mathbf{x}\cdot\mathbf{x})/2\lambda^2}, \qquad \delta_{\rm c} = \frac{{\rm smooth}(D_{\rm c})}{{\rm smooth}(R_{\rm c})} - 1$$
  where $D_{\rm c}$ and $R_{\rm c}$ are the galaxy counts and normalized selection function binned on a $5\,h^{-1}\mathrm{Mpc}$ 3D comoving grid, smoothed with $\lambda = 15\,h^{-1}\mathrm{Mpc}$ such that $\langle \delta_{\rm c} \rangle = 0$.[^raw]
- Akaike Information Criterion for cosmological model comparison:
  $$AIC_{\rm M} \equiv 2p - 2\ln(L), \qquad \Delta AIC \equiv AIC_{\Lambda{\rm CDM}} - AIC_{\rm M}$$
  where $p$ is the number of free parameters and $L$ is the maximized likelihood; $\Delta AIC > 0$ favors model $\mathrm{M}$ over $\Lambda$CDM with relative likelihood $\exp(\Delta AIC / 2)$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $D_{\rm V}$ | Volume-averaged distance | $\mathrm{Mpc}$ |
| $r_{\rm s}$ | Sound horizon at the end of the baryon drag epoch | $\mathrm{Mpc}$ |
| $z_{\rm eff}$ | Weighted mean redshift of galaxy pairs in $100 < s < 110\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $\xi(r)$ | Two-point galaxy correlation function | dimensionless |
| $\boldsymbol{\Psi}$ | Zel'dovich displacement field | $h^{-1}\mathrm{Mpc}$ |
| $\delta_{\rm c}$ | Smoothed observed galaxy overdensity in grid cell $c$ | dimensionless |
| $\tilde{\delta}$ | Constrained overdensity field in the embedded volume | dimensionless |
| $\lambda$ | Gaussian smoothing scale for density-field reconstruction | $15\,h^{-1}\mathrm{Mpc}$ |
| $b$ | Linear galaxy-to-matter density bias ($\delta_{\rm gal}/\delta_m$) | dimensionless ($\sim 1$) |
| $H_0$ | Current cosmic expansion rate ($100h$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\Omega_{\rm K}$ | Spatial curvature density parameter | dimensionless |
| $w_{\rm DE}$ | Dark energy equation-of-state parameter | dimensionless |
| $\Delta AIC$ | Akaike Information Criterion difference relative to $\Lambda$CDM | dimensionless |

## Data, Mocks & Tools Used
- [WiggleZ Dark Energy Survey](../entities/wigglez.md) — Final sample of $158{,}741$ UV-selected emission-line galaxies across six equatorial regions (9-hr, 11-hr, 15-hr, 22-hr, 1-hr, 3-hr) over $0.2 < z < 1$.[^raw]
- **WiZ-COLA** (`entities/wiz-cola`, candidate) — $3{,}600$ 10-timestep parallel COLA simulations ($600$ realizations per WiggleZ region, $1296^3$ particles in a $600\,h^{-1}\mathrm{Mpc}$ box, resolving $\sim 10^{12}\,h^{-1}M_\odot$ haloes) plus $300$ stitched mocks for overlapping-bin covariances.[^raw]
- [Planck Collaboration](../entities/planck.md) — CMB temperature anisotropy measurements combined with WiggleZ BAO constraints.[^raw]
- [WMAP9](../entities/wmap.md) — CMB polarization measurements used alongside Planck temperature data, and WMAP fiducial flat $\Lambda$CDM cosmology ($\Omega_{\rm m} = 0.27$, $\Omega_{\rm b} = 0.0226$, $n_{\rm s} = 0.963$, $\sigma_8 = 0.8$, $h = 0.71$).[^raw]
- [6dF Galaxy Survey (6dFGS)](../entities/6dfgs.md) — Low-redshift BAO measurement combined with CMB and WiggleZ to break $H_0$–$w$ degeneracies.[^raw]

## Entities Mentioned
- [WiggleZ Dark Energy Survey](../entities/wigglez.md) — Primary spectroscopic galaxy survey analyzed in this work.
- **WiZ-COLA** (`entities/wiz-cola`, candidate) — Mock galaxy catalog suite built with COmoving Lagrangian Acceleration simulations.
- [Planck Collaboration](../entities/planck.md) — CMB temperature dataset and best-fit cosmology compared against WiggleZ distance measurements.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS-II LRG and SDSS-III BOSS surveys referenced as prior BAO reconstruction benchmarks.
- [6dF Galaxy Survey (6dFGS)](../entities/6dfgs.md) — Low-redshift BAO survey included in joint cosmological parameter fits.
- [WMAP9](../entities/wmap.md) — CMB polarization dataset and fiducial cosmology reference.

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Standard ruler at $\sim 150\,\mathrm{Mpc}$ used to measure $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ across $0.2 < z < 1$.
- **BAO Reconstruction** (`concepts/bao-reconstruction`, candidate) — Density-field displacement reversal that sharpens the acoustic peak damped by $\sim 5\,\mathrm{Mpc}$ bulk flows.
- **Zel'dovich Approximation** (`concepts/zeldovich-approximation`, candidate) — Linear-theory framework used to compute the galaxy displacement field $\boldsymbol{\Psi}$.
- **Hoffman-Ribak Constrained Realization** (`concepts/hoffman-ribak-algorithm`, candidate) — Algorithm used to extrapolate the observed overdensity field into unobserved gaps and a $200\,h^{-1}\mathrm{Mpc}$ padding volume.
- **COmoving Lagrangian Acceleration (COLA)** (`concepts/cola-simulations`, candidate) — Fast approximate $N$-body method resolving $10^{12}\,h^{-1}M_\odot$ WiggleZ host haloes where 2LPT fails.
- **Two-Point Correlation Function** (`concepts/two-point-correlation-function`, candidate) — Clustering statistic $\xi(s)$ whose broadband shape is marginalized over for model-independent BAO peak fitting.

## Limitations & Caveats
- WiggleZ survey volumes are patchy ($\sim 500\,h^{-1}\mathrm{Mpc}$ per region) with substantial edge effects, survey-mask incompleteness, and high shot noise ($nP \sim 1$ at $k \sim 0.15\,h\,\mathrm{Mpc}^{-1}$), limiting reconstruction efficiency compared to contiguous surveys.[^raw]
- Reconstruction fails to improve BAO detection significance in $\sim 30\%\text{--}40\%$ of mock realizations depending on redshift, and fails to detect a post-reconstruction BAO feature in $3\%\text{--}6\%$ of mocks.[^raw]
- Because density-field smoothing alters the broadband shape of the post-reconstruction power spectrum, the analysis marginalizes over the full shape of $\xi$, sacrificing full-shape constraints on $\Omega_{\rm m}h^2$ and $n_{\rm s}$ in favor of model-independent geometric $D_{\rm V}/r_{\rm s}$ measurements.[^raw]
- Single WiZ-COLA simulation boxes ($600\,h^{-1}\mathrm{Mpc}$) cannot span the full $0.2 < z < 1$ range continuously, requiring stitched mocks across $z = 0.6$ that do not preserve accurate clustering across the stitch boundary.[^raw]
- Joint cosmological analyses omit SDSS BAO data because the small-overlap covariance between WiggleZ and SDSS was not yet quantified.[^raw]

## Key Figures
- `Dvrs_posteriors_pre_post_z0pt2_0pt6.eps` — Pre- and post-reconstruction $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ posterior distributions for the $0.2 < z < 0.6$ redshift bin.[^raw]
- `Dvrs_posteriors_pre_post_z0pt4_0pt8.eps` — Pre- and post-reconstruction $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ posterior distributions for the $0.4 < z < 0.8$ redshift bin.[^raw]
- `Dvrs_posteriors_pre_post_z0pt6_1pt0.eps` — Pre- and post-reconstruction $D_{\rm V}(r_{\rm s}^{\rm fid}/r_{\rm s})$ posterior distributions for the $0.6 < z < 1.0$ redshift bin.[^raw]
- `NCij_z26__norec.eps`, `NCij_z48__norec.eps`, `NCij_z60__norec.eps` — Pre-reconstruction normalized correlation matrices in the three redshift bins.[^raw]
- `NCij_z26__recon.eps`, `NCij_z48__recon.eps`, `NCij_z60__recon.eps` — Post-reconstruction normalized correlation matrices in the three redshift bins.[^raw]
- `WiZCOLA_full_zrange_Xi0_ds5.eps` — Monopole correlation function $\xi_0$ across the full redshift range from WiZ-COLA mocks.[^raw]
- `WiZCOLA_pre_post_rec_SN0_z26.eps`, `WiZCOLA_pre_post_rec_SN0_z48.eps`, `WiZCOLA_pre_post_rec_SN0_z60.eps` — Pre- versus post-reconstruction BAO detection signal-to-noise distributions across WiZ-COLA mocks in the three redshift bins.[^raw]
- `WiZCOLA_pre_post_rec_Xi0_z26.eps`, `WiZCOLA_pre_post_rec_Xi0_z48.eps` — Pre- versus post-reconstruction monopole correlation function $\xi_0$ in WiZ-COLA mocks for the lower and middle redshift bins.[^raw]

[^raw]: Kazin, Eyal A. (2014). "The WiggleZ Dark Energy Survey: improved distance measurements to z = 1 with reconstruction of the baryonic acoustic feature." 2014MNRAS.441.3524K.
