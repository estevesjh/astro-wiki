---
type: Source
title: "Chandra Cluster Cosmology Project. II. Samples and X-Ray Data Reduction"
description: "Presents the Chandra and ROSAT data reduction, X-ray mass-proxy calibrations, evolving L_X-M relation, and cluster mass functions at z ~ 0.05 and z ~ 0.5."
tags: ["x-ray-clusters", "cluster-cosmology", "halo-mass-function"]
aliases: ["2009ApJ...692.1033V", "0805.2207"]
bibcode: "2009ApJ...692.1033V"
arxiv: "0805.2207"
doi: "10.48550/arXiv.0805.2207"
year: 2009
first_author: "Vikhlinin, A."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:51Z }
resource: "https://ui.adsabs.harvard.edu/abs/2009ApJ...692.1033V"
sources:
  - id: "raw"
    resource: "../../raw/2009ApJ...692.1033V"
    title: "Chandra Cluster Cosmology Project. II. Samples and X-Ray Data Reduction"
    author: "human:vikhlinin"
    last_modified: "2009-01-01T00:00:00Z"
---

# Vikhlinin (2009): Chandra Cluster Cosmology Project. II. Samples and X-Ray Data Reduction

## Summary
This paper presents the sample selection, X-ray data reduction, mass-proxy calibration, and cluster mass function measurements at $z \approx 0.05$ and $z \approx 0.5$ using uniform *Chandra* observations of *ROSAT*-selected galaxy clusters.[^raw] The high-redshift sample consists of 36 clusters at $z = 0.35$–$0.9$ ($\langle z \rangle = 0.5$) drawn from the 400~deg$^2$ (400d) survey, while the low-redshift sample comprises 49 clusters at $z > 0.025$ selected from *ROSAT* All-Sky Survey (RASS) catalogs over 8.14~sr, supplemented by pointed *ROSAT* PSPC data at large radii.[^raw]

Using *Chandra* exposures yielding at least 1500–2000 photons per cluster, the authors measure three total-mass proxies—the core-excised spectral temperature $T_X$ in $[0.15\text{--}1]\,r_{500}$, the integrated gas mass $M_{\rm gas}$, and $Y_X$ (the product of $T_X$ and $M_{\rm gas}$)—calibrated at low redshift via hydrostatic mass estimates of relaxed clusters and cross-checked against weak lensing.[^raw] They also derive the evolving $L_X$–$M_{\rm tot}$ relation with Malmquist bias corrections to compute survey volumes $V(M)$, and quantify systematic uncertainties from *Chandra* effective-area calibration, intracluster medium (ICM) metallicity evolution, and mass-proxy evolution.[^raw]

The resulting cluster mass functions demonstrate significant evolution in the comoving cluster number density at fixed mass between $z = 0$ and $z = 0.5$, reflecting the growth of density perturbations and providing a foundation for cosmological parameter constraints in Paper~III.[^raw]

## Key Claims & Measurements
- **Number density evolution:** At a fixed mass threshold of $M_{500} = 2.5 \times 10^{14}\,h^{-1}\,M_\odot$, the comoving cluster number density evolves by a factor of $5.0 \pm 1.2$ between $z = 0$ and $z = 0.5$ (assuming $\Omega_M = 0.30$, $\Omega_\Lambda = 0.70$, $h = 0.72$).[^raw]
- **High-redshift sample:** 39 clusters from the 400d survey met the selection criteria at $z > 0.35$, and 3 clusters (0216$-$1747, 0521$-$2530, 1117$+$1744) with *Chandra* fluxes $< 10^{-13}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ were excluded, leaving a final sample of 36 clusters at $z = 0.35$–$0.9$ ($\langle z \rangle = 0.5$).[^raw]
- **Low-redshift sample:** 49 clusters at $z > 0.025$ (mostly $z \lesssim 0.15$, with only 3 clusters beyond $z \sim 0.15$) with re-measured 0.5–2~keV flux $f > 1.3 \times 10^{-11}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ over an area of 8.14~sr, excluding $|b| < 20^\circ$ and regions around the LMC, SMC, and Virgo.[^raw]
- **Effective mass scale:** Both samples have similar effective mass limits $M_{\rm min} \simeq (1\text{--}2) \times 10^{14}\,h^{-1}\,M_\odot$ and a median mass near $M_{500} = 2.5 \times 10^{14}\,h^{-1}\,M_\odot$ (corresponding to $T = 4.5$~keV at $z = 0$).[^raw]
- **Evolving $L_X$–$M_{\rm tot}$ relation:** With $M_{\rm tot}$ estimated from $Y_X$ and Malmquist bias accounted for, the $L_X$–$M_{\rm tot}$ relation is described by a single power law with log-normal scatter and normalization evolving as $E(z)^{1.85}$.[^raw]
- **Volume and statistical errors:** Uncertainty in the $L_X$–$M_{\rm tot}$ evolutionary factor contributes $\pm 22\%$ to $V(M)$ at the high-$z$ median mass ($\sim 2.1 \times 10^{14}\,h^{-1}\,M_\odot$), compared to $\pm 26\%$ Poisson errors and $\pm 3\%$ from the 400d selection function calibration.[^raw]
- **Calibration and mass systematics:** Relative *Chandra* effective-area variations are $< 3\%$ and absolute soft-band effective-area accuracy is $\approx 3\%$ ($\lesssim 5\%$ across all energies); mirror hydro-carbon overlayer uncertainty allows $-6\% < \delta T_{\rm cal} < 0$, equivalent to up to a $-9\%$ $z$-independent mass shift (consistent with the $\pm 9\%$ low-$z$ mass-scale uncertainty from X-ray vs. weak-lensing comparisons, alongside a $\sim 7\%$ *XMM-Newton* vs. *Chandra* temperature difference).[^raw]
- **Evolutionary mass-proxy and metallicity systematics:** By $z = 0.5$, evolutionary $M_{\rm tot}$ biases are estimated at up to $\pm 7\%$ for $M_{\rm tot}$–$T_X$ and $\pm 5\%$ for $M_{\rm tot}$–$M_{\rm gas}$ and $M_{\rm tot}$–$Y_X$; assuming ICM metallicity drops from $0.3$ to $0.15$~Solar at high $z$ shifts $T_X$ by $\approx +4\%$, $M_{\rm gas}$ by $+1\%$, and derived masses by $+3\%$ ($Y_X$), $+1\%$ ($M_{\rm gas}$), and $+6\%$ ($T_X$).[^raw]

## Key Equations & Formalism
- **High-redshift luminosity selection threshold** ($0.35 < z < 0.473$; above $z = 0.473$ the 400d flux limit $1.4 \times 10^{-13}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ dominates):
  $$L_{X,\text{min}} = 4.8 \times 10^{43}\,(1+z)^{1.8}\,\mathrm{erg\,s^{-1}}$$
  where $L_{X,\text{min}}$ is the *ROSAT*-derived 0.5–2~keV luminosity in the default $\Lambda$CDM cosmology.[^raw]
- **Soft-band effective-area scaling of luminosity and gas mass:**
  $$L_X \propto A_{\rm soft}^{-1}, \qquad M_{\rm gas} \propto A_{\rm soft}^{-1/2}$$
  where $A_{\rm soft}$ is the absolute *Chandra* soft-band ($\sim 0.5$–$2$~keV) effective area.[^raw]
- **Hydrostatic mass sensitivity to temperature calibration:**
  $$\frac{\Delta M_{500}}{M_{500}} = \frac{3}{2}\,\delta T_{\rm cal}$$
  where $\delta T_{\rm cal} = \Delta T / T$ is the relative calibration shift in measured temperature for $\sim 5$~keV clusters.[^raw]
- **Evolution of the $L_X$–$M_{\rm tot}$ normalization:**
  $$L_X(M, z) \propto E(z)^{1.85}$$
  where $E(z) = H(z)/H_0$ and cluster masses are estimated via the $M_{\rm tot}$–$Y_X$ relation assuming self-similar evolution.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Total cluster mass within $r_{500}$ | $h^{-1}\,M_\odot$ or $M_\odot$ |
| $r_{500}$ | Cluster radius enclosing 500 times critical density | spatial aperture ($[0.15\text{--}1]\,r_{500}$ spectral extraction) |
| $T_X$ | Core-excised X-ray spectral temperature in $[0.15\text{--}1]\,r_{500}$ | keV |
| $M_{\rm gas}$ | Integrated intracluster gas mass | $M_\odot$ |
| $Y_X$ | X-ray mass proxy equal to $T_X \times M_{\rm gas}$ | $M_\odot\,\mathrm{keV}$ |
| $L_X$ | Total X-ray luminosity (0.5–2~keV, object frame) | $\mathrm{erg\,s^{-1}}$ |
| $f_x$ | Total X-ray flux (0.5–2~keV, observer frame) | $\mathrm{erg\,s^{-1}\,cm^{-2}}$ (cgs) |
| $\delta T_{\rm cal}$ | Relative temperature calibration shift $\Delta T / T$ | dimensionless |
| $E(z)$ | Dimensionless Hubble parameter $H(z)/H_0$ | dimensionless |
| $V(M)$ | Survey volume as a function of cluster mass | comoving volume |
| $h$ | Dimensionless Hubble constant ($h = 0.72$ default) | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray imaging and spectral observations for all 49 low-$z$ and 36 high-$z$ clusters, providing $T_X$, $M_{\rm gas}$, $Y_X$, and accurate 0.5–2~keV fluxes.[^raw]
- [ROSAT](../entities/rosat.md) — PSPC pointed observations (400d survey at high $z$, and large-radius surface brightness profiles for low-$z$ clusters) and parent catalogs.[^raw]
- [RASS](../entities/rass.md) — *ROSAT* All-Sky Survey catalogs (BCS, REFLEX, HIGFLUGCS) used to select the 49-cluster low-$z$ sample and provide fluxes for 8 objects without pointed data.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Reference for cross-telescope temperature calibration comparison ($\sim 7\%$ systematic difference relative to *Chandra*).[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for uniform low- and high-$z$ cluster mass-proxy measurements.
- [ROSAT](../entities/rosat.md) — Parent X-ray survey telescope (400d PSPC pointings and large-radius low-$z$ profiles).
- [RASS](../entities/rass.md) — Parent all-sky survey for the low-$z$ cluster sample.
- [XMM-Newton](../entities/xmm-newton.md) — Cross-calibration reference for cluster X-ray temperatures.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Measurement of cluster mass function evolution between $z \approx 0$ and $z \approx 0.5$ to constrain density perturbation growth.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Empirical cumulative cluster mass functions derived at $z \approx 0.05$ and $z \approx 0.5$ in $\Lambda$CDM.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Calibration of X-ray mass proxies using hydrostatic $M_{500}$ in relaxed low-$z$ clusters and cross-check against weak lensing ($\pm 9\%$ mass-scale uncertainty).
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Cross-checking X-ray mass scales against weak-lensing mass measurements.

## Limitations & Caveats
- The derived evolution of the $L_X$–$M_{\rm tot}$ relation ($\propto E(z)^{1.85}$) assumes that the $M_{\rm tot}$–$Y_X$ relation evolves strictly self-similarly.[^raw]
- Photon statistics in the high-$z$ sample are insufficient to measure ICM metallicity individually, requiring a fixed $0.3$~Solar assumption; potential metallicity evolution to $0.15$~Solar would shift high-$z$ masses by $+1\%$ to $+6\%$ depending on the proxy.[^raw]
- *Chandra* mirror hydro-carbon overlayer modeling introduces up to a $-6\%$ temperature calibration uncertainty ($-9\%$ in hydrostatic mass), though using the same instrument uniformly at low and high $z$ largely cancels this in the mass function evolution.[^raw]
- Three 400d clusters with *Chandra* flux $< 10^{-13}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ were excluded to avoid sensitivity to the wings of the *ROSAT* flux-measurement scatter in the selection function.[^raw]

## Key Figures
- `a85.pdf`, `a2163.pdf`, `a2597.pdf` — *Chandra* X-ray images ($50' \times 50'$) of the low-redshift clusters A85, A2163, and A2597 showing masked point sources, excluded substructures, and adopted centroids.[^raw]
- `a85ros.pdf`, `a2163ros.pdf`, `a2597ros.pdf` — *ROSAT* PSPC X-ray images ($64' \times 64'$) of A85, A2163, and A2597 covering larger cluster radii than the *Chandra* field of view.[^raw]
- `cl0230p1836.pdf`, `cl1120p2326.pdf` — *Chandra* X-ray images ($8.4' \times 8.4'$) of the high-redshift clusters 0230+1836 ($z = 0.80$) and cl1120+2326 ($z = 0.56$) with masked point sources and centroids.[^raw]
- `a85sprof.pdf`, `a2163sprof.pdf`, `cl0230p1836sprof.pdf`, `cl1120p2326sprof.pdf`, `fgas_trend.pdf`, `fgas_trend_mphys.pdf`, `fgas_trend_mstar.pdf` — Additional extracted figure files present in the raw directory (surface-brightness profiles and gas-mass fraction trend plots from sections not included in the provided text excerpt).[^raw]

[^raw]: Vikhlinin, A. (2009). "Chandra Cluster Cosmology Project. II. Samples and X-Ray Data Reduction." 2009ApJ...692.1033V.
