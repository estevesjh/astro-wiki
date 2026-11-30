---
type: Source
title: "Detailed cluster lensing profiles at large radii and the impact on cluster weak lensing studies"
description: "Calibrates a smoothly truncated NFW (BMO) plus 2-halo analytic cluster lensing model against 1000 ray-tracing simulations and quantifies mass, concentration, and peak-SNR biases from assuming an untruncated NFW profile."
tags: ["weak-lensing", "halo-model", "cluster-cosmology", "author-selection"]
author_selection: true
aliases: ["2011MNRAS.414.1851O", "1101.0650"]
bibcode: "2011MNRAS.414.1851O"
arxiv: "1101.0650"
doi: "10.1111/j.1365-2966.2011.18481.x"
year: 2011
first_author: "Oguri, Masamune"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:12:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.414.1851O"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.414.1851O"
    title: "Detailed cluster lensing profiles at large radii and the impact on cluster weak lensing studies"
    author: "human:oguri"
    last_modified: "2011-01-01T00:00:00Z"
---

# Oguri (2011): Detailed cluster lensing profiles at large radii and the impact on cluster weak lensing studies

## Summary
This paper investigates the radial convergence and tangential shear profiles of massive dark matter haloes from the inner halo out to several tens of virial radii, focusing on the transition between the 1-halo and 2-halo regimes near the virial radius. Using 1000 independent ray-tracing realisations covering an effective area of $25000\,\mathrm{deg}^2$ at source redshift $z_s = 0.997$, the author stacks convergence profiles across 5 mass bins ($M_{\rm FOF} = 10^{13.75}\text{--}10^{14.75}\,h^{-1}M_\odot$) and 7 redshift bins ($z = 0.1\text{--}0.7$) and tests three analytic 1-halo models—untruncated Navarro-Frenk-White (NFW), hard-truncated Takada-Jain (TJ), and smoothly truncated Baltz-Marshall-Oguri (BMO)—combined with a linear 2-halo term.[^raw]

The smoothly truncated BMO profile ($n=2$) with dimensionless truncation radius $\tau_v \equiv r_t/r_{\rm vir} \sim 2\text{--}3$ plus the 2-halo term best reproduces the simulated lensing profiles out to more than $10$ times the virial radius, whereas NFW overpredicts and TJ underpredicts the signal around the virial radius. Adopting the calibrated BMO + 2-halo model as the truth, the author quantifies systematic biases incurred when interpreting weak lensing observables with a single, untruncated NFW profile: reduced tangential shear fits out to $\sim 10'\text{--}30'$ underestimate cluster virial masses by $\sim 5\text{--}10\%$ and overestimate concentrations by $\sim 20\%$, while weak lensing mass peak signal-to-noise ratios $\nu$ are biased by $\lesssim 4\%$ for $\nu \gtrsim 3$.[^raw]

## Key Claims & Measurements
- **Best-fit BMO truncation radius:** Across all mass and redshift bins, the BMO ($n=2$) truncation parameter is $\tau_v \sim 2\text{--}3$ with no strong mass or redshift dependence; the median across all bins is $\tau_v = 3.0$ when $c_{\rm vir}$ is fixed to the $c(M,z)$ relation and $\tau_v = 2.6$ when $c_{\rm vir}$ is fitted simultaneously.[^raw]
- **Failure of NFW and TJ near $r_{\rm vir}$:** When the 2-halo term is included, the untruncated NFW profile overpredicts simulated convergence profiles by $20\text{--}30\%$ at twice the virial radius, while the hard-truncated TJ profile significantly underpredicts lensing signals around the virial radius.[^raw]
- **Weak lensing mass bias:** Fitting reduced tangential shear profiles with a single NFW component out to $\theta_{\rm out} \sim 10'\text{--}30'$ underestimates cluster virial masses by $\sim 5\text{--}10\%$ (and by more than $10\%$ if $\tau_v = 2$); restricting the fitting range to $\theta_{\rm out} \lesssim \theta_{\rm vir}$ reduces this bias.[^raw]
- **Concentration bias:** In the same $\sim 10'\text{--}30'$ fitting range, the NFW concentration parameter $c_{\rm vir}$ is overestimated typically by $\sim 20\%$ (or higher) to compensate for the underestimated mass via the mass-concentration degeneracy.[^raw]
- **Mass peak SNR bias:** Assuming $\sigma_e = 0.35$ and $n_{\rm gal} = 30\,\mathrm{arcmin}^{-2}$ with Gaussian ($\theta_{\rm in} = 1'$) and HS05 ($\theta_{\rm in} = 0.5'$, $\theta_{\rm out} = 10'$) filters, adopting a single NFW or TJ profile instead of the BMO ($\tau_v = 2$) + 2-halo profile biases the peak signal-to-noise ratio $\nu$ by $\lesssim 4\%$ for peaks with $\nu \gtrsim 3$ (and less for $\tau_v = 2.6$ or higher $\nu$).[^raw]

## Key Equations & Formalism
- **Smoothly truncated NFW (BMO) density profile** (with $n=2$ adopted in this work):
  $$\rho_{\rm BMO}(r) = \frac{\rho_s}{(r/r_s)(1+r/r_s)^2}\left(\frac{r_t^2}{r^2+r_t^2}\right)^n$$
  where $\rho_s$ is the characteristic NFW density, $r_s$ is the scale radius, and $r_t = \tau_v r_{\rm vir}$ is the truncation radius so that $\rho_{\rm BMO}(r) \propto r^{-7}$ at large radii for $n=2$.[^raw]
- **Dimensionless truncation radius and total BMO mass** ($n=2$):
  $$\tau_v \equiv \frac{r_t}{r_{\rm vir}}, \qquad M_{\rm tot} = \frac{m_{\rm tot}}{m_{\rm nfw}(c_{\rm vir})} M_{\rm vir}$$
  where $\tau \equiv r_t/r_s = \tau_v c_{\rm vir}$, $m_{\rm nfw}(c_{\rm vir}) = \ln(1+c_{\rm vir}) - c_{\rm vir}/(1+c_{\rm vir})$, and $m_{\rm tot} \equiv m_{\rm bmo}(\infty)$ yields $M_{\rm tot}/M_{\rm vir} \sim 1\text{--}1.3$ and $M(<r_{\rm vir})/M_{\rm vir} \sim 0.9$.[^raw]
- **2-halo convergence term** (Limber approximation):
  $$\kappa_{\rm 2h}(\theta) = \int \frac{\ell\,d\ell}{2\pi} J_0(\ell\theta)\frac{\bar{\rho}_m(z)b_h(M)}{(1+z)^3 \Sigma_{\rm crit} D_A^2(z)} P_m(k_\ell; z)$$
  where $k_\ell \equiv \ell / \{(1+z)D_A(z)\}$, $D_A(z)$ is the angular diameter distance, $\Sigma_{\rm crit}$ is the physical critical surface mass density, $P_m(k)$ is the linear matter power spectrum, and $b_h(M)$ is the Tinker et al. (2010) halo bias evaluated at $\Delta = 800$ (with $J_0 \to J_2$ for tangential shear $\gamma_{\rm T}$).[^raw]
- **Weak lensing mass peak signal-to-noise ratio**:
  $$\nu = \frac{\kappa_{\rm peak}}{\sigma_{\rm noise}}, \qquad \kappa_{\rm peak} = \int \gamma_{\rm T}(\theta) Q(\theta)\,2\pi\theta\,d\theta$$
  where $Q(\theta)$ is the aperture filter function (Gaussian or HS05) and $\sigma_{\rm noise}$ is set by source intrinsic ellipticity $\sigma_e$ and number density $n_{\rm gal}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm vir}$ | Halo virial mass parameter | $h^{-1}M_\odot$ |
| $M_{\rm FOF}$ | Friends-of-friends halo mass ($b=0.2$) | $h^{-1}M_\odot$ |
| $r_{\rm vir}, \theta_{\rm vir}$ | Virial radius (physical / angular) | $h^{-1}\mathrm{Mpc}$ / arcmin |
| $r_s$ | NFW scale radius | $h^{-1}\mathrm{Mpc}$ |
| $c_{\rm vir}$ | Halo concentration parameter ($r_{\rm vir}/r_s$) | dimensionless |
| $r_t$ | BMO truncation radius | $h^{-1}\mathrm{Mpc}$ |
| $\tau_v$ | Dimensionless truncation radius ($r_t/r_{\rm vir}$) | dimensionless |
| $\tau$ | Scale-normalized truncation radius ($r_t/r_s = \tau_v c_{\rm vir}$) | dimensionless |
| $\kappa(\theta)$ | Weak lensing convergence | dimensionless |
| $\gamma_{\rm T}(\theta)$ | Tangential shear profile | dimensionless |
| $\Sigma_{\rm crit}$ | Physical critical surface mass density | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $b_h(M)$ | Linear halo bias (at $\Delta = 800$) | dimensionless |
| $\nu$ | Weak lensing mass peak signal-to-noise ratio | dimensionless |
| $Q(\theta)$ | Aperture mass filter function | $\mathrm{arcmin}^{-2}$ |

## Data, Mocks & Tools Used
- **Sato et al. (2009) Ray-Tracing Simulations** (`entities/sato09-ray-tracing`, candidate) — $1000$ independent $5^\circ \times 5^\circ$ ray-tracing realisations ($25000\,\mathrm{deg}^2$ total, $0.15'$ grid, $z_s = 0.997$) built from $200 \times 2$ $N$-body runs ($240$ and $480\,h^{-1}\mathrm{Mpc}$ boxes, $256^3$ particles) assuming $\Omega_M = 0.238$, $\Omega_\Lambda = 0.762$, $\sigma_8 = 0.76$, $h = 0.732$.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Cited as an application of stacked cluster weak lensing for cosmological constraints.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Stacked cluster weak lensing survey context.
- **Sato et al. (2009) Ray-Tracing Simulations** (`entities/sato09-ray-tracing`, candidate) — Primary $N$-body ray-tracing simulation suite used to measure stacked halo lensing profiles.
- [WMAP](../entities/wmap.md) — Third-year cosmological parameters used for the concentration-mass relation.

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — 1-halo (NFW, TJ, BMO) plus linear 2-halo decomposition of cluster lensing profiles.
- [Stacked Cluster Weak Lensing](../concepts/weak-lensing-deltasigma.md) — Radial convergence $\kappa(\theta)$ and tangential shear $\gamma_{\rm T}(\theta)$ profiles from inner radii to $>10\,\theta_{\rm vir}$.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Implications of outer-profile modeling for cluster mass calibration, concentration estimates, and shear-selected peak counts.
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight matter fluctuations in ray-tracing and large-scale structure (cosmic shear) error contributions at $\theta \gtrsim 20'$.
- [Miscentering](../concepts/miscentering.md) — Avoided in simulation stacking by centering on convergence map peaks rather than FOF centroids.

## Limitations & Caveats
- **Numerical resolution limit:** Central density profiles in the $N$-body simulations suffer from two-body relaxation and finite time-step effects below $\sim 0.08\,r_{\rm vir}$, restricting fits to $\theta/\theta_{\rm vir} \geq 0.079$.[^raw]
- **Input vs. true virial mass in BMO:** The input $M_{\rm vir}$ parameterizing $\rho_s$ in the BMO profile differs from the true nonlinear overdensity virial mass ($M(<r_{\rm vir})/M_{\rm vir} \sim 0.9$, $M_{\rm tot}/M_{\rm vir} \sim 1\text{--}1.3$), though mass-bias conclusions hold at larger overdensities such as $\Delta \approx 1600$.[^raw]
- **Linear 2-halo approximation:** The 2-halo term uses the linear matter power spectrum and deterministic Tinker et al. (2010) bias, neglecting non-linearity and stochasticity of halo bias near the virial radius.[^raw]
- **Omitted systematics in shear-fit bias tests:** Reduced shear fitting tests include only intrinsic galaxy shape noise ($\sigma_e$), omitting cosmic shear from large-scale structure (which downweights outer bins at $\theta \gtrsim 20'$ and reduces the bias) as well as halo triaxiality and correlated-matter scatter.[^raw]

## Key Figures
- `f1.eps` — Best-fit dimensionless truncation radius $\tau_v$ in the BMO profile across redshift ($z = 0.1\text{--}0.7$) and mass ($M_{\rm FOF} = 10^{13.75}\text{--}10^{14.75}\,h^{-1}M_\odot$) bins for fixed and fitted concentration parameters (median $\tau_v = 3.0$ and $2.6$, respectively).[^raw]
- `f2.eps` — Comparison of best-fit NFW, TJ, and BMO (with 1-halo and 2-halo decomposition) convergence and tangential shear profiles against ray-tracing simulation stacks for $M_{\rm FOF} = 10^{14}\,h^{-1}M_\odot$ at $z = 0.4$.[^raw]
- `f3.eps`, `f4.eps`, `f5.eps` — Figures from the middle sections (profiles and mass/concentration bias analysis; exact captions omitted in truncated source text).[^raw]
- `f6.eps` — Contours of relative bias $(\nu_{\rm NFW} - \nu)/\nu$ in weak lensing mass peak signal-to-noise ratio in the mass-redshift plane (comparing untruncated NFW without 2-halo term against BMO with $\tau_v = 2$) for Gaussian and HS05 filters.[^raw]
- `f7.eps` — Same as `f6.eps`, showing contours of relative bias in $\nu$ for the hard-truncated TJ profile.[^raw]

[^raw]: Oguri, Masamune (2011). "Detailed cluster lensing profiles at large radii and the impact on cluster weak lensing studies." 2011MNRAS.414.1851O.
