---
type: Source
title: "On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum"
description: "Uses hydrodynamical AGN-feedback simulations to parameterize the cluster thermal pressure profile and quantify how substructure, asphericity, mass, redshift, and outer-halo radii shape the thermal Sunyaev-Zel'dovich power spectrum and $\sigma_8$ constraints."
tags: ["cluster-cosmology", "thermal-sz", "baryonic-feedback"]
aliases: ["2012ApJ...758...75B", "1109.3711"]
bibcode: "2012ApJ...758...75B"
arxiv: "1109.3711"
doi: ""
year: 2012
first_author: "N. Battaglia"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ApJ...758...75B"
sources:
  - id: "raw"
    resource: "../../raw/2012ApJ...758...75B"
    title: "On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum"
    author: "human:battaglia"
    last_modified: "2012-01-01T00:00:00Z"
---

# N. Battaglia (2012): On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum

## Summary
This paper investigates the physical and modeling uncertainties in the angular power spectrum of the thermal Sunyaev-Zel'dovich (tSZ) effect using a suite of 10 cosmological TreePM-SPH simulations run with a modified version of GADGET-2.[^raw] The simulations include radiative cooling, star formation, supernova feedback, and an active galactic nuclei (AGN) feedback prescription that couples black hole accretion to the global star formation rate within clusters, preventing the central over-cooling seen in cooling-only runs.[^raw] From the simulated cluster population, the authors measure average thermal pressure profiles as a function of radius, mass, and redshift, and provide a global empirical generalized NFW fitting function.[^raw]

To isolate the sources of discrepancy between theoretical tSZ templates, the paper compares three approaches for computing $C_{\ell,\mathrm{tSZ}}$: a fully analytic halo-model calculation using the global pressure profile fit, a semi-analytic method that pastes the fitted profile onto simulated cluster positions, and direct numerical integration of the simulated pressure maps.[^raw] They show that cluster substructure and asphericity boost the tSZ power spectrum at $\ell \sim 2000\text{--}8000$, and decompose the signal by cluster mass, redshift, and radial extent.[^raw] Finally, the AGN-feedback tSZ template is combined with WMAP7, ACT, and SPT CMB power spectrum measurements via CosmoMC to place updated constraints on the template amplitude $A_{\mathrm{tSZ}}$ and $\sigma_8$.[^raw]

## Key Claims & Measurements
- **Simulation suite parameters:** 10 periodic boxes of side $165\,h^{-1}\,\mathrm{Mpc}$ with $N_{\mathrm{DM}} = N_{\mathrm{gas}} = 256^3$, $\Omega_{\mathrm{m}} = 0.25$, $\Omega_{\mathrm{b}} = 0.043$, $\Omega_{\Lambda} = 0.75$, $n_{\mathrm{s}} = 0.96$, $\sigma_8 = 0.8$, $m_{\mathrm{gas}} = 3.2 \times 10^9\,h^{-1}\,M_\odot$, $m_{\mathrm{DM}} = 1.54 \times 10^{10}\,h^{-1}\,M_\odot$, and gravitational smoothing $\varepsilon_{\mathrm{s}} = 20\,h^{-1}\,\mathrm{kpc}$ (masses and distances quoted for $h = 0.7$).[^raw]
- **Pressure profile fit accuracy:** Independent generalized NFW fits (with fixed $\alpha$ and $\gamma$) to individual mass and redshift bins match the mean simulated pressure profiles within $\sim 5\%$, while the constrained global fit matches the mean profiles across mass and redshift to better than $\sim 10\%$.[^raw]
- **Analytic vs. full simulation recovery:** Both the analytic halo-model calculation and the semi-analytic profile-pasting method recover the directly integrated simulated tSZ power spectrum to $\sim 15\%$ at $\ell = 3000$.[^raw]
- **Substructure and asphericity:** Cluster substructure and asphericity increase the tSZ power spectrum by $10\text{--}20\%$ at $\ell \sim 2000\text{--}8000$, with substructure providing most of the excess; the effect is largest for $M_{500} \gtrsim 4.2 \times 10^{14}\,M_\odot$ and remains at the $10\text{--}15\%$ level across all mass bins.[^raw]
- **Mass and redshift contributions at $\ell = 3000$:** Half of the tSZ power at $\ell = 3000$ comes from clusters at $z > 0.6$, and half originates from low-mass clusters with $M_{500} < 2 \times 10^{14}\,M_\odot$.[^raw]
- **Radial truncation:** Using a Gaussian taper on maps with $M_{500} > 4.2 \times 10^{13}\,M_\odot$ ($0.07 < z < 5$), integrating only to $R_{500}$ yields $\sim 30\text{--}65\%$ of the total power over $\ell = 100\text{--}1000$, and $\sim 80\text{--}90\%$ at $\ell = 3000$ (with $\sim 10\text{--}20\%$ contributed from $r > R_{500}$), while virtually all power at $\ell > 2000$ arises within $r < 2R_{500}$.[^raw]
- **Non-constant polytropic index:** The assumption of a constant logarithmic $P\text{--}\rho$ slope $\Gamma$ used in hydrostatic analytic models breaks down in the simulations, where both the thermal $\Gamma$ and effective $\Gamma$ (including bulk-flow non-thermal pressure) rise substantially in cluster outskirts.[^raw]
- **ACT and SPT constraints on $A_{\mathrm{tSZ}}$ and $\sigma_8$:** Fixing $A_{\mathrm{kSZ}}/A_{\mathrm{tSZ}} = 0.44$ at $\ell = 3000$ (150 GHz) and marginalizing over non-negative point-source power $A_{\mathrm{src}}$, WMAP7 + ACT yields $A_{\mathrm{tSZ}} = 0.85 \pm 0.36$ and $\sigma_8 = 0.784^{+0.036}_{-0.053}$, while WMAP7 + SPT yields $A_{\mathrm{tSZ}} = 0.69 \pm 0.29$ and $\sigma_8 = 0.764^{+0.035}_{-0.051}$ (both consistent within $68\%$ confidence with primary CMB $\sigma_8 = 0.814$ using $A_{\mathrm{tSZ}} \propto \sigma_8^{7\ldots 9}$).[^raw]

## Key Equations & Formalism
- **Non-relativistic tSZ temperature shift and Compton-$y$:**
  $$\frac{\Delta T}{T} = f(\nu) y = f(\nu) \frac{\sigma_{\mathrm{T}}}{m_e c^2} \int P_e(l)\, \mathrm{d}l$$
  where $f(\nu)$ is the tSZ spectral function, $\sigma_{\mathrm{T}}$ is the Thomson cross-section, $m_e$ is the electron mass, $P_e$ is the electron pressure, and $P_{\mathrm{th}} = 1.932 P_e$ for a fully ionized gas with primordial hydrogen fraction $X_{\mathrm{H}} = 0.76$.[^raw]
- **Analytic tSZ angular power spectrum (halo formalism):**
  $$C_{\ell,\mathrm{tSZ}} = f(\nu)^2 \int \frac{\mathrm{d}V}{\mathrm{d}z}\,\mathrm{d}z \int \frac{\mathrm{d}n(M,z)}{\mathrm{d}M} |\tilde{y}_\ell(M,z)|^2\,\mathrm{d}M$$
  where $\mathrm{d}n/\mathrm{d}M$ is the [Tinker et al. (2008)](../concepts/halo-mass-function.md) halo mass function and clustering of clusters is neglected for $\ell > 300$.[^raw]
- **Projected pressure form factor (Limber approximation):**
  $$\tilde{y}_\ell(M,z) = \frac{4\pi r_s}{\ell_s^2} \frac{\sigma_{\mathrm{T}}}{m_e c^2} \int x^2 P_e(x) \frac{\sin(\ell x / \ell_s)}{\ell x / \ell_s}\,\mathrm{d}x$$
  where $x \equiv r/r_s$, $r_s \equiv r_{\mathrm{vir}}/c_{\mathrm{NFW}}$, and $\ell_s \equiv D_{\mathrm{A}}/r_s$ with angular diameter distance $D_{\mathrm{A}}$.[^raw]
- **Full-sky power spectrum variance and trispectrum:**
  $$\sigma^2_{\ell\ell',\mathrm{tSZ}} = \left[ \frac{2(C_{\ell,\mathrm{tSZ}})^2}{2\ell + 1}\delta_{\ell\ell'} + \frac{T_{\ell\ell'}}{4\pi} \right], \qquad T_{\ell\ell,\mathrm{tSZ}} = f(\nu)^4 \int \frac{\mathrm{d}V}{\mathrm{d}z}\,\mathrm{d}z \int \frac{\mathrm{d}n(M,z)}{\mathrm{d}M} |\tilde{y}_\ell(M,z)|^4\,\mathrm{d}M$$
  which scales inversely with sky fraction $f_{\mathrm{sky}}$.[^raw]
- **Gaussian radial taper for map truncation:**
  $$\mathcal{T}(r) = \exp\left[-\left(\frac{r - r_t}{80 \times R_{500}}\right)^2\right]$$
  applied for $r > r_t$ (with $\mathcal{T}(r) = 1$ for $r \le r_t$) to suppress Fourier ringing when truncating pressure maps at $r_t \in \{R_{500}, 2R_{500}, 3R_{500}, 6R_{500}\}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton-$y$ parameter | dimensionless |
| $P_e$ | Electron thermal pressure | physical pressure |
| $P_{\mathrm{th}}$ | Total thermal gas pressure ($1.932 P_e$ for $X_{\mathrm{H}}=0.76$) | physical pressure |
| $f(\nu)$ | Non-relativistic tSZ spectral function | dimensionless |
| $C_{\ell,\mathrm{tSZ}}$ | Thermal SZ angular power spectrum | dimensionless ($\Delta T/T$ units) |
| $\tilde{y}_\ell(M,z)$ | 2D projected electron pressure form factor | dimensionless |
| $\ell$ | Angular multipole moment | dimensionless |
| $R_\Delta, M_\Delta$ | Spherical-overdensity radius and mass relative to $\Delta \rho_{\mathrm{cr}}(z)$ | $\Delta \in \{200, 500\}$, $h=0.7$ |
| $r_s, c_{\mathrm{NFW}}$ | NFW scale radius ($r_{\mathrm{vir}}/c_{\mathrm{NFW}}$) and concentration | $h=0.7$ |
| $A_{\mathrm{tSZ}}$ | tSZ power spectrum template amplitude relative to $\sigma_8 = 0.8$ | dimensionless |
| $T_{\ell\ell,\mathrm{tSZ}}$ | Diagonal of the tSZ angular trispectrum | dimensionless |
| $\Gamma$ | Logarithmic slope of the cluster $P\text{--}\rho$ relation | dimensionless |

## Data, Mocks & Tools Used
- [GADGET-2](../entities/gadget-2.md) — Modified TreePM-SPH code used to run the suite of 10 cosmological hydrodynamical simulations with AGN feedback.[^raw]
- **CosmoMC** (`entities/cosmomc`, candidate) — Modified Markov-Chain Monte Carlo sampler used to constrain cosmological parameters and $A_{\mathrm{tSZ}}$.[^raw]
- [WMAP](../entities/wmap.md) — WMAP7 primary CMB anisotropy data included in joint MCMC parameter fits.[^raw]
- [ACT](../entities/act.md) — High-$\ell$ CMB power spectrum measurements used to constrain $A_{\mathrm{tSZ}}$ and $\sigma_8$.[^raw]
- [SPT](../entities/spt-sz.md) — Dusty star-forming galaxy-subtracted CMB power spectrum measurements used to constrain $A_{\mathrm{tSZ}}$ and $\sigma_8$.[^raw]

## Entities Mentioned
- [ACT](../entities/act.md) — High-resolution CMB experiment providing tSZ power spectrum constraints at $\ell \sim 2000\text{--}4000$.[^raw]
- [SPT](../entities/spt-sz.md) — High-resolution CMB experiment providing tSZ power spectrum constraints at 150 GHz.[^raw]
- [WMAP](../entities/wmap.md) — Primary CMB dataset (WMAP7) anchoring cosmological parameters in MCMC fits.[^raw]
- [Planck](../entities/planck.md) — Early SZ science referenced; future Planck data noted for tSZ shape constraints.[^raw]
- [SPTpol](../entities/sptpol.md) — Upcoming polarization/CMB experiment expected to constrain tSZ spectral shape.[^raw]
- **ACTpol** (`entities/actpol`, candidate) — Upcoming CMB experiment expected to constrain tSZ spectral shape.[^raw]
- **BIMA** (`entities/bima`, candidate) — Earlier CMB experiment providing upper limits on excess high-$\ell$ power.[^raw]
- **APEX-SZ** (`entities/apex-sz`, candidate) — Earlier CMB experiment providing upper limits on excess high-$\ell$ power.[^raw]
- **QUaD** (`entities/quad`, candidate) — Earlier CMB experiment providing upper limits on excess high-$\ell$ power.[^raw]
- **ACBAR** (`entities/acbar`, candidate) — Earlier CMB experiment providing upper limits on excess high-$\ell$ power.[^raw]
- **CBI** (`entities/cbi`, candidate) — Earlier CMB experiment providing upper limits on excess high-$\ell$ power.[^raw]

## Concepts Covered
- **Thermal Sunyaev-Zel'dovich Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Secondary CMB anisotropy from inverse-Compton scattering off hot ICM electrons and its angular power spectrum.[^raw]
- **Kinetic Sunyaev-Zel'dovich Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) — Secondary CMB anisotropy from bulk ionized gas motions, modeled with $A_{\mathrm{kSZ}}/A_{\mathrm{tSZ}} = 0.44$ at $\ell = 3000$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Radiative cooling, star formation, supernova feedback, and AGN thermal feedback shaping ICM pressure profiles.[^raw]
- [Halo Model](../concepts/halo-model.md) — One-halo Poisson formalism used to compute analytic $C_{\ell,\mathrm{tSZ}}$ and trispectrum variance.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used in analytic tSZ power spectrum integrals.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Scale radius $r_s$ and concentration $c_{\mathrm{NFW}}$ parameterization underlying the generalized NFW pressure profile.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Breakdown of constant-$\Gamma$ hydrostatic equilibrium and role of non-thermal bulk-flow pressure in cluster outskirts.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraints on $\sigma_8$ from the steep scaling of the tSZ power spectrum amplitude.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Gaussian and non-Gaussian trispectrum variance of $C_{\ell,\mathrm{tSZ}}$.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — MCMC parameter estimation of $A_{\mathrm{tSZ}}$ and $\sigma_8$ with CosmoMC.[^raw]

## Limitations & Caveats
- The analytic and semi-analytic calculations neglect the two-halo cluster clustering term, which is sub-dominant only at $\ell > 300$.[^raw]
- Higher-order relativistic corrections to the tSZ spectral function $f(\nu)$ are omitted.[^raw]
- The kSZ template from the simulations does not fully sample the long-wavelength tail of the velocity power spectrum and excludes patchy reionization, making it a lower limit to the true kSZ power.[^raw]
- The MCMC analysis assumes a perfect degeneracy $C_{\ell,\mathrm{kSZ}} \propto C_{\ell,\mathrm{tSZ}}$ and ignores the spatial clustering component of point sources.[^raw]
- The derived mean pressure profile is appropriate for individual cluster comparisons; it excludes the boost from substructure and asphericity needed for sub-10% analytic tSZ power spectrum predictions.[^raw]

## Key Figures
- `f1a.eps` — Normalized average thermal pressure profiles and independent generalized NFW fits in mass bins, with 68% and 95% thermal-energy radii and percent residuals.[^raw]
- `f1b.eps` — Normalized average thermal pressure profiles and independent generalized NFW fits in redshift bins, with 68% and 95% thermal-energy radii and percent residuals.[^raw]
- `f2a.eps` — Normalized average thermal pressure profiles and constrained global pressure profile fits in mass bins, matching mean profiles within $\sim 10\%$.[^raw]
- `f2b.eps` — Normalized average thermal pressure profiles and constrained global pressure profile fits in redshift bins, matching mean profiles within $\sim 10\%$.[^raw]
- `f4ab.eps`, `f4ac.eps`, `f4ad.eps`, `f4bb.eps`, `f4bc.eps`, `f4bd.eps`, `f4cb.eps`, `f4cc.eps`, `f4cd.eps`, `f10a.eps`, `f10b.eps` — Additional figures present in the raw archive (captioned in middle sections not included in the provided text excerpt).[^raw]

[^raw]: N. Battaglia (2012). "On the Cluster Physics of Sunyaev-Zel'dovich Surveys II: Deconstructing the Thermal SZ Power Spectrum." 2012ApJ...758...75B.
