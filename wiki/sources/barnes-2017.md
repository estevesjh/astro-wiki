---
type: Source
title: "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies"
description: "Introduces the Cluster-EAGLE (C-EAGLE) suite of 30 cosmological hydrodynamical zoom simulations of galaxy clusters (10^14 < M_200/M_sun < 10^15.4) using the EAGLE AGNdT9 galaxy formation model and evaluates their low-redshift global stellar, black hole, X-ray, and SZ properties against observations."
tags: ["galaxy-clusters", "hydrodynamical-simulations", "baryonic-feedback"]
aliases: ["2017MNRAS.471.1088B", "1703.10907"]
bibcode: "2017MNRAS.471.1088B"
arxiv: "1703.10907"
doi: "10.1093/mnras/stx1647"
year: 2017
first_author: "Barnes, David J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:05:19Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.471.1088B"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.471.1088B"
    title: "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies"
    author: "human:barnes"
    last_modified: "2017-01-01T00:00:00Z"
---

# Barnes (2017): The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies

## Summary
The Cluster-EAGLE (`C-EAGLE`) project presents cosmological hydrodynamical zoom simulations of $30$ galaxy clusters evenly spaced across $10^{14} < M_{200}/\mathrm{M}_{\odot} < 10^{15.4}$, selected from a $3.2\,\mathrm{Gpc}$ cubic periodic parent volume in a *Planck* 2013 $\Lambda\mathrm{CDM}$ cosmology and incorporating the *Hydrangea* sample ($24$ of the $30$ clusters) whose high-resolution regions extend to $10\,r_{200}$ (at least $5\,r_{200}$ for the full sample).[^raw] Rather than recalibrating subgrid physics on cluster scales, the simulations apply the [EAGLE simulations](../entities/eagle.md) AGNdT9 galaxy formation model—originally calibrated to the field galaxy stellar mass function, galaxy size–mass relation, and black hole mass–stellar mass relation—at the same mass and spatial resolution as the largest periodic EAGLE volume (`Ref-L100N1504`).[^raw]

To enable a fair comparison with observations, global X-ray and Sunyaev–Zel'dovich (SZ) properties are computed using mock observational techniques, quantifying the bias and scatter introduced by hydrostatic mass estimation relative to true masses.[^raw] The simulated clusters match observed stellar mass fractions, black hole–stellar mass scaling, global spectroscopic temperatures, soft-band X-ray luminosities, $Y_{\mathrm{SZ}}$–mass scaling, and ICM iron abundance profiles.[^raw] However, the clusters are overly gas rich by $\approx 30\%$ and exhibit hotter, lower-density cores with larger-than-observed entropy cores and no cool-core clusters, indicating that the EAGLE AGN feedback prescription is insufficiently energetic in high-redshift cluster progenitors and overly smooth/continuous in formed cluster cores.[^raw]

## Key Claims & Measurements
- **Sample and resolution:** $30$ clusters evenly sampled across $10$ log-mass bins in $14.0 \le \log_{10}(M_{200}/\mathrm{M}_{\odot}) \le 15.4$ from a $3.2\,\mathrm{Gpc}$ parent box containing $185{,}150$ haloes with $M_{200} > 10^{14}\,\mathrm{M}_{\odot}$ and $1{,}701$ haloes with $M_{200} > 10^{15}\,\mathrm{M}_{\odot}$ at $z=0$.[^raw] Dark matter particle mass is $m_{\mathrm{DM}} = 9.7 \times 10^{6}\,\mathrm{M}_{\odot}$, initial gas particle mass is $m_{\mathrm{gas}} = 1.81 \times 10^{6}\,\mathrm{M}_{\odot}$ ($1.8 \times 10^{6}\,\mathrm{M}_{\odot}$), and gravitational softening is $2.66\,\mathrm{kpc}$ comoving ($z > 2.8$) and $0.70\,\mathrm{kpc}$ physical ($z < 2.8$).[^raw]
- **Cosmological parameters:** Flat $\Lambda\mathrm{CDM}$ (*Planck* 2013 + BAO + WMAP polarization + high-$\ell$): $\Omega_{\mathrm{b}} = 0.04825$, $\Omega_{\mathrm{m}} = 0.307$, $\Omega_{\Lambda} = 0.693$, $h = 0.6777$, $\sigma_8 = 0.8288$, $n_{\mathrm{s}} = 0.9611$, and $Y = 0.248$.[^raw]
- **Hydrostatic mass bias:** Estimating cluster masses from mock X-ray observations rather than true masses yields a hydrostatic bias of $15\text{--}20\%$; restricting to relaxed clusters gives a similar bias while substantially reducing scatter.[^raw]
- **Stellar and black hole content:** The clusters follow a flat stellar fraction–total mass relation and match the trend, normalization, and scatter of the observed black hole mass–stellar mass relation, though BCGs are too massive and clusters host a population of orphan supermassive black holes from galaxy mergers (several residing inside BCGs).[^raw]
- **Gas fractions:** The gas fraction–total mass relation reproduces the observed slope but is normalized too high by $\approx 30\%$, with all EAGLE AGN calibrations yielding similar cluster-scale results.[^raw]
- **Global X-ray, SZ, and metallicity scaling:** Global spectroscopic temperature ($T_{\mathrm{X}}$), soft-band X-ray luminosity, $Y_{\mathrm{SZ}}$–mass, and ICM metallicity and radial iron abundance profiles agree well with observations, while $Y_{\mathrm{X}}$–mass has a marginally high normalization due to elevated gas fractions.[^raw]
- **Thermodynamic core structure:** Median hot gas profiles show uniformly hotter, less dense cores and larger-than-observed entropy cores with zero cool-core clusters, whereas the median pressure profile agrees reasonably well with observations—demonstrating that discrepancies are primarily thermodynamic rather than dynamical.[^raw]

## Key Equations & Formalism
- **Metallicity-dependent star formation density threshold:**
  $$n_{\mathrm{H}}(Z) = 10^{-1}\,\mathrm{cm}^{-3}\left(\frac{Z}{0.002}\right)^{-0.64}$$
  where $n_{\mathrm{H}}$ is the hydrogen number density threshold and $Z$ is the gas metallicity; gas above this threshold follows a pressure-law equation of state $P_{\mathrm{eos}} \propto \rho_{\mathrm{g}}^{4/3}$ normalized to $T_{\mathrm{eos}} = 8 \times 10^{3}\,\mathrm{K}$ at $n_{\mathrm{H}} = 10^{-1}\,\mathrm{cm}^{-3}$.[^raw]
- **Supermassive black hole accretion rate:**
  $$\dot{m}_{\mathrm{accr}} = \dot{m}_{\mathrm{Bondi}} \times \min\left(C_{\mathrm{visc}}^{-1}(c_{\mathrm{s}}/V_{\phi})^{3},\, 1\right)$$
  where $\dot{m}_{\mathrm{Bondi}}$ is the spherically symmetric Bondi–Hoyle accretion rate, $c_{\mathrm{s}}$ is the gas sound speed, $V_{\phi}$ is the gas rotation speed around the black hole, and $C_{\mathrm{visc}}$ parameterizes the effective viscosity of the subgrid accretion disc ($C_{\mathrm{visc}} = 2\pi \times 10^2$ in AGNdT9 vs. $2\pi$ in REF).[^raw]
- **Black hole mass growth rate:**
  $$\dot{m}_{\mathrm{BH}} = (1 - \epsilon_{\mathrm{r}})\dot{m}_{\mathrm{accr}}$$
  where $\epsilon_{\mathrm{r}} = 0.1$ is the radiative efficiency.[^raw]
- **Stochastic thermal AGN feedback heating probability:**
  $$P = \frac{E_{\mathrm{BH}}}{\Delta\epsilon_{\mathrm{AGN}} N_{\mathrm{ngb}} \langle m_{\mathrm{gas}} \rangle}$$
  where $E_{\mathrm{BH}}$ is the black hole energy reservoir, $\Delta\epsilon_{\mathrm{AGN}}$ is the specific energy required to heat a gas particle by $\Delta T$ ($\Delta T = 10^{9}\,\mathrm{K}$ in AGNdT9 vs. $10^{8.5}\,\mathrm{K}$ in REF), $N_{\mathrm{ngb}}$ is the number of gas neighbours, and $\langle m_{\mathrm{gas}} \rangle$ is their mean mass.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Mass enclosed within $r_{200}$ at mean density $200\,\rho_{\mathrm{crit}}$ | $\mathrm{M}_{\odot}$ |
| $r_{200}$ | Virial-scale radius enclosing $200\,\rho_{\mathrm{crit}}$ | $\mathrm{Mpc}$ or $\mathrm{kpc}$ |
| $m_{\mathrm{DM}}, m_{\mathrm{gas}}$ | Dark matter and initial gas particle masses | $\mathrm{M}_{\odot}$ (no $h^{-1}$) |
| $\epsilon$ | Physical gravitational softening length ($z < 2.8$) | $\mathrm{kpc}$ ($0.70\,\mathrm{kpc}$) |
| $n_{\mathrm{H}}(Z)$ | Metallicity-dependent star formation density threshold | $\mathrm{cm}^{-3}$ |
| $\dot{m}_{\mathrm{accr}}, \dot{m}_{\mathrm{Bondi}}$ | Subgrid BH gas accretion rate and Bondi–Hoyle rate | $\mathrm{M}_{\odot}\,\mathrm{yr}^{-1}$ |
| $C_{\mathrm{visc}}$ | Subgrid accretion disc viscosity parameter | dimensionless ($2\pi\times 10^2$ for AGNdT9) |
| $\epsilon_{\mathrm{r}}, \epsilon_{\mathrm{f}}$ | BH radiative efficiency ($0.1$) and feedback coupling fraction ($0.15$) | dimensionless |
| $\Delta T$ | AGN stochastic heating temperature increment | $\mathrm{K}$ ($10^{9}\,\mathrm{K}$ for AGNdT9) |
| $E_{\mathrm{BH}}$ | Black hole feedback energy reservoir | $\mathrm{erg}$ |
| $T_{\mathrm{X}}, Y_{\mathrm{X}}, Y_{\mathrm{SZ}}$ | X-ray spectroscopic temperature, X-ray $Y_{\mathrm{X}}$, and SZ Compton parameter | $\mathrm{keV}$, $\mathrm{M}_{\odot}\,\mathrm{keV}$, $\mathrm{Mpc}^2$ |

## Data, Mocks & Tools Used
- **C-EAGLE simulations** (`entities/c-eagle`, candidate) — Suite of $30$ zoom simulations of galaxy clusters ($10^{14} < M_{200}/\mathrm{M}_{\odot} < 10^{15.4}$) introduced and analyzed in this work.[^raw]
- **Hydrangea simulations** (`entities/hydrangea`, candidate) — Subset of $24$ C-EAGLE clusters with high-resolution zoom regions extending to $10\,r_{200}$.[^raw]
- [EAGLE simulations](../entities/eagle.md) — Underlying galaxy formation subgrid physics (AGNdT9 calibration) and periodic reference volumes (`Ref-L100N1504`).[^raw]
- **P-Gadget-3** (`entities/p-gadget-3`, candidate) — Heavily modified Tree-PM SPH $N$-body/hydrodynamics code used to run the simulations.[^raw]
- **ANARCHY** (`entities/anarchy`, candidate) — Pressure-entropy SPH hydrodynamics implementation with artificial viscosity/conductivity switches and Wendland $C^2$ kernel ($58$ neighbours).[^raw]
- **CLOUDY** (`entities/cloudy`, candidate) — Version 07.02 photoionization code used to tabulate element-by-element radiative cooling rates for $11$ elements.[^raw]
- **Panphasia** (`entities/panphasia`, candidate) — Multi-scale Gaussian white noise field used to generate second-order Lagrangian perturbation theory zoom initial conditions at $z = 127$.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of the *Planck* 2013 cosmological parameters used for the parent box and zoom runs.[^raw]
- [WMAP](../entities/wmap.md) — Polarization constraints combined with *Planck* 2013, BAO, and high-$\ell$ data for the assumed cosmology.[^raw]

## Entities Mentioned
- **C-EAGLE simulations** (`entities/c-eagle`, candidate) — Primary simulation suite introduced in this paper.[^raw]
- **Hydrangea simulations** (`entities/hydrangea`, candidate) — Companion $10\,r_{200}$ zoom sample of $24$ clusters.[^raw]
- [EAGLE simulations](../entities/eagle.md) — Reference galaxy formation model (AGNdT9 and REF calibrations).[^raw]
- [OWLS](../entities/owls.md) — Predecessor simulation suite upon which EAGLE's subgrid physics and BH coupling ($\epsilon_{\mathrm{f}}=0.15$) are based.[^raw]
- **cosmo-OWLS** (`entities/cosmo-owls`, candidate) — Prior lower-resolution cluster simulation suite compared against C-EAGLE.[^raw]
- **GIMIC** (`entities/gimic`, candidate) — Prior zoom simulation project using related subgrid physics.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Baseline 2013 $\Lambda\mathrm{CDM}$ cosmology.[^raw]
- [WMAP](../entities/wmap.md) — Polarization dataset included in the cosmological parameter set.[^raw]
- **P-Gadget-3** (`entities/p-gadget-3`, candidate) — Simulation code base.[^raw]
- **ANARCHY** (`entities/anarchy`, candidate) — Hydrodynamics solver.[^raw]
- **CLOUDY** (`entities/cloudy`, candidate) — Cooling table generator.[^raw]
- **Panphasia** (`entities/panphasia`, candidate) — Initial-condition white noise field.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Evaluates stellar and stochastic thermal AGN feedback (AGNdT9 vs. REF) on cluster gas fractions, entropy cores, and high-redshift gas expulsion.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Quantifies a $15\text{--}20\%$ hydrostatic mass bias from mock X-ray observations relative to true masses, with reduced scatter for relaxed clusters.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Compares global X-ray ($T_{\mathrm{X}}$, $L_{\mathrm{X}}$, $Y_{\mathrm{X}}$) and SZ ($Y_{\mathrm{SZ}}$) mass-observable scaling relations against observations.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Finds BCGs are overly massive and host orphan supermassive black holes from mergers.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Used as a primary calibration target for EAGLE on field scales, extended to cluster environments via C-EAGLE and *Hydrangea*.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivates cluster mass estimation systematics and baryonic physics modelling for cosmological inference.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Explains why uniform log-mass binning is used to avoid biasing the sample toward low-mass clusters.[^raw]

## Limitations & Caveats
- **Excessive gas fractions:** Simulated clusters are $\approx 30\%$ too gas rich compared to observations, indicating that AGN feedback does not inject enough energy into high-redshift ($z \approx 2\text{--}4$) cluster progenitors with deeper potential wells.[^raw]
- **Absence of cool cores:** Higher mass resolution ($100\text{--}500\times$ finer than prior cluster studies) lowers the energy threshold per AGN heating event, making feedback smoother and less episodic so that energy is continually injected into formed cores, producing overly hot, low-density, large-entropy cores and no cool-core clusters.[^raw]
- **Numerical energy conservation constraint:** The pressure-entropy SPH formalism fails to conserve energy if too many particles are heated simultaneously in a single time step, limiting increases to the AGN heating threshold; feedback is also distributed isotropically rather than in collimated jets.[^raw]
- **Overly massive BCGs and orphan BHs:** BCGs are more massive than observed, and the simulations produce a population of orphan supermassive black holes resulting from galaxy mergers.[^raw]

## Key Figures
- `Mass_bias.pdf` — Hydrostatic mass bias ($15\text{--}20\%$) between mock X-ray estimated masses and true masses for the full and relaxed cluster samples.[^raw]
- `Mstar_Mass_spec.pdf` — Stellar mass fraction versus total mass relation showing a flat trend in agreement with observations.[^raw]
- `BHmass-Mstar.pdf` — Black hole mass versus stellar mass relation matching observed trend, normalization, and scatter.[^raw]
- `BHmass-Radius.pdf` — Black hole mass radial distribution across the simulated clusters.[^raw]
- `Mgas_Mass_spec.pdf` — Gas fraction versus total spectroscopic mass relation showing $\approx 30\%$ higher normalization than observed.[^raw]
- `Mgas_Mass_true.pdf` — Gas fraction versus true total mass relation.[^raw]
- `Tx_Mass_spec.pdf` — Global spectroscopic X-ray temperature versus mass scaling relation.[^raw]
- `Lx-sft_Mass_spec.pdf` — Soft-band X-ray luminosity versus mass scaling relation.[^raw]
- `Ysz_Mass_spec.pdf` — Sunyaev–Zel'dovich $Y_{\mathrm{SZ}}$–mass scaling relation.[^raw]
- `Density_profile_spec.pdf` — Median hot gas density profile showing less dense cores than observed.[^raw]
- `Temperature_profile_spec.pdf` — Median hot gas temperature profile showing hotter cores than observed.[^raw]
- `Entropy_profile_spec.pdf` — Median entropy profile demonstrating larger-than-observed entropy cores and lack of cool cores.[^raw]
- `Pressure_profile_spec.pdf` — Median pressure profile in reasonable agreement with observations.[^raw]
- `Metallicity_profile_spec.pdf` — Median emission-weighted iron abundance profile at $z=0.1$ for the full and relaxed C-EAGLE samples compared with Leccardi & Molendi (2008) and Matsushita (2011).[^raw]
- `CE5-Gas+Xrays.png` — Visualization of gas and X-ray emission in cluster CE5.[^raw]

[^raw]: Barnes, David J. (2017). "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies." 2017MNRAS.471.1088B.
