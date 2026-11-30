---
type: Source
title: "A comprehensive picture of baryons in groups and clusters of galaxies"
description: "Investigates the gas, stellar, and total baryon mass fractions within r_2500 and r_500 across 123 galaxy groups and clusters using XMM-Newton, Chandra, and SDSS-DR8 data."
tags: ["cluster-cosmology", "baryon-fraction", "galaxy-clusters"]
aliases: ["2013A&A...555A..66L", "1304.6061"]
bibcode: "2013A&A...555A..66L"
arxiv: "1304.6061"
doi: "10.1051/0004-6361/201220423"
year: 2013
first_author: "Laganá, T. F."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:55:24Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013A&A...555A..66L"
sources:
  - id: "raw"
    resource: "../../raw/2013A&A...555A..66L"
    title: "A comprehensive picture of baryons in groups and clusters of galaxies"
    author: "human:lagana"
    last_modified: "2013-01-01T00:00:00Z"
---

# Laganá (2013): A comprehensive picture of baryons in groups and clusters of galaxies

## Summary
This work investigates the distribution of baryons—hot intracluster gas and stars in galaxies—in galaxy groups and clusters and evaluates their use as cosmological probes.[^raw] The authors assemble a sample of 123 systems spanning $0.02 < z < 1.3$, temperatures $kT_{500} = 1.0\text{--}9.0\ \mathrm{keV}$, and total masses $M_{500} \sim 10^{13}\text{--}4 \times 10^{15}\ h_{70}^{-1}\ M_{\odot}$, combining 9 galaxy groups analyzed with [XMM-Newton](../entities/xmm-newton.md) and 114 clusters from [Chandra](../entities/chandra.md) (M12).[^raw] For a subsample of 37 systems (9 groups and 28 clusters) with overlapping [SDSS](../entities/sdss.md) DR8 photometry, they homogeneously compute stellar masses alongside X-ray hydrostatic gas and total masses inside $r_{2500}$ and $r_{500}$.[^raw]

The authors find that the cumulative gas mass fraction $f_{\rm gas}$ inside both $r_{2500}$ and $r_{500}$ increases with total mass, whereas the differential gas mass fraction between $r_{2500}$ and $r_{500}$ is independent of total mass for systems with $M_{500} > 10^{14}\ M_{\odot}$.[^raw] Conversely, the stellar mass fraction decreases toward higher-mass systems more steeply than $f_{\rm gas}$ increases, reflecting lower star-formation efficiency in massive clusters.[^raw] Adding both components yields a total baryon fraction $f_{\rm b}$ that rises with mass to match the [WMAP](../entities/wmap.md) 7-year value at $M_{500} \sim 10^{14}\ M_{\odot}$, while remaining significantly below the cosmic value in lower-mass groups.[^raw]

Testing whether diffuse intracluster light (ICL) can account for the missing baryons in groups, the authors show that the stellar component would need to increase by a factor of three, which is inconsistent with current observations.[^raw] They conclude that non-thermal processes such as AGN feedback expel gas from the shallower potential wells of groups beyond $r_{2500}$ and $r_{500}$, while ram-pressure stripping quenches star formation in massive clusters.[^raw] Because the differential gas mass fraction is nearly constant with mass and $f_{\rm gas}$ shows no redshift evolution at the $2\sigma$ level, clusters provide a clean probe for constraining $\Omega_{\rm m}$.[^raw]

## Key Claims & Measurements
- **Sample & mass range:** 123 systems ($0.02 < z < 1.3$) with $kT_{500} = 1.0\text{--}9.0\ \mathrm{keV}$ and $M_{500} = (\sim 10^{13}\text{--}4 \times 10^{15})\ h_{70}^{-1}\ M_{\odot}$; 37 systems (9 groups, 28 clusters) have both optical and X-ray data, and 123 systems (9 groups, 114 clusters) enter the gas-fraction analysis.[^raw]
- **Cosmological baseline:** Adopts $\Lambda$CDM with $H_0 = 70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ and $\Omega_M = 0.3$, quoting 68% confidence errors, and compares against $f_{\rm b}^{\rm WMAP-7} = 0.169 \pm 0.009$.[^raw]
- **Mass-dependent gas & stellar fractions:** Cumulative $f_{\rm gas}$ inside $r_{2500}$ and $r_{500}$ depends on total mass (more steeply inside $r_{2500}$), whereas the differential gas mass fraction ($f_{\rm gas, 2500} - f_{\rm gas, 500}$) shows no dependence on total mass for $M_{500} > 10^{14}\ M_{\odot}$.[^raw]
- **Star-formation efficiency:** The stellar mass fraction inside $r_{2500}$ and $r_{500}$ decreases by an order of magnitude from groups to massive clusters, and both the cold baryon fraction and star-formation efficiency decrease from $r_{2500}$ to $r_{500}$.[^raw]
- **Low-mass baryon deficit & ICL:** For $M_{500} < 10^{14}\ M_{\odot}$, the observed $f_{\rm b}$ is discrepant with WMAP-7 at the $5\sigma$ level; explaining this deficit with ICL would require increasing the stellar component by a factor of three.[^raw]
- **Redshift independence & $\Omega_{\rm m}$ bounds:** $f_{\rm gas}$ within $r_{2500}$ and $r_{500}$ does not depend on redshift at the $2\sigma$ level; total $f_{\rm b}$ estimates imply $0.22 < \Omega_{\rm m} < 0.55$ (abstract) or $0.17 < \Omega_{\rm m} < 0.55$ when combined with primordial nucleosynthesis (conclusions).[^raw]

## Key Equations & Formalism
- **Absolute magnitude conversion:**
  $$M = m - 25 - 5 \log(d_{L}/ 1\,\mathrm{Mpc}) - K(z)$$
  where $m$ is the apparent $i$-band magnitude, $d_L$ is the luminosity distance, and $K(z)$ is the morphological-type-dependent $K$-correction.[^raw]
- **Limiting stellar mass for completeness:**
  $$\log \mathcal{M}_{\rm lim}^{\rm star} = \log \mathcal{M} + 0.4 \times (i - 21.3)$$
  where $\mathcal{M}$ is the stellar mass of a galaxy with apparent magnitude $i$, fitted across redshift bins as $\log \mathcal{M}_{\rm lim}^{\rm star}(z) = 11.67 \times z^{0.13}$.[^raw]
- **Missing stellar mass fraction below completeness limit:**
  $$f = 1 - \frac{\int_{\mathcal{M}_{\rm lim}}^{\mathcal{M}_{\rm max}} \mathcal{M} f(\mathcal{M})\, d\mathcal{M}}{\int_{\mathcal{M}_{\rm min}}^{\mathcal{M}_{\rm max}} \mathcal{M} f(\mathcal{M})\, d\mathcal{M}}$$
  where $f(\mathcal{M})$ is a Schechter stellar mass function with $\mathcal{M}_{\rm min} = 10^{8}\ M_{\odot}$ and $\mathcal{M}_{\rm max} = 10^{13}\ M_{\odot}$, yielding missing fractions of $<1\%$ up to $4\%$ (at $z > 0.3$).[^raw]
- **Gas mass from a $\beta$-model electron density profile:**
  $$M_{\rm gas}(r) = 4\pi m_{p} \mu_{e} \int_{0}^{r_{\Delta}} n_{e}(r) r^{2}\, dr, \qquad n_{e}(r) = \frac{n_{0}}{\left[1 + (r/r_{c})^{2}\right]^{3\beta/2}}$$
  where $m_p$ is the proton mass, $\mu_e = 0.81$, $n_0$ is the central electron density, $r_c$ is the core radius, and $\beta$ is the surface-brightness slope.[^raw]
- **Total baryon mass fraction and WMAP-7 deficit:**
  $$f_{\rm b} = \frac{M_{\rm gas} + M_{\rm star}}{M_{\rm tot}}, \qquad M_{\rm diff} = \left(f_{\rm b}^{\rm WMAP-7} - f_{\rm b}^{\rm obs}\right) \times M_{500}$$
  where $M_{\rm diff}$ is the missing baryonic mass relative to $f_{\rm b}^{\rm WMAP-7}$ inside $r_{500}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}, M_{2500}$ | Total mass within overdensity radius $r_{500}$ or $r_{2500}$ | $h_{70}^{-1}\ M_{\odot}$ |
| $r_{500}, r_{2500}$ | Characteristic radii enclosing mean density $500$ or $2500$ times critical density | $\mathrm{Mpc}$ |
| $M_{\rm gas}$ | Hot intracluster gas mass within $r_{\Delta}$ | $M_{\odot}$ |
| $M_{\rm star}$ | Total stellar mass in member galaxies within $r_{\Delta}$ | $M_{\odot}$ |
| $f_{\rm gas}$ | Gas mass fraction $M_{\rm gas}/M_{\rm tot}$ | dimensionless |
| $f_{\rm b}$ | Total baryon mass fraction $(M_{\rm gas} + M_{\rm star})/M_{\rm tot}$ | dimensionless |
| $kT_{500}$ | X-ray gas temperature within $r_{500}$ | $\mathrm{keV}$ |
| $\mathcal{M}_{\rm lim}^{\rm star}$ | Redshift-dependent galaxy stellar mass completeness limit | $M_{\odot}$ |
| $n_e(r)$ | Radial electron number density profile ($\beta$-model) | $\mathrm{cm}^{-3}$ |
| $(M/L_i)_{\star}$ | Stellar mass-to-light ratio in the $i$-band | $M_{\odot}/L_{\odot}$ ($0.74$ late, $1.70$ early) |
| $\Omega_{\rm m}$ | Cosmic matter density parameter | dimensionless |

## Data, Mocks & Tools Used
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations of the 9 galaxy groups reduced with SAS v11.0.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observations of the 114 galaxy clusters from M12.[^raw]
- [CIAO](../entities/ciao.md) — Version 4.2 (with CALDB 4.3.0) used in M12 to reanalyze the 114 Chandra clusters.[^raw]
- [SDSS](../entities/sdss.md) — DR8 `DERED` photometry and `GALAXY` catalog ($i < 21.3$) for stellar masses in 37 systems.[^raw]

## Entities Mentioned
- [XMM-Newton](../entities/xmm-newton.md) — Source of X-ray group data and spectra.[^raw]
- [Chandra](../entities/chandra.md) — Source of X-ray cluster sample (M12).[^raw]
- [SDSS](../entities/sdss.md) — Optical photometry and photometric redshifts for stellar mass estimates.[^raw]
- [CIAO](../entities/ciao.md) — X-ray reduction software for the Chandra cluster sample.[^raw]
- [WMAP](../entities/wmap.md) — 7-year CMB universal baryon fraction benchmark ($f_{\rm b}^{\rm WMAP-7} = 0.169 \pm 0.009$).[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_{\rm m}$ using the cluster baryon and differential gas mass fractions.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback expelling gas from the inner regions of low-mass groups.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Evaluating whether diffuse ICL can explain the baryon deficit in groups.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — X-ray total masses rely on hydrostatic equilibrium and spherical symmetry.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Schechter function used to estimate the incompleteness correction below $\mathcal{M}_{\rm lim}^{\rm star}$.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Reduced star-formation efficiency in massive clusters relative to groups.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Proposed mechanism depleting galaxy gas reservoirs in massive clusters.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Comparison of missing stellar surface brightness to BCG magnitudes.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — SDSS-DR8 photo-$z$ selection ($z_c \pm 0.1(1 + z_{\rm photo}^{\rm SDSS})$) for cluster membership.[^raw]

## Limitations & Caveats
- Total and gas masses from X-ray data assume hydrostatic equilibrium and spherical symmetry.[^raw]
- Stellar masses carry a $\sim 30\%$ total uncertainty, dominated by the $\sim 26\%$ uncertainty on the stellar mass-to-light ratio $(M/L_i)_{\star}$, alongside $\sim 14\%$ photometric uncertainty and $6\%$ ($r_{500}$) to $9\%$ ($r_{2500}$) geometrical-correction uncertainty.[^raw]
- Out of 19 candidate groups meeting the X-ray flux limit ($L_X = 1.9 \times 10^{43}\ \mathrm{erg\ s^{-1}}$), 9 were excluded due to shallow exposures and 1 because it fell on the detector border; Hickson groups were also excluded.[^raw]
- Optical SDSS-DR8 stellar masses are only available for 37 of the 123 systems (9 groups and 28 of 114 clusters).[^raw]
- Large scatter is present in the missing-mass-to-$M_{\rm star}$ and missing surface brightness relations within both $r_{2500}$ and $r_{500}$.[^raw]

## Key Figures
- `GeorCorrR2500.eps` — Geometrical correction figure at $r_{2500}$ (figure file present in raw directory).[^raw]
- `GeorCorrR500.eps` — Geometrical correction figure at $r_{500}$ (figure file present in raw directory).[^raw]
- `Mdyn_kTprofile_Isotherm.eps` — Dynamical mass and isothermal temperature profile comparison (figure file present in raw directory).[^raw]
- `Mgas_kTprofile_Isotherm.eps` — Gas mass and isothermal temperature profile comparison (figure file present in raw directory).[^raw]
- `r500_Maughan_hydro_bis.eps` — Comparison of $r_{500}$ estimates with Maughan et al. hydrostatic values (figure file present in raw directory).[^raw]
- `r500_profile_isother.eps` — Comparison of $r_{500}$ from temperature profile vs. isothermal assumption (figure file present in raw directory).[^raw]

[^raw]: Laganá, T. F. (2013). "A comprehensive picture of baryons in groups and clusters of galaxies." 2013A&A...555A..66L.
