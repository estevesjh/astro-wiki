---
type: Source
title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
description: "An empirical MCMC framework connecting galaxy stellar mass functions, specific star formation rates, and cosmic star formation rates to dark matter halo accretion histories from z = 0 to z = 8, constraining baryon conversion efficiencies, star formation histories, and intracluster light."
tags: ["galaxy-evolution", "halo-galaxy-connection", "star-formation-histories"]
aliases: ["2013ApJ...770...57B", "1207.6105"]
bibcode: "2013ApJ...770...57B"
arxiv: "1207.6105"
doi: "10.48550/arXiv.1207.6105"
year: 2013
first_author: "Behroozi, Peter S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...770...57B"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...770...57B"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi"
    last_modified: "2013-01-01T00:00:00Z"
---

# Behroozi (2013): The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8

## Summary
Behroozi, Wechsler, & Conroy (2013) present a self-consistent empirical framework to constrain the stellar mass–halo mass (SMHM) relation, average galaxy star formation rates (SFRs), star formation histories (SFHs), and the buildup of intracluster light (ICL) across $z = 0$ to $z = 8$ (spanning 13.2 billion years of cosmic time).[^raw] By combining observed galaxy stellar mass functions (SMFs) down to $M_\ast \sim 10^{7.25}\,\Msun$ with specific star formation rates and cosmic star formation rates, the method breaks degeneracies between in-situ star formation, passive stellar mass loss, and stellar mass accreted or ejected during satellite mergers.[^raw]

The authors introduce a five-parameter SMHM fitting function with a subpower-law high-mass behavior and use a Markov Chain Monte Carlo (MCMC) approach to marginalize over observational and modeling systematics, including stellar population synthesis, dust, star formation history, completeness, and SMHM scatter uncertainties.[^raw] They also provide recalibrations of the dark matter halo mass function, halo mass accretion histories, and subhalo merger/disruption rates out to $z = 8$ using N-body simulations (Bolshoi, MultiDark, and Consuelo), alongside new compilations of cosmic and specific SFRs that reconcile the observed cosmic SFR density with the buildup of cosmic stellar mass density at all redshifts.[^raw]

## Key Claims & Measurements
- Halos near $M_h \sim 10^{12}\,\Msun$ are the most efficient at converting baryons into stars at every epoch from $z = 0$ to $z = 8$, achieving baryon conversion efficiencies of $20\text{--}40\%$, whereas halos at both higher and lower masses are orders of magnitude less efficient, particularly at low redshift.[^raw]
- Massive halos maintain reasonably high baryon conversion efficiencies of $10\text{--}20\%$ until $z = 2\text{--}3$, after which their efficiency drops steeply (markedly after $z \sim 2.5$), consistent with theories of reduced cold-mode accretion, shock heating, or AGN feedback.[^raw]
- The progenitors of today's massive halos ($\gtrsim 10^{14}\,\Msun$) passed quickly through the $\sim 10^{12}\,\Msun$ peak efficiency mass scale and formed most of their stars in $1\text{--}2\text{ Gyr}$, with SFHs peaking around $z \sim 3$; conversely, low-mass galaxies have SFHs that increase nearly to the present day.[^raw]
- At $z > 1$, stellar mass buildup in all but the most massive galaxies is strongly dominated by in-situ star formation; at $z = 0$, the transition between merger-dominated growth (at high mass) and star formation-dominated growth (at low mass) occurs near the Milky Way mass scale.[^raw]
- The fraction of merging satellites' stellar mass that reaches the central galaxy depends strongly on halo mass: $< 10\%$ since $z = 1$ in halos $> 10^{13}\,\Msun$ (with most disrupted stars entering the ICL), compared to $\sim 70\%$ in Milky Way-sized halos ($\sim 10^{12}\,\Msun$).[^raw]
- For massive galaxies ($M_\ast > 10^{11}\,\Msun$), the predicted stellar mass in the ICL is at least as large as the stellar mass in the central galaxy itself out to $z \sim 1\text{--}1.5$, and disrupted galaxies in high-mass halos can contain up to five times the stellar mass of the central galaxy.[^raw]
- Upturns in the SMF at low stellar masses ($M_\ast < 10^{8.5}\,\Msun$) imply higher stellar-to-halo mass ratios for dwarf galaxies than predicted by extrapolating higher-mass trends; a standard double power-law SMHM fit errs by up to $0.1\text{ dex}$ in the $z=0$ SMF, whereas the adopted five-parameter form reduces maximum errors to $\sim 0.025\text{ dex}$.[^raw]
- Dominant systematic uncertainties remain at $\sim 0.2\text{--}0.3\text{ dex}$ in stellar masses and $0.15\text{--}0.3\text{ dex}$ in SFRs, with high-redshift ($z > 3$) SMFs disagreeing by up to $0.5\text{ dex}$.[^raw]

## Key Equations & Formalism
- **Schematic Star Formation Rate Conservation**:
  $$\mathrm{SFR} \cdot \Delta t = \textrm{Expected Stellar Mass Now} - \textrm{Remaining Stellar Mass from Previous Timestep} - (\textrm{Stellar Mass from Mergers}) \times (1 - \textrm{Fraction Ejected})$$
  where $\mathrm{SFR} \cdot \Delta t$ is the new stellar mass formed over timestep $\Delta t$ after accounting for passive stellar mass loss and satellite stellar mass that is either merged onto the central galaxy or ejected into the ICL.[^raw]
- **Five-Parameter SMHM Relation**:
  $$\log_{10}(M_\ast(M_h)) = \log_{10}(\epsilon M_1) + f\left(\log_{10}\left(\frac{M_h}{M_1}\right)\right) - f(0)$$
  $$f(x) = -\log_{10}(10^{\alpha x} + 1) + \delta \frac{(\log_{10}(1+\exp(x)))^\gamma}{1+\exp(10^{-x})}$$
  where $M_1$ is the characteristic halo mass, $\epsilon$ is the characteristic $M_\ast / M_h$ ratio at $M_1$, $\alpha$ is the low-mass slope ($M_h \ll M_1$), and $\gamma$ and $\delta$ govern the high-mass subpower-law behavior ($M_h \gg M_1$, scaling as $\log_{10} M_\ast \propto (\log_{10}(M_h/M_1))^\gamma$).[^raw]
- **Redshift Scaling of SMHM Parameters**:
  $$\nu(a) = \exp(-4 a^2)$$
  $$\log_{10}(M_1) = M_{1,0} + (M_{1,a}(a-1) + M_{1,z}z)\nu$$
  $$\log_{10}(\epsilon) = \epsilon_0 + (\epsilon_a (a-1) + \epsilon_z z)\nu + \epsilon_{a,2} (a-1)$$
  where $a = 1/(1+z)$ is the cosmic scale factor and $\nu(a)$ exponentially suppresses high-redshift scaling terms at low redshift to preserve tight $z=0$ constraints (with analogous scalings for $\alpha$, $\delta$, and $\gamma$).[^raw]
- **Redshift Evolution of SMHM Scatter**:
  $$\xi = \xi_0 + \xi_a (a-1)$$
  where $\xi$ is the scatter in stellar mass at fixed halo mass, with a $z=0$ prior of $\xi_0 = 0.20 \pm 0.03\text{ dex}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_h$ | Host dark matter halo mass | $\Msun$ (virial mass $\mvir$ for centrals; $\mpeak$ for satellites) |
| $\mpeak$ | Peak progenitor virial mass for satellite halos | $\Msun$ |
| $M_\ast$ | Galaxy stellar mass | $\Msun$ (Chabrier 2003 IMF) |
| $M_1$ | Characteristic halo mass in the SMHM relation | $\Msun$ |
| $\epsilon$ | Characteristic stellar-to-halo mass ratio $M_\ast / M_h$ at $M_1$ | dimensionless |
| $\alpha$ | Low-mass slope parameter of the SMHM relation | dimensionless |
| $\gamma$ | High-mass subpower-law index of the SMHM relation | dimensionless |
| $\delta$ | High-mass amplitude parameter of the SMHM relation | dimensionless |
| $\xi$ | Scatter in $\log_{10} M_\ast$ at fixed halo mass | dex |
| $\sigma$ | Scatter between observed and true stellar mass | dex |
| $\mathrm{SFR}$ | Star formation rate | $\Msun\,\mathrm{yr}^{-1}$ |
| $a$ | Cosmic scale factor $1/(1+z)$ | dimensionless |
| $\nu(a)$ | Low-redshift exponential shutoff function $\exp(-4a^2)$ | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — provides tight low-redshift ($z \approx 0$) stellar mass function constraints.[^raw]
- [GALEX](../entities/galex.md) — combined with SDSS for consistent $z = 0$ stellar mass function analysis.[^raw]
- **PRIMUS** (`entities/primus`, candidate) — provides consistent stellar mass function constraints from $z = 0$ to $z = 1$.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — high-redshift galaxy observations reaching $z \sim 8$.[^raw]
- **CANDELS** (`entities/candels`, candidate) — cited as an upcoming deep multiwavelength survey to reduce systematic errors in SMFs and SFRs.[^raw]
- [Bolshoi](../entities/bolshoi.md), [MultiDark](../entities/multidark.md), and **Consuelo** (`entities/consuelo`, candidate) (via **LasDamas** (`entities/lasdamas`, candidate)) — dark matter N-body simulations used to calibrate the halo mass function, mass accretion histories, and subhalo merger/disruption rates to $z = 8$.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — low-redshift stellar mass function anchor.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — high-redshift ($z \sim 8$) galaxy observations and theory grant support.[^raw]
- [GALEX](../entities/galex.md) — $z = 0$ UV/optical stellar mass function dataset.[^raw]
- **PRIMUS** (`entities/primus`, candidate) — $z = 0\text{--}1$ stellar mass function dataset.[^raw]
- [Bolshoi](../entities/bolshoi.md) — N-body simulation for halo mass function and merger calibrations.[^raw]
- [MultiDark](../entities/multidark.md) — large-volume N-body simulation for massive halo statistics.[^raw]
- **Consuelo** (`entities/consuelo`, candidate) — LasDamas N-body simulation used in halo calibrations.[^raw]
- **CANDELS** (`entities/candels`, candidate) — deep multiwavelength survey discussed for future constraints.[^raw]

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — recalibrated out to $z = 8$ as the backbone for mapping galaxy abundances to dark matter halos.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — discussed alongside Conditional Luminosity Function and abundance matching as methods for linking galaxies to dark matter halos.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — directly constrained via the fraction of merging satellite stellar mass ejected rather than deposited onto the central galaxy.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — primary observational input from $z = 0$ to $z = 8$, including low-mass upturns below $10^{8.5}\,\Msun$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — invoked (alongside shock heating and reduced cold-mode accretion) to explain the steep drop in massive-halo star formation efficiency after $z \sim 2.5$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC posterior exploration of SMHM parameters and observational nuisance parameters.[^raw]

## Limitations & Caveats
- The model assumes a fixed flat $\Lambda$CDM cosmology ($\Omega_M = 0.27$, $\Omega_\Lambda = 0.73$, $h = 0.7$, $n_s = 0.95$, $\sigma_8 = 0.82$), a Chabrier (2003) IMF, the Bruzual & Charlot (2003) stellar population synthesis model, and the Blanton & Roweis (2007) dust model.[^raw]
- The framework models the median stellar mass $M_\ast(M_h, z)$ and scatter in mass bins rather than tracking individual halo star formation histories directly, introducing small second-order effects from varying stellar mass loss rates across individual histories.[^raw]
- Satellite halos are matched using peak progenitor virial mass ($\mpeak$) rather than peak maximum circular velocity ($\vpeak$), which may slightly underestimate galaxy clustering and satellite fractions.[^raw]
- Systematic uncertainties in stellar mass ($\sim 0.2\text{--}0.3\text{ dex}$) and SFR ($\sim 0.15\text{--}0.3\text{ dex}$) inference dominate the error budget, with $z > 3$ SMFs differing by up to $0.5\text{ dex}$ across surveys and galaxies below $M_\ast < 10^{10}\,\Msun$ remaining the least constrained.[^raw]
- Unusual non-monotonic behavior in the inferred baryon conversion efficiency of $10^{11}\,\Msun$ halos (high at $z > 5$, low at $2 < z < 5$, high at low $z$) occurs near survey completeness limits and may reflect observational biases.[^raw]
- The predicted ICL fraction at $z \sim 1$ for massive clusters depends on the operational separation between ICL and central galaxy stellar mass.[^raw]

## Key Figures
- `sfh_method2.eps` — schematic/method figure illustrating the derivation of average star formation histories in dark matter halos.[^raw]

[^raw]: Behroozi, Peter S. (2013). "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8." 2013ApJ...770...57B.
