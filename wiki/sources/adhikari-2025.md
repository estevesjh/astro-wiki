---
type: Source
title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
description: "Constrains elastic (sigma/m < 1.05 cm^2/g at 95% CL) and dissipative self-interacting dark matter models using DES Y3 weak lensing around 908 ACT DR5 SZ-selected galaxy clusters."
tags: ["dark-matter", "weak-lensing", "galaxy-clusters", "author-selection"]
author_selection: true
aliases: ["2025ApJ...983...50A", "2401.05788"]
bibcode: "2025ApJ...983...50A"
arxiv: "2401.05788"
doi: "10.3847/1538-4357/adb0c4"
year: 2025
first_author: "Adhikari, Susmita"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...983...50A"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...983...50A"
    title: "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey"
    author: "human:adhikari"
    last_modified: "2025-01-01T00:00:00Z"
---

# Adhikari (2025): Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey

## Summary
This paper constrains self-interacting dark matter (SIDM) models—both elastic, isotropic scattering (eSIDM) and dissipative scattering (dSIDM)—using stacked cluster weak-lensing measurements across a wide radial range ($0.2\,h^{-1}\mathrm{Mpc}$ to $10\,h^{-1}\mathrm{Mpc}$).[^raw] The observational dataset consists of [DES Year 3](../entities/des-y3.md) galaxy shapes measured with [Metacalibration](../entities/metacalibration.md) cross-correlated with 908 Sunyaev–Zeldovich (SZ)-selected galaxy clusters from the [Atacama Cosmology Telescope (ACT) DR5](../entities/act.md) catalog over $4552\ \mathrm{deg}^2$ ($\mathrm{SNR} > 4$, $0.15 < z < 0.7$, mean mass $3.1 \times 10^{14}\,h^{-1}M_\odot$).[^raw]

To model the resulting excess surface mass density $\Delta\Sigma(R)$, the authors combine two simulation frameworks: full cosmological dark-matter-only (DMO) N-body simulations using a modified [Gadget-2](../entities/gadget-2.md) for CDM and eSIDM ($\sigma/m \in \{0.2, 0.5, 1.0, 2.0\}\,\mathrm{cm}^2\,\mathrm{g}^{-1}$), and semi-analytical DMO fluid simulations initialized from CDM halos for dSIDM ($\sigma/m = \sigma'/m = 1.0\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ with velocity-loss parameters $\nu_{\mathrm{loss}} = 300, 600, 2000\,\mathrm{km}\,\mathrm{s}^{-1}$).[^raw] While eSIDM produces an inner core and an adjacent steepening out to $\mathcal{O}(1\,h^{-1}\mathrm{Mpc})$, dSIDM can trigger accelerated gravothermal core collapse within a Hubble time via bulk cooling, steepening the inner profile relative to CDM.[^raw]

Forward-modeling the full redshift and mass distribution of the ACT DR5 cluster sample yields an upper limit on the elastic cross section of $\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ at 95% confidence level (CL), comparable to Bullet Cluster and strong-lensing bounds.[^raw] At smaller radii ($R < 0.4\,h^{-1}\mathrm{Mpc}$), the observed stacked profile is cuspier than DMO CDM predictions and is best fit by the dSIDM-600 benchmark ($\chi^2/\mathrm{d.o.f.}$ better than CDM), demonstrating that weak lensing of outer and intermediate cluster regions is a competitive probe of dark matter microphysics.[^raw]

## Key Claims & Measurements
- **Elastic SIDM constraint:** Forward-modeling the stacked DES Y3 $\times$ ACT DR5 $\Delta\Sigma(R)$ profile over $0.2\,h^{-1}\mathrm{Mpc} \le R \le 10\,h^{-1}\mathrm{Mpc}$ constrains the velocity-independent, isotropic elastic cross section per unit mass to $\sigma/m < 1.05\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ at $95\%$ CL (reported as $\sigma/m < 1\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ in the abstract).[^raw]
- **Cluster sample properties:** Applying $\mathrm{SNR} > 4$ and $0.15 < z < 0.7$ to ACT DR5 in the $4552\ \mathrm{deg}^2$ DES overlap selects 908 clusters with a mean mass of $3.1 \times 10^{14}\,h^{-1}M_\odot$ and mean redshift $\overline{z} = 0.48$.[^raw]
- **Inner profile steepening and dSIDM preference:** At $R < 0.4\,h^{-1}\mathrm{Mpc}$, the measured dark matter density profile is cuspier than CDM-only N-body predictions.[^raw] While eSIDM steepens the profile between $0.3\,h^{-1}\mathrm{Mpc} < R < 1\,h^{-1}\mathrm{Mpc}$, its inner core deviates from the data; in contrast, dSIDM-600 ($\sigma/m = \sigma'/m = 1\,\mathrm{cm}^2\,\mathrm{g}^{-1}$, $\nu_{\mathrm{loss}} = 600\,\mathrm{km}\,\mathrm{s}^{-1}$, corresponding to $E_{\mathrm{loss}} = 4\,\mathrm{keV}\,(m_\chi/\mathrm{GeV})$) achieves the best fit with a lower $\chi^2/\mathrm{d.o.f.}$ than CDM.[^raw]
- **Dissipative SIDM exclusion:** The weak-lensing measurements place novel constraints on the energy loss per unit mass ($\nu_{\mathrm{loss}}$) at fixed $\sigma/m$ and $\sigma'/m$ using the fraction of core-collapsed halos as an intermediate quantity.[^raw]
- **N-body simulation suite:** Simulated in a $1000\,h^{-1}\mathrm{Mpc}$ box with $1024^3$ particles under [Planck](../entities/planck.md) cosmology ($h = 0.68$, $\Omega_m = 0.31$, $\Omega_\Lambda = 0.69$), achieving mass resolution $7.78 \times 10^{10}\,h^{-1}M_\odot$ and force softening $0.015\,h^{-1}\mathrm{Mpc}$, with $>1000$ particles within $R_{500c}$ for all selected cluster halos.[^raw]

## Key Equations & Formalism
- **Yukawa differential scattering cross section (Born regime, $\alpha_\chi m_\chi / m_\phi \ll 1$):**
  $$\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{\sigma_0}{\left(1 + \frac{m_\chi^2}{m_\phi^2}\frac{v_{\mathrm{rel}}^2}{c^2}\sin^2\frac{\theta}{2}\right)^2}, \quad \sigma_0 = \frac{\hbar^2 \alpha_\chi^2 m_\chi^2}{c^2 m_\phi^4}$$
  where $\Omega$ and $\theta$ are the center-of-mass scattering angle, $\alpha_\chi$ is the dark coupling constant, $m_\chi$ is the dark matter mass, $m_\phi$ is the mediator mass, and $v_{\mathrm{rel}}$ is the relative particle velocity.[^raw]
- **Comoving excess surface mass density and tangential shear relation:**
  $$\Delta\Sigma(R) = \frac{2}{R^2}\int_0^R \Sigma(R') R'\,\mathrm{d}R' - \Sigma(R) = \overline{\gamma_t}(R)\,\Sigma_{\mathrm{crit}}(z_{\mathrm{l}}, z_{\mathrm{s}})$$
  where $\Sigma(R) = 2\int_R^\infty \rho(R')R'(R'^2 - R^2)^{-1/2}\,\mathrm{d}R'$ is the projected comoving mass density, $\overline{\gamma_t}(R)$ is the mean tangential shear, and $\Sigma_{\mathrm{crit}}^{-1}(z_{\mathrm{l}}, z_{\mathrm{s}}) = \frac{4\pi G}{c^2}(1+z_{\mathrm{l}})\chi(z_{\mathrm{l}})\left[1 - \frac{\chi(z_{\mathrm{l}})}{\chi(z_{\mathrm{s}})}\right]$ is the inverse critical surface density.[^raw]
- **N-body self-interaction probability:**
  $$P_{ij} = \sigma v_{\mathrm{rel}} g_{ij} \Delta t$$
  where $\Delta t$ is the simulation time step and $g_{ij} = \int_0^{h_{\mathrm{SI}}} W(|\mathbf{x}'|, h_{\mathrm{SI}}) W(|\mathbf{x}' + \delta\mathbf{x}'_{ij}|, h_{\mathrm{SI}})\,\mathrm{d}^3 x'$ is the SPH-kernel overlap integral within smoothing length $h_{\mathrm{SI}}$.[^raw]
- **Boost factor and contamination-corrected $\Delta\Sigma$ estimator:**
  $$P(z|R) = f_{\mathrm{cl}}(R)\,P_{\mathrm{cont}}(z|R) + \left(1 - f_{\mathrm{cl}}(R)\right)P_{\mathrm{bg}}(z), \qquad \mathcal{B}(R) = \frac{1}{1 - f_{\mathrm{cl}}(R)}, \qquad \Delta\tilde{\Sigma}_{\mathrm{corr}} = \mathcal{B}\Delta\tilde{\Sigma}$$
  where $f_{\mathrm{cl}}(R)$ is the cluster-member contamination fraction estimated via $P(z)$ decomposition, $P_{\mathrm{cont}}(z|R)$ is the member redshift distribution (assumed Gaussian), and $P_{\mathrm{bg}}(z)$ is the background source redshift distribution around random points.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Comoving excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Sigma(R)$ | Comoving projected surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $R$ | Comoving projected radius from cluster center | $h^{-1}\mathrm{Mpc}$ |
| $\rho(R)$ | 3D comoving dark matter mass density | $h^2\,M_\odot\,\mathrm{Mpc}^{-3}$ |
| $\overline{\gamma_t}(R)$ | Mean tangential shear at projected radius $R$ | dimensionless |
| $\Sigma_{\mathrm{crit}}(z_{\mathrm{l}}, z_{\mathrm{s}})$ | Critical surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\sigma/m$ | Elastic self-interaction cross section per unit mass | $\mathrm{cm}^2\,\mathrm{g}^{-1}$ |
| $\sigma'/m$ | Dissipative self-interaction cross section per unit mass | $\mathrm{cm}^2\,\mathrm{g}^{-1}$ |
| $E_{\mathrm{loss}}/m$ | Energy loss per unit dark matter mass (bulk cooling) | $\mathrm{keV}/\mathrm{GeV}$ |
| $\nu_{\mathrm{loss}}$ | Velocity-loss scale $\equiv \sqrt{E_{\mathrm{loss}}/m}$ | $\mathrm{km}\,\mathrm{s}^{-1}$ |
| $M_{500c}$ | Mass within radius enclosing $500\rho_{\mathrm{crit}}$ | $h^{-1}M_\odot$ |
| $\mathcal{B}(R)$ | Lensing boost factor correcting for cluster-member dilution | dimensionless |
| $f_{\mathrm{cl}}(R)$ | Cluster-member contamination fraction in source sample | dimensionless |

## Data, Mocks & Tools Used
- [DES Year 3](../entities/des-y3.md) — source galaxy shape catalog (DES Y3 Gold + [Metacalibration](../entities/metacalibration.md) shapes and BPZ photometric redshifts).[^raw]
- [Atacama Cosmology Telescope (ACT) DR5](../entities/act.md) — SZ-selected cluster catalog providing 908 lens clusters ($\mathrm{SNR} > 4$, $0.15 < z < 0.7$) across $4552\ \mathrm{deg}^2$.[^raw]
- [Gadget-2](../entities/gadget-2.md) — modified cosmological DMO N-body code incorporating SIDM scattering for CDM and eSIDM benchmarks.[^raw]
- [Rockstar](../entities/rockstar.md) — halo finder used to extract cluster-mass halos from the N-body simulations.[^raw]
- [Colossus](../entities/colossus.md) — used to generate Diemer & Kravtsov (2014) CDM density profiles for comparison.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — imaging survey providing the galaxy shape catalog.
- [DES Year 3](../entities/des-y3.md) — third-year DES Gold, shape, and photo-$z$ catalogs used for weak lensing.
- [Atacama Cosmology Telescope (ACT) / AdvACT](../entities/act.md) — CMB/SZ survey providing the DR5 cluster catalog.
- [Planck Collaboration / CMB](../entities/planck.md) — source of the cosmological parameters used in the N-body simulations.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future optical survey expected to tighten weak-lensing SIDM bounds.
- [Euclid](../entities/euclid.md) — future space-based weak-lensing survey discussed for $\gamma_t$ and cluster profile constraints.
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey noted for future large cluster samples and multi-wavelength calibration.
- [Simons Observatory](../entities/simons-observatory.md) — upcoming CMB experiment for larger SZ cluster samples.
- [CMB-S4](../entities/cmb-s4.md) — next-generation CMB experiment for SZ cluster samples.
- [Illustris](../entities/illustris.md) — hydrodynamical simulation suite referenced for evaluating baryonic feedback impacts on cluster profiles.
- [Gadget-2](../entities/gadget-2.md) — N-body simulation code.
- [Rockstar](../entities/rockstar.md) — halo finder.
- [Colossus](../entities/colossus.md) — cosmology/halo profile toolkit.

## Concepts Covered
- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — primary observable $\Delta\Sigma(R)$ used from $0.2\,h^{-1}\mathrm{Mpc}$ to $10\,h^{-1}\mathrm{Mpc}$ to constrain SIDM halo profiles.
- **Self-Interacting Dark Matter (SIDM)** (`concepts/self-interacting-dark-matter`, candidate) — elastic (eSIDM) and dissipative (dSIDM) dark matter scattering models tested against cluster lensing.
- **Gravothermal Core Collapse** (`concepts/gravothermal-core-collapse`, candidate) — accelerated inner-halo collapse driven by bulk cooling in dSIDM within a Hubble time.
- **Lensing Boost Factor** (`concepts/lensing-boost-factor`, candidate) — $P(z)$ decomposition correction $\mathcal{B}(R)$ for cluster-member contamination in the source sample.
- [Cluster Miscentering](../concepts/miscentering.md) — noted as a cluster systematic that future multi-wavelength datasets will help constrain.
- [Line-of-Sight Projection Effects](../concepts/projection-effects.md) — noted as a systematic alongside mass-observable relations and miscentering.
- [Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — referenced in the context of multi-wavelength calibration for future SZ/X-ray cluster samples.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — combining optical lensing with SZ and X-ray surveys to control cluster systematics.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback effects on cluster dark matter profiles, neglected in the DMO models here.

## Limitations & Caveats
- **Velocity-independent scattering assumption:** Both eSIDM and dSIDM benchmarks assume velocity-independent cross sections for simplicity; velocity-dependent SIDM models are deferred to future work.[^raw]
- **Neglected baryonic effects:** The N-body and fluid simulations are dark-matter-only and do not model baryonic physics (such as AGN feedback or a central galaxy potential), which will need to be modeled or marginalized over as measurement errors shrink in future surveys.[^raw]
- **Sparse dSIDM parameter grid:** Constraints on dSIDM energy loss $\nu_{\mathrm{loss}}$ are derived at fixed $\sigma/m = \sigma'/m = 1.0\,\mathrm{cm}^2\,\mathrm{g}^{-1}$ across three benchmark values ($\nu_{\mathrm{loss}} = 300, 600, 2000\,\mathrm{km}\,\mathrm{s}^{-1}$), limiting finer parameter-space coverage.[^raw]
- **Inner radial cutoff:** Galaxy crowding prevents weak-lensing measurements below $0.2\,h^{-1}\mathrm{Mpc}$, restricting direct sensitivity to the deepest core region.[^raw]

## Key Figures
- `figure1.pdf` — stacked comoving excess surface density $R\Delta\Sigma(R)$ from DES Y3 $\times$ ACT DR5 compared with CDM, eSIDM ($\sigma/m = 0.5, 1.0, 2.0\,\mathrm{cm}^2\,\mathrm{g}^{-1}$), and dSIDM ($\sigma/m = \sigma'/m = 1\,\mathrm{cm}^2\,\mathrm{g}^{-1}$, $\nu_{\mathrm{loss}} = 300, 600, 2000\,\mathrm{km}\,\mathrm{s}^{-1}$).[^raw]
- `slope_profile_comparison.pdf` — stacked 3D density profiles and logarithmic density slopes for CDM, eSIDM, and dSIDM benchmarks compared against the $1\sigma$ observational model fit.[^raw]
- `figure3.png` — individual halo and stacked 3D density profiles, ratios relative to CDM (from Colossus DK14), and log-slopes for dSIDM-300, dSIDM-600, dSIDM-2000, and CDM.[^raw]
- `nuloss_excl_dSIDM_updated.pdf` — exclusion plot for dSIDM energy-loss parameter $\nu_{\mathrm{loss}}$ derived via the core-collapsed halo fraction.[^raw]
- `acc_dSIDM_updated.pdf` — additional figure in the raw source directory characterizing dSIDM models.[^raw]
- `current_constraints.pdf` — additional figure in the raw source directory summarizing current SIDM constraints.[^raw]
- `constraints_future1.pdf` — additional figure in the raw source directory showing projected sensitivities for future surveys.[^raw]

[^raw]: Adhikari, Susmita (2025). "Constraints on Dark Matter Self-interactions from Weak Lensing of Galaxies from the Dark Energy Survey around Clusters from the Atacama Cosmology Telescope Survey." 2025ApJ...983...50A.
