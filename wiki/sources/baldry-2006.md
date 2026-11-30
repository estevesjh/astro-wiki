---
type: Source
title: "Galaxy bimodality versus stellar mass and environment"
description: "Quantifies how the SDSS DR4 galaxy colour bimodality and stellar mass function vary with stellar mass and projected neighbour density, and tests Millennium semi-analytical AGN-feedback models against the unified red-fraction relation."
tags: ["galaxy-evolution", "galaxy-bimodality", "environment"]
aliases: ["2006MNRAS.373..469B", "astro-ph/0607648"]
bibcode: "2006MNRAS.373..469B"
arxiv: "astro-ph/0607648"
doi: "10.48550/arXiv.astro-ph/0607648"
year: 2006
first_author: "Baldry, I. K."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:15Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.373..469B"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.373..469B"
    title: "Galaxy bimodality versus stellar mass and environment"
    author: "human:baldry"
    last_modified: "2006-01-01T00:00:00Z"
---

# Baldry (2006): Galaxy bimodality versus stellar mass and environment

## Summary
This paper analyses a $z < 0.1$ sample of 151,642 galaxies from Sloan Digital Sky Survey (SDSS) Data Release Four (DR4) to measure how galaxy colour bimodality and the galaxy stellar mass function (GSMF) depend jointly on stellar mass and local environment.[^raw] Environmental density $\Sigma$ is estimated from the projected comoving distance to the 4th and 5th nearest neighbours in a luminosity-limited density-defining population ($M_r < -20$ evolved with $Q=1.6$), combining spectroscopic redshifts with calibrated photometric redshifts to correct for fibre-collision incompleteness and survey edges.[^raw]

The galaxy population divides cleanly into a red sequence and a blue sequence in rest-frame $u-r$ colour ($C_{ur}$), with the loci of both sequences in colour–mass and colour–concentration index ($\mathcal{C} = R50/R90$) showing little variation with environment.[^raw] By contrast, the red-sequence fraction $f_r$ increases continuously with both $\Sigma$ and stellar mass $\mathcal{M}$, following a unified relation $f_r = F(\Sigma, \mathcal{M})$, while the characteristic mass of the GSMF increases by $\sim 0.4\,\mathrm{dex}$ from low- to high-density environments.[^raw]

Comparing the observed unified $f_r(\Sigma, \mathcal{M})$ relation against two semi-analytical galaxy formation models built on the Millennium Simulation—Croton et al. (2006) and Bower et al. (2006)—shows that both qualitatively reproduce the mass and environmental trends because low-density regions are dominated by central galaxies and high-density regions by red satellite galaxies.[^raw] However, the Bower et al. (2006) model provides a significantly better quantitative match, primarily because its AGN feedback prescription yields a higher fraction of red central galaxies in low-density environments.[^raw]

## Key Claims & Measurements
- **Primary sample and sky coverage:** Sample C comprises 151,642 SDSS DR4 galaxies with Petrosian $r < 17.77$ and $0.010 \le z \le 0.085$, drawn from a spectroscopic area of $4,780\,\mathrm{deg}^2$ within a $6,670\,\mathrm{deg}^2$ photometric footprint (initial Sample A: 1,016,565 objects; trimmed Sample B: 850,906 galaxies).[^raw]
- **Photometric redshift calibration:** Using a spectroscopic training set of 396,302 galaxies and a $\chi^2 < 15$ matching threshold, calibrated 95% confidence-limit photo-$z$ errors have a median of $z_{\rm err, 95} = 0.04$ (typical range $0.02$–$0.07$, with a $0.02$ floor).[^raw]
- **Characteristic stellar mass vs. environment:** The characteristic mass of the GSMF increases with projected density from about $10^{10.6}\,M_\odot$ to $10^{10.9}\,M_\odot$ (Kroupa IMF, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) across $\Sigma \in [0.1, 10]\,\mathrm{Mpc}^{-2}$, corresponding to an overall increase of $\sim 0.4\,\mathrm{dex}$ from $\log \Sigma \simeq -1.2$ to $\log \Sigma \simeq +1.3$.[^raw]
- **Unified red-fraction relation:** Measuring $f_r$ in $12 \times 13$ bins of width $0.2\,\mathrm{dex}$ in $\log\Sigma$ and $\log\mathcal{M}$ demonstrates that $f_r$ increases continuously in both variables and is well described by a unified relation $f_r = F(\Sigma, \mathcal{M})$ fitted by two simple empirical functions.[^raw]
- **Double Schechter GSMFs and stellar mass density:** Double Schechter fits to the overall GSMFs across environments use a fixed faint-end slope $\alpha_2 = -1.5$, yielding a total cosmic stellar mass density parameter $\Omega_{\rm stars} \approx 0.002$ for the adopted Kroupa IMF and mass-to-light ratios.[^raw]
- **Model comparison (Millennium Simulation):** Both Croton et al. (2006) and Bower et al. (2006) semi-analytical models qualitatively match the $f_r(\Sigma, \mathcal{M})$ trends, but Croton et al. (2006) underpredicts the red fraction of central galaxies in low-density environments whereas Bower et al. (2006) achieves good quantitative agreement.[^raw]

## Key Equations & Formalism
- **Calibrated photometric redshift uncertainty:**
  $$z_{\rm err, 95} = f_{95} \left( \frac{|z_{\rm photo} - z_{\rm spec}|}{z_{\rm err, initial}} \right) z_{\rm err, initial}$$
  where $z_{\rm err, initial}$ is the weighted standard deviation of training-set matches and $f_{95}()$ scales errors to the 95th percentile of $|z_{\rm photo} - z_{\rm spec}|/z_{\rm err, initial}$.[^raw]
- **Absolute $r$-band magnitude and rest-frame colour:**
  $$M_r = r - k_r - 5\log(D_L / 10\,\mathrm{pc}), \qquad C_{ur} = (u_{\rm model} - k_u) - (r_{\rm model} - k_r)$$
  where $r$ is the Milky-Way-extinction-corrected Petrosian magnitude, $D_L$ is the luminosity distance for $(\Omega_m, \Omega_\Lambda) = (0.3, 0.7)$ and $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, and $k_u, k_r$ are $k$-corrections from `kcorrect` v4.1.3.[^raw]
- **$N$th nearest-neighbour projected density:**
  $$\Sigma_N = \frac{N}{\pi d_N^2}$$
  where $d_N$ is the projected comoving distance to the $N$th nearest neighbour in the density-defining population ($M_r < -20 - 1.6(z - 0.05)$ within $\pm 1000\,\mathrm{km\,s^{-1}}$ for spec-$z$ or $\pm z_{\rm err, 95}$ for photo-$z$); $\Sigma$ averages $\log \Sigma_4$ and $\log \Sigma_5$.[^raw]
- **Double Schechter mass function:**
  $$\phi_X \, \mathrm{d}X = e^{-X/X^{*}} \left[ \phi^{*}_1 \left( \frac{X}{X^{*}} \right)^{\alpha_1} + \phi^{*}_2 \left( \frac{X}{X^{*}} \right)^{\alpha_2} \right] \frac{\mathrm{d}X}{X^{*}}$$
  where $\phi_X\,\mathrm{d}X$ is the number density in $[X, X + \mathrm{d}X]$, $X^*$ is the characteristic scale, $\phi_1^*, \phi_2^*$ are normalizations, and $\alpha_2 < \alpha_1$ (with $\alpha_2 = -1.5$ fixed) captures the faint/low-mass end.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathcal{M}$ | Galaxy stellar mass (Kroupa IMF, $H_0=70$) | $M_\odot$ |
| $\Sigma$ | Best-estimate projected neighbour density (mean of $\log\Sigma_4, \log\Sigma_5$) | $\mathrm{Mpc}^{-2}$ (comoving) |
| $\Sigma_N$ | Projected density to the $N$th nearest neighbour | $\mathrm{Mpc}^{-2}$ (comoving) |
| $d_N$ | Projected comoving distance to the $N$th nearest neighbour | $\mathrm{Mpc}$ |
| $f_r$ | Fraction of galaxies on the red sequence | dimensionless |
| $C_{ur}$ | Rest-frame $u - r$ model colour | $\mathrm{mag}$ |
| $M_r$ | $r$-band Petrosian absolute magnitude | $\mathrm{mag}$ |
| $\mathcal{C}$ | Inverse concentration index ($R50 / R90$, $r/i$-band average) | dimensionless |
| $\mu_{\rm mod}$ | Modified $r$-band half-light surface brightness | $\mathrm{mag\,arcsec^{-2}}$ |
| $z_{\rm err, 95}$ | Calibrated 95% confidence photometric redshift error | dimensionless |
| $\phi_X$ | Double Schechter stellar mass or luminosity function | $\mathrm{Mpc}^{-3}$ per unit $X$ |
| $\alpha_1, \alpha_2$ | Bright/intermediate and faint-end Schechter slopes ($\alpha_2 = -1.5$) | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 imaging ($ugriz$) and Main Galaxy Sample spectroscopy ($r < 17.77$) accessed via CasJobs.[^raw]
- [Millennium Simulation](../entities/millennium.md) — Dark matter $N$-body simulation underlying the Bower et al. (2006) and Croton et al. (2006) semi-analytical galaxy catalogues.[^raw]
- `kcorrect` (v4.1.3) and `idlutils` — IDL software packages used for $k$-corrections and data utilities.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR4).
- [Millennium Simulation](../entities/millennium.md) — $N$-body simulation hosting the semi-analytical galaxy formation models compared to observations.

## Concepts Covered
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — Central topic: red-sequence fraction $f_r(\Sigma, \mathcal{M})$ and satellite vs. central quenching in halos.
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Environmental variation of the GSMF and double Schechter fits with fixed $\alpha_2 = -1.5$.
- [Galaxy Morphology-Density Relation](../concepts/morphology-density-relation.md) — Colour–concentration ($\mathcal{C}$) and environmental density trends across groups and clusters.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Empirical $\chi^2$-weighted photo-$z$ estimation and $z_{\rm err, 95}$ calibration used to mitigate fibre-collision incompleteness.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback in central galaxies in the Bower et al. (2006) and Croton et al. (2006) models.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as an environmental process not explicitly included in the semi-analytical models, which instead strip external gas reservoirs upon satellite infall.

## Limitations & Caveats
- **Fibre-collision and edge effects:** SDSS spectrograph fibres cannot be placed closer than $55''$ on a single plate, requiring neighbour-dependent completeness weights and photo-$z$ supplementation (with typical $z_{\rm err, 95} \sim 0.04$) for $\Sigma$ measurements near edges and in dense regions.[^raw]
- **Over-quenching of satellites in models:** Both Millennium-based semi-analytical models remove external gas reservoirs too rapidly when galaxies become satellites, producing overly red satellite populations even in relatively low-mass parent halos.[^raw]
- **Model degeneracy:** While the Bower et al. (2006) model matches the unified $f_r(\Sigma, \mathcal{M})$ relation well, matching other observables such as lower-mass galaxies, detailed colour–mass relations, and environmental GSMFs requires further testing.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Baldry, I. K. (2006). "Galaxy bimodality versus stellar mass and environment." 2006MNRAS.373..469B.
