---
type: Source
title: "Measuring $Ω_m$ with the ROSAT Deep Cluster Survey"
description: "Derives cosmological constraints on $\Omega_m$ and $\sigma_8$ from the X-ray luminosity and redshift distribution of 103 galaxy clusters in the ROSAT Deep Cluster Survey (RDCS-3) out to $z \simeq 0.85$ and its 4-cluster high-$z$ extension (RDCS-1) at $0.90 \le z \le 1.26$."
tags: ["cluster-cosmology", "x-ray-clusters", "halo-mass-function"]
aliases: ["2001ApJ...561...13B", "0106428"]
bibcode: "2001ApJ...561...13B"
arxiv: "0106428"
doi: ""
year: 2001
first_author: "S. Borgani"
journal: "ApJ"
data_tier: "full-md"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001ApJ...561...13B"
sources:
  - id: "raw"
    resource: "../../raw/2001ApJ...561...13B"
    title: "Measuring $Ω_m$ with the ROSAT Deep Cluster Survey"
    author: "human:borgani"
    last_modified: "2001-01-01T00:00:00Z"
---

# S. Borgani (2001): Measuring $Ω_m$ with the ROSAT Deep Cluster Survey

## Summary

Borgani et al. (2001) use the final version of the ROSAT Deep Cluster Survey (RDCS) to constrain the matter density parameter $\Omega_m$, the fluctuation amplitude $\sigma_8$, and the CDM power-spectrum shape parameter $\Gamma$ from the evolution of the cluster X-ray luminosity function (XLF). The primary complete sample (RDCS-3) comprises 103 spectroscopically confirmed galaxy clusters out to $z = 0.85$ above a $[0.5\text{--}2.0]\ \mathrm{keV}$ flux limit of $F_{\mathrm{lim}} = 3 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ over $\sim 50\ \mathrm{deg}^2$, supplemented by a deeper four-cluster subsample (RDCS-1) at $0.90 \le z \le 1.26$ down to $F_{\mathrm{lim}} = 1 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$.[^raw]

Rather than binning the XLF in finite $(L_X, z)$ intervals, the authors apply an unbinned maximum-likelihood analysis in the flux-redshift $(F, z)$ plane, accounting for flux measurement errors via Gaussian smoothing and modeling the Sheth & Tormen (1999) halo mass function. Theoretical virial masses are mapped to $[0.5\text{--}2.0]\ \mathrm{keV}$ fluxes in two steps: first converting mass to intra-cluster gas temperature $T_X$ under hydrostatic equilibrium ($\beta = 1.15$), and then converting $T_X$ to bolometric luminosity via an empirical $L_{\mathrm{bol}}\text{--}T_X$ relation calibrated with nearby clusters and seven distant ($0.57 \le z \le 1.27$) Chandra clusters.[^raw]

For a spatially flat Universe with a cosmological constant ($\Omega_\Lambda = 1 - \Omega_m$), the RDCS-3 likelihood yields $\Omega_m = 0.35_{-0.10}^{+0.13}$ and $\sigma_8 = 0.66_{-0.05}^{+0.06}$ ($1\sigma$ errors for three parameters), while excluding an Einstein-de-Sitter ($\Omega_m = 1$) model at far more than $3\sigma$. Even when varying the slope, normalization, and redshift evolution of the mass-luminosity conversion within observational and theoretical uncertainties, $\Omega_m < 0.6$ holds at $\ge 3\sigma$, and the four $z > 0.9$ clusters in RDCS-1 are naturally predicted within the $1\sigma$ RDCS-3 contours.[^raw]

## Key Claims & Measurements

- **Primary flat $\Lambda$CDM constraints (RDCS-3, 3-parameter $1\sigma$):** $\Omega_m = 0.35_{-0.10}^{+0.13}$ and $\sigma_8 = 0.66_{-0.05}^{+0.06}$, with no significant constraint on $\Gamma$ because RDCS spans $\sim 2.6$ decades in $L_X$ ($\sim 1.3$ decades in mass, $\sim 0.4$ decades in physical scale).[^raw]
- **Exclusion of Einstein-de-Sitter:** $\Omega_m = 1$ is excluded at far more than the $3\sigma$ level in the reference analysis, and $\Omega_m < 0.6$ at $\ge 3\sigma$ under realistic variations of the $M\text{--}L_X$ conversion ($\alpha$, $A$, $\beta$).[^raw]
- **Constraints at fixed $\Gamma = 0.25$ (2-parameter $1\sigma$):** Flat $\Lambda$CDM gives $\Omega_m = 0.28 \pm 0.05$ and $\sigma_8 = 0.69 \pm 0.06$; an open Universe ($\Omega_\Lambda = 0$) shifts these to $\Omega_m = 0.35 \pm 0.06$ and $\sigma_8 = 0.60 \pm 0.03$.[^raw]
- **RDCS-3 sample properties:** 103 spectroscopically confirmed clusters at $z \le 0.85$ over $\sim 50\ \mathrm{deg}^2$ down to $F_{\mathrm{lim}} = 3 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ ($[0.5\text{--}2.0]\ \mathrm{keV}$), with $z_{\mathrm{med}} = 0.29$, 26 clusters at $z > 0.5$, 4 clusters at $z > 0.8$, $F_{\mathrm{med}} = 9.9 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$, and $F_{\mathrm{max}} = 1.24 \times 10^{-12}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$.[^raw]
- **High-redshift $L_{\mathrm{bol}}\text{--}T_X$ evolution:** Seven distant clusters observed with Chandra at $0.57 \le z \le 1.27$ (including MS1137.5+6625 at $z=0.78$ with $T = 5.7_{-0.6}^{+0.8}\ \mathrm{keV}$ and RXJ0848+4452 at $z=1.26$ with $T = 5.8_{-1.3}^{+2.4}\ \mathrm{keV}$) lie on or below the local relation, supporting $A < 1$ (no strong positive evolution, disfavoring self-similar $A = 1.5$ and consistent with non-gravitational pre-heating).[^raw]
- **RDCS-1 consistency:** The 4 clusters at $0.90 \le z \le 1.26$ above $F_{\mathrm{lim}} = 1 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ match the counts expected from cosmological models within the $1\sigma$ RDCS-3 contours.[^raw]

## Key Equations & Formalism

- **Sheth & Tormen (1999) halo mass function multiplicity:**
  $$f(\nu)=\sqrt{\frac{2a}{\pi}} C\left(1+\frac{1}{\left(a \nu^{2}\right)^{q}}\right) \exp\left(-\frac{a \nu^{2}}{2}\right)$$
  where $\nu = \delta_c / \sigma_M(z)$, $a = 0.707$, $C = 0.3222$, and $q = 0.3$ (reducing to Press-Schechter for $a=1$, $C=1/2$, $q=0$).[^raw]

- **Virial mass-to-temperature relation:**
  $$k_{B} T = 1.38 \beta^{-1} M_{15}^{2/3}\left[\Omega_{m} \Delta_{vir}(z)\right]^{1/3}(1+z)\ \mathrm{keV}$$
  where $M_{15}$ is the virial mass in units of $10^{15}\ h^{-1}\ M_\odot$, $\beta$ is the ratio of dark-matter kinetic energy to gas thermal energy (reference $\beta = 1.15$ with 15% scatter), and $\Delta_{\mathrm{vir}}(z)$ is the virial overdensity relative to the mean cosmic density.[^raw]

- **Phenomenological bolometric $L_{\mathrm{bol}}\text{--}T_X$ relation:**
  $$L_{bol}=L_{6}\left(\frac{T_{X}}{6\ \mathrm{keV}}\right)^{\alpha}(1+z)^{A}\left(\frac{d_{L}(z)}{d_{L,EdS}(z)}\right)^{2} 10^{44} h^{-2}\ \mathrm{erg\ s}^{-1}$$
  where $L_6$ is a dimensionless normalization (reference $L_6 = 3$), $\alpha$ is the slope (reference $\alpha = 3$), $A$ parameterizes redshift evolution (reference $A = 0$), and $d_L(z)$ is the luminosity distance; a 30% scatter in $L_{\mathrm{bol}}\text{--}T_X$ is combined in quadrature with the 15% $M\text{--}T_X$ scatter for a total 34% Gaussian scatter in $M\text{--}L_X$.[^raw]

- **Unbinned maximum-likelihood statistic in the $(F, z)$ plane:**
  $$S = -2 \sum_{i} \ln\left[\lambda\left(F_{i}, z_{i}\right)\right] + 2 \int_{0}^{z_{\max }} d z \int_{F_{\text {lim }}}^{\infty} d F\ \lambda(F, z)$$
  where $\lambda(F, z) dF dz = n[M(F), z] (dM/dF) (dV/dz) f_{\mathrm{sky}}(F) dF dz$ is the expected cluster count per $(F, z)$ element, $z_{\max} = 1.5$, and each cluster is smoothed along $F$ by its flux error $\epsilon_F$ using weights $w_i$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_m$ | Present-day matter density parameter | dimensionless |
| $\Omega_\Lambda$ | Cosmological constant density parameter ($\Omega_\Lambda = 1 - \Omega_m$ for flat) | dimensionless |
| $\sigma_8$ | RMS linear density fluctuation within $8\ h^{-1}\ \mathrm{Mpc}$ | dimensionless |
| $\Gamma$ | CDM-like power-spectrum shape parameter | dimensionless |
| $M_{15}$ | Cluster virial mass | $10^{15}\ h^{-1}\ M_\odot$ |
| $T_X$ | Intra-cluster gas X-ray temperature | $\mathrm{keV}$ |
| $\beta$ | Ratio of dark-matter kinetic energy to gas thermal energy | dimensionless (ref. $1.15$) |
| $L_X$ | Cluster X-ray luminosity in $[0.5\text{--}2.0]\ \mathrm{keV}$ (or bolometric $L_{\mathrm{bol}}$) | $\mathrm{erg\ s^{-1}}$ ($h=0.5$ in Table 1 / Fig. 2) |
| $L_6$ | Dimensionless normalization of $L_{\mathrm{bol}}\text{--}T_X$ at $6\ \mathrm{keV}$ | dimensionless (ref. $3$) |
| $\alpha$ | Power-law slope of $L_{\mathrm{bol}}\text{--}T_X$ relation | dimensionless (ref. $3$) |
| $A$ | Redshift evolution exponent of $L_{\mathrm{bol}}\text{--}T_X$, $(1+z)^A$ | dimensionless (ref. $0$) |
| $F_{\mathrm{lim}}$ | Survey X-ray flux limit in $[0.5\text{--}2.0]\ \mathrm{keV}$ | $\mathrm{erg\ s^{-1}\ cm^{-2}}$ |
| $f_{\mathrm{sky}}(F)$ | Flux-dependent survey sky coverage | solid angle / area |

## Data, Mocks & Tools Used

- [ROSAT](../entities/rosat.md) — PSPC pointed observations ($>15\ \mathrm{ksec}$ exposures across 180 fields) used to construct the RDCS-3 and RDCS-1 cluster catalogs via wavelet-based extended-source detection.[^raw]
- [Chandra](../entities/chandra.md) — ACIS-I and ACIS-S observations of seven distant clusters ($0.57 \le z \le 1.27$) used to constrain the high-redshift $L_{\mathrm{bol}}\text{--}T_X$ relation.[^raw]
- **ROSAT Deep Cluster Survey (RDCS)** (`entities/rdcs`, candidate) — Primary flux-limited X-ray cluster sample (RDCS-3: 103 clusters, $z \le 0.85$; RDCS-1: 4 clusters, $0.90 \le z \le 1.26$).[^raw]

## Entities Mentioned

- [ROSAT](../entities/rosat.md) — X-ray observatory whose PSPC archive forms the RDCS.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory providing high-$z$ cluster temperatures and Lynx field flux checks.[^raw]
- **ROSAT Deep Cluster Survey (RDCS)** (`entities/rdcs`, candidate) — Serendipitous X-ray cluster survey analyzed in this work.[^raw]
- **Einstein Extended Medium Sensitivity Survey (EMSS)** (`entities/emss`, candidate) — Earlier X-ray cluster survey used in prior cosmological studies.[^raw]
- **WARPS** (`entities/warps`, candidate) — Wide Angle ROSAT Pointed Survey (source of 1WGAJ1226.9+3332).[^raw]
- **CNOC Survey** (`entities/cnoc`, candidate) — Spectroscopic velocity-dispersion survey of EMSS clusters.[^raw]
- [ASCA](../entities/asca.md) — X-ray satellite providing earlier temperature measurements for MS1137 and MS1054.[^raw]
- **160 deg² Survey** (`entities/160-deg2-survey`, candidate) — Serendipitous ROSAT high-$z$ cluster survey.[^raw]
- **SHARC** (`entities/sharc`, candidate) — Serendipitous High-Redshift Archival ROSAT Cluster survey.[^raw]
- **NEP Survey** (`entities/nep`, candidate) — ROSAT North Ecliptic Pole cluster survey.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\Omega_m$ and $\sigma_8$ from the redshift evolution of cluster abundance.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Sheth & Tormen (1999) mass function modeling $n(M, z)$ for Press-Schechter/N-body calibrated halo counts.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Mapping virial mass to X-ray temperature via hydrostatic equilibrium ($\beta = 1.15$) and accounting for non-gravitational pre-heating uncertainties.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Comparing flat $\Lambda$CDM ($\Omega_\Lambda = 1 - \Omega_m$) against open ($\Omega_\Lambda = 0$) cosmological models.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Unbinned maximum-likelihood parameter estimation in the $(F, z)$ plane with flux-error smoothing.[^raw]
- **X-Ray Luminosity Function (XLF)** (`concepts/xray-luminosity-function`, candidate) — Primary observable distribution modeled via the $M\text{--}L_X$ conversion.[^raw]
- **Luminosity-Temperature Relation ($L_X$-$T_X$)** (`concepts/lx-tx-relation`, candidate) — Empirical $L_{\mathrm{bol}}\text{--}T_X$ scaling and its redshift evolution $(1+z)^A$.[^raw]
- **Mass-Temperature Relation ($M$-$T_X$)** (`concepts/mass-temperature-relation`, candidate) — Virial $M\text{--}T_X$ conversion with 15% intrinsic scatter.[^raw]

## Limitations & Caveats

- **Mass-observable systematics:** Cluster masses are not directly observed and depend on the two-step $M\text{--}T_X\text{--}L_X$ conversion, which is sensitive to non-gravitational ICM pre-heating, cooling flows, and potential evolution in $L_{\mathrm{bol}}\text{--}T_X$ ($A$).[^raw]
- **Insensitivity to $\Gamma$ and $\Omega_\Lambda$:** Because RDCS spans only $\sim 2.6$ decades in $L_X$ ($\sim 0.4$ decades in physical scale), it cannot constrain the power-spectrum shape $\Gamma$, and the evolution of the mass function has limited sensitivity to $\Omega_\Lambda$.[^raw]
- **Faint-flux incompleteness and point-source contamination:** Below $F_X \lesssim 3 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ ($\lesssim 50$ PSPC counts), extended-source detection becomes uncertain and Chandra observations in the Lynx field show that PSPC fluxes can be contaminated by foreground/background point sources, motivating the $F_{\mathrm{lim}} = 3 \times 10^{-14}\ \mathrm{erg\ s^{-1}\ cm^{-2}}$ cut for RDCS-3.[^raw]

## Key Figures

- `fig_01.jpg` — Cumulative redshift distribution $n(>z)$ and differential redshift distribution $N(z)$ of the RDCS-3 and RDCS-1 cluster samples.[^raw]
- `fig_02.jpg` — Luminosity-temperature ($L_{\mathrm{bol}}\text{--}T_X$) relation for nearby and distant ($0.57 \le z \le 1.27$) clusters in EdS and $\Lambda$03 cosmologies, compared with model curves for $A=0$ and $A=1$.[^raw]
- `fig_03.jpg` — $1\sigma$, $2\sigma$, and $3\sigma$ confidence contours in the $(\Omega_m, \sigma_8)$ plane for different values of $\Gamma$, overlaid with curves of expected cluster counts $N_c$ in RDCS-1 at $z \ge 0.9$.[^raw]
- `fig_04.jpg` — Effect of varying the mass-luminosity conversion parameters ($\alpha$, $A$, $\beta$) on the $(\Omega_m, \sigma_8)$ confidence contours at fixed $\Gamma = 0.25$.[^raw]

[^raw]: S. Borgani (2001). "Measuring $Ω_m$ with the ROSAT Deep Cluster Survey." 2001ApJ...561...13B.
