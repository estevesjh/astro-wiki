---
type: Source
title: "The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters"
description: "Compiles the 63-cluster flux-limited HIFLUGCS sample from the ROSAT All-Sky Survey to establish the X-ray luminosity–mass relation, measure the local cluster mass function, and constrain Omega_m and sigma_8."
tags: ["cluster-cosmology", "x-ray-clusters", "halo-mass-function"]
aliases: ["2002ApJ...567..716R", "astro-ph/0111285"]
bibcode: "2002ApJ...567..716R"
arxiv: "astro-ph/0111285"
doi: "10.48550/arXiv.astro-ph/0111285"
year: 2002
first_author: "Reiprich, Thomas H."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:11Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002ApJ...567..716R"
sources:
  - id: "raw"
    resource: "../../raw/2002ApJ...567..716R"
    title: "The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters"
    author: "human:reiprich"
    last_modified: "2002-01-01T00:00:00Z"
---

# Reiprich (2002): The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters

## Summary

This paper constructs a new X-ray selected and X-ray flux-limited sample of the 63 brightest galaxy clusters (HIFLUGCS, the HIghest X-ray FLUx Galaxy Cluster Sample) from the [RASS](../entities/rass.md) ([ROSAT](../entities/rosat.md) All-Sky Survey) covering $26\,721.8\ \mathrm{deg}^2$ ($8.13994\ \mathrm{sr}$, roughly two-thirds of the sky) at galactic latitude $|\bii| \ge 20.0\ \mathrm{deg}$ and redetermined flux $f_X(0.1\text{--}2.4\ \mathrm{keV}) \ge 2.0 \times 10^{-11}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ (excluding the Magellanic Clouds and the Virgo cluster region).[^raw] Candidates were drawn from nine input catalogs—with $98\%$ flagged in [REFLEX](../entities/reflex.md), [NORAS](../entities/noras.md), or NORAS II—and fluxes and gas density profiles were homogeneously reanalyzed using pointed [ROSAT](../entities/rosat.md) PSPC observations (available for $86\%$ of the sample, with $75\%$ used directly and [RASS](../entities/rass.md) data used for the remainder) combined with published [ASCA](../entities/asca.md) gas temperatures ($87\%$ of the sample) to determine gravitational masses under the assumption of hydrostatic equilibrium.[^raw]

Using both the complete 63-cluster sample and an extended sample of 106 clusters, the authors establish a tight X-ray luminosity–gravitational mass ($L_X$–$M$) relation and construct the local galaxy cluster mass function over $3.5 \times 10^{13} < M < 5.2 \times 10^{15}\ h_{50}^{-1}\,M_\odot$.[^raw] Comparing the observed mass function to Press–Schechter-type models in Cold Dark Matter (CDM) cosmologies with a Harrison–Zeldovich initial power spectrum yields $\Omega_m = 0.12^{+0.06}_{-0.04}$ and $\sigma_8 = 0.96^{+0.15}_{-0.12}$ ($90\%$ confidence level, statistical uncertainty), with a worst-case combined systematic and statistical upper limit of $\Omega_m < 0.31$ and a best-fit degeneracy relation $\sigma_8 = 0.43\,\Omega_m^{-0.38}$.[^raw] Integrating the mass function shows that only $\Omega_{\rm cl} = 0.012^{+0.003}_{-0.004}$ of the critical density resides inside virialized cluster regions above $6.4^{+0.7}_{-0.6} \times 10^{13}\ h_{50}^{-1}\,M_\odot$, implying that roughly $90\%$ of the total matter in the universe lies outside such clusters.[^raw]

## Key Claims & Measurements

- **Complete HIFLUGCS sample:** $63$ X-ray selected clusters with $|\bii| \ge 20.0\ \mathrm{deg}$, redetermined flux $f_X(0.1\text{--}2.4\ \mathrm{keV}) \ge 2.0 \times 10^{-11}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$, and sky coverage $26\,721.8\ \mathrm{deg}^2$ ($8.13994\ \mathrm{sr}$), excluding $324\ \mathrm{deg}^2$ around the Magellanic Clouds and $98\ \mathrm{deg}^2$ around Virgo; effective sky coverage in the [REFLEX](../entities/reflex.md) area is $99\%$ with no volume correction required.[^raw]
- **Extended sample:** $43$ additional clusters from the candidate list are combined with the $63$ HIFLUGCS clusters to form an extended sample of $106$ clusters for establishing the $L_X$–$M$ scaling relation.[^raw]
- **Observational data coverage:** $86\%$ of HIFLUGCS clusters have pointed [ROSAT](../entities/rosat.md) PSPC observations ($75\%$ used in the final analysis, with [RASS](../entities/rass.md) used when clusters extend beyond the PSPC field of view) and $87\%$ have published [ASCA](../entities/asca.md) temperatures.[^raw]
- **Cosmological parameter constraints:** Comparing the HIFLUGCS mass function (over $3.5 \times 10^{13} < M < 5.2 \times 10^{15}\ h_{50}^{-1}\,M_\odot$) to Press–Schechter models gives $\Omega_m = 0.12^{+0.06}_{-0.04}$ and $\sigma_8 = 0.96^{+0.15}_{-0.12}$ ($90\%$ c.l., statistical), with a worst-case systematic + statistical upper limit $\Omega_m < 0.31$ and fixed-$\sigma_8$ relation $\sigma_8 = 0.43\,\Omega_m^{-0.38}$.[^raw]
- **Quasi mass function consistency check:** Estimating cluster masses from $L_X$ via the power-law $L_X$–$M$ relation yields $(\Omega_m, \sigma_8) = (0.14, 0.85)$ for the $(L \mid M)$ fit (slope $\alpha = 1.310$, scatter $\sigma_{\log M} = 0.22$) and $(0.22, 0.74)$ for the $(M \mid L)$ fit (slope $\alpha = 1.538$, scatter $\sigma_{\log M} = 0.21$), compared to a mean measured mass uncertainty $\bar{\sigma}_{M,\log} = 0.12$.[^raw]
- **Cluster mass density fraction:** Summing $M_i / V_{{\rm max},i}$ yields $\Omega_{\rm cl} = 0.012^{+0.003}_{-0.004}$ for cluster masses above $6.4^{+0.7}_{-0.6} \times 10^{13}\ h_{50}^{-1}\,M_\odot$, independent of $H_0$, implying that $\sim 90\%$ of the total matter density (for $\Omega_m = 0.12$) resides outside virialized cluster regions.[^raw]

## Key Equations & Formalism

- **Cluster mass density fraction** (normalized to critical density $\rho_{\rm crit}$):
  $$\Omega_{\rm cl}(> M_{\rm min}) = \frac{1}{\rho_{\rm crit}} \int_{M_{\rm min}}^{\infty} M\,\phi(M)\,dM \approx \frac{1}{\rho_{\rm crit}} \sum_i \frac{M_i}{V_{{\rm max},i}}$$
  where $\phi(M)$ is the cluster mass function, $M_i$ is the individual gravitational mass, and $V_{{\rm max},i}$ is the maximum search volume for cluster $i$.[^raw]
- **Measured cluster mass fraction**:
  $$\Omega_{\rm cl} = 0.012^{+0.003}_{-0.004}$$
  for $M > 6.4^{+0.7}_{-0.6} \times 10^{13}\ h_{50}^{-1}\,M_\odot$.[^raw]
- **Amplitude–matter density degeneracy relation** (best-fit $\Omega_m$ for fixed $\sigma_8$):
  $$\sigma_8 = 0.43\,\Omega_m^{-0.38}$$
  derived from the HIFLUGCS mass function.[^raw]
- **Baseline cosmological parameter definitions** (present-day normalized quantities):
  $$\Omega_\Lambda \equiv \frac{\Lambda}{3\,H_0^2}, \qquad \Omega_k \equiv 1 - \Omega_m - \Omega_\Lambda$$
  with fiducial parameter determination carried out for $H_0 = 50\,h_{50}\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ ($h_{50}=1$), $\Omega_m = 1$, $\Omega_\Lambda = 0$, and $\Omega_k = 0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_X$ | X-ray flux (primarily in $0.1\text{--}2.4\ \mathrm{keV}$) | $\mathrm{erg\ s^{-1}\ cm^{-2}}$ |
| $L_X$ | Cluster X-ray luminosity | $\mathrm{erg\ s^{-1}}$ |
| $T_g$ | Intracluster gas temperature | $\mathrm{keV}$ |
| $M$ | Cluster gravitational mass | $h_{50}^{-1}\,M_\odot$ |
| $\phi(M)$ | Differential galaxy cluster mass function ($dn/dM$) | $\mathrm{Mpc}^{-3}\,(h_{50}^{-1}\,M_\odot)^{-1}$ |
| $V_{\rm max}$ | Maximum search volume for a flux-limited cluster | $\mathrm{Mpc}^3$ |
| $\Omega_m$ | Normalized total matter density | dimensionless |
| $\Omega_\Lambda$ | Normalized cosmological constant ($\Lambda / 3H_0^2$) | dimensionless |
| $\Omega_k$ | Normalized spatial curvature ($1 - \Omega_m - \Omega_\Lambda$) | dimensionless |
| $\Omega_{\rm cl}$ | Mass density in galaxy clusters relative to $\rho_{\rm crit}$ | dimensionless |
| $\sigma_8$ | Amplitude of mass fluctuations on $8\ h^{-1}\ \mathrm{Mpc}$ scale | dimensionless |
| $\rho_{\rm crit}$ | Critical density of the universe | $M_\odot\ \mathrm{Mpc}^{-3}$ |
| $H_0$ | Hubble constant ($50\,h_{50}\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$) | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ |
| $N_{\rm H}$ | Galactic hydrogen column density | $\mathrm{cm}^{-2}$ |

## Data, Mocks & Tools Used

- [ROSAT](../entities/rosat.md) — PSPC pointed observations (channels 52–201, hard band) and [RASS](../entities/rass.md) data used for cluster detection, growth-curve count-rate measurements, and gas density profiles.[^raw]
- [ASCA](../entities/asca.md) — Source of published intracluster gas temperatures for $87\%$ of HIFLUGCS clusters.[^raw]
- [REFLEX](../entities/reflex.md), [NORAS](../entities/noras.md), NORAS II, [BCS](../entities/bcs.md), RASS 1 Bright Sample, **XBACs** (`entities/xbacs`, candidate), Abell/ACO, early-type galaxy, and earlier X-ray catalogs — Input candidate catalogs for constructing HIFLUGCS.[^raw]
- **EXSAS** (`entities/exsas`, candidate) — ROSAT data reduction software used in the analysis.[^raw]
- **BCES** (`entities/bces`, candidate) — Bivariate correlated errors and intrinsic scatter regression software used for $L_X$–$M$ fitting.[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — Primary X-ray observatory providing PSPC pointed data and the all-sky survey.[^raw]
- [RASS](../entities/rass.md) — ROSAT All-Sky Survey providing homogeneous all-sky cluster selection.[^raw]
- [REFLEX](../entities/reflex.md) — Southern hemisphere RASS cluster survey contributing 33 clusters to HIFLUGCS.[^raw]
- **HIFLUGCS** (`entities/hiflugcs`, candidate) — The 63-cluster flux-limited sample compiled in this work.[^raw]
- [ASCA](../entities/asca.md) — X-ray observatory providing published cluster gas temperatures.[^raw]
- [NORAS](../entities/noras.md) — Northern RASS cluster survey contributing 25 clusters (plus 4 from NORAS II) to HIFLUGCS.[^raw]
- [BCS](../entities/bcs.md) — ROSAT Brightest Cluster Sample contributing 1 cluster to HIFLUGCS.[^raw]
- **XBACs** (`entities/xbacs`, candidate) — All-sky X-ray Brightest Abell-type Clusters catalog checked for candidates.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_m$ and $\sigma_8$ from the abundance of X-ray-selected galaxy clusters.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Constructing the observed cluster mass function and comparing it with Press–Schechter and $N$-body universal mass functions.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Cluster gravitational masses are derived from X-ray gas density profiles and temperatures under the assumption of hydrostatic equilibrium.[^raw]
- [Mass–Richness Relation](../concepts/mass-richness-relation.md) — Analogous mass–observable scaling ($L_X$–$M$ relation) calibrated and tested for constructing quasi-mass functions.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Noted as minimized by selecting clusters via X-ray emission from the hot intracluster medium rather than optical richness.[^raw]
- [$S_8$ Tension](../concepts/s8-tension.md) — Early $\Omega_m$–$\sigma_8$ degeneracy constraint ($\sigma_8 = 0.43\,\Omega_m^{-0.38}$) from local cluster abundance.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmological constant $\Omega_\Lambda$ parameterization and $\Lambda$CDM comparison.[^raw]

## Limitations & Caveats

- **Hydrostatic equilibrium assumption:** Cluster gravitational masses are derived from X-ray gas density profiles and temperatures assuming hydrostatic equilibrium, and masses extrapolated to fixed physical radii (such as $3\ \mathrm{Mpc}$ in earlier optical studies) can overestimate $\Omega_{\rm cl}$ when the virial radius is smaller ($\sim 1\ \mathrm{Mpc}$).[^raw]
- **Luminosity–mass relation uncertainties:** Using a pure power-law $L_X$–$M$ relation to construct a quasi-mass function introduces slope-dependent shifts (e.g., $(M \mid L)$ vs. $(L \mid M)$ yields $\Omega_m = 0.22$ vs. $0.14$) and potential deviations from a pure power law.[^raw]
- **RASS exposure and sky exclusions:** Low [RASS](../entities/rass.md) exposure times underestimate fluxes by $\sim 6\%$ on average in input catalogs (motivating the $1.7 \times 10^{-11}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ candidate pre-selection), and the Galactic plane ($|\bii| < 20\ \mathrm{deg}$), Magellanic Clouds ($324\ \mathrm{deg}^2$), and Virgo region ($98\ \mathrm{deg}^2$) are excluded.[^raw]
- **Systematic uncertainties:** Combining all identified systematic uncertainties (including mass-function theoretical prescription differences and $L_X$–$M$ / $M$–$T_g$ effects) with statistical errors in a worst-case fashion widens the constraint to an upper limit $\Omega_m < 0.31$.[^raw]

## Key Figures

- `f1.eps` — Aitoff projection in Galactic coordinates of the 63 HIFLUGCS clusters (filled circles) and 11 additional clusters above the flux limit at $|\bii| < 20.0\ \mathrm{deg}$ (open triangles).[^raw]
- `f17.eps` — HIFLUGCS mass function (filled circles) compared to quasi-mass functions estimated from measured X-ray luminosities using the $(M \mid L)$ (open squares) and $(L \mid M)$ (open triangles) relations.[^raw]
- `f18.eps` — Cumulative mass density $\Omega_{\rm cl}(> M)$ contained in galaxy clusters as a function of minimum mass for the full HIFLUGCS sample and its northern ($34$ clusters) and southern ($29$ clusters) Galactic subsamples.[^raw]
- `f2.eps`, `f3.eps`, `f4.eps`, `f5.eps`, `f6.eps`, `f10.eps`, `f11.eps`, `f12.eps`, `f13.eps`, `f14.eps`, `f15.eps`, `f16.eps` — Additional figures present in the raw directory (captions not included in the provided text excerpt).[^raw]

[^raw]: Reiprich, Thomas H. (2002). "The Mass Function of an X-Ray Flux-limited Sample of Galaxy Clusters." 2002ApJ...567..716R.
