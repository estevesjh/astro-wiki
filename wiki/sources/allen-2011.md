---
type: Source
title: "Cosmological Parameters from Observations of Galaxy Clusters"
description: "Annual Review of Astronomy and Astrophysics review of the theoretical framework, multiwavelength observations, statistical modeling, and cosmological parameter constraints from galaxy clusters."
tags: ["cluster-cosmology", "dark-energy", "multiwavelength"]
aliases: ["2011ARA&A..49..409A", "1103.4829"]
bibcode: "2011ARA&A..49..409A"
arxiv: "1103.4829"
doi: "10.48550/arXiv.1103.4829"
year: 2011
first_author: "Allen, Steven W."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:14Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011ARA&A..49..409A"
sources:
  - id: "raw"
    resource: "../../raw/2011ARA&A..49..409A"
    title: "Cosmological Parameters from Observations of Galaxy Clusters"
    author: "human:allen"
    last_modified: "2011-01-01T00:00:00Z"
---

# Allen (2011): Cosmological Parameters from Observations of Galaxy Clusters

## Summary

Allen, Evrard & Mantz (2011) review the theoretical foundations, multiwavelength observational windows, statistical likelihood frameworks, and cosmological constraints derived from galaxy clusters.[^raw] Clusters trace the highest peaks of the large-scale matter density field and act as multi-component, quasi-equilibrium systems containing dark matter, hot intracluster medium (ICM) plasma, stars, cold gas, and relativistic particles, making them sensitive probes of dark matter, dark energy, and modified gravity.[^raw]

The review outlines the hierarchical halo framework connecting inflationary primordial fluctuations to the non-linear halo population, and details how cluster counts, clustering, and ICM gas mass fraction ($f_{\rm gas}$) measurements complement Type Ia supernovae (SNIa), the cosmic microwave background (CMB), baryon acoustic oscillations (BAO), and cosmic shear.[^raw] It emphasizes that realizing the statistical power of upcoming optical, near-infrared, X-ray, and millimeter Sunyaev-Zel'dovich (SZ) surveys requires rigorous Bayesian modeling of survey selection, correlated observables, mass-observable scaling relations, astrophysical systematics, and blind analysis protocols to prevent experimenter's bias.[^raw]

## Key Claims & Measurements

- **Concordance Cosmology ($\Lambda$CDM):** Cluster counts and ICM gas mass fraction studies are consistent with a universe dominated by dark energy ($73\%$), dark matter ($23\%$), and baryons ($4.6\%$).[^raw]
- **Reference Flat $\Lambda$CDM Parameters (WMAP+BAO+$H_0$, Komatsu et al. 2010):** $\Omega_\Lambda = 0.725 \pm 0.016$, $\Omega_{\rm c} = 0.229 \pm 0.015$, $\Omega_{\rm b} = 0.0458 \pm 0.0016$, $h = 0.702 \pm 0.014$, $n_s = 0.968 \pm 0.012$, $10^{10} \Delta_{\cal R}^2(k_0) = 0.2430 \pm 0.0091$ at $k_0 = 0.002\text{ Mpc}^{-1}$, and $\sigma_8 = 0.816 \pm 0.024$, with spatial curvature $1 - \sum_X \Omega_X = 0 \pm 0.007$.[^raw]
- **All-Sky Halo Population:** Full-sky expectations in the reference $\Lambda$CDM cosmology reach $\sim 10^5$ peaks in upcoming surveys; halos with mass $M > 10^{14} M_\odot$ (group-to-cluster transition) have median redshift $z = 0.8$, while halos with $M > 10^{15} M_\odot$ ($kT \gtrsim 5\text{ keV}$) have median redshift $z = 0.4$.[^raw]
- **Scale & Baryon Budget:** Massive clusters exceed the largest galaxies by roughly a factor of $100$ in length and $1000$ in mass, and stellar mass accounts for only $12 \pm 2\%$ of the total baryon budget in the most massive halos (Giodini et al. 2009).[^raw]
- **Abell 2163 Extreme System:** At $z \sim 0.2$, Abell 2163 has a plasma virial temperature $kT = 12.27 \pm 0.90\text{ keV}$ and galaxy velocity dispersion $\sigma_{\rm gal} = 1434 \pm 60\text{ km s}^{-1}$.[^raw]
- **Characteristic Cluster Mass Scale:** A comoving top-hat radius $R = 8\,h^{-1}\text{ Mpc}$ corresponds to a mass $M = 0.59 \times 10^{15}\,h^{-1} M_\odot$ in the early matter-dominated universe.[^raw]

## Key Equations & Formalism

- **Post-Recombination Matter Power Spectrum:**
  $$P_{\rm m}(k,a,\theta_{\rm cosm,B}) = G^2(a,\theta_{\rm cosm,B})\, T^2(k,\theta_{\rm cosm,B})\, P_{\rm prim}(k)$$
  where $G(a,\theta_{\rm cosm,B})$ is the linear density perturbation growth factor, $T(k,\theta_{\rm cosm,B})$ is the transfer function, $P_{\rm prim}(k) \sim k^{n_s}$ is the primordial power spectrum, and $\theta_{\rm cosm,B} = \{\Omega_{\rm b}h^2, \Omega_{\rm c}h^2, \Omega_\Lambda\}$ is the background cosmological parameter set.[^raw]

- **Filtered Linear Matter Variance:**
  $$\sigma^2(M,a) = \int \frac{d^3 k}{(2\pi)^3}\, W^2(kR)\, P_{\rm m}(k,a)$$
  where $W(y) = 3[\sin(y)/y^3 - \cos(y)/y^2]$ is the Fourier transform of a spherical top-hat filter of comoving radius $R$, with $M = (4\pi/3)\rho_{\rm crit} R^3$ when $\Omega_{\rm m}(a)=1$; evaluating at $R = 8\,h^{-1}\text{ Mpc}$ and $a=1$ defines $\sigma_8$.[^raw]

- **Critical Density & Density Parameters:**
  $$\rho_{\rm crit} = \frac{3H_0^2}{8\pi G}, \qquad \Omega_X \equiv \frac{\rho_X}{\rho_{\rm crit}}, \qquad \Omega_{\rm m} = \Omega_{\rm b} + \Omega_{\rm c}$$
  where $H_0 = 100\,h\text{ km s}^{-1}\text{ Mpc}^{-1}$ and $w = p/(\rho c^2)$ defines the dark energy equation of state ($w = -1$ for $\Omega_\Lambda$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cosmological redshift | dimensionless |
| $a$ | Cosmic expansion scale factor | dimensionless |
| $h$ | Dimensionless Hubble constant ($H_0 / 100$) | $\text{km s}^{-1}\text{ Mpc}^{-1}$ normalized |
| $\Omega_{\rm m}, \Omega_{\rm b}, \Omega_{\rm c}$ | Total matter, baryon, and CDM density parameters | dimensionless |
| $\Omega_\Lambda, \Omega_{\rm DE}$ | Cosmological constant and general dark energy density parameters | dimensionless |
| $w$ | Dark energy equation of state ($p/\rho c^2$) | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\text{ Mpc}$ spheres | dimensionless |
| $n_s$ | Primordial scalar spectral index | dimensionless |
| $P_{\rm m}(k,a)$ | Linearly evolved matter power spectrum | $\text{Mpc}^3$ or $h^{-3}\text{ Mpc}^3$ |
| $kT$ | Intracluster medium plasma virial temperature | $\text{keV}$ |
| $\sigma_{\rm gal}$ | Cluster galaxy line-of-sight velocity dispersion | $\text{km s}^{-1}$ |
| $f_{\rm gas}$ | Cluster ICM gas mass fraction | dimensionless |
| $\gamma$ | Cosmic structure growth index | dimensionless |

## Data, Mocks & Tools Used

- [WMAP](../entities/wmap.md) — Combined with BAO and $H_0$ measurements to provide the reference flat $\Lambda$CDM cosmological parameter table.[^raw]
- [ROSAT](../entities/rosat.md) — Historical X-ray survey era providing foundational cluster samples for cosmological constraints.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — Short snapshot X-ray observations used to identify massive, dynamically relaxed clusters for $f_{\rm gas}$ and XSZ tests.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations used alongside Chandra for identifying dynamically relaxed cluster samples and measuring ICM properties.[^raw]

## Entities Mentioned

- [WMAP](../entities/wmap.md) — CMB anisotropy baseline for concordance $\Lambda$CDM parameters.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray satellite era reviewed for early cluster cosmology studies.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — High-resolution X-ray follow-up for relaxed cluster selection.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory for ICM temperature and gas mass measurements.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Core topic of the review: constraining cosmological parameters, dark energy, and gravity with cluster counts, clustering, and $f_{\rm gas}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical abundance of dark matter halos as a function of mass and redshift.[^raw]
- [Halo Model](../concepts/halo-model.md) — Statistical framework linking non-linear halo properties to cosmological parameters.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Cosmic acceleration and vacuum energy vs. scalar field or modified gravity interpretations.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameterization $w = p/(\rho c^2)$ tested by cluster growth and expansion histories.[^raw]
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Millimeter-wavelength inverse Compton scattering signature used in SZ cluster surveys and XSZ tests.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mass-observable scaling relations and intrinsic scatter in cluster likelihoods.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Systematic considerations in X-ray hydrostatic mass estimation and parametric profile modeling.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Gravitational lensing as a total-matter probe for cluster identification and mass calibration.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint X-ray, optical/NIR, SZ, and lensing analyses to control systematics.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight projection and close halo pairs confounding cluster observables.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova and AGN feedback counteracting radiative cooling in the ICM.[^raw]
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — Early standard-candle studies and optical cluster emission.[^raw]
- [Intracluster Light](../concepts/intracluster-light.md) — Diffuse optical/NIR stellar component of galaxy clusters.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Complementary expansion-history probe from the same wide-field survey catalogs.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Complementary weak-lensing probe from optical survey catalogs.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Simultaneous likelihood modeling over true cluster properties and sampling distributions.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Signal covariance $\mathrm{COV}(\mathbf{y}_i, \mathbf{y}_j)$ and correlated measurement uncertainties within overdensity radii.[^raw]

## Limitations & Caveats

- **Astrophysical Nuisance Degeneracies:** Numerical LSS simulations remain limited by finite resolution and sub-grid baryonic physics uncertainty, requiring marginalization over astrophysical parameters $\alpha_{\rm cosm}$ rather than sharp priors.[^raw]
- **Selection Bias & Priors:** Strong assumptions such as log-normal scatter with negligible redshift evolution in mass-observable scaling relations can bias cosmological inference if not checked empirically.[^raw]
- **Artificial Model Covariance:** Fitting parametric temperature and gas density profiles to infer overdensity radii and hydrostatic masses introduces artificial mass-temperature covariance that can be avoided by independent profile modeling.[^raw]
- **Dataset Combination & Experimenter's Bias:** Combining mutually inconsistent datasets yields unphysically tight formal constraints; blind analysis (e.g., hiding the answer with an unknown offset) is required to prevent subconscious bias on $w$ or $\gamma$.[^raw]

## Key Figures

- `surveyHistory.eps` — Yields (number of clusters vs. publication year, symbol size proportional to median redshift) for optical, X-ray, and mm cluster surveys compared against full-sky $\Lambda$CDM halo counts above $10^{14} M_\odot$ and $10^{15} M_\odot$.[^raw]
- `A1835_5.2arcmin_gr.eps` — Multiwavelength/optical view of Abell 1835 ($5.2\text{ arcmin}$ field, $g,r$ bands).[^raw]
- `Allen08_Wm_Wl.eps` — Cosmological constraints in the $\Omega_{\rm m}$–$\Omega_\Lambda$ plane from Allen et al. (2008).[^raw]
- `Allen08_fgas_kt.eps` — Cluster gas mass fraction $f_{\rm gas}$ versus ICM temperature $kT$ from Allen et al. (2008).[^raw]
- `Allen08_fgas_z_lcdm.eps` — $f_{\rm gas}(z)$ under a $\Lambda$CDM cosmology from Allen et al. (2008).[^raw]
- `Allen08_fgas_z_scdm.eps` — $f_{\rm gas}(z)$ under an sCDM cosmology from Allen et al. (2008).[^raw]
- `Andersson10_Ysz-M.eps` — SZ $Y_{\rm SZ}$–mass scaling relation from Andersson et al. (2010).[^raw]
- `Hoekstra07_T-M.eps` — Temperature–weak-lensing mass relation from Hoekstra (2007).[^raw]
- `Johnston07_N-M.eps` — Optical richness $N$–mass relation from Johnston et al. (2007).[^raw]
- `Leauthaud10_L-M.eps` — X-ray luminosity–weak-lensing mass relation from Leauthaud et al. (2010).[^raw]
- `MantzII_Lce.eps` — Center-excised X-ray luminosity scaling from Mantz et al. (Paper II).[^raw]
- `MantzII_ccfrac.eps` — Cool-core fraction plot from Mantz et al. (Paper II).[^raw]
- `MantzIV_mnu_s8.eps` — Neutrino mass $\sum m_\nu$ vs. $\sigma_8$ constraints from Mantz et al. (Paper IV).[^raw]
- `MantzI_Wm_w.eps` — $\Omega_{\rm m}$ vs. $w$ constraints from Mantz et al. (Paper I).[^raw]
- `MantzI_s8_w.eps` — $\sigma_8$ vs. $w$ constraints from Mantz et al. (Paper I).[^raw]
- `MantzI_w_wa.eps` — Dark energy equation-of-state $w_0$–$w_a$ constraints from Mantz et al. (Paper I).[^raw]

[^raw]: Allen, Steven W. (2011). "Cosmological Parameters from Observations of Galaxy Clusters." 2011ARA&A..49..409A.
