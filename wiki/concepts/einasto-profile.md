---
type: Concept
title: "Einasto Profile"
description: "A three-parameter nonsingular radial density profile used to model dark matter haloes, galactic structural components, and intracluster medium mass distributions."
tags: ["model", "halo-structure"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:30:51Z }
sources:
  - id: "brown-2020"
    resource: "../sources/brown-2020.md"
    title: "Connecting the structure of dark matter haloes to the primordial power spectrum"
    author: "human:brown-shaun-t"
    last_modified: 2020-01-01T00:00:00Z
  - id: "dhar-2021"
    resource: "../sources/dhar-2021.md"
    title: "High-accuracy analytical solutions for the projected mass (counts) and surface density (brightness) of Einasto profiles"
    author: "human:dhar-barun-k"
    last_modified: 2021-01-01T00:00:00Z
  - id: "diemer-2014"
    resource: "../sources/diemer-2014.md"
    title: "Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate"
    author: "human:diemer-benedikt"
    last_modified: 2014-01-01T00:00:00Z
  - id: "diemer-2022"
    resource: "../sources/diemer-2022.md"
    title: "A dynamics-based density profile for dark haloes - I. Algorithm and basic results"
    author: "human:diemer-benedikt"
    last_modified: 2022-01-01T00:00:00Z
  - id: "diemer-2025a"
    resource: "../sources/diemer-2025a.md"
    title: "A dynamics-based density profile for dark haloes - III. Parameter space"
    author: "human:diemer-benedikt"
    last_modified: 2025-01-01T00:00:00Z
  - id: "duffy-2008"
    resource: "../sources/duffy-2008.md"
    title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
    author: "human:duffy-alan-r"
    last_modified: 2008-01-01T00:00:00Z
  - id: "dutton-2014"
    resource: "../sources/dutton-2014.md"
    title: "Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles"
    author: "human:dutton-aaron-a"
    last_modified: 2014-01-01T00:00:00Z
  - id: "mirakhor-2018"
    resource: "../sources/mirakhor-2018.md"
    title: "Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile"
    author: "human:mirakhor-mohammad-s"
    last_modified: 2018-01-01T00:00:00Z
  - id: "retana-montenegro-2012"
    resource: "../sources/retana-montenegro-2012.md"
    title: "Analytical properties of Einasto dark matter haloes"
    author: "human:retana-montenegro-e"
    last_modified: 2012-01-01T00:00:00Z
---

# Einasto Profile

## Definition

The Einasto profile is a three-parameter, nonsingular spherically averaged radial density model used to describe cold dark matter (CDM) haloes in $N$-body simulations, as well as multiple structural components in galaxy surface brightness profiles and the gravitational potential of galaxy clusters.[^dhar-2021][^mirakhor-2018][^retana-montenegro-2012] Unlike two-parameter singular density laws such as the [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md), the Einasto profile includes an additional shape parameter—commonly written either as the exponent $\alpha$ or the Einasto index $n$—that allows the logarithmic density slope to vary continuously across halo mass and radius, outperforming singular two-parameter models over a wide mass range in $\Lambda$CDM simulations.[^dhar-2021][^mirakhor-2018][^retana-montenegro-2012]

## Mathematical Formulation

The three-parameter Einasto density profile is characterized by a scale radius $r_{-2}$, a normalization density, and a shape parameter $\alpha$ (or equivalently the Einasto index $n$), reducing to an exponential profile for $\alpha = 1$ and a Gaussian profile for $\alpha = 2$.[^dhar-2021][^mirakhor-2018][^retana-montenegro-2012]

- **3D Mass and Potential:** Integrating the spherical density profile yields closed-form expressions in terms of incomplete gamma functions for the 3D cumulative mass profile $M(r)$ (also denoted $M_{3D}(R)$ at radius $R$) and gravitational potential $\Psi(r)$, alongside an asymptotic expansion for the dimensionless half-mass parameter $d_n$.[^dhar-2021][^retana-montenegro-2012]
- **Exact Projected and Lensing Quantities:** Applying the Mellin integral transform to the Abel projection integral gives closed-form solutions for the projected surface mass density $\Sigma(x)$ (or $\Sigma(\xi)$), cumulative surface mass $M(x)$, deflection angle $\alpha(x)$, deflection potential $\psi(x)$, convergence $\kappa(x)$, mean convergence $\bar{\kappa}(x)$, shear $\gamma(x)$, and magnification $\mu(x)$ in terms of the Fox $H$ function; for integer and half-integer Einasto index $n$, these expressions reduce to Meijer $G$ functions (and elementary or exponential-integral functions for $n = 1/2$).[^retana-montenegro-2012]
- **Closed-Form Projected Approximation:** Decomposing the projected cylindrical mass $M_{2D}(R)$ into the enclosed 3D spherical mass $M_{3D}(R)$ plus an integral over spherical caps of base radius $R$ and area $A(r)$ for $r \ge R$, and applying Bonnet's second mean value theorem to a convergent power series expansion of the spherical-cap kernel, yields a 7-term closed-form approximation for $M_{2D}(R)$ (and by differentiation with respect to $R$, a self-consistent $\Sigma(R)$) across $0.05 \le \alpha \le 5.0$:
  - The approximation relies on incomplete gamma functions and constant, $\alpha$-independent parameters $(c_i, \zeta_i)$ fitted to the exact $\alpha = 2$ Gaussian surface density.[^dhar-2021]
- **Dynamics-Based Orbiting + Infalling Extension:** In dynamical halo modeling, the total halo density profile is modeled as the sum of an orbiting (one-halo) term—represented by an exponentially truncated Einasto profile (Model B)—and a power-law infalling overdensity term.[^diemer-2025a][^diemer-2022]
- **Polytropic Intracluster Medium (ICM) Extension:** Assuming spherical symmetry, hydrostatic equilibrium, and a polytropic equation of state ($n_e \propto T_e^n$) inside an Einasto dark matter halo yields closed-form expressions in terms of incomplete gamma functions for total gravitating mass, gravitational potential, electron temperature, electron number density, and electron pressure parameterized by five global parameters ($n_{e0}$, $T_{e0}$, $r_{-2}$, $\alpha$, $n$) plus three cool-core parameters ($\xi$, $r_{\mathrm{cool}}$, $a_{\mathrm{cool}}$) via a central cooling factor $\tau_{\mathrm{cool}}(r)$.[^mirakhor-2018]

## How It Works

In cosmological $N$-body simulations, spherically averaged halo density profiles are fitted with the Einasto form to measure structural parameters—including scale radius, concentration, and shape $\alpha$ (or index $n$)—across halo mass, redshift, overdensity definition ($M_{\rm vir}$, $M_{200}$, $M_{\rm mean}$), and dynamical state (full versus relaxed samples).[^dutton-2014][^duffy-2008] Because the shape parameter depends on halo mass and redshift, [Millennium](../entities/millennium.md) simulation fits show systematic trends in Einasto index from galaxy-sized haloes ($n \sim 5.88$) to cluster-sized haloes ($n \sim 4.35$) and the most massive haloes ($n \sim 3.33$).[^retana-montenegro-2012]

In the outer halo ($r \gtrsim 0.5\,R_{200\mathrm{m}}$), overlapping orbiting and first-infalling particle populations cause total density profiles of massive or rapidly accreting haloes to deviate from universal Einasto and [NFW](../concepts/nfw-profile.md) shapes, steepening sharply to logarithmic slopes of $-4$ and steeper near $R_{200\mathrm{m}}$.[^diemer-2022][^diemer-2014] Using pericentre-counting in [SPARTA](../entities/sparta.md) to separate particles that have passed at least one pericentre from infalling matter isolates the orbiting component, revealing its asymptotic truncation near the [Splashback Radius](../concepts/splashback-radius.md) ($R_{\rm sp,75\%}$) and motivating the truncated Einasto plus power-law infalling profile whose parameters link physically to halo formation time and mass accretion rate.[^diemer-2025a][^diemer-2022]

## Key Points

- **Superior Fit Across Mass Scales:** The three-parameter nonsingular Einasto profile captures the radial curvature of simulated CDM halo density profiles better than two-parameter singular models like the [NFW Profile](../concepts/nfw-profile.md) across wide mass ranges.[^dhar-2021][^retana-montenegro-2012]
- **Cosmology & Initial-Condition Sensitivity:** Halo concentrations derived from Einasto and NFW fits depend on cosmological parameters—dropping by $16$–$23\%$ at $z = 0$ between WMAP1 ($\sigma_8 = 0.9$) and WMAP5 ($\sigma_8 = 0.796$) due to later halo formation—and halo density profiles retain memory of the primordial power spectrum ($n_s$, $A_s$, $k_{\rm pivot}$) rather than being strictly universal.[^brown-2020][^duffy-2008]
- **Projection & Lensing Tractability:** While the Abel projection $\Sigma(R)$ and cylindrical mass $M_{2D}(R)$ lack elementary closed forms outside $\alpha = 1$ and $\alpha = 2$, exact Mellin-transform solutions (Fox $H$ and Meijer $G$ functions, plus series expansions) and 7-term incomplete-gamma approximations accurate over $0.05 \le \alpha \le 5.0$ enable analytical lensing and surface-brightness modeling in standard libraries such as **GNU Scientific Library (GSL)** (`entities/gsl`, candidate).[^dhar-2021][^retana-montenegro-2012]
- **Breakdown in Outer Haloes:** Universal Einasto profiles fail beyond $r \gtrsim 0.5\,R_{200\mathrm{m}}$ for high-peak-height ($\nu$) or rapidly accreting haloes unless extended with an outer steepening truncation and an infalling overdensity component.[^diemer-2025a][^diemer-2022][^diemer-2014]

## Measurement & Model Evolution

- **2025 (`diemer-2025a`):** Analyses the full parameter space of the dynamics-based density profile—combining an exponentially truncated Einasto orbiting term (Model B) with a power-law infalling term—across $14$ simulations in the **Erebos simulation suite** (`entities/erebos`, candidate) spanning [WMAP](../entities/wmap.md), [Planck](../entities/planck.md), and four self-similar ($n = -1, -1.5, -2, -2.5$) cosmologies, demonstrating non-degeneracy in stacked profiles and physical links to formation time and accretion rate.[^diemer-2025a]
- **2022 (`diemer-2022`):** Introduces particle pericentre counting in [SPARTA](../entities/sparta.md) out to $10\,R_{200\mathrm{m}}$, cleanly separating orbiting and infalling populations in phase space and exposing the true asymptotic truncation of the orbiting Einasto component near the [Splashback Radius](../concepts/splashback-radius.md).[^diemer-2022]
- **2021 (`dhar-2021`):** Derives a 7-term closed-form analytical approximation for $M_{2D}(R)$ and $\Sigma(R)$ across $0.05 \le \alpha \le 5.0$ in terms of incomplete gamma functions fitted via Levenberg--Marquardt non-linear least squares (see [Bayesian Inference](../concepts/bayesian-inference.md)), providing a fast standard-library alternative to the special-function Fox $H$ and Meijer $G$ solutions of [retana-montenegro-2012](../sources/retana-montenegro-2012.md).[^dhar-2021][^retana-montenegro-2012]
- **2020 (`brown-2020`):** Uses $200\,h^{-1}\,\mathrm{Mpc}$, $512^3$-particle collisionless $N$-body simulations run with [GADGET-3](../entities/gadget-3.md) and [SUBFIND](../entities/subfind.md) to show that dark matter halo density and pseudo-phase space density profiles retain memory of primordial initial conditions ($n_s$, $A_s$, $k_{\rm pivot}$) rather than obeying strict universality.[^brown-2020]
- **2018 (`mirakhor-2018`):** Incorporates the three-parameter Einasto dark matter profile into a hydrostatic-polytropic analytical ICM model and tests it against archival [Chandra X-ray Observatory](../entities/chandra.md) observations of seven regular galaxy clusters ($0.10 < z < 0.60$), achieving reduced $\chi_{\mathrm{tot}}^2$ values comparable to the 8-parameter Bulbul et al. (2010) model.[^mirakhor-2018]
- **2014 (`dutton-2014`):** Quantifies the evolution of Einasto and [NFW](../concepts/nfw-profile.md) structural parameters from $z = 5$ to $z = 0$ across $10^{10}$–$10^{15}\,h^{-1}{\rm M}_\odot$ ($92,903$ relaxed haloes with $N_{\rm vir}>500$ at $z=0$) using $17$ **PKDGRAV** (`entities/pkdgrav`, candidate) simulations in the [Planck](../entities/planck.md) DR1 cosmology ($\Omega_{\rm m}=0.3175$, $\sigma_8=0.8344$), updating earlier WMAP5 concentration calibrations from [duffy-2008](../sources/duffy-2008.md) *(cosmological parameter baseline superseded by [dutton-2014](../sources/dutton-2014.md))*.[^dutton-2014][^duffy-2008]
- **2014 (`diemer-2014`):** Shows across $0.1 < r / R_{\mathrm{vir}} < 9$ ($0 < z < 6$, $M_{\mathrm{vir}} > 1.7 \times 10^{10}\,h^{-1}\,M_\odot$) that halo density profiles deviate significantly from universal Einasto and NFW fits at $r \gtrsim 0.5\,R_{200\mathrm{m}}$ due to steepening near $R_{200\mathrm{m}}$ driven by peak height $\nu$ and mass accretion rate *(physically decomposed into truncated orbiting and infalling terms by [diemer-2022](../sources/diemer-2022.md) and [diemer-2025a](../sources/diemer-2025a.md))*.[^diemer-2014][^diemer-2022][^diemer-2025a]
- **2012 (`retana-montenegro-2012`):** Establishes closed-form analytical expressions for Einasto 3D mass and potential (incomplete gamma functions) and projected gravitational lensing properties (Fox $H$ and Meijer $G$ functions evaluated in **Mathematica** (`entities/mathematica`, candidate), plus series expansions) *(supplemented for general numerical evaluation across $0.05 \le \alpha \le 5.0$ by [dhar-2021](../sources/dhar-2021.md))*.[^retana-montenegro-2012][^dhar-2021]
- **2008 (`duffy-2008`):** Measures the [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) $c(M, z)$ for both Einasto and [NFW](../concepts/nfw-profile.md) fits across $10^{11}$–$10^{15}\,h^{-1}\mathrm{M}_\odot$ and $z = 0$–$2$ in WMAP5 using [Gadget2](../entities/gadget2.md) and [SUBFIND](../entities/subfind.md), finding $16$–$23\%$ lower $z=0$ concentrations than WMAP1 ([Millennium](../entities/millennium.md)) *(cosmological baseline superseded by [Planck](../entities/planck.md)-era fits in [dutton-2014](../sources/dutton-2014.md))*.[^duffy-2008][^dutton-2014]

## Applications

- **Gravitational Lensing & Galaxy Modeling:** Analytical expressions for $\Sigma(R)$, $M_{2D}(R)$, convergence $\kappa(x)$, shear $\gamma(x)$, and magnification $\mu(x)$ enable fast modeling of strong and weak gravitational lensing by dark matter haloes and multi-component galaxy surface brightness profiles.[^dhar-2021][^retana-montenegro-2012]
- **Cluster X-Ray & ICM Thermodynamics:** Using an Einasto dark matter potential within hydrostatic equilibrium models predicts radial electron density, temperature, and pressure profiles tested against [Chandra X-ray Observatory](../entities/chandra.md) cluster observations (reduced with [CIAO](../entities/ciao.md)), supporting gas mass fraction and Sunyaev--Zel'dovich cosmological studies alongside [XMM-Newton](../entities/xmm-newton.md) and [Planck](../entities/planck.md).[^mirakhor-2018]
- **Simulation Halo Calibration & Outer-Profile Modeling:** Cosmological $N$-body suites—including **Erebos** (`entities/erebos`, candidate), [Bolshoi](../entities/bolshoi.md), [Millennium](../entities/millennium.md), [MultiDark](../entities/multidark.md), **Aquarius** (`entities/aquarius`, candidate), and **PKDGRAV** (`entities/pkdgrav`, candidate) runs—use Einasto and truncated-Einasto fits implemented in toolkits such as [Colossus](../entities/colossus.md) and [SPARTA](../entities/sparta.md) to calibrate [Concentration-Mass Relations](../concepts/concentration-mass-relation.md), $\alpha(z)$ evolution, and dynamical halo boundaries.[^diemer-2025a][^diemer-2022][^dhar-2021][^dutton-2014]
- **Rotation-Curve Fitting:** Applied to HI rotation-curve modeling of spiral galaxies such as in the **THINGS** (`entities/things`, candidate) survey, as well as testing simulated $c$–$M$ relations against the **DiskMass Survey** (`entities/diskmass`, candidate).[^dutton-2014][^retana-montenegro-2012]

## Related Concepts

- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Two-parameter singular dark matter density profile routinely benchmarked against the three-parameter Einasto profile in simulations, lensing, and ICM modeling.[^dutton-2014][^retana-montenegro-2012][^mirakhor-2018]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Scaling of Einasto and NFW halo concentration with mass, redshift, and cosmology ($\sigma_8$, $\Omega_{\rm m}$).[^dutton-2014][^duffy-2008]
- [Splashback Radius](../concepts/splashback-radius.md) — Dynamical halo boundary ($R_{\rm sp,75\%}$) near which the orbiting truncated Einasto component drops off sharply.[^diemer-2025a][^diemer-2022]
- [Halo Model](../concepts/halo-model.md) — Framework connecting the orbiting one-halo term and outer infalling density profiles across halo mass and accretion rate.[^diemer-2025a][^diemer-2022][^diemer-2014]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Projected lensing observable directly tied to analytical $\Sigma(R)$ and shear $\gamma(x)$ formulations of Einasto haloes.[^dhar-2021][^retana-montenegro-2012]

## Source History

- [diemer-2025a](../sources/diemer-2025a.md) — Analyses the parameter space of the truncated Einasto orbiting plus power-law infalling density profile across 14 Erebos $N$-body simulations.[^diemer-2025a]
- [diemer-2022](../sources/diemer-2022.md) — Introduces pericentre counting in [SPARTA](../entities/sparta.md) to dynamically separate orbiting and infalling halo components out to $10\,R_{200\mathrm{m}}$.[^diemer-2022]
- [dhar-2021](../sources/dhar-2021.md) — Derives 7-term incomplete-gamma analytical approximations for $M_{2D}(R)$ and $\Sigma(R)$ of Einasto profiles over $0.05 \le \alpha \le 5.0$.[^dhar-2021]
- [brown-2020](../sources/brown-2020.md) — Demonstrates that simulated dark matter halo density and pseudo-phase space density profiles retain memory of the primordial power spectrum.[^brown-2020]
- [mirakhor-2018](../sources/mirakhor-2018.md) — Builds a closed-form hydrostatic-polytropic ICM model using an Einasto dark matter profile and tests it on seven [Chandra](../entities/chandra.md) clusters.[^mirakhor-2018]
- [diemer-2014](../sources/diemer-2014.md) — Shows that outer halo profiles steepen sharply near $R_{200\mathrm{m}}$ with peak height and accretion rate, deviating from universal NFW and Einasto fits beyond $0.5\,R_{200\mathrm{m}}$.[^diemer-2014]
- [dutton-2014](../sources/dutton-2014.md) — Quantifies the $z = 5$ to $z = 0$ evolution of Einasto and NFW structural parameters across $10^{10}$–$10^{15}\,h^{-1}{\rm M}_\odot$ in the [Planck](../entities/planck.md) cosmology.[^dutton-2014]
- [retana-montenegro-2012](../sources/retana-montenegro-2012.md) — Derives closed-form analytical expressions for Einasto 3D properties (incomplete gamma functions) and projected lensing quantities (Fox $H$ and Meijer $G$ functions).[^retana-montenegro-2012]
- [duffy-2008](../sources/duffy-2008.md) — Measures Einasto and NFW concentration-mass-redshift relations in WMAP5 simulations, showing $16$–$23\%$ lower $z=0$ concentrations than WMAP1.[^duffy-2008]

[^brown-2020]: Connecting the structure of dark matter haloes to the primordial power spectrum. human:brown-shaun-t. 2020.
[^dhar-2021]: High-accuracy analytical solutions for the projected mass (counts) and surface density (brightness) of Einasto profiles. human:dhar-barun-k. 2021.
[^diemer-2014]: Dependence of the Outer Density Profiles of Halos on Their Mass Accretion Rate. human:diemer-benedikt. 2014.
[^diemer-2022]: A dynamics-based density profile for dark haloes - I. Algorithm and basic results. human:diemer-benedikt. 2022.
[^diemer-2025a]: A dynamics-based density profile for dark haloes - III. Parameter space. human:diemer-benedikt. 2025.
[^duffy-2008]: Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology. human:duffy-alan-r. 2008.
[^dutton-2014]: Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles. human:dutton-aaron-a. 2014.
[^mirakhor-2018]: Properties of the Intracluster Medium Assuming an Einasto Dark Matter Profile. human:mirakhor-mohammad-s. 2018.
[^retana-montenegro-2012]: Analytical properties of Einasto dark matter haloes. human:retana-montenegro-e. 2012.
