---
type: Source
title: "Next generation cosmology: constraints from the Euclid galaxy cluster survey"
description: "Forecasts cosmological parameter constraints on dark energy, primordial non-Gaussianity, modified gravity, and neutrino masses from the Euclid photometric galaxy cluster survey using an analytical selection function and Fisher Matrix formalism."
tags: ["cluster-cosmology", "euclid", "cosmological-forecasts", "author-selection"]
author_selection: true
aliases: ["2016MNRAS.459.1764S", "1505.02165"]
bibcode: "2016MNRAS.459.1764S"
arxiv: "1505.02165"
doi: "10.48550/arXiv.1505.02165"
year: 2016
first_author: "Sartoris, B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.459.1764S"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.459.1764S"
    title: "Next generation cosmology: constraints from the Euclid galaxy cluster survey"
    author: "human:sartoris"
    last_modified: "2016-01-01T00:00:00Z"
---

# Sartoris (2016): Next generation cosmology: constraints from the Euclid galaxy cluster survey

## Summary
This paper characterizes the galaxy cluster sample expected from the European Space Agency's [Euclid](../entities/euclid.md) mission (covering $15,000\ \deg^2$ up to $z \sim 2$) and forecasts cosmological constraints using the Fisher Matrix (FM) formalism adopted in the *Euclid* Red Book.[^raw] The authors derive an analytical selection function for the wide photometric cluster survey ($H_\mathrm{AB} = 24$) by modelling the cluster galaxy luminosity function in the $K_s$ band as a passively evolving Schechter function and estimating field-galaxy contamination including both Poisson noise and cosmic variance after a $\pm 3\Delta z_\mathrm{p}$ photometric-redshift cut.[^raw]

Combining cluster number counts (NC) and the cluster power spectrum (PS) from the photometric selection function, the paper forecasts constraints on extensions to $\Lambda$CDM: dynamical dark energy ($w_0, w_a$), local-type primordial non-Gaussianity ($f_\mathrm{NL}$), deviations from General Relativity via the growth index ($\gamma$), and massive neutrinos ($\Omega_\nu$, $\sum m_\nu$).[^raw] The analysis highlights that the precision of the observable–mass scaling relation is a primary driver of cosmological constraining power, which *Euclid* can calibrate internally up to $z = 1.5$ using weak lensing and spectroscopic galaxy dynamics, complemented by the $40\ \deg^2$ deep survey and external multiwavelength cluster surveys.[^raw]

## Key Claims & Measurements
- **Photometric selection mass threshold and sample size:** At a detection significance threshold of $N_{500,c}/\sigma_\mathrm{field} \ge 3$, *Euclid* reaches a minimum cluster mass of $M_{200,c} \sim 8 \times 10^{13}\ M_\odot$ (corresponding to $\sim 80\%$ completeness at $z \le 2$ on *Euclid* mocks; $\sim 0.9\text{--}1 \times 10^{14}\ M_\odot$ in the conclusions), yielding $\sim 2 \times 10^6$ clusters in total with roughly one fifth at $z \ge 1$ ($\sim 1.6 \times 10^6$ total and $\sim 1.9 \times 10^5$ at $z > 1$ in the Section 5 comparison against a flat $\log(M_{200,c}) = 13.9$ selection yielding $\sim 1.4 \times 10^6$ total and $\sim 3.2 \times 10^5$ at $z > 1$).[^raw]
- **Dynamical dark energy ($w_0, w_a$):** With free spatial curvature $\Omega_k$, *Euclid* clusters alone achieve $\Delta w_0 = 0.03$, $\Delta w_a = 0.2$, and a Figure of Merit $\mathrm{FoM} = 291$; adding the [Planck Collaboration / CMB](../entities/planck.md) covariance matrix tightens these to $\Delta w_0 = 0.02$, $\Delta w_a = 0.07$, and $\mathrm{FoM} = 802$.[^raw]
- **Primordial non-Gaussianity:** For local-shape scale-invariant non-Gaussianity, *Euclid* clusters alone constrain $\Delta f_\mathrm{NL} \simeq 6.6$.[^raw]
- **Modified gravity ($\gamma$):** Using *Euclid* clusters alone, the growth factor parameter is constrained to $\Delta \gamma = 0.02$ (and $\Delta \gamma = 0.006$ when restricting to $\Lambda\mathrm{CDM} + \gamma$ with a strong prior on nuisance parameters, $N_{500,c}/\sigma_\mathrm{field} \ge 3$, NC+PS, and no *Planck* prior).[^raw]
- **Massive neutrinos:** *Euclid* clusters constrain the neutrino density parameter to $\Delta \Omega_\nu = 0.0013$ ($\Delta \sum m_\nu = 0.01$) alone in the abstract summary, and $\Delta \Omega_\nu = 0.0012$ ($\Delta \sum m_\nu = 0.01$) when including the *Planck* prior, with a $\sim 2\times$ degradation if the detection threshold is raised to $N_{500,c}/\sigma_\mathrm{field} \ge 5$.[^raw]
- **Sensitivity to selection shape and calibration:** Switching to a flat $\log(M_{200,c}) = 13.9$ selection function over $0.2 \le z \le 2$ changes dark energy parameter constraints by $< 10\%$, whereas internal *Euclid* mass calibration up to $z = 1.5$ is expected to reach $\lesssim 10\%$ accuracy from weak lensing and $\lesssim 30\%$ from the spectroscopic survey.[^raw]

## Key Equations & Formalism
- **Cluster richness within $r_{500,c}$:**
  $$N_{500,c} = \frac{4\pi}{3} n_{500,c} r_{500,c}^3 = \frac{8\pi}{3} \frac{n_{500,c} G M_{500,c}}{500 H^2(z)}$$
  where $n_{500,c}$ is the redshift-dependent number density of cluster galaxies down to $H_\mathrm{AB} = 24$ obtained by integrating the passively evolving $K_s$-band Schechter luminosity function, $M_{500,c}$ is the cluster mass within $r_{500,c}$, $G$ is the gravitational constant, and $H(z)$ is the Hubble parameter.[^raw]
- **Field galaxy contamination count:**
  $$N_\mathrm{field} = n_\mathrm{field}\,\pi r_{500,c}^2$$
  where $n_\mathrm{field} \simeq 33\ \mathrm{arcmin}^{-2}$ is the $H_\mathrm{AB} = 24$ field galaxy surface density and $r_{500,c}$ is expressed in arcminutes.[^raw]
- **Photometric redshift cut:**
  $$\Delta z_\mathrm{p} \equiv 0.05 (1 + z_\mathrm{c})$$
  where galaxies outside $\pm 3\Delta z_\mathrm{p}$ of the mean cluster redshift $z_\mathrm{c}$ are excluded, leaving a redshift-dependent field fraction $f(z_\mathrm{c}) = 0.07, 0.23, 0.34, 0.33$ at $z_\mathrm{c} = 0.2, 0.8, 1.4, 2.0$, respectively.[^raw]
- **Cluster detection significance:**
  $$N_{500,c} / \sigma_\mathrm{field}$$
  where $\sigma_\mathrm{field}$ is the rms of the filtered field counts $f(z_\mathrm{c}) N_\mathrm{field}$ combining Poisson noise and cosmic variance.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $N_{500,c}$ | Number of cluster galaxies within $r_{500,c}$ (cluster richness) | dimensionless |
| $r_\Delta$ | Radius enclosing mean density $\Delta$ times critical density $\rho_c(z)$ | $\mathrm{Mpc}$ or $\mathrm{arcmin}$ |
| $M_{500,c}, M_{200,c}$ | Cluster mass within $r_{500,c}$ or $r_{200,c}$ | $M_\odot$ |
| $\sigma_\mathrm{field}$ | rms fluctuation of field galaxy counts within $r_{500,c}$ and $\pm 3\Delta z_\mathrm{p}$ | dimensionless |
| $H_\mathrm{AB}$ | *Euclid* near-infrared $H$-band limiting magnitude | $\mathrm{AB\ mag}$ ($H_\mathrm{AB} = 24$) |
| $z_\mathrm{p}, z_\mathrm{c}$ | Photometric redshift and mean cluster redshift | dimensionless |
| $\sigma_8$ | Amplitude (rms) of linear matter power spectrum | dimensionless |
| $\Omega_\mathrm{m}, \Omega_k, \Omega_\nu$ | Present-day matter, curvature, and neutrino density parameters | dimensionless |
| $w_0, w_a$ | Dark energy equation-of-state parameters | dimensionless |
| $f_\mathrm{NL}$ | Amplitude of local primordial non-Gaussianity | dimensionless |
| $\gamma$ | Linear growth rate index parameterizing deviations from GR | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses | $\mathrm{eV}$ |

## Data, Mocks & Tools Used
- [Euclid](../entities/euclid.md) — Wide photometric ($15,000\ \deg^2$, $H_\mathrm{AB} = 24$), spectroscopic, and deep ($40\ \deg^2$) survey specifications and **Euclid mocks** (`entities/euclid-mocks`, candidate) for selection completeness checks.[^raw]
- **quickcv** (`entities/quickcv`, candidate) — IDL code by John Moustakas used to compute cosmic variance for field galaxy counts.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Fiducial $\Lambda$CDM parameters ($H_0 = 67\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_\mathrm{m} = 0.32$, $\Omega_k = 0$) and CMB Fisher covariance matrix priors.[^raw]

## Entities Mentioned
- [Euclid](../entities/euclid.md) — ESA Cosmic Vision mission ($15,000\ \deg^2$, $z \lesssim 2$) whose photometric cluster survey is forecast.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Provides fiducial cosmological parameters and external CMB priors.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift optical cluster detection benchmark (maxBCG).[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Framework for $(w_0, w_a)$ dark energy parametrization and Figure of Merit.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — External X-ray cluster survey for mass calibration cross-correlation and $f_\mathrm{NL}$ forecast comparison.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — External SZ cluster survey for mass calibration cross-correlation.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — External SZ cluster survey for mass calibration cross-correlation.[^raw]
- [XMM Cluster Survey (XCS)](../entities/xcs.md) — External X-ray cluster survey for mass calibration cross-correlation.[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — Forecasts constraints from *Euclid* cluster number counts and spatial power spectrum across $\Lambda$CDM extensions.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Models cluster richness $N_{500,c}$ by integrating a passively evolving Schechter luminosity function down to $H_\mathrm{AB} = 24$.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Shows that nuisance parameters in the observable–mass relation strongly impact cosmological constraints and evaluates internal WL and spectroscopic calibration.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Notes that current $\sim 5\%$ theoretical HMF uncertainty in $\Lambda$CDM must be improved to sub-percent/few-percent accuracy across cosmologies to match *Euclid* statistics.[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — Discusses cross-correlating *Euclid* with eROSITA, XCS, SPT, and ACT to tighten mass calibration.[^raw]

## Limitations & Caveats
- The photometric selection function assumes a redshift-invariant faint-end slope $\alpha = -1.1$ and passive $M^\star$ evolution across all cluster masses, even though some high-$z$ low-mass surveys report deviations from passive evolution.[^raw]
- Observers do not select clusters strictly within a fixed spherical overdensity $\Delta_c = 500$; the resulting upturn of the selection mass limit at $z < 0.5$ driven by cosmic variance is therefore an approximation (though switching to a flat $\log M_{200,c} = 13.9$ selection changes DE constraints by $< 10\%$).[^raw]
- Theoretical halo mass functions currently carry $\sim 5\%$ uncertainty in standard $\Lambda$CDM, and baryonic effects on cluster mass profiles from hydrodynamic simulations must be controlled to reach percent-level cosmological precision.[^raw]
- Scale-invariant local $f_\mathrm{NL}$ is assumed in the non-Gaussianity forecast; scale-dependent $f_\mathrm{NL}$ models require joint cluster and CMB constraints.[^raw]

## Key Figures
- `constr_ng_fnl_s8.eps` — 68% c.l. constraints in the $f_\mathrm{NL}$–$\sigma_8$ plane for $N_{500,c}/\sigma_\mathrm{field} \ge 3$ (PS, NC+PS, NC+PS+known SR, and NC+PS+known SR+*Planck* prior) and $5\sigma$ selection.[^raw]
- `constr_gamma_s8.eps` — 68% c.l. constraints in the $\gamma$–$\sigma_8$ plane for NC+PS, NC+PS+known SR, and NC+PS+known SR+*Planck* prior at $3\sigma$ and $5\sigma$ thresholds.[^raw]
- `constr_nu_onu_s8.eps` — 68% c.l. constraints in the $\Omega_\nu$–$\sigma_8$ plane for NC+PS, NC+PS+known SR, and NC+PS+known SR+*Planck* prior at $3\sigma$ and $5\sigma$ thresholds.[^raw]
- `constr_de_om_s8.eps` — Extracted raw figure (`\Omega_m`–`\sigma_8` dark energy constraints; caption not in provided excerpt).[^raw]
- `constr_de_w0_wa.eps` — Extracted raw figure ($w_0$–$w_a$ dark energy constraints; caption not in provided excerpt).[^raw]
- `constr_de_w0_wa_nuis.eps` — Extracted raw figure ($w_0$–$w_a$ constraints with nuisance parameters; caption not in provided excerpt).[^raw]
- `constr_nc_zmax_fom_rel.eps` — Extracted raw figure (number counts / $z_{\max}$ / FoM relation; caption not in provided excerpt).[^raw]
- `rd.eps` — Extracted raw figure (redshift distribution; caption not in provided excerpt).[^raw]

[^raw]: Sartoris, B. (2016). "Next generation cosmology: constraints from the Euclid galaxy cluster survey." 2016MNRAS.459.1764S.
