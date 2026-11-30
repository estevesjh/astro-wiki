---
type: Source
title: "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium"
description: "Compares Eulerian cosmological cluster simulations with and without radiative cooling and star formation against deep Chandra observations, finding improved agreement in ICM profiles and scaling relations outside cores alongside a factor of 2–3 stellar overcooling discrepancy."
tags: ["cluster-cosmology", "icm-thermodynamics", "hydrodynamical-simulations"]
aliases: ["2007ApJ...668....1N", "astro-ph/0703661"]
bibcode: "2007ApJ...668....1N"
arxiv: "astro-ph/0703661"
doi: "10.48550/arXiv.astro-ph/0703661"
year: 2007
first_author: "Nagai, Daisuke"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJ...668....1N"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJ...668....1N"
    title: "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium"
    author: "human:nagai"
    last_modified: "2007-01-01T00:00:00Z"
---

# Nagai (2007): Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium

## Summary
This paper investigates how galaxy formation processes—specifically radiative cooling, star formation, metal enrichment, and supernova thermal feedback—shape the thermodynamic structure of the intracluster medium (ICM). Using high-resolution Eulerian cosmological simulations of 16 galaxy clusters with the Adaptive Refinement Tree (ART) code, the authors compare a non-radiative ("non-radiative") baseline suite against a matched radiative suite ("cooling+SF" or CSF) started from identical initial conditions, and test both against deep [Chandra](../entities/chandra.md) X-ray observations of 13 nearby relaxed clusters.[^raw]

Outside cluster cores, the CSF simulations reproduce the observed ICM density, temperature, entropy, and pressure profiles substantially better than the non-radiative runs, enhancing ICM entropy to observed levels out to half the virial radius while preserving near self-similar entropy scaling with mean temperature outside cores. Pressure profiles in both simulations and observations are close to self-similar with small cluster-to-cluster scatter, motivating an analytic generalized NFW pressure parameterization for Sunyaev-Zel'dovich (SZ) and X-ray studies.[^raw]

Mock [Chandra](../entities/chandra.md) analyses of the simulated sample yield $M_{500}$–$T_X$ and $M_{500}$–$Y_X$ scaling relations consistent with self-similar expectations and agreeing with observations to $\approx 10\%$–$20\%$ in normalization, with the residual offset attributable to $\approx 15\%$ hydrostatic mass bias from subsonic turbulent gas motions. Despite this success in the hot gas phase, the CSF runs convert $\approx 40\%$ of cluster baryons within $r_{500}$ into stars by $z=0$, exceeding observed stellar mass fractions by a factor of $2$–$3$ (the overcooling problem).[^raw]

## Key Claims & Measurements
- **Sample and cosmology:** 16 simulated clusters at $z=0$ (and their most massive progenitors at $z=0.6$) in flat $\Lambda$CDM ($\Omega_{\rm m}=0.3$, $\Omega_\Lambda=0.7$, $\Omega_{\rm b}=0.04286$, $h=0.7$, $\sigma_8=0.9$; scaled to fiducial $f_b=0.175$ for observational comparisons), with peak spatial resolution $\approx 5$–$7\,h^{-1}\,{\rm kpc}$ and dark matter particle masses $2.7\times 10^8$ to $9.1\times 10^8\,h^{-1}\,M_\odot$.[^raw]
- **Overdensity radii ratios:** Across the CSF, non-radiative, and observational samples, $r_{200} \approx 1.52\,r_{500}$, $r_{1000} \approx 0.71\,r_{500}$, and $r_{2500} \approx 0.44\,r_{500}$.[^raw]
- **ICM entropy and pressure profiles:** Cooling and star formation enhance ICM entropy to observed levels out to $\sim 0.5\,r_{\rm vir}$, and entropy scaling with mean ICM temperature outside cores is consistent with self-similarity within observational uncertainties; pressure profiles are nearly self-similar with very small cluster-to-cluster scatter.[^raw]
- **Scaling relation scatter:** Among X-ray mass proxies, $M_{500}$–$Y_X$ exhibits only $\approx 7\%$ scatter across both $z=0$ and $z=0.6$ and both relaxed and unrelaxed clusters, whereas $M_{500}$–$T_X$ exhibits $\sim 20\%$ scatter in $M_{500}$, driven primarily by unrelaxed merging systems biased low in $T_X$ at fixed mass.[^raw]
- **Hydrostatic mass bias:** X-ray observable–mass relation normalizations agree between CSF simulations and [Chandra](../entities/chandra.md) observations to $\approx 10\%$–$20\%$, matching an $\approx 15\%$ underestimate in X-ray hydrostatic mass estimates caused by non-thermal pressure support from subsonic turbulent gas motions.[^raw]
- **Generalized NFW pressure fits (Appendix A):** Relaxed [Chandra](../entities/chandra.md) clusters ($T_X > 5\,{\rm keV}$) are well fit by $(P_0, c_{500}, \alpha, \beta, \gamma) = (3.3, 1.8, 1.3, 4.3, 0.7)$; relaxed CSF clusters match the same parameters except for a steeper inner slope $\gamma = 1.1$, unrelaxed CSF clusters give $(2.0, 1.5, 1.4, 4.3, 1.0)$, and relaxed non-radiative clusters require $(38.0, 3.0, 1.1, 4.3, 0.3)$.[^raw]
- **Baryon budget and overcooling:** CSF clusters at $z=0$ have hot gas mass fractions of $\approx 60\%$–$70\%$ of the universal value (consistent with observations) but $\approx 40\%$ of baryons within $r_{500}$ in stars, a factor of $2$–$3$ higher than observed stellar fractions of $\approx 5\%$–$10\%$ to $\approx 15\%$–$20\%$.[^raw]

## Key Equations & Formalism
- **Star formation rate prescription:**
  $$\dot{\rho}_{\ast} = \frac{\rho_{\rm gas}^{1.5}}{t_{\ast}}$$
  where $\dot{\rho}_{\ast}$ is the star formation rate density, $\rho_{\rm gas}$ is the local gas density, and $t_{\ast} = 4\times 10^9\,{\rm yr}$, applied in regions with $T < 2\times 10^4\,{\rm K}$ and $n > 0.1\,{\rm cm}^{-3}$.[^raw]
- **X-ray integrated pressure proxy:**
  $$Y_X \equiv M_{\rm gas} T_X$$
  where $M_{\rm gas}$ is the ICM gas mass and $T_X$ is the single-temperature spectral fit within $[0.15, 1]r_{500}$.[^raw]
- **Generalized NFW pressure profile (Appendix A):**
  $$\frac{P(r)}{P_{500}} = \frac{P_0}{x^{\gamma}(1 + x^{\alpha})^{(\beta - \gamma)/\alpha}}$$
  where $x \equiv r/r_s$, $r_s = r_{500}/c_{500}$, $P_{500}$ is the characteristic pressure scale, and $(\alpha, \beta, \gamma)$ are the logarithmic slopes at $r \sim r_s$, $r \gg r_s$, and $r \ll r_s$, respectively.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{500}$ | Radius enclosing mean density $500\rho_{\rm crit}(z)$ | $h^{-1}\,{\rm Mpc}$ |
| $r_{200}, r_{1000}, r_{2500}$ | Overdensity radii ($\approx 1.52, 0.71, 0.44 \times r_{500}$) | $h^{-1}\,{\rm Mpc}$ |
| $M_{500}^{\rm tot}$ | Total cluster mass within $r_{500}$ | $h^{-1}\,10^{13}\,M_\odot$ |
| $M_{500}^{\rm gas}$ | ICM gas mass within $r_{500}$ | $h^{-1}\,10^{13}\,M_\odot$ |
| $T_X$ | Mock or observed X-ray spectral temperature in $[0.15, 1]r_{500}$ | ${\rm keV}$ |
| $T_{\rm mg}$ | 3D gas-mass-weighted average ICM temperature in simulations | ${\rm keV}$ |
| $Y_X$ | X-ray equivalent of integrated pressure ($M_{\rm gas} T_X$) | $M_\odot\,{\rm keV}$ |
| $L_X$ | Cluster X-ray luminosity | ${\rm erg\ s^{-1}}$ |
| $P(r)$ | ICM thermal pressure profile | normalized to $P_{500}$ |
| $P_0, c_{500}$ | Generalized NFW pressure normalization and concentration ($r_{500}/r_s$) | dimensionless |
| $\alpha, \beta, \gamma$ | Generalized NFW slopes at $r \sim r_s$, $r \gg r_s$, and $r \ll r_s$ | dimensionless |
| $f_b$ | Cosmic baryon fraction ($\Omega_{\rm b}/\Omega_{\rm m}$) | dimensionless |

## Data, Mocks & Tools Used
- [Adaptive Refinement Tree (ART)](../entities/art.md) — Eulerian adaptive mesh refinement $N$-body + gasdynamics code used to run the 16 non-radiative and CSF cluster simulations.[^raw]
- [Cloudy](../entities/cloudy.md) — Photoionization and radiative cooling/heating table generator (ver. 96b4) used for metallicity-dependent cooling and UV background heating.[^raw]
- [Chandra](../entities/chandra.md) — Observational sample of 13 relaxed $z \sim 0$ clusters (with 10 used for $r_{500}$/mass comparisons) and mock X-ray image/spectrum pipeline for simulated clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Entropy measurements of 10 clusters and mass-profile $r_{200}/r_{500}$ comparisons.[^raw]
- [ROSAT](../entities/rosat.md) and [ASCA](../entities/asca.md) — Joint archival entropy measurements for 64 clusters used in the entropy scaling comparison.[^raw]

## Entities Mentioned
- [Chandra](../entities/chandra.md) — Primary X-ray observational dataset and mock-observation analysis framework.
- [XMM-Newton](../entities/xmm-newton.md) — External X-ray cluster entropy and mass-profile comparison dataset.
- [ROSAT](../entities/rosat.md) — External X-ray cluster entropy comparison dataset (joint with ASCA).
- [Adaptive Refinement Tree (ART)](../entities/art.md) — Cosmological $N$-body + Eulerian AMR hydrodynamics simulation code.
- [Cloudy](../entities/cloudy.md) — Radiative cooling and heating rate table code.
- [ASCA](../entities/asca.md) — X-ray observatory contributing to the 64-cluster archival entropy sample.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates cluster counts, $M$–$Y_X$ scaling, and self-similar redshift evolution as cosmological probes.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Identifies an $\approx 15\%$ underestimate in X-ray hydrostatic masses due to subsonic turbulent gas motions.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Evaluates supernova thermal feedback, radiative cooling, and metal enrichment versus missing AGN/cosmic-ray/viscosity physics.
- [NFW Profile](../concepts/nfw-profile.md) — Adapts the generalized NFW functional form to parameterize the ICM pressure profile $P(r)/P_{500}$.
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Motivates analytic ICM pressure profile parameterizations for SZ cluster surveys and $Y_X$ modeling.
- [Intracluster Light](../concepts/intracluster-light.md) — Discusses potential missed low-surface-brightness stellar light in optical stellar-fraction measurements.

## Limitations & Caveats
- **Missing non-thermal and AGN physics:** The simulations omit AGN feedback/bubbles, physical viscosity, magnetic fields, and cosmic rays, which could alter core thermodynamics and non-thermal pressure support.[^raw]
- **Overcooling problem:** The CSF runs convert $\approx 40\%$ of cluster baryons within $r_{500}$ into stars by $z=0$, a factor of $2$–$3$ above optical stellar-fraction estimates; ad hoc stronger feedback that suppresses star formation pushes gas profiles back toward the non-radiative limit and degrades agreement with X-ray data.[^raw]
- **Excluded low-temperature observational systems:** Three low-$T_X$ [Chandra](../entities/chandra.md) clusters (USGC S152, A262, RXJ1159+5531) are excluded from $M_{500}$ and $r_{500}$-normalized comparisons due to insufficient radial coverage.[^raw]
- **Erratum to prior work:** Table 1 corrects erroneous $T_X$ values previously reported in Table 1 of Nagai et al. (2007).[^raw]

## Key Figures
- `fig1a.eps`, `fig1b.eps`, `fig1c.eps`, `fig1d.eps` — Multi-panel ICM profile comparisons (figure captions appear in the truncated middle sections of the source text).[^raw]
- `fig2a.eps`, `fig2b.eps`, `fig2c.eps`, `fig2d.eps` — Multi-panel ICM profile/scaling comparisons (figure captions appear in the truncated middle sections of the source text).[^raw]
- `fig3.eps` — ICM comparison figure (caption appears in the truncated middle sections of the source text).[^raw]
- `fig4.eps` — ICM comparison figure (caption appears in the truncated middle sections of the source text).[^raw]
- `fig5a.eps`, `fig5b.eps`, `fig5c.eps`, `fig5d.eps`, `fig5e.eps` — Multi-panel scaling/comparison figures (figure captions appear in the truncated middle sections of the source text).[^raw]

[^raw]: Nagai, Daisuke (2007). "Effects of Galaxy Formation on Thermodynamics of the Intracluster Medium." 2007ApJ...668....1N.
