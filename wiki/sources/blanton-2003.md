---
type: Source
title: "The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1"
description: "Measures the optical galaxy luminosity function and luminosity density at z = 0.1 across five shifted SDSS bandpasses using 147,986 galaxies and an evolution-aware maximum likelihood estimator."
tags: ["galaxy-evolution", "luminosity-function", "sdss"]
aliases: ["2003ApJ...592..819B", "astro-ph/0210215"]
bibcode: "2003ApJ...592..819B"
arxiv: "astro-ph/0210215"
doi: "10.1086/375776"
year: 2003
first_author: "Blanton, Michael R."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003ApJ...592..819B"
sources:
  - id: "raw"
    resource: "../../raw/2003ApJ...592..819B"
    title: "The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1"
    author: "human:blanton"
    last_modified: "2003-01-01T00:00:00Z"
---

# Blanton (2003): The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1

## Summary
Using a catalog of 147,986 galaxy redshifts and fluxes from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Large-Scale Structure `sample10`, this paper measures the galaxy luminosity function and total luminosity density at $z = 0.1$ in five optical bandpasses ($^{0.1}u$, $^{0.1}g$, $^{0.1}r$, $^{0.1}i$, $^{0.1}z$) defined by shifting the SDSS filters to match their rest-frame shapes at $z = 0.1$.[^raw] The analysis assumes a flat $\Lambda$CDM cosmology with $\Omega_0 = 0.3$, $\Omega_\Lambda = 0.7$, and $h = 1$ ($H_0 = 100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$).[^raw]

To estimate the luminosity function, the authors apply a maximum likelihood method that accommodates a general luminosity function shape, incorporates simple luminosity and number density evolution, accounts for flux uncertainties, and models the survey flux and surface-brightness limits across unique tile-overlap regions ("sectors").[^raw] Galaxy magnitudes are primarily measured with SDSS Petrosian apertures, and are cross-checked against axisymmetric Sérsic profile fits to test whether flux outside the finite Petrosian aperture biases the inferred luminosity density.[^raw]

The resulting luminosity densities are $\sim 0.5$ mag fainter than earlier SDSS commissioning-data estimates, a shift driven almost entirely by the inclusion of luminosity evolution in the model.[^raw] Once evolution and bandpass/zeropoint conversions are accounted for, the SDSS optical luminosity densities agree well with measurements from the [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) and the Millennium Galaxy Catalog, and are compared alongside near-infrared estimates from [Two-Micron All Sky Survey (2MASS)](../entities/2mass.md).[^raw]

## Key Claims & Measurements
- **Sample size and sky coverage:** The `sample10` catalog contains 147,986 Main Sample galaxy redshifts drawn from $\sim 2,000\text{ deg}^2$ of spectroscopic observations out of $2,873\text{ deg}^2$ imaged and targeted as of April 2002.[^raw]
- **Shifted bandpasses:** The $z = 0.1$-shifted SDSS filters $^{0.1}u$, $^{0.1}g$, $^{0.1}r$, $^{0.1}i$, and $^{0.1}z$ have effective wavelengths $\lambda_{\mathrm{eff}} = [3216, 4240, 5595, 6792, 8111\text{ \AA}]$, respectively.[^raw]
- **Luminosity densities at $z = 0.1$ (Petrosian magnitudes):** Expressed in absolute AB magnitudes per $\mathrm{Mpc}^3$ (for $\Omega_0 = 0.3$, $\Omega_\Lambda = 0.7$, $h = 1$), the measured luminosity densities are $[-14.10 \pm 0.15, -15.18 \pm 0.03, -15.90 \pm 0.03, -16.24 \pm 0.03, -16.56 \pm 0.02]$ in $[^{0.1}u, ^{0.1}g, ^{0.1}r, ^{0.1}i, ^{0.1}z]$, respectively.[^raw]
- **$^{0.1}r$-band Schechter function parameters:** The best-fit Schechter function yields $\phi_\ast = (1.49 \pm 0.04) \times 10^{-2}\,h^3\text{ Mpc}^{-3}$, $M_\ast - 5\log_{10} h = -20.44 \pm 0.01$, and $\alpha = -1.05 \pm 0.01$.[^raw]
- **Solar luminosity density in $^{0.1}r$:** The $^{0.1}r$-band luminosity density corresponds to $(1.84 \pm 0.04) \times 10^8\,h\,L_{^{0.1}r,\odot}\text{ Mpc}^{-3}$.[^raw]
- **Aperture corrections:** Sérsic model magnitudes yield luminosity densities similar to Petrosian magnitudes, indicating that flux outside the Petrosian aperture is not a major correction.[^raw]
- **AB calibration offsets:** Small *a posteriori* shifts of $\Delta m = [-0.042, 0.036, 0.015, 0.013, -0.002]$ mag in $[u, g, r, i, z]$ are applied to place SDSS pipeline magnitudes on a true AB system.[^raw]
- **2dFGRS and 2MASS comparison:** Converting 2dFGRS $b_j$ magnitudes via $b_j(\mathrm{AB}) = b_j(\mathrm{2dFGRS}) + 0.04 - 0.07$ (uncertain at $\sim 0.05$ mag) reconciles SDSS and 2dFGRS; 2MASS $J$ and $K_s$ Vega-to-AB shifts are $(0.91, 1.85)$ mag with an assumed $Q = 1$ evolution correction to $z = 0.1$.[^raw]

## Key Equations & Formalism
- **SDSS Petrosian ratio:** Defines the Petrosian radius where the local annular surface brightness falls to a threshold fraction ($0.2$) of the mean interior surface brightness, with $\alpha_{\mathrm{lo}} = 0.8$, $\alpha_{\mathrm{hi}} = 1.25$, and flux integrated within $N_P = 2$ Petrosian radii:
  $$\mathcal{R}_P(\theta) \equiv \frac{\left. \int_{\alpha_{\mathrm{lo}} \theta}^{\alpha_{\mathrm{hi}} \theta} d\theta'\, 2\pi \theta' I(\theta') \right/ \left[\pi(\alpha_{\mathrm{hi}}^2 - \alpha_{\mathrm{lo}}^2)\theta^2\right]}{\left. \int_0^\theta d\theta'\, 2\pi \theta' I(\theta') \right/ [\pi \theta^2]}$$
  where $I(\theta)$ is the azimuthally averaged surface brightness profile.[^raw]
- **Axisymmetric Sérsic profile:** Fit to the $i$-band radial profile (convolved with the double-Gaussian seeing model) to estimate total galaxy flux extrapolated to infinity:
  $$I(r) = A \exp\left[ - (r/r_0)^{1/n} \right]$$
  where $A$, $r_0$, and $n$ quantify amplitude, scale radius, and concentration ($n=1$ exponential; $n=4$ de Vaucouleurs).[^raw]
- **SDSS Main Sample target selection criteria:**
  $$r_{\mathrm{PSF}} - r_{\mathrm{model}} > s_{\mathrm{limit}}, \quad r_{\mathrm{petro}} < r_{\mathrm{limit}}, \quad \mu_{50} < \mu_{50,\mathrm{limit}}$$
  with typical bulk-area thresholds $s_{\mathrm{limit}} = 0.3$, $r_{\mathrm{limit}} = 17.77$, and $\mu_{50,\mathrm{limit}} = 24.5$.[^raw]
- **2dFGRS $b_j$ to AB magnitude conversion:**
  $$b_j - B = -0.28(B - V), \qquad b_j(\mathrm{AB}) = b_j(\mathrm{2dFGRS}) + 0.04 - 0.07$$
  derived from photographic plate response tests to place 2dFGRS on the AB system.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $^{0.1}u, ^{0.1}g, ^{0.1}r, ^{0.1}i, ^{0.1}z$ | SDSS bandpasses blueshifted to $z = 0.1$ | AB magnitudes |
| $\lambda_{\mathrm{eff}}$ | Effective wavelength of shifted bandpass | $\text{\AA}$ |
| $\phi_\ast$ | Schechter function characteristic number density | $h^3\text{ Mpc}^{-3}$ |
| $M_\ast$ | Schechter function characteristic absolute magnitude | AB mag ($-5\log_{10} h$) |
| $\alpha$ | Schechter function faint-end slope | dimensionless |
| $I(r), I(\theta)$ | Azimuthally averaged surface brightness profile | flux per unit solid angle |
| $r_0, n$ | Sérsic scale radius and concentration index | angular / dimensionless |
| $r_{\mathrm{petro}}$ | Extinction-corrected $r$-band Petrosian magnitude | AB mag |
| $\mu_{50}$ | Petrosian half-light surface brightness in $r$-band | $\text{mag arcsec}^{-2}$ |
| $Q$ | Luminosity evolution parameter | $\text{mag}$ per unit redshift |
| $\Omega_0, \Omega_\Lambda, h$ | Matter density, vacuum energy density, Hubble parameter | dimensionless ($H_0 = 100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$) |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Imaging and spectroscopic Main Sample (`sample10`, 147,986 galaxy redshifts over $\sim 2,000\text{ deg}^2$), reduced with `photo` (`v5_0`–`v5_2`), `specBS v4_8`, and `kcorrect v1_11`[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — External $b_j$-band luminosity density comparison sample[^raw]
- [Two-Micron All Sky Survey (2MASS)](../entities/2mass.md) — External near-infrared ($J, K_s$) luminosity density comparison sample[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey providing `sample10`[^raw]
- [2dF Galaxy Redshift Survey (2dFGRS)](../entities/2df.md) — Optical redshift survey compared in $b_j$[^raw]
- [Two-Micron All Sky Survey (2MASS)](../entities/2mass.md) — Near-infrared survey compared in $J$ and $K_s$[^raw]

## Concepts Covered
- [Galaxy Stellar Mass Function and Luminosity Function](../concepts/stellar-mass-function.md) — Maximum likelihood estimation of the $z = 0.1$ optical galaxy luminosity function, Schechter parameterization, and integrated luminosity density across five bands[^raw]

## Limitations & Caveats
- **Evolution modeling and differential evolution:** The current fits assume global luminosity evolution rather than allowing different galaxy types (red vs. blue) to evolve at different rates or allowing the luminosity function shape to evolve.[^raw]
- **Surface-brightness selection:** While SDSS is estimated to miss only $\sim 5\%$ of luminosity density below $\mu_{r,50} \sim 24$, significant incompleteness could still arise if sky-subtraction systematics affect low-surface-brightness galaxies (testing via simulated galaxies is noted as ongoing).[^raw]
- **Absolute spectrophotometric calibration:** Uncertainties of at least $\sim 5\%$ in the spectrophotometric calibration of the primary standard BD+17 4708, bandpass response variations, and unverified infrared Vega models for 2MASS limit cross-survey physical luminosity density comparisons to $\gtrsim 5\%$.[^raw]
- **Petrosian vs. total flux:** Petrosian apertures capture $>99\%$ of an exponential ($n=1$) profile's flux but only $\sim 80\%$ of a de Vaucouleurs ($n=4$) profile's flux in the absence of seeing, though Sérsic-fit comparisons indicate this is not a major bias in the total luminosity density.[^raw]
- **Early `photo` model magnitudes:** The versions of `photo` (`v5_0`–`v5_2`) used for `sample10` had an outer model-fit radius too small to accurately model large galaxies, motivating the use of custom Sérsic fits instead of SDSS model magnitudes.[^raw]

## Key Figures
- `f1.eps`, `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6.eps`, `f7.eps`, `f8.eps`, `f9.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f13.eps`, `f14.eps` — Figures from the raw arXiv source (the truncated text excerpt references the `sample10` equatorial pie slice, Galactic sky distribution, shifted $z=0.1$ filter responses, band quality-assurance model counts, and multi-survey luminosity density versus wavelength).[^raw]

[^raw]: Blanton, Michael R. (2003). "The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1." 2003ApJ...592..819B.
