---
type: Source
title: "Chandra Cluster Cosmology Project III: Cosmological Parameter Constraints"
description: "Uses Chandra X-ray mass functions of 86 ROSAT-selected clusters spanning z = 0.025–0.9 to constrain dark energy, sigma_8, Omega_M, and neutrino mass."
tags: ["cluster-cosmology", "x-ray-clusters", "dark-energy"]
aliases: ["2009ApJ...692.1060V", "0812.2720"]
bibcode: "2009ApJ...692.1060V"
arxiv: "0812.2720"
doi: "10.1088/0004-637X/692/2/1060"
year: 2009
first_author: "Vikhlinin, A."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:57Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...692.1060V"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...692.1060V"
    title: "Chandra Cluster Cosmology Project III: Cosmological Parameter Constraints"
    author: "human:vikhlinin"
    last_modified: "2009-01-01T00:00:00Z"
---

# Vikhlinin (2009): Chandra Cluster Cosmology Project III: Cosmological Parameter Constraints

## Summary

This paper derives cosmological parameter constraints from [Chandra X-ray Observatory](../entities/chandra.md) follow-up observations of two [ROSAT](../entities/rosat.md)-selected galaxy cluster samples: 49 brightest low-redshift ($z \approx 0.05$, $|b| > 20^\circ$, $z > 0.025$, effective depth $z < 0.15$) clusters from the [ROSAT All-Sky Survey](../entities/rass.md), and 37 high-redshift ($z > 0.35$, $\langle z \rangle = 0.55$, extending to $z \approx 0.9$) clusters from the **400d ROSAT Serendipitous Survey** (`entities/400d`, candidate).[^raw] Using spatially resolved X-ray spectroscopy, total cluster masses ($M_{500}$) are estimated via three low-scatter proxies calibrated in Paper II: the core-excised gas temperature $T_X$ in $[0.15\text{--}1]\,r_{500}$, the gas mass $M_{\rm gas}$ within $r_{500}$, and their product $Y_X = T_X \times M_{\rm gas}$, with small simulation-derived corrections applied to self-similar scaling relations.[^raw]

The cluster mass function encodes cosmological information through three quasi-independent channels: its overall normalization at $z \approx 0$ constrains $\sigma_8$ (which, compared against the CMB power spectrum normalization at $z \approx 1000$, measures total perturbation growth), its slope constrains $\Omega_M h$, and its redshift evolution between $z \approx 0$ and $z \approx 0.55$ probes a combination of linear growth and the distance-redshift relation.[^raw] By combining the [Tinker et al. (2008)](../concepts/halo-mass-function.md) halo mass function calibration with these uniformly observed samples, the authors demonstrate that cluster abundance evolution independently requires $\Omega_\Lambda > 0$ at $\sim 5\sigma$ significance and significantly tightens constraints on the dark energy equation of state and light neutrino masses when combined with [WMAP](../entities/wmap.md), Type Ia supernovae (SN), and [SDSS](../entities/sdss.md) [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) (BAO).[^raw]

## Key Claims & Measurements

- **Low-redshift $\sigma_8$ and $\Omega_M h$:** From the normalization and slope of the low-$z$ cluster mass function, the authors measure $\sigma_8 (\Omega_M / 0.25)^{0.47} = 0.813 \pm 0.013\text{ (stat)} \pm 0.024\text{ (sys)}$ and $\Omega_M h = 0.184 \pm 0.037$.[^raw] Combined with the [HST](../entities/hst.md) prior on $h$, this yields $\Omega_M = 0.255 \pm 0.043$.[^raw]
- **Matter density from temperature function evolution:** Evolution of the temperature function independently gives $\Omega_M = 0.30 \pm 0.05$ in a flat $\Lambda$CDM model and $\Omega_M = 0.34 \pm 0.08$ in a general cosmology.[^raw]
- **Detection of dark energy from clusters alone:** Evolution of the cluster mass function between $z \approx 0$ and $z \approx 0.5$ requires $\Omega_\Lambda > 0$ at $\sim 5\sigma$ confidence, yielding $\Omega_\Lambda = 0.83 \pm 0.15$ in non-flat $\Lambda$CDM.[^raw]
- **Constant $w_0$ in a flat universe:** Using clusters plus the [HST](../entities/hst.md) $h$ prior gives $w_0 = -1.14 \pm 0.21$.[^raw] Combining clusters with 5-year [WMAP](../entities/wmap.md) gives $w_0 = -1.08 \pm 0.15$.[^raw]
- **Joint constraint (Clusters + WMAP + SN + BAO):** Adding clusters to WMAP + SN + SDSS BAO yields $w_0 = -0.991 \pm 0.045\text{ (stat)} \pm 0.039\text{ (sys)}$ (quoted as $\pm 0.040\text{ (sys)}$ in the conclusions), reducing statistical errors by a factor of $1.5$ and systematic errors by nearly a factor of $2$ compared to SN + WMAP + BAO without clusters.[^raw]
- **Light neutrino mass upper limit:** Comparing cluster-derived $\sigma_8$ to the [WMAP](../entities/wmap.md) CMB normalization (with WMAP+BAO+SN ISW prior) yields $\sum m_\nu = 0.10 \pm 0.12\text{ eV}$ and a conservative 95% CL upper limit of $\sum m_\nu < 0.33\text{ eV}$ (tighter than $< 0.66\text{ eV}$ without clusters), while relaxing the dark energy constraint slightly to $w_0 = -1.02 \pm 0.055$.[^raw]
- **General dark energy models:** For evolving $w(z) = w_0 + w_a z / (1 + z)$ in a flat universe, clusters narrow the $w_0\text{--}w_a$ confidence region and shift the pivot redshift from $z_p \approx 0.29$ to $z_p \approx 0.38$.[^raw] For constant $w_0$ in a non-flat universe, the joint fit gives $w_0 = -1.03 \pm 0.06$ (versus $\pm 0.085$ without clusters) and $\Omega_K = -0.008 \pm 0.009$.[^raw]

## Key Equations & Formalism

- **Dark energy equation of state (constant and evolving CPL parametrization):**
  $$p = w\rho, \qquad w(a) = w_0 + w_a(1 - a) = w_0 + w_a \frac{z}{1 + z}$$
  where $p$ and $\rho$ are the dark energy pressure and energy density, $a = (1+z)^{-1}$ is the scale factor, and $(w_0, w_a) = (-1, 0)$ corresponds to a cosmological constant.[^raw]
- **Pivot redshift from linear $w_0\text{--}w_a$ degeneracy:**
  $$w_a = A + B\,w_0, \qquad a_p = (1 + z_p)^{-1} = 1 + \frac{1}{B}$$
  where $z_p$ is the pivot redshift at which constant-$w$ constraints apply to evolving-$w$ models.[^raw]
- **Low-scatter X-ray mass proxy $Y_X$:**
  $$Y_X = T_X \times M_{\rm gas}$$
  where $T_X$ is the average X-ray temperature in $[0.15\text{--}1]\,r_{500}$ and $M_{\rm gas}$ is the intracluster gas mass integrated within $r_{500}$.[^raw]
- **Low-redshift $\sigma_8\text{--}\Omega_M$ constraint:**
  $$\sigma_8 \left(\frac{\Omega_M}{0.25}\right)^{0.47} = 0.813 \pm 0.013\text{ (stat)} \pm 0.024\text{ (sys)}$$
  where $\sigma_8$ is the $z=0$ linear matter fluctuation amplitude and $\Omega_M$ is the matter density parameter.[^raw]
- **Clusters + WMAP neutrino mass degeneracy:**
  $$w_0 + 1 = -0.4 \sum m_\nu$$
  describing the approximate degeneracy direction between $w_0$ and total neutrino mass $\sum m_\nu$ (in eV) when contrasting cluster $\sigma_8$ with CMB normalization.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w$, $w_0$, $w_a$ | Dark energy equation of state parameter and evolution ($w(a) = w_0 + w_a(1-a)$) | dimensionless |
| $\Omega_M$ | Present-day matter density parameter | dimensionless |
| $\Omega_\Lambda$, $\Omega_X$ | Cosmological constant / dark energy density parameter ($\Omega_X = 1 - \Omega_M - \Omega_K$) | dimensionless |
| $\Omega_K$ | Spatial curvature density parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter | dimensionless |
| $\sigma_8$ | RMS linear matter density fluctuation amplitude at $z=0$ | dimensionless |
| $M_{500}$, $M_{\rm tot}$ | Total cluster mass within $r_{500}$ ($\Delta_{\rm crit} = 500$) | $h^{-1}\,M_\odot$ |
| $T_X$ | Average X-ray gas temperature in annulus $[0.15\text{--}1]\,r_{500}$ | X-ray observable |
| $M_{\rm gas}$ | Intracluster gas mass integrated within $r_{500}$ | Integrated within $r_{500}$ |
| $Y_X$ | Composite X-ray mass proxy ($T_X \times M_{\rm gas}$) | Product of $T_X$ and $M_{\rm gas}$ |
| $L_X$ | X-ray luminosity used in $L_X\text{--}M_{\rm tot}$ survey volume $V(M)$ | X-ray observable |
| $\sum m_\nu$ | Sum of light neutrino masses (3 degenerate species) | eV |
| $z_p$ | Pivot redshift for evolving $w(z)$ constraints | dimensionless |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — Spatially resolved X-ray spectroscopy for all 49 low-$z$ and 37 high-$z$ clusters, plus hydrostatic mass calibration in relaxed low-$z$ clusters.[^raw]
- [ROSAT](../entities/rosat.md) and [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Parent X-ray selection for the 49 brightest low-$z$ ($z > 0.025$, $|b| > 20^\circ$) clusters and the 400d serendipitous survey for the 37 $z > 0.35$ clusters.[^raw]
- [WMAP](../entities/wmap.md) — 5-year CMB power spectrum normalization and cosmological priors combined with cluster mass functions.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Detection of baryon acoustic oscillations (BAO) used in joint cosmological fits.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Prior on the Hubble parameter $h$ used in cluster-only and $\Omega_M h$ fits.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray follow-up observatory for mass proxy measurements and hydrostatic calibration.
- [ROSAT](../entities/rosat.md) — Parent X-ray mission for both the RASS low-$z$ and 400d high-$z$ cluster catalogs.
- [ROSAT All-Sky Survey (RASS)](../entities/rass.md) — Source of the 49 brightest low-$z$ clusters.
- **400d ROSAT Serendipitous Survey** (`entities/400d`, candidate) — Source of the 37 high-$z$ ($\langle z \rangle = 0.55$) clusters.
- [WMAP](../entities/wmap.md) — 5-year CMB dataset used to anchor perturbation normalization and curvature/BAO constraints.
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — BAO measurements used in joint dark energy and neutrino mass fits.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Source of the external prior on $h$.
- **MACS Survey** (`entities/macs`, candidate) — Referenced for earlier distant-cluster $w$ constraints using X-ray luminosity.
- **Einstein Medium Sensitivity Survey (EMSS)** (`entities/emss`, candidate) — Referenced for earlier temperature-function $w$ constraints.

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Uses cluster abundance normalization, slope, and redshift evolution as a growth-of-structure and geometric probe.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Employs the Tinker et al. (2008) universal spherical-overdensity mass function calibration.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constrains constant $w_0$ (flat and non-flat) and evolving $w(a) = w_0 + w_a(1-a)$.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Accounts for a 9% systematic uncertainty in absolute cluster mass scale from comparing Chandra hydrostatic masses to weak lensing studies.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — External weak lensing mass calibrations (Hoekstra 2007; Zhang et al. 2008) used to bound the absolute Chandra mass scale uncertainty.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Combined with clusters, WMAP, and SN Ia to break $w_0\text{--}\sum m_\nu$ and $\Omega_K\text{--}w_0$ degeneracies.
- [S8 Tension](../concepts/s8-tension.md) — Measures $z=0$ $\sigma_8 (\Omega_M/0.25)^{0.47}$ and contrasts it with CMB normalization.

## Limitations & Caveats

- **Absolute mass scale calibration (9%):** The dominant systematic uncertainty in $\sigma_8$ (3% systematic error) and $\sum m_\nu$ ($\approx \pm 0.075\text{ eV}$) arises from the 9% uncertainty in calibrating the absolute mass scale via Chandra hydrostatic masses of relaxed low-$z$ clusters compared against weak lensing; if hydrostatic masses are underestimated by more than 9%, $\sigma_8$ would be higher and the $\sum m_\nu$ upper limit tighter.[^raw]
- **Evolution of mass-proxy scaling relations (5–6%):** Potential departures from self-similar evolution in $M_{\rm tot}\text{--}T_X$, $M_{\rm tot}\text{--}M_{\rm gas}$, and $M_{\rm tot}\text{--}Y_X$ between $z=0$ and $z=0.5$ introduce a $\sim 5\text{--}6\%$ mass-scale systematic uncertainty.[^raw]
- **Survey volume ($L_X\text{--}M_{\rm tot}$) uncertainty:** Evolution in the $L_X\text{--}M_{\rm tot}$ relation affects the 400d survey volume $V(M)$; this is negligible at high mass but becomes comparable to Poisson errors for low-mass clusters.[^raw]
- **Weak $w_a$ constraints and neutrino mass assumptions:** Constraints on $w_a$ remain weak even with clusters included, and the neutrino mass analysis assumes 3 degenerate neutrino species with $\sum m_\nu$ varied between $0$ and $1\text{ eV}$ plus an approximate Gaussian prior ($\sum m_\nu = 0 \pm 0.33\text{ eV}$) for the WMAP+BAO+SN early ISW effect.[^raw]
- **High-$z$ statistical fluctuation:** The distant sample shows a $2\sigma$ deficit near $M_{500} = 3 \times 10^{14}\,h^{-1}\,M_\odot$ (4 clusters observed vs. 9.5 expected).[^raw]

## Key Figures

- `mfun_all.pdf` — Estimated low-$z$ and high-$z$ cluster mass functions for $\Omega_M = 0.25$, $\Omega_\Lambda = 0.75$, $h = 0.72$, with volume-weighted model curves fitted for $\sigma_8$.[^raw]
- `mfun.pdf` — Mass function and predicted models for a cosmology close to the best-fit $\Lambda$CDM model (showing low-$z$ and $z > 0.55$ clusters).[^raw]
- `mfun_nolambda.pdf` — Mass function data and models recomputed for $\Omega_\Lambda = 0$, illustrating strong disagreement with the $z > 0.55$ cluster abundance when normalized at low $z$.[^raw]
- `w0-wa.pdf` — Joint constraints on the evolving dark energy equation of state $w(z) = w_0 + w_a z/(1+z)$ in a flat universe.[^raw]
- `omegar-w.pdf` — Constraints on $w_0$ and $\Omega_K$ in a non-flat universe from WMAP, BAO, SN Ia, and clusters ($w_0 = -1.03 \pm 0.06$, $\Omega_K = -0.008 \pm 0.009$).[^raw]
- `w-mnu.pdf` — Joint constraints on $w_0$ and total neutrino mass $\sum m_\nu$.[^raw]
- `clusters+cmb.pdf` — Combined cosmological constraints from clusters and CMB data.[^raw]
- `clusters-cmb-sn-bao.pdf` — Combined cosmological constraints from clusters, CMB, SN Ia, and BAO.[^raw]
- `evol-g-y.pdf` — Growth and redshift-evolution constraints from the cluster mass function.[^raw]
- `omega-w-combined.pdf` — Combined constraints in the $\Omega_M\text{--}w_0$ plane.[^raw]
- `omegam-lambda-combined.pdf` — Combined constraints in the $\Omega_M\text{--}\Omega_\Lambda$ plane.[^raw]
- `omegam-lambda-y.pdf` — $\Omega_M\text{--}\Omega_\Lambda$ constraints from cluster mass function evolution.[^raw]
- `omegam-s8-comp.pdf` — Comparison of $\Omega_M\text{--}\sigma_8$ constraints across probes.[^raw]
- `omegam-s8.pdf` — Constraints in the $\Omega_M\text{--}\sigma_8$ plane from the low-$z$ cluster mass function.[^raw]

[^raw]: Vikhlinin, A. (2009). "Chandra Cluster Cosmology Project III: Cosmological Parameter Constraints." 2009ApJ...692.1060V.
