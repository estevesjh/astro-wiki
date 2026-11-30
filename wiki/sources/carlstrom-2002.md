---
type: Source
title: "Cosmology with the Sunyaev-Zel'dovich Effect"
description: "Annual Review of Astronomy and Astrophysics review of the thermal, kinetic, and polarized Sunyaev-Zel'dovich effect, observational status, and cosmological constraints from upcoming SZE cluster surveys."
tags: ["cluster-cosmology", "sunyaev-zeldovich-effect", "cmb"]
aliases: ["2002ARA&A..40..643C", "astro-ph/0208192"]
bibcode: "2002ARA&A..40..643C"
arxiv: "astro-ph/0208192"
doi: "10.48550/arXiv.astro-ph/0208192"
year: 2002
first_author: "Carlstrom, John E."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:07Z }
resource: "https://ui.adsabs.harvard.edu/abs/2002ARA&A..40..643C"
sources:
  - id: "raw"
    resource: "../../raw/2002ARA&A..40..643C"
    title: "Cosmology with the Sunyaev-Zel'dovich Effect"
    author: "human:carlstrom"
    last_modified: "2002-01-01T00:00:00Z"
---

# Carlstrom (2002): Cosmology with the Sunyaev-Zel'dovich Effect

## Summary
This review synthesizes the theory, observational status, and cosmological applications of the Sunyaev-Zel'dovich effect (SZE), a small spectral distortion ($\lesssim 1\text{ mK}$) of the cosmic microwave background (CMB) caused by inverse Compton scattering of CMB photons off energetic electrons in the intracluster medium (ICM) of galaxy clusters.[^raw] Because the SZE measures a fractional temperature distortion $\Delta T_{\rm SZE} / T_{\rm CMB}$ that is independent of redshift, and because the integrated SZE flux scales with the temperature-weighted cluster mass divided by $D_A^2(z)$, blind SZE surveys yield a nearly redshift-independent mass selection threshold extending past $z \sim 2$.[^raw]

The authors review how combining SZE observations with X-ray, weak/strong lensing, and optical velocity-dispersion measurements enables constraints on the Hubble constant $H_0$ via angular diameter distances $D_A(z)$, the matter density $\Omega_M$ via cluster gas mass fractions, and the evolution of cluster abundance.[^raw] Looking ahead to interferometric arrays and large-format bolometric surveys, the review highlights that extracting precision constraints on $\Omega_M$, $\Omega_\Lambda$, $\sigma_8$, and the dark energy equation of state will be limited by systematics in the SZE–mass relation, ICM gas evolution (heating and cooling), and theoretical uncertainties in the halo mass function.[^raw]

## Key Claims & Measurements
- Over the decade preceding the review, SZE observations progressed from low signal-to-noise detections to high-confidence detections and imaging for more than 50 clusters extending up to $z \sim 1$.[^raw]
- CMB photons passing through the center of a massive galaxy cluster have an interaction probability of $\approx 1\%$, producing a spectral distortion with a decrement in intensity below $\approx 218\text{ GHz}$ and an increment at higher frequencies.[^raw]
- Accounting for the $(1 + z)^3$ increase in universal matter density and the flattening of $D_A(z)$ at high redshift, the mass limit for a given SZE survey flux sensitivity varies by no more than a factor of $\sim 2\text{--}3$ for clusters at $z > 0.05$.[^raw]
- For massive clusters with $k_B T_e \sim 10\text{ keV}$ ($k_B T_e / m_e c^2 \sim 0.02$), relativistic corrections to the thermal SZE are a few percent in the Rayleigh-Jeans regime (and larger near the $218\text{ GHz}$ null); for the kinetic SZE, the leading relativistic correction $(k_B T_e / m_e c^2)(v_{\rm pec}/c)$ is $\sim 8\%$ for a $10\text{ keV}$ cluster moving at $1000\text{ km s}^{-1}$.[^raw]
- SZE polarization from anisotropic optical depth reaches $\sim 0.1\,\mu\text{K}$ for $\tau_e = 0.01$, while transverse-motion terms are $\sim 10\text{ nK}$ (for $v_{\rm pec} = 500\text{ km s}^{-1}$) and CMB-quadrupole-induced polarization is $50(\tau_e / 0.01)\text{ nK}$.[^raw]
- A modest $\sim 10\text{ deg}^2$ deep SZE survey can place meaningful constraints on $\Omega_M$, $\Omega_\Lambda$, and $\sigma_8$; a deep $\sim 1000\text{ deg}^2$ survey with $\sim 1'$ resolution and a $\sim 1000$-element bolometer array would yield $\sim 10^4$ clusters; and the *Planck Surveyor* satellite ($\sim 5'$ resolution) is expected to detect $\sim 10^4\text{--}10^5$ clusters, mostly at $z < 1$.[^raw]
- Fully exploiting large SZE cluster surveys for cosmology requires characterizing the survey mass limit as a function of redshift to better than $5\%$ and reducing theoretical uncertainties in the halo mass function to better than $10\%$, while keeping ICM heating/cooling systematics below $10\%$ in $\Omega_M$.[^raw]

## Key Equations & Formalism
- Thermal SZE temperature distortion and Compton $y$-parameter:
  $$\frac{\Delta T_{\rm SZE}}{T_{\rm CMB}} = f(x) y = f(x) \int n_e \frac{k_B T_e}{m_e c^2} \sigma_T \, d\ell$$
  where $x \equiv h\nu / (k_B T_{\rm CMB})$ is the dimensionless frequency, $n_e$ is the electron number density, $T_e$ is the electron temperature, $\sigma_T$ is the Thomson cross-section, and $f(x) = \left(x \frac{e^x + 1}{e^x - 1} - 4\right)(1 + \delta_{\rm SZE}(x, T_e))$ with $f(x) \to -2$ in the non-relativistic Rayleigh-Jeans limit.[^raw]
- Thermal SZE specific intensity distortion:
  $$\Delta I_{\rm SZE} = g(x) I_0 y, \qquad g(x) = \frac{x^4 e^x}{(e^x - 1)^2} \left(x \frac{e^x + 1}{e^x - 1} - 4\right)(1 + \delta_{\rm SZE}(x, T_e))$$
  where $I_0 = 2 (k_B T_{\rm CMB})^3 / (hc)^2$ and $\delta_{\rm SZE}(x, T_e)$ is the relativistic correction.[^raw]
- Integrated SZE flux over the cluster solid angle $d\Omega = dA / D_A^2$:
  $$\int \Delta T_{\rm SZE} \, d\Omega \propto \frac{N_e \langle T_e \rangle}{D_A^2} \propto \frac{M \langle T_e \rangle}{D_A^2}$$
  where $N_e$ is the total number of cluster electrons, $\langle T_e \rangle$ is the mean electron temperature, $M$ is the gas or total cluster mass ($M_{\rm gas} = f_g M_{\rm total}$), and $D_A$ is the angular diameter distance.[^raw]
- Non-relativistic kinetic SZE temperature distortion:
  $$\frac{\Delta T_{\rm SZE}}{T_{\rm CMB}} = -\tau_e \left(\frac{v_{\rm pec}}{c}\right)$$
  where $\tau_e$ is the electron optical depth and $v_{\rm pec}$ is the line-of-sight peculiar velocity of the cluster relative to the CMB rest frame.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $y$ | Compton $y$-parameter | dimensionless |
| $x$ | Dimensionless frequency $h\nu / (k_B T_{\rm CMB})$ | dimensionless |
| $\Delta T_{\rm SZE}$ | SZE CMB temperature distortion | $\text{mK}$ / $\text{K}$ |
| $\Delta I_{\rm SZE}$ | SZE specific intensity distortion | $\text{erg s}^{-1}\text{ cm}^{-2}\text{ Hz}^{-1}\text{ sr}^{-1}$ |
| $f(x), g(x)$ | Thermal SZE spectral dependence in temperature / intensity | dimensionless |
| $\delta_{\rm SZE}(x, T_e)$ | Relativistic correction to thermal SZE spectrum | dimensionless |
| $n_e, T_e$ | ICM electron number density and temperature | $\text{cm}^{-3}$, $\text{keV}$ |
| $\tau_e$ | Electron Thomson scattering optical depth | dimensionless |
| $v_{\rm pec}$ | Cluster line-of-sight peculiar velocity | $\text{km s}^{-1}$ |
| $D_A(z)$ | Angular diameter distance | $\text{Mpc}$ |
| $f_g$ | Cluster gas mass fraction $M_{\rm gas}/M_{\rm total}$ | dimensionless |
| $h, \Omega_M, \Omega_\Lambda$ | Dimensionless Hubble constant ($H_0 = 100h\text{ km s}^{-1}\text{ Mpc}^{-1}$), matter and vacuum energy densities | dimensionless |

## Data, Mocks & Tools Used
- [Planck Collaboration / CMB](../entities/planck.md) — Discussed as an upcoming space-based all-sky SZE survey at $\sim 5'$ resolution expected to detect $10^4\text{--}10^5$ clusters at $z < 1$.[^raw]
- **Sunyaev-Zel'dovich Array (SZA)** (`entities/sza`, candidate) — Interferometric array discussed for deep tens-of-square-degree SZE surveys and high-resolution follow-up when combined with OVRO.[^raw]
- **OVRO Array** (`entities/ovro`, candidate) — Interferometric array paired with SZA for high-resolution SZE follow-up observations.[^raw]

## Entities Mentioned
- [Planck Collaboration / CMB](../entities/planck.md) — All-sky satellite SZE survey benchmark (*Planck Surveyor*).[^raw]
- **Sunyaev-Zel'dovich Array (SZA)** (`entities/sza`, candidate) — Upcoming interferometric SZE survey instrument.[^raw]
- **OVRO Array** (`entities/ovro`, candidate) — Owens Valley Radio Observatory millimeter array for heterogeneous follow-up.[^raw]

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Thermal, kinetic, and polarized SZE formalism, relativistic corrections, and redshift independence.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $H_0$, $\Omega_M$, $\Omega_\Lambda$, $\sigma_8$, $w$, and primordial non-Gaussianity from SZE cluster counts and $f_g$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Theoretical mapping from primordial density fluctuations to cluster abundance $dn/dM(z)$ and its required $<10\%$ calibration accuracy.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZE, X-ray, weak/strong lensing, and optical velocity-dispersion diagnostics of cluster mass, $T_e$, and $f_g$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Non-gravitational gas heating, cooling, and entropy-floor evolution altering central ICM density and SZE survey yields.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Sensitivity of high-redshift SZE cluster abundance evolution and $D_A(z)$ to the dark energy equation of state.[^raw]

## Limitations & Caveats
- Precision cosmological constraints from large ($\sim 1000\text{ deg}^2$) SZE surveys are limited by systematic uncertainties in cluster structure, non-gravitational gas heating/cooling (entropy floor evolution), and the redshift evolution of the SZE–mass relation.[^raw]
- Theoretical uncertainties in the halo mass function must be reduced below $10\%$ and the redshift-dependent survey mass selection threshold calibrated to better than $5\%$ to avoid systematic bias exceeding statistical errors.[^raw]
- In the non-relativistic regime, the kinetic SZE has the same spectral shape as a primary CMB temperature fluctuation, complicating separation without multi-frequency or relativistic constraints.[^raw]
- SZE polarization signals ($\sim 10\text{--}100\text{ nK}$) lie well below the sensitivity of instrumentation available at the time of the review.[^raw]

## Key Figures
- `sze_cmb.eps` — Undistorted CMB blackbody spectrum compared with the SZE-distorted spectrum (scaled by $1000\times$ for illustration), showing the decrement below $\sim 218\text{ GHz}$ and increment above.[^raw]
- `mlim_inset_bw.eps` — Impact of ICM gas heating (entropy floor) versus no heating on SZE survey mass limits (inset) and redshift distributions (main panel) for a deep survey and a *Planck Surveyor*-like survey.[^raw]

[^raw]: Carlstrom, John E. (2002). "Cosmology with the Sunyaev-Zel'dovich Effect." 2002ARA&A..40..643C.
