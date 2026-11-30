---
type: Concept
title: "Concentration-Mass Relation"
description: "The scaling relation connecting a dark matter halo's internal density concentration to its spherical overdensity mass, redshift, and cosmological initial conditions."
tags: ["scaling-relation", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:26:08Z }
sources:
  - id: "brown-2020"
    resource: "../sources/brown-2020.md"
    title: "Connecting the structure of dark matter haloes to the primordial power spectrum"
    author: "human:brown-shaun-t"
    last_modified: 2020-01-01T00:00:00Z
  - id: "child-2018"
    resource: "../sources/child-2018.md"
    title: "Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe"
    author: "human:child-hillary-l"
    last_modified: 2018-01-01T00:00:00Z
  - id: "diemer-2013a"
    resource: "../sources/diemer-2013a.md"
    title: "The Pseudo-evolution of Halo Mass"
    author: "human:diemer-benedikt"
    last_modified: 2013-01-01T00:00:00Z
  - id: "diemer-2019a"
    resource: "../sources/diemer-2019a.md"
    title: "An Accurate Physical Model for Halo Concentrations"
    author: "human:diemer-benedikt"
    last_modified: 2019-01-01T00:00:00Z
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
  - id: "mead-2015"
    resource: "../sources/mead-2015.md"
    title: "An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models"
    author: "human:mead-a-j"
    last_modified: 2015-01-01T00:00:00Z
  - id: "meneghetti-2014"
    resource: "../sources/meneghetti-2014.md"
    title: "The MUSIC of CLASH: predictions on the concentration-mass relation"
    author: "human:m-meneghetti"
    last_modified: 2014-01-01T00:00:00Z
  - id: "schrabback-2018"
    resource: "../sources/schrabback-2018.md"
    title: "Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey"
    author: "human:schrabback-t"
    last_modified: 2018-01-01T00:00:00Z
---

# Concentration-Mass Relation

## Definition

The **concentration-mass ($c$–$M$) relation** characterizes how the internal density concentration of a dark matter halo depends on its spherical overdensity mass $M_\Delta$ (such as $M_{\rm vir}$, $M_{200\rm c}$, or $M_{200\bar{\rho}}$) and redshift $z$.[^duffy-2008][^diemer-2013a][^dutton-2014] Halo concentrations are measured by fitting spherically averaged or projected density profiles with **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate), generalized NFW (gNFW), or **Einasto Profile** (`concepts/einasto-profile`, candidate) models, via radial mass distribution $dM/dr$ or accumulated mass methods, via profile-independent peak-finding, or from $V_{\max}/V_{200}$.[^dutton-2014][^meneghetti-2014][^child-2018] Across $\Lambda$CDM cosmologies, the $c$–$M$ relation reflects both the assembly epoch of haloes set by the linear matter power spectrum and apparent boundary growth driven by an evolving cosmological reference density.[^duffy-2008][^diemer-2013a][^diemer-2019a][^brown-2020]

## Mathematical Formulation

- **Power-law $c(M, z)$ parameterization:** Over intermediate mass and redshift ranges ($10^{11}\text{–}10^{15}\,h^{-1}\mathrm{M}_\odot$, $z = 0\text{–}2$), the median relation has historically been parameterized as a decreasing power law in both mass $M$ and redshift $z$ across $M_{\rm vir}$, $M_{200}$, and $M_{\rm mean}$ definitions.[^duffy-2008]
- **Scaled mass $c$–$M/M_\star$ relation:** Expressing halo mass relative to the nonlinear collapse mass scale $M_\star(z)$ yields a non-power-law $c$–$M/M_\star$ relation across eight decades in $M/M_\star$ and $0 \le z \le 4$, transitioning from an approximate power law below a threshold mass $M_T \simeq 500\text{–}1000\,M_\star$ to a constant concentration floor $c_0 \sim 3$ at higher masses.[^child-2018]
- **Universal physical parameterization:** The Diemer & Joyce (2019) six-parameter semianalytical model formulates $c_{200\rm c}$ in terms of three physical quantities: peak height $\nu$, the effective power-spectrum slope $n_{\rm eff}$ defined from the logarithmic slope of $\sigma(R)$ (or $\sigma(M)$) rather than $P(k)$, and the effective linear growth exponent $\alpha_{\rm eff}$ measuring deviations from an Einstein–de Sitter (EdS) expansion history.[^diemer-2019a]
- **Pseudo-evolution mass decomposition:** Defining spherical overdensity boundaries $R_\Delta(z)$ at overdensity $\Delta(z)$ relative to a reference density $\rho_{\rm ref}(z)$ (critical density $\rho_c(z)$ or mean matter density $\bar{\rho}(z)$) splits total halo mass evolution into physical accretion $\Delta M_{\rm phys}$ and definition-driven pseudo-evolution $\Delta M_{\rm pseudo}$.[^diemer-2013a]
- **Halo-structure feedback parameters:** In optimized [Halo Model](../concepts/halo-model.md) treatments of non-linear matter power spectra, changes to halo internal structure from [Baryonic Feedback](../concepts/baryonic-feedback.md) are parameterized with two redshift-independent parameters ($A$ and $\eta_0$).[^mead-2015]

## How It Works

Halo concentration is closely tied to halo formation time: haloes that collapse earlier—when the background density of the universe is higher—are more centrally concentrated than haloes of the same mass forming later.[^duffy-2008][^brown-2020] Consequently, cosmological parameters and primordial initial conditions directly regulate the normalization of the $c$–$M$ relation: lowering $\sigma_8$ delays halo collapse and lowers concentrations, while raising $\Omega_{\rm m}$, $\sigma_8$, or the primordial fluctuation amplitude $A_s$ shifts formation earlier and increases concentration.[^duffy-2008][^dutton-2014][^brown-2020]

At low masses and low peak heights ($\nu \lesssim 1.4$), the redshift evolution of the $c$–$M$ relation is dominated not by physical growth of the inner density profile $\rho(r)$, but by *pseudo-evolution* of the outer spherical overdensity boundary $R_\Delta(z)$ as $\rho_{\rm ref}(z)$ decreases with cosmic time.[^diemer-2013a][^diemer-2019a] Because real cluster-scale haloes are often un-relaxed or triaxial, 2D projected lensing concentrations and fitted profile shapes also depend on dynamical state, line-of-sight alignment, and whether NFW, gNFW, or **Einasto Profile** (`concepts/einasto-profile`, candidate) forms are assumed.[^meneghetti-2014][^child-2018]

## Key Points

- **Cosmology sensitivity:** Moving from [WMAP](../entities/wmap.md) year 1 ($\sigma_8 = 0.9$) to WMAP5 ($\sigma_8 = 0.796$) reduces $z=0$ halo concentrations by $23\%$ at $10^{11}\,h^{-1}\mathrm{M}_\odot$ and $16\%$ at $10^{14}\,h^{-1}\mathrm{M}_\odot$, whereas adopting [Planck Collaboration](../entities/planck.md) DR1 parameters ($\Omega_{\rm m}=0.3175$, $\sigma_8=0.8344$) raises the $z=0$ normalization by $\sim 20\%$ relative to WMAP5 (with only $3.5\%$ uncertainty from propagating Planck parameter errors at Milky Way masses).[^duffy-2008][^dutton-2014]
- **Memory of primordial initial conditions:** Varying the primordial spectral index $n_s$, amplitude $A_s$, and pivot scale $k_{\rm pivot}$ at fixed expansion history alters halo concentrations and formation times, and sufficiently large initial amplitudes produce outer density slopes steeper than $\gamma = -3$ that deviate strongly from NFW.[^brown-2020]
- **High-mass flattening:** Rather than following an unbroken power law, $c(M/M_\star)$ flattens above $M_T \simeq 500\text{–}1000\,M_\star$ toward an asymptotic floor of $c_0 \sim 3$.[^child-2018]
- **Profile choice:** Across both individual relaxed haloes and stacked simulation profiles, the three-parameter **Einasto Profile** (`concepts/einasto-profile`, candidate) provides a better overall fit than the two-parameter **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate), particularly for un-relaxed clusters and non-standard primordial spectra, though NFW and Einasto agree well at cluster scales and low redshift.[^dutton-2014][^meneghetti-2014][^child-2018][^brown-2020]
- **Pseudo-evolution dominance at low mass:** Between $z = 1$ and $z = 0$ in Bolshoi, pseudo-evolution of $R_\Delta(z)$ accounts for nearly all apparent SO mass growth for $M_{200\bar{\rho}} \lesssim 10^{12}\,h^{-1}\,M_\odot$ (with only $\sim 10\%$ physical profile growth), driving nearly all low-mass evolution of the $c$–$M$ relation.[^diemer-2013a]
- **Selection and orientation bias in clusters:** Selecting simulated cluster haloes to match the X-ray morphological regularity of CLASH yields a $\sim 70\%$ relaxed sample that still retains line-of-sight aligned un-relaxed systems, biasing the mean 2D concentration high by $\sim 11 \pm 3\%$ relative to the full cluster sample.[^meneghetti-2014]

## Measurement & Model Evolution

- **2020:** Collisionless $N$-body suites varying $n_s$, $A_s$, and $k_{\rm pivot}$ at fixed WMAP 9-yr expansion history demonstrate that halo concentrations retain memory of the primordial power spectrum and that high initial amplitudes yield outer slopes steeper than $\gamma = -3$, breaking NFW universality while remaining well described by Einasto profiles.[^brown-2020]
- **2019:** Six-parameter semianalytical model for mean and median $c_{200\rm c}(\nu, n_{\rm eff}, \alpha_{\rm eff})$ combines analytical pseudo-evolution at $\nu \lesssim 1.4$ with a $\sigma(R)$-based $n_{\rm eff}$ and linear growth exponent $\alpha_{\rm eff}$; calibrated on 14 dissipationless simulations (*WMAP7*/*Bolshoi*, *Planck*, and scale-free $n = -1.0, -1.5, -2.0, -2.5$), it achieves $\le 5\%$ accuracy (and $\sim 15\%$ against MultiDark) with one fewer free parameter than Diemer & Kravtsov (2015), and is implemented in [Colossus](../entities/colossus.md).[^diemer-2019a]
- **2018:** Stacked and individual profile measurements in the Q Continuum and Outer Rim simulations (WMAP-7, $0 \le z \le 4$, $M_{200c} \ge 2 \times 10^{11}\,M_\odot$) establish a non-power-law $c$–$M/M_\star$ relation across eight decades in $M/M_\star$ with a transition at $M_T \simeq 500\text{–}1000\,M_\star$ to a floor $c_0 \sim 3$, confirming Einasto superiority overall while finding NFW and Einasto agree with cluster-scale low-$z$ weak lensing.[^child-2018]
- **2018:** [Hubble Space Telescope (HST)](../entities/hst.md)/ACS weak-lensing analysis of 13 high-$z$ ($z_\mathrm{median} = 0.88$) [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters calibrates mass-modelling biases from the $c$–$M$ relation and [Miscentering](../concepts/miscentering.md) using simulations, within a $\sim 9\%$ total high-$z$ mass-scale systematic uncertainty.[^schrabback-2018]
- **2015:** Optimized [Halo Model](../concepts/halo-model.md) calibrated to Coyote Universe and [OWLS](../entities/owls.md) hydrodynamical simulations models baryonic modifications to halo internal structure via two redshift-independent parameters ($A$ and $\eta_0$), reproducing matter power spectra to $\sim 5\%$ for $k \le 10\,\mathrm{Mpc}^{-1}$ and $z \le 1$.[^mead-2015]
- **2014:** **PKDGRAV** (`entities/pkdgrav`, candidate) simulations in the [Planck Collaboration](../entities/planck.md) DR1 cosmology ($10^{10}$–$10^{15}\,h^{-1}\mathrm{M}_\odot$, $0 \le z \le 5$, 92,903 haloes at $z=0$) find a $\sim 20\%$ higher $z=0$ normalization than WMAP5 and provide NFW and Einasto fitting formulae agreeing with low-$z$ spiral galaxy and cluster observations *(superseded by [diemer-2019a](../sources/diemer-2019a.md) for general cosmologies and [child-2018](../sources/child-2018.md) for the high-mass floor)*.[^dutton-2014]
- **2014:** Non-radiative `MUSIC-2` simulations of 1419 cluster halos ($M_{\mathrm{vir}} > 2 \times 10^{14}\,h^{-1}\,M_\odot$, $z = 0.250\text{–}0.667$) with synthetic [Chandra X-ray Observatory](../entities/chandra.md) imaging predict an expected CLASH NFW concentration range of $[3$–$6]$, a $\sim 11 \pm 3\%$ positive 2D orientation/projection bias, and superior gNFW/Einasto fits for un-relaxed systems.[^meneghetti-2014]
- **2013:** Bolshoi analysis ($z = 1$ to $z = 0$) and static NFW modeling isolate pseudo-evolution of $R_\Delta(z)$, showing that low-mass $c$–$M$ evolution is almost entirely driven by reference-density boundary evolution *(later incorporated analytically into the $\nu \lesssim 1.4$ model of [diemer-2019a](../sources/diemer-2019a.md))*.[^diemer-2013a]
- **2008:** **Gadget2** (`entities/gadget2`, candidate) $N$-body simulations in the [WMAP](../entities/wmap.md) year 5 cosmology ($10^{11}$–$10^{15}\,h^{-1}\mathrm{M}_\odot$, $z = 0\text{–}2$) calibrate power-law $c(M, z)$ fits and semi-empirical NFW/ENS prescriptions, finding $16\text{–}23\%$ lower $z=0$ concentrations than WMAP1 (**Millennium Simulation** (`entities/millennium`, candidate)) and tension with $z \simeq 0.1$ X-ray group/cluster NFW concentrations *(superseded by [dutton-2014](../sources/dutton-2014.md), [child-2018](../sources/child-2018.md), and [diemer-2019a](../sources/diemer-2019a.md))*.[^duffy-2008]

## Applications

- **Cluster weak-lensing mass calibration:** Accurate $c$–$M$ priors and simulation-based bias calibrations are required when fitting [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) or shear profiles of high-redshift and X-ray/SZ-selected clusters to constrain scaling relations and [Cluster Cosmology](../concepts/cluster-cosmology.md).[^meneghetti-2014][^schrabback-2018][^child-2018]
- **Non-linear matter power spectra and cosmic shear:** [Halo Model](../concepts/halo-model.md) predictions for $P(k)$, convergence power spectra $C(\ell)$, and [Cosmic Shear](../concepts/cosmic-shear.md) correlation functions $\xi_\pm(\theta)$ depend on halo concentration prescriptions and their modification by [Baryonic Feedback](../concepts/baryonic-feedback.md).[^mead-2015]
- **Interpretation of halo and galaxy-cluster evolution:** Separating physical accretion from pseudo-evolution is essential when interpreting redshift trends in the [Halo Mass Function](../concepts/halo-mass-function.md), stellar mass–halo mass relation, and cluster scaling relations.[^diemer-2013a]

## Related Concepts

- **Navarro-Frenk-White (NFW) Profile** (`concepts/nfw-profile`, candidate) — Two-parameter density profile standardly used to define halo concentration.[^duffy-2008][^dutton-2014][^child-2018]
- **Einasto Profile** (`concepts/einasto-profile`, candidate) — Three-parameter density profile that better fits stacked and un-relaxed simulated haloes across cosmologies.[^dutton-2014][^meneghetti-2014][^child-2018][^brown-2020]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Shares sensitivity to $\sigma(M)$, peak height $\nu$, and spherical overdensity pseudo-evolution.[^diemer-2013a][^diemer-2019a]
- [Halo Model](../concepts/halo-model.md) — Uses the $c$–$M$ relation and halo-structure parameters ($A$, $\eta_0$) to predict non-linear matter power spectra.[^mead-2015]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Alters halo internal structure in hydrodynamical simulations, modifying effective halo concentrations in matter power-spectrum models.[^mead-2015]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Depends on assumed halo density profiles and $c$–$M$ priors during cluster mass modelling.[^schrabback-2018][^child-2018]
- [Miscentering](../concepts/miscentering.md) — Co-dominant mass-modelling systematic alongside the $c$–$M$ relation in cluster weak-lensing calibration.[^schrabback-2018]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight alignment of un-relaxed cluster structures biases 2D projected concentrations high.[^meneghetti-2014]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Relies on calibrated $c$–$M$ relations for unbiased cluster mass scales and scaling relations.[^meneghetti-2014][^schrabback-2018]

## Source History

- [brown-2020](../sources/brown-2020.md) — Demonstrated that halo concentrations and outer profile slopes retain memory of primordial power-spectrum parameters ($A_s$, $n_s$, $k_{\rm pivot}$).[^brown-2020]
- [diemer-2019a](../sources/diemer-2019a.md) — Derived the six-parameter $c_{200\rm c}(\nu, n_{\rm eff}, \alpha_{\rm eff})$ model incorporating low-$\nu$ pseudo-evolution and released it in [Colossus](../entities/colossus.md).[^diemer-2019a]
- [child-2018](../sources/child-2018.md) — Measured $c$–$M/M_\star$ across eight decades in mass and $0 \le z \le 4$ in Q Continuum and Outer Rim, identifying the high-mass floor $c_0 \sim 3$.[^child-2018]
- [schrabback-2018](../sources/schrabback-2018.md) — Calibrated $c$–$M$ mass-modelling biases in [Hubble Space Telescope (HST)](../entities/hst.md) weak-lensing mass measurements of 13 high-$z$ [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) clusters.[^schrabback-2018]
- [mead-2015](../sources/mead-2015.md) — Parameterized baryonic modifications to halo internal structure ($A$, $\eta_0$) within an optimized [Halo Model](../concepts/halo-model.md).[^mead-2015]
- [dutton-2014](../sources/dutton-2014.md) — Quantified NFW, Einasto, and $V_{\max}/V_{200}$ $c$–$M$ relations over $0 \le z \le 5$ in the [Planck Collaboration](../entities/planck.md) DR1 cosmology.[^dutton-2014]
- [meneghetti-2014](../sources/meneghetti-2014.md) — Quantified 3D vs. 2D concentration–mass predictions and X-ray orientation/projection biases for CLASH-like clusters in `MUSIC-2`.[^meneghetti-2014]
- [diemer-2013a](../sources/diemer-2013a.md) — Showed that low-mass $c$–$M$ redshift evolution is driven primarily by spherical overdensity pseudo-evolution of $R_\Delta(z)$.[^diemer-2013a]
- [duffy-2008](../sources/duffy-2008.md) — Calibrated power-law $c(M, z)$ relations in the [WMAP](../entities/wmap.md) year 5 cosmology and demonstrated $16\text{–}23\%$ lower $z=0$ concentrations than WMAP1.[^duffy-2008]

[^brown-2020]: Connecting the structure of dark matter haloes to the primordial power spectrum. human:brown-shaun-t. 2020.
[^child-2018]: Halo Profiles and the Concentration-Mass Relation for a ΛCDM Universe. human:child-hillary-l. 2018.
[^diemer-2013a]: The Pseudo-evolution of Halo Mass. human:diemer-benedikt. 2013.
[^diemer-2019a]: An Accurate Physical Model for Halo Concentrations. human:diemer-benedikt. 2019.
[^duffy-2008]: Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology. human:duffy-alan-r. 2008.
[^dutton-2014]: Cold dark matter haloes in the Planck era: evolution of structural parameters for Einasto and NFW profiles. human:dutton-aaron-a. 2014.
[^mead-2015]: An accurate halo model for fitting non-linear cosmological power spectra and baryonic feedback models. human:mead-a-j. 2015.
[^meneghetti-2014]: The MUSIC of CLASH: predictions on the concentration-mass relation. human:m-meneghetti. 2014.
[^schrabback-2018]: Cluster mass calibration at high redshift: HST weak lensing analysis of 13 distant galaxy clusters from the South Pole Telescope Sunyaev-Zel'dovich Survey. human:schrabback-t. 2018.
