---
type: Source
title: "A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data"
description: "Combines weak-lensing distortion, magnification, and strong-lensing measurements across four massive clusters (A1689, A1703, A370, and Cl0024+17) to measure a 58-sigma stacked mass profile from 40 to 2800 kpc/h consistent with an NFW profile."
tags: ["cluster-lensing", "dark-matter", "mass-profile"]
aliases: ["2011ApJ...738...41U", "1105.0444"]
bibcode: "2011ApJ...738...41U"
arxiv: "1105.0444"
doi: ""
year: 2011
first_author: "Keiichi Umetsu"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011ApJ...738...41U"
sources:
  - id: "raw"
    resource: "../../raw/2011ApJ...738...41U"
    title: "A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data"
    author: "human:umetsu"
    last_modified: "2011-01-01T00:00:00Z"
---

# Keiichi Umetsu (2011): A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data

## Summary
This paper develops a unified Bayesian lensing methodology that combines independent weak-lensing distortion, weak-lensing magnification, and central strong-lensing measurements to reconstruct projected cluster mass profiles from cluster cores out to beyond the virial radius.[^raw] Because distortion data alone suffer from the mass-sheet degeneracy, incorporating number-count magnification bias breaks the degeneracy and unambiguously fixes the absolute mass normalization, while strong lensing and weak lensing provide equal logarithmic radial coverage for supercritical massive clusters.[^raw]

Applying this method to deep [Hubble Space Telescope (HST)](../entities/hst.md) and [Subaru Telescope](../entities/subaru.md) observations of four similarly high-mass clusters—A1689, A1703, A370, and Cl0024+17, at mean redshift $\langle z_l \rangle = 0.32$—the authors stack the individual profiles over $R = 40\text{--}2800\,\mathrm{kpc}\,h^{-1}$ to suppress cosmic noise from uncorrelated large-scale structure along the line of sight as well as cluster asphericity and substructure.[^raw] The resulting stacked mass profile is detected at $58\sigma$ significance, exhibits a continuously steepening gradient consistent with the Navarro-Frenk-White (NFW) profile, and strongly disfavors a singular isothermal sphere (SIS) model.[^raw] The measured mean concentration is relatively high compared to standard $\Lambda$CDM $N$-body predictions, though it comes into line with $\Lambda$CDM when a sizable ($\sim 50\%$) lensing projection/selection bias and intrinsic scatter in halo concentration are accounted for.[^raw]

## Key Claims & Measurements
- **Stacked profile detection and radial range:** The stacked projected mass profile $\langle\Sigma(R)\rangle$ of A1689, A1703, A370, and Cl0024+17 is measured across $R = 40\,\mathrm{kpc}\,h^{-1}$ to $2800\,\mathrm{kpc}\,h^{-1}$ (with the inner boundary chosen above the typical BCG–dark matter miscentering offset $d \lesssim 20\,\mathrm{kpc}\,h^{-1}$) and detected at $58\sigma$ significance including cosmic noise.[^raw]
- **Impact of cosmic noise:** Ignoring the cosmic covariance from uncorrelated large-scale structure along the line of sight underestimates the mass-profile errors by $\sim 30\%$–$40\%$.[^raw]
- **NFW fit to the stacked profile:** Fitting an NFW model yields $M_{\rm vir} = 1.54^{+0.11}_{-0.10} \times 10^{15}\,M_\odot\,h^{-1}$ and $c_{\rm vir} = c_{-2} = 7.68^{+0.42}_{-0.40}$ with $\chi^2_{\rm min}/{\rm dof} = 5.8/13$ ($Q = 0.952$) and an Einstein radius $\theta_{\rm Ein} = 39.9''^{+4.4}_{-4.1}$ for a fiducial source at $z_s = 3$, consistent with the weighted means of individual cluster fits ($\langle M_{\rm vir}\rangle = 1.44 \pm 0.11 \times 10^{15}\,M_\odot\,h^{-1}$, $\langle c_{\rm vir}\rangle = 7.76 \pm 0.79$).[^raw]
- **Generalized NFW (gNFW) inner slope:** Allowing the inner slope $\alpha$ to vary gives $M_{\rm vir} = 1.50^{+0.14}_{-0.13} \times 10^{15}\,M_\odot\,h^{-1}$, $c_{-2} = 7.91^{+0.72}_{-0.75}$, and $\alpha = 0.89^{+0.27}_{-0.39}$ ($\chi^2_{\rm min}/{\rm dof} = 5.7/12$, $Q = 0.931$, $\theta_{\rm Ein} = 38.4''^{+12.2}_{-10.2}$ at $z_s = 3$), consistent with the standard NFW value $\alpha = 1$.[^raw]
- **Rejection of SIS profile:** A forced fit to a singular isothermal sphere ($\rho \propto r^{-2}$) yields $\chi^2_{\rm min}/{\rm dof} = 78.5/14$, disfavored relative to the NFW fit at $62\sigma$ significance ($\Delta\chi^2 = 72.6$ for 1 degree of freedom).[^raw]
- **Concentration comparison with $\Lambda$CDM:** At $\langle z_l \rangle = 0.32$, the measured $c_{\rm vir} = 7.68^{+0.42}_{-0.40}$ exceeds standard $\Lambda$CDM predictions for relaxed clusters ($c_{\rm vir} = 4.5^{+1.3}_{-1.0}$ from WMAP5-based simulations and $c_{\rm vir} \approx 4.4$ from Bolshoi), leaving a $\sim 1.8\sigma$ discrepancy even after a conservative $50\%$ lensing projection bias correction unless combined with intrinsic concentration scatter $\sigma[\log_{10} c_{\rm vir}] = 0.11\text{--}0.15$ or the high-mass upturn seen in larger simulations ($c_{\rm vir} \sim 7$ at $z=0$).[^raw]

## Key Equations & Formalism
- **Lensing convergence and critical surface mass density:**
  $$\kappa(\boldsymbol{\theta}) = \Sigma_{\rm crit}^{-1}\Sigma(\boldsymbol{\theta}), \qquad \Sigma_{\rm crit} = \frac{c^2}{4\pi G D_l}\beta^{-1}, \qquad \beta(z_s) \equiv \max\left[0, \frac{D_{ls}(z_s)}{D_s(z_s)}\right]$$
  where $\Sigma(\boldsymbol{\theta})$ is the projected mass density, and $D_s$, $D_l$, and $D_{ls}$ are the proper angular-diameter distances to the source, to the lens, and between lens and source, respectively.[^raw]
- **Reduced shear and mass-sheet degeneracy transformation:**
  $$g(\boldsymbol{\theta}) = \frac{\gamma(\boldsymbol{\theta})}{1-\kappa(\boldsymbol{\theta})}, \qquad \kappa(\boldsymbol{\theta}) \to \lambda\kappa(\boldsymbol{\theta}) + 1 - \lambda, \qquad \gamma(\boldsymbol{\theta}) \to \lambda\gamma(\boldsymbol{\theta})$$
  where $g(\boldsymbol{\theta})$ is the observable spin-2 reduced shear in the subcritical regime ($\det\mathcal{A} > 0$), which remains invariant under global scaling by an arbitrary scalar constant $\lambda \neq 0$.[^raw]
- **Magnification and magnification bias:**
  $$\mu = \frac{1}{|(1-\kappa)^2 - |\gamma|^2|}, \qquad n_\mu(\boldsymbol{\theta}) = n_0 \mu(\boldsymbol{\theta})^{2.5s - 1}$$
  where $\mu$ transforms as $\mu(\boldsymbol{\theta}) \to \lambda^2 \mu(\boldsymbol{\theta})$ (breaking the mass-sheet degeneracy), $n_0 = dN_0(<m_{\rm cut})/d\Omega$ is the unlensed background number density, and $s = d\log_{10} N_0(<m)/dm$ is the intrinsic faint-end count slope ($\delta n_\mu / n_0 \approx (5s-2)\kappa$ in the strict weak-lensing limit).[^raw]
- **Tangential shear identity:**
  $$\gamma_+(\vartheta) = \bar{\kappa}(<\vartheta) - \kappa(\vartheta)$$
  where $\gamma_+(\vartheta)$ is the azimuthally averaged tangential shear around a circular loop of radius $\vartheta$, $\bar{\kappa}(<\vartheta)$ is the mean convergence interior to $\vartheta$, and $\kappa(\vartheta)$ is the azimuthal average of $\kappa$ on the loop.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\kappa(\boldsymbol{\theta})$ | Lensing convergence ($\Sigma / \Sigma_{\rm crit}$) | dimensionless |
| $\Sigma(\boldsymbol{\theta})$ | Projected surface mass density | $M_\odot\,h\,\mathrm{kpc}^{-2}$ |
| $\Sigma_{\rm crit}$ | Critical surface mass density for lensing | $c^2 D_s / (4\pi G D_l D_{ls})$ |
| $\gamma(\boldsymbol{\theta})$ | Complex gravitational shear ($\gamma_1 + i\gamma_2$) | dimensionless |
| $g(\boldsymbol{\theta})$ | Complex reduced shear ($\gamma / (1-\kappa)$) | dimensionless |
| $\mu(\boldsymbol{\theta})$ | Gravitational lensing magnification | $|(1-\kappa)^2 - |\gamma|^2|^{-1}$ |
| $s$ | Faint-end background galaxy count slope ($d\log_{10} N_0(<m)/dm$) | dimensionless |
| $M_{\rm vir}$ | Cluster virial mass | $M_\odot\,h^{-1}$ |
| $c_{\rm vir}$ | Halo concentration ($r_{\rm vir}/r_s$) | dimensionless |
| $\alpha$ | Inner cusp slope parameter in the gNFW density profile | dimensionless |
| $\gamma_{\rm 3D}(r)$ | Logarithmic 3D density slope ($-d\ln\rho / d\ln r$) | dimensionless |
| $\theta_{\rm Ein}$ | Einstein radius | arcsec |

## Data, Mocks & Tools Used
- [Hubble Space Telescope (HST)](../entities/hst.md) — Deep multicolor ACS imaging used to identify multiple strong-lensing image systems in the cores of A1689, A1703, A370, and Cl0024+17.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Wide-field prime-focus imaging used for color-selected weak-lensing shear and magnification measurements out to beyond the virial radius.[^raw]
- **IMCAT** (`entities/imcat`, candidate) — Weak-lensing shape measurement software package acknowledged for public availability.[^raw]

## Entities Mentioned
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space telescope providing ACS strong-lensing observations of the four cluster cores.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Ground-based telescope providing wide-field weak-lensing distortion and magnification data.[^raw]
- **Canada-France-Hawaii Telescope (CFHT)** (`entities/cfht`, candidate) — Referenced for wide-field prime-focus cluster weak-lensing imaging.[^raw]
- [WMAP](../entities/wmap.md) — Cited for cosmological constraints (WMAP7) and WMAP5-based $N$-body mass-concentration relations.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Cited as an upcoming Subaru cluster survey to probe the $c_{\rm vir}$–$M_{\rm vir}$ relation.[^raw]
- [CLASH](../entities/clash.md) — *HST* Multi-Cycle Treasury cluster lensing survey highlighted for future $c_{\rm vir}$–$M_{\rm vir}$ tests.[^raw]
- [LoCuSS](../entities/locuss.md) — Upcoming cluster survey cited for extending mass-concentration measurements.[^raw]
- **XMM-XXL** (`entities/xmm-xxl`, candidate) — Upcoming X-ray cluster survey cited for $c_{\rm vir}$–$M_{\rm vir}$ studies.[^raw]
- [Bolshoi](../entities/bolshoi.md) — $\Lambda$CDM $N$-body simulation used for $c_{\rm vir}$–$M_{\rm vir}$ comparison.[^raw]
- [MultiDark](../entities/multidark.md) — Large-volume $\Lambda$CDM $N$-body simulation referenced in the high-mass concentration comparison.[^raw]
- [Millennium Simulations](../entities/millennium.md) — Millennium-I and Millennium-II $N$-body simulations referenced for the high-mass concentration upturn.[^raw]

## Concepts Covered
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Tested as the universal CDM halo density profile and generalized (gNFW) with free inner slope $\alpha$.[^raw]
- **Mass-Concentration Relation** (`concepts/mass-concentration-relation`, candidate) — Central observable tested via the stacked $M_{\rm vir}$ and $c_{\rm vir}$ against $\Lambda$CDM $N$-body predictions.[^raw]
- **Magnification Bias** (`concepts/magnification-bias`, candidate) — Number-count depletion/enhancement of background galaxies used to break the mass-sheet degeneracy.[^raw]
- **Mass-Sheet Degeneracy** (`concepts/mass-sheet-degeneracy`, candidate) — Global invariance transformation of reduced shear broken by combining distortion and magnification.[^raw]
- **Strong Gravitational Lensing** (`concepts/strong-gravitational-lensing`, candidate) — Multiple-image constraints in cluster cores combined with weak lensing for full radial coverage.[^raw]
- [Miscentering](../concepts/miscentering.md) — Avoided in the stacked profile by setting the inner radial boundary at $R = 40\,\mathrm{kpc}\,h^{-1}$, larger than the typical BCG–dark matter offset $d \lesssim 20\,\mathrm{kpc}\,h^{-1}$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Addressed both via cosmic covariance from uncorrelated line-of-sight LSS and via $\sim 34\%$–$50\%$ triaxiality/projection bias corrections on $c_{\rm vir}$.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating framework for testing dark matter models (CDM vs. ELBDM) and structure formation via cluster mass profiles.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Cited as a complementary cosmological probe alongside CMB and galaxy cluster measurements.[^raw]

## Limitations & Caveats
- **Small sample and lensing selection bias:** The stacked sample consists of only four massive, well-behaved supercritical lensing clusters (A1689, A1703, A370, Cl0024+17), which are subject to strong-lensing orientation and projection biases estimated at $\sim 34\%$–$50\%$ in concentration.[^raw]
- **Neglect of higher-order weak-lensing flexion:** The weak-lensing analysis assumes background galaxy angular sizes are small compared to the scale over which the lensing fields vary, neglecting flexion.[^raw]
- **Color selection requirement:** Without adequate color information to exclude unlensed cluster members, weak-lensing signals near cluster centers suffer dilution that biases concentrations low.[^raw]
- **Fixed fiducial cosmology:** Analysis assumes a flat $\Lambda$CDM cosmology with $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, and $h = 0.7$.[^raw]

## Key Figures
- `f1.eps` — Stacked projected mass profile $\langle\Sigma(R)\rangle$ across $R = 40\text{--}2800\,\mathrm{kpc}\,h^{-1}$ compared with NFW, gNFW, and SIS models.[^raw]
- `f2.eps` — Two-dimensional marginalized confidence contours ($68.3\%$, $95.4\%$, and $99.7\%$) on $(M_{\rm vir}, \alpha)$ and $(c_{-2}, \alpha)$ from the gNFW fit.[^raw]
- `f3.eps` — Comparison of the stacked $(M_{\rm vir}, c_{\rm vir})$ measurement with $\Lambda$CDM $N$-body predictions.[^raw]

[^raw]: Keiichi Umetsu (2011). "A Precise Cluster Mass Profile Averaged from the Highest-Quality Lensing Data." 2011ApJ...738...41U.
