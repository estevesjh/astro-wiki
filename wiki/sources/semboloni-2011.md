---
type: Source
title: "Quantifying the effect of baryon physics on weak lensing tomography"
description: "Quantifies biases in cosmic shear cosmological constraints from baryonic feedback in OWLS hydrodynamic simulations and demonstrates a halo-model correction calibrated on gas and stellar fractions."
tags: ["cosmology", "weak-lensing", "baryonic-feedback", "author-selection"]
author_selection: true
aliases: ["2011MNRAS.417.2020S", "1105.1075"]
bibcode: "2011MNRAS.417.2020S"
arxiv: "1105.1075"
doi: "10.48550/arXiv.1105.1075"
year: 2011
first_author: "Semboloni, Elisabetta"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:12:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011MNRAS.417.2020S"
sources:
  - id: "raw"
    resource: "../../raw/2011MNRAS.417.2020S"
    title: "Quantifying the effect of baryon physics on weak lensing tomography"
    author: "human:semboloni"
    last_modified: "2011-01-01T00:00:00Z"
---

# Semboloni (2011): Quantifying the effect of baryon physics on weak lensing tomography

## Summary
This paper quantifies how baryonic physics—specifically radiative cooling, star formation, supernova winds, and feedback from active galactic nuclei (AGN)—alters the matter power spectrum and biases cosmological parameters inferred from weak gravitational lensing tomography.[^raw] Using matter power spectra tabulated from the OverWhelmingly Large Simulations (OWLS) hydrodynamic suite alongside a matched dark-matter-only (`DMONLY`) run, the authors show that ignoring baryonic feedback in cosmic shear analyses introduces parameter biases that substantially exceed the statistical uncertainties of upcoming space-based surveys such as a Euclid-like mission.[^raw]

Among the baryonic models tested (`REF`, `DBLIMFV1618`, and `AGN`), the `AGN` simulation—which best reproduces observed X-ray and optical properties of galaxy groups—produces the strongest large-scale power suppression and induces a $\sim 40\%$ bias in the dark energy equation of state $w_0$ when interpreted with dark-matter-only predictions.[^raw] Because simply excluding small angular scales ($\lesssim 40$ arcminutes) inflates statistical errors by a factor of three, the authors propose an extended halo model that treats dark matter, gas, and stars as distinct components calibrated to halo gas fractions and stellar masses, reducing the $w_0$ bias to a level comparable to Euclid-like statistical uncertainties.[^raw] The paper also evaluates how baryonic feedback affects cosmic shear constraints on the running of the spectral index, warm dark matter (WDM), and massive neutrinos.[^raw]

## Key Claims & Measurements
- **Power spectrum suppression from AGN feedback:** The `AGN` OWLS run predicts a $\sim 10\%$ decrease in total matter power relative to `DMONLY` on scales of $0.1 - 10~h^{-1}~{\rm Mpc}$ at $z = 0$, with suppression growing toward lower redshift as early AGN gas ejection ($2 \lesssim z \lesssim 4$) prevents subsequent cooling.[^raw]
- **Bias on dark energy equation of state ($w_0$):** Interpreting `AGN` weak lensing shear signals with a dark-matter-only power spectrum produces a $\sim 40\%$ bias in $w_0$, far larger than the $\sim 1\%$ to few-percent statistical precision targeted by Euclid-like missions.[^raw]
- **Angular scale-cut trade-off:** Discarding angular scales smaller than $\sim 40$ arcminutes reduces the baryonic bias in a Euclid-like analysis to acceptable levels, at the cost of a factor of three increase in statistical uncertainties on dark energy parameters.[^raw]
- **Halo-model mitigation performance:** Extending the halo model with separate dark matter, gas, and stellar components—calibrated on $z = 0$ simulated group/cluster gas fractions and stellar masses—reproduces the OWLS power spectra fairly well for $k < 10\,h\,{\rm Mpc}^{-1}$ and reduces the bias in $w_0$ to the level of Euclid-like statistical errors.[^raw]
- **Calibration mass floor:** Useful observational calibration of the baryonic halo model requires measuring gas and stellar distributions down to halo masses of $10^{12}\,h^{-1}\,M_\odot$, below the typical reach of X-ray and Sunyaev–Zel'dovich (SZ) observations.[^raw]
- **Warm dark matter degeneracy:** Given the Lyman-$\alpha$ forest bound $m_{\rm WDM} > 4\,{\rm keV}$, WDM suppresses the linear matter power spectrum by only $5\%$ at $k = 10\,h\,{\rm Mpc}^{-1}$ and $< 1\%$ at $k = 1\,h\,{\rm Mpc}^{-1}$, which is dwarfed by `AGN` baryonic feedback.[^raw]
- **Massive neutrino distinguishability:** For heavy neutrinos ($f_\nu \equiv \Omega_\nu/\Omega_{\rm m} \sim 0.05$, $\sum m_\nu \sim 6.0\,{\rm eV}$), neutrino free-streaming suppression dominates over baryon physics; for light neutrinos ($f_\nu = 0.01$, $\sum m_\nu \sim 1.2\,{\rm eV}$), baryon physics dominates at $k > 1\,h\,{\rm Mpc}^{-1}$, while neutrinos still produce a distinct suppression on scales larger than $\sim 10\,{\rm Mpc}$.[^raw]

## Key Equations & Formalism
- **Tomographic convergence cross-power spectrum:**
  $$P^{ij}_\kappa(s)=\frac{9H_0^4}{4c^4} \Omega_{\rm m}^2 \int^{w_{\rm H}}_{0} {\rm d}w \frac{g_i(w)g_j(w)}{a^2(w)} P\Big(\frac{s}{f_\mathrm{K}(w)},w\Big)$$
  where $s$ is the angular wave number, $w$ is comoving radial distance up to the horizon $w_{\rm H}$, $a(w)$ is the scale factor, $f_{\rm K}(w)$ is the comoving angular diameter distance, and $P(k,w)$ is the 3D matter power spectrum.[^raw]
- **Tomographic lensing efficiency kernel:**
  $$g_i(w)=\int_w^{w_{\rm H}} {\rm d} w^\prime p_i( w^\prime) \frac{f_\mathrm{K}(w^\prime-w)}{f_\mathrm{K}(w^\prime)}$$
  where $p_i(w^\prime)$ is the source redshift distribution in tomographic bin $i$.[^raw]
- **Shear two-point correlation functions:**
  $$\xi_{+/-}^{ij}(\theta)=\frac{1}{2\pi}\int_0^\infty {\rm d} s^\prime s^\prime {\rm J}_{0/4}(s^\prime \theta) P_\kappa^{ij}(s^\prime)$$
  where ${\rm J}_0$ and ${\rm J}_4$ are the 0th- and 4th-order Bessel functions of the first kind and $\theta$ is the angular separation.[^raw]
- **Warm dark matter transfer function:**
  $$T(k)=\Big(\frac{P_{\rm WDM}(k)}{P_{\rm CDM}(k)}\Big)^{1/2} = [1+(\alpha k)^{(2 \mu)}]^{(-5/\mu)}$$
  with $\mu = 1.12$ and break scale $\alpha = 0.049 (m_{\rm WDM}/{\rm keV})^{-1.11} (\Omega_{\rm WDM}/0.25)^{0.11} (h/0.7)^{1.22}\,h^{-1}\,{\rm Mpc}$.[^raw]
- **Massive neutrino density and non-relativistic free-streaming scale:**
  $$\Omega_\nu= \frac{\sum m_\nu}{93.8 h^2 {\rm eV}}, \qquad k_{\rm nr}=0.018\,\Omega_{\rm m}^{1/2}\Big(\frac{m_\nu}{1 {\rm eV}} \Big)^{1/2}$$
  where $\sum m_\nu$ is the sum of neutrino masses and $k_{\rm nr}$ is the wave number below which massive neutrinos do not suppress the power spectrum.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k, z)$ | 3D matter power spectrum | $h^{-3}\,{\rm Mpc}^3$ |
| $P_\kappa^{ij}(s)$ | Tomographic convergence cross-power spectrum | dimensionless |
| $\xi_{\pm}^{i,j}(\theta)$ | Tomographic two-point shear correlation functions | dimensionless |
| $\bm{\gamma}$ | Complex weak-lensing shear ($\gamma_1 + i\gamma_2$) | dimensionless |
| $\kappa$ | Weak-lensing convergence | dimensionless |
| $s$ | Angular wave number | ${\rm rad}^{-1}$ |
| $k$ | 3D comoving wave number | $h\,{\rm Mpc}^{-1}$ |
| $w$ | Comoving radial distance | $h^{-1}\,{\rm Mpc}$ |
| $g_i(w)$ | Lensing efficiency weight in tomographic bin $i$ | dimensionless |
| $w_0$ | Dark energy equation-of-state parameter | dimensionless |
| $\alpha_s$ | Running of the primordial spectral index ($dn_s/d\ln k$) | dimensionless |
| $f_\nu$ | Neutrino-to-matter density fraction ($\Omega_\nu/\Omega_{\rm m}$) | dimensionless |
| $m_{\rm WDM}$ | Warm dark matter particle mass | ${\rm keV}$ |
| $r_{\rm vir}$ | Halo virial radius | $h^{-1}\,{\rm Mpc}$ |

## Data, Mocks & Tools Used
- [OWLS (OverWhelmingly Large Simulations)](../entities/owls.md) — Suite of $100\,h^{-1}\,{\rm Mpc}$ cosmological hydrodynamic and dark-matter-only simulations (`DMONLY`, `REF`, `DBLIMFV1618`, `AGN`) in a WMAP3 cosmology, from which $P(k,z)$ over $0 \le z \le 6$ is used.[^raw]
- **Gadget** (`entities/gadget`, candidate) — Modified SPH hydrodynamic simulation code used to run the OWLS simulations.[^raw]
- [CAMB](../entities/camb.md) — Boltzmann code used to compute transfer functions for cosmologies with massive neutrinos.[^raw]

## Entities Mentioned
- [OWLS (OverWhelmingly Large Simulations)](../entities/owls.md) — Primary simulation suite providing the baryonic and dark-matter-only matter power spectra.[^raw]
- **Gadget** (`entities/gadget`, candidate) — Hydrodynamic/N-body code underlying the OWLS runs.[^raw]
- [WMAP](../entities/wmap.md) — WMAP3 cosmology used for the OWLS initial conditions and WMAP7 cosmology used for neutrino bounds and cosmology-independence checks.[^raw]
- [Euclid](../entities/euclid.md) — Reference space-based weak lensing mission used to forecast cosmological parameter biases and statistical errors.[^raw]
- [CAMB](../entities/camb.md) — Used to compute linear transfer functions for massive neutrino models.[^raw]
- [Dark Energy Task Force (DETF)](../entities/detf.md) — Cited for establishing cosmic shear as a premier dark energy probe and defining the dark energy figure of merit.[^raw]

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Extended with separate dark matter, gas, and stellar density profiles to model baryonic modifications to $P(k,z)$ and mitigate cosmic shear biases.[^raw]
- **Weak Lensing Tomography** (`concepts/weak-lensing-tomography`, candidate) — Redshift-binned two-point cosmic shear statistics ($\xi_\pm^{ij}$, $P_\kappa^{ij}$) used to constrain dark energy and structure growth.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Radiative cooling, supernova winds, and AGN gas ejection that redistribute mass in groups and clusters and alter $P(k,z)$.[^raw]
- **Matter Power Spectrum** (`concepts/matter-power-spectrum`, candidate) — Non-linear 3D matter density power spectrum $P(k,z)$ up to $k \approx 10\,h\,{\rm Mpc}^{-1}$ driving cosmic shear predictions.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Parameter $w_0$ whose inferred value is biased by $\sim 40\%$ when baryonic feedback is neglected.[^raw]
- **Massive Neutrinos** (`concepts/massive-neutrinos`, candidate) — Free-streaming hot dark matter component whose $P(k)$ suppression is compared against baryonic feedback.[^raw]
- **Warm Dark Matter** (`concepts/warm-dark-matter`, candidate) — Thermal dark matter candidate whose subgalactic suppression is shown to be smaller than baryonic uncertainties.[^raw]

## Limitations & Caveats
- **Ad-hoc ejected gas profile:** The extended halo model assumes ejected gas is distributed uniformly between $r_{\rm vir}$ and $2r_{\rm vir}$, which is an ad-hoc approximation requiring further refinement.[^raw]
- **Simulation box size and resolution:** The OWLS $100\,h^{-1}\,{\rm Mpc}$ box limits power spectrum estimates at small $k$ (where linear theory is used instead), and estimates are reliable up to $k \approx 10\,h\,{\rm Mpc}^{-1}$ for $z \lesssim 1$.[^raw]
- **Single-redshift calibration:** Halo-model gas fraction and stellar mass scaling relations were fitted to simulated groups and clusters only at $z = 0$.[^raw]
- **Low-mass calibration gap:** Calibrating the baryonic halo model to the precision required by future weak lensing surveys demands gas and stellar measurements down to $10^{12}\,h^{-1}\,M_\odot$, where current X-ray and SZ observations lack sensitivity.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Semboloni, Elisabetta (2011). "Quantifying the effect of baryon physics on weak lensing tomography." 2011MNRAS.417.2020S.
