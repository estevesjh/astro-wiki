---
type: Source
title: "Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models"
description: "Implements the 1+3 covariant line-of-sight integration method in a Fortran 90 code based on CMBFAST to compute scalar and tensor CMB temperature and polarization power spectra in closed FRW models."
tags: ["cosmology", "cmb", "cmb-polarization"]
aliases: ["2000ApJ...538..473L", "astro-ph/9911177"]
bibcode: "2000ApJ...538..473L"
arxiv: "astro-ph/9911177"
doi: "10.48550/arXiv.astro-ph/9911177"
year: 2000
first_author: "Lewis, Antony"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:23Z }
resource: "https://ui.adsabs.harvard.edu/abs/2000ApJ...538..473L"
sources:
  - id: "raw"
    resource: "../../raw/2000ApJ...538..473L"
    title: "Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models"
    author: "human:lewis"
    last_modified: "2000-01-01T00:00:00Z"
---

# Lewis (2000): Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models

## Summary
Joint analyses of cosmic microwave background (CMB) and Type Ia supernovae observations indicate that the total energy density is $\Omega_{\mathrm{tot}} \equiv \Omega_{\mathrm{m}} + \Omega_\Lambda = 1 \pm 0.2$, making closed Friedmann-Robertson-Walker (FRW) models ($\Omega_{\mathrm{tot}} > 1$) a crucial region of parameter space for maximum-likelihood searches.[^raw] Prior parameter studies relied on analytical approximations in the closed regime because existing fast Boltzmann codes such as [CMBFAST](../entities/cmbfast.md) did not yet support positive spatial curvature, while earlier direct Boltzmann integrations for closed models omitted polarization.[^raw]

This paper presents a numerical implementation of the linearized 1+3 covariant radiative-transfer and perturbation equations in open, flat, and closed FRW backgrounds, extending the line-of-sight integration algorithm of [CMBFAST](../entities/cmbfast.md) version 2.4.1.[^raw] The authors evolve projected symmetric trace-free (PSTF) tensor multipoles for intensity ($I_{A_\ell}$) and electric/magnetic linear polarization ($\mathcal{E}_{A_\ell}$, $\mathcal{B}_{A_\ell}$) in the cold dark matter (CDM) rest frame, compute hyperspherical Bessel functions via differential equation integration with recursive or WKB starting values, and support adiabatic, two types of isocurvature, and non-parametric primordial initial conditions.[^raw]

Using this Fortran 90 code, the authors present the first calculations of scalar and tensor CMB polarization power spectra in closed FRW models and compare a closed $\Lambda$CDM model ($\Omega_{\mathrm{tot}} = 1.2$, $\Omega_\Lambda = 0.8$) against a flat model ($\Omega_{\mathrm{tot}} = 1$, $\Omega_\Lambda = 0.6$) with identical physical densities $\Omega_{\mathrm{m}} H_0^2$ and $\Omega_{\mathrm{b}} H_0^2$.[^raw] On small angular scales, the spectra obey an approximate angular-diameter-distance scaling $C_\ell \rightarrow C_{\alpha\ell}$, whereas on large scales the late-time integrated Sachs-Wolfe effect enhances low-$\ell$ scalar power in the closed model and the discrete $\nu \geq 3$ cutoff suppresses the tensor intensity quadrupole.[^raw]

## Key Claims & Measurements
- Current CMB and Type Ia supernovae constraints motivate fast, accurate CMB calculations across at least $0.4 < \Omega_{\mathrm{tot}} < 1.6$ around $\Omega_{\mathrm{tot}} \equiv \Omega_{\mathrm{m}} + \Omega_\Lambda = 1 \pm 0.2$.[^raw]
- In closed FRW models, regular eigenfunctions of the comoving Laplacian are discrete with integer $\nu \geq 1$ for scalars ($\nu = 1$ does not contribute to perturbations; $\nu = 2$ represents only isocurvature modes contributing solely to the CMB dipole) and integer $\nu \geq 3$ for tensors.[^raw]
- Because a given discrete wavenumber $\nu \geq 3$ only contributes to multipoles $\ell < \nu$, the Boltzmann hierarchies truncate at finite $\ell$ in closed models.[^raw]
- Requiring the development angle $\chi = \sqrt{|K|}\eta_0 < \pi$ permits calculations up to $\Omega_{\mathrm{tot}} \approx 1.7$ for $\Omega_{\mathrm{m}} \approx 0.4$.[^raw]
- The code agrees with [CMBFAST](../entities/cmbfast.md) v2.4.1 for open and flat models, and agrees well into the damping tail with a pre-release closed-model version of [CMBFAST](../entities/cmbfast.md).[^raw]
- Comparing closed ($\Omega_{\mathrm{tot}} = 1.2$, $\Omega_\Lambda = 0.8$) and flat ($\Omega_{\mathrm{tot}} = 1$, $\Omega_\Lambda = 0.6$) $\Lambda$CDM models with $\Omega_{\mathrm{m}} = 0.4$, $\Omega_{\mathrm{b}} = 0.045$, $H_0 = 65\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, and no reionization, small-scale spectra scale approximately as $C_\ell \rightarrow C_{\alpha\ell}$, while at low $\ell$ the closed model exhibits enhanced scalar power from the late-time integrated Sachs-Wolfe effect and a suppressed tensor intensity quadrupole due to curvature terms and the $\nu = 3$ infrared cutoff (avoiding the open-model infrared divergence for scale-invariant $\mathcal{P}_{\mathrm{T}}(\nu) = \mathrm{constant}$).[^raw]

## Key Equations & Formalism
- Linearized 1+3 covariant evolution of intensity PSTF multipoles $I_{A_\ell}$:
  $$\dot{I}_{A_\ell} + \frac{4}{3}\Theta I_{A_\ell} + \mathrm{D}^b I_{bA_\ell} - \frac{\ell}{(2\ell+1)}\mathrm{D}_{\langle a_\ell}I_{A_{\ell-1}\rangle} + \frac{4}{3} \delta_\ell^1 I A_{a_1} - \frac{8}{15} \delta_\ell^2 I \sigma_{a_1 a_2} = -n_{\mathrm{e}} \sigma_{\mathrm{T}}\left[I_{A_\ell} -\delta_\ell^0 I - \frac{4}{3} \delta_\ell^1 I v_{a_1} - \frac{1}{10} \delta_\ell^2( I_{a_1 a_2} + 6 \mathcal{E}_{a_1 a_2})\right]$$
  where $\Theta$ is the expansion of the 4-velocity $u^a$, $\sigma_{ab}$ is the shear, $A_a$ is the acceleration, $\mathrm{D}^a$ is the totally projected covariant derivative, an overdot denotes the covariant derivative along $u^a$, $n_{\mathrm{e}}$ is the electron number density, $v^a$ is the baryon/electron relative velocity, and $\sigma_{\mathrm{T}}$ is the Thomson cross section.[^raw]
- Linearized 1+3 covariant evolution of electric ($\mathcal{E}_{A_\ell}$) and magnetic ($\mathcal{B}_{A_\ell}$) linear polarization multipoles:
  $$\dot{\mathcal{E}}_{A_\ell} + \frac{4}{3}\Theta \mathcal{E}_{A_\ell} + \frac{(\ell+3)(\ell-1)}{(\ell+1)^2}\mathrm{D}^b \mathcal{E}_{b A_\ell} -\frac{\ell}{(2\ell+1)} \mathrm{D}_{\langle a_\ell}\mathcal{E}_{A_{\ell-1}\rangle}-\frac{2}{(\ell+1)} \mathrm{curl}\,\mathcal{B}_{A_\ell} = -n_{\mathrm{e}}\sigma_{\mathrm{T}}\left[\mathcal{E}_{A_\ell}-\frac{1}{10} \delta_{\ell}^{2} (I_{a_1 a_2} + 6 \mathcal{E}_{a_1 a_2})\right]$$
  $$\dot{\mathcal{B}}_{A_\ell} + \frac{4}{3}\Theta \mathcal{B}_{A_\ell} + \frac{(\ell+3)(\ell-1)}{(\ell+1)^2}\mathrm{D}^b \mathcal{B}_{b A_\ell} -\frac{\ell}{(2\ell+1)} \mathrm{D}_{\langle a_\ell} \mathcal{B}_{A_{\ell-1} \rangle} + \frac{2}{(\ell+1)} \mathrm{curl}\,\mathcal{E}_{A_\ell} = -n_{\mathrm{e}} \sigma_{\mathrm{T}} \mathcal{B}_{A_\ell}$$
  where $\mathrm{curl}\,\mathcal{E}_{A_\ell} \equiv \epsilon_{bc\langle a_\ell}\mathrm{D}^b \mathcal{E}_{A_{\ell-1}\rangle}{}^c$ couples electric and magnetic modes.[^raw]
- Dimensionless intensity angular power spectrum:
  $$C_\ell^{II} = \frac{4\pi}{(4I)^2}\frac{(2\ell)!}{(-2)^\ell(\ell!)^2} \langle I_{A_\ell} I^{A_\ell} \rangle$$
  with $C_\ell^{\mathcal{E}\mathcal{E}}$, $C_\ell^{\mathcal{B}\mathcal{B}}$, and $C_\ell^{I\mathcal{E}}$ defined analogously by including a factor of $\sqrt{(\ell+1)(\ell+2)/[\ell(\ell-1)]}$ per polarization factor.[^raw]
- Super-Hubble primordial power conventions for scalar (comoving 3-Ricci scalar gradient $\tilde{D}_a\tilde{R}^{(3)}$) and tensor (electric Weyl tensor $E_{ab}$) modes in closed models:
  $$\langle |\tilde{D}_a \tilde{R}^{(3)}|^2 \rangle \propto \sum_{\nu \geq 3}\left(\frac{k}{S}\right)^6\left(\frac{\nu^2-4}{\nu^2-1}\right)^2\frac{\nu \mathcal{P}_{\mathrm{S}}(\nu)}{(\nu^2-1)}, \qquad \langle E_{ab}E^{ab} \rangle \propto \sum_{\nu \geq 3} \left(\frac{k}{S}\right)^4 \frac{(\nu^2-4)}{\nu^2}\left(\frac{\nu^2-1}{\nu^2-3}\right)^2 \frac{\nu \mathcal{P}_{\mathrm{T}}(\nu)}{(\nu^2-1)}$$
  where $\mathcal{P}_{\mathrm{S}}(\nu)$ and $\mathcal{P}_{\mathrm{T}}(\nu)$ are the scalar and tensor primordial power spectra, $S$ is the scale factor, and $k$ is the Laplacian eigenvalue parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{tot}}$ | Total energy density parameter ($\Omega_{\mathrm{m}} + \Omega_\Lambda$) | dimensionless |
| $\Omega_{\mathrm{m}}, \Omega_{\mathrm{b}}, \Omega_\Lambda$ | Matter, baryon, and cosmological constant density parameters | dimensionless |
| $H_0$ | Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $u^a$ | Timelike 4-velocity field (set to CDM rest frame) | dimensionless ($u^a u_a = 1$ / normalized) |
| $I_{A_\ell}$ | PSTF intensity multipole tensor of rank $\ell$ | intensity units |
| $\mathcal{E}_{A_\ell}, \mathcal{B}_{A_\ell}$ | PSTF electric and magnetic linear polarization multipoles | intensity units |
| $C_\ell^{II}, C_\ell^{\mathcal{E}\mathcal{E}}, C_\ell^{\mathcal{B}\mathcal{B}}$ | Dimensionless CMB intensity and $E$/$B$-mode polarization power spectra | dimensionless |
| $\nu$ | Dimensionless discrete wavenumber ($\nu^2 = (k^2+K)/|K|$ scalar; $(k^2+3K)/|K|$ tensor) | integer ($\nu \geq 3$ for $\ell \geq 2$) |
| $K, S$ | Spatial curvature constant ($6K/S^2$ is background 3-curvature) and scale factor | length$^{-2}$, dimensionless |
| $\chi$ | Development angle ($\chi = \sqrt{|K|}\eta_0$) | radians |
| $\mathcal{P}_{\mathrm{S}}(\nu), \mathcal{P}_{\mathrm{T}}(\nu)$ | Scalar and tensor primordial power spectra | dimensionless |
| $n_{\mathrm{e}}, \sigma_{\mathrm{T}}$ | Rest-frame electron number density and Thomson cross section | $\mathrm{cm^{-3}}$, $\mathrm{cm^2}$ |

## Data, Mocks & Tools Used
- [CMBFAST](../entities/cmbfast.md) — version 2.4.1 serves as the codebase foundation for the Fortran 90 line-of-sight implementation and as a validation benchmark in open and flat models, alongside a pre-release closed-model version.[^raw]
- **WKB Hyperspherical Bessel Routine** (`entities/wkb-bessel-code`, candidate) — WKB approximation code (from Arthur Kosowsky) used alongside recursive evaluation to initialize hyperspherical Bessel function integration.[^raw]

## Entities Mentioned
- [CMBFAST](../entities/cmbfast.md) — reference line-of-sight Boltzmann code extended to closed FRW geometries.[^raw]

## Concepts Covered
- **CMB Anisotropies** (`concepts/cmb-anisotropies`, candidate) — computation of scalar and tensor temperature power spectra $C_\ell^{II}$ in closed FRW models.[^raw]
- **CMB Polarization** (`concepts/cmb-polarization`, candidate) — first calculation of scalar $C_\ell^{\mathcal{E}\mathcal{E}}$ and tensor $C_\ell^{\mathcal{E}\mathcal{E}}, C_\ell^{\mathcal{B}\mathcal{B}}$ polarization power spectra in closed FRW geometries.[^raw]
- **1+3 Covariant Perturbation Formalism** (`concepts/covariant-perturbation-theory`, candidate) — gauge-invariant PSTF multipole formulation of polarized radiative transfer and linearized Einstein-Boltzmann equations.[^raw]
- **Line-of-Sight Integration** (`concepts/line-of-sight-integration`, candidate) — efficient integral solution of mode-expanded Boltzmann hierarchies using hyperspherical Bessel functions.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — $\Lambda$CDM background models with $\Omega_\Lambda$ and late-time integrated Sachs-Wolfe enhancement on large scales.[^raw]

## Limitations & Caveats
- The implementation assumes the development angle satisfies $\chi = \sqrt{|K|}\eta_0 < \pi$, limiting calculations to $\Omega_{\mathrm{tot}} \lesssim 1.7$ for $\Omega_{\mathrm{m}} \approx 0.4$; near $\chi \approx \pi$, lines of sight converge at the antipodal point near last scattering and the power spectrum becomes featureless.[^raw]
- Only linear polarization is modeled, as circular polarization is not generated by Thomson scattering.[^raw]
- The example results in Figure 1 assume no reionization.[^raw]
- For large $\nu$, Boltzmann hierarchies are artificially truncated at lower $\ell$ for source computation, requiring care to avoid spurious reflection of power.[^raw]

## Key Figures
- `plot.eps` — Scalar (left) and tensor (right) CMB intensity ($C_\ell^{II}$), electric polarization ($C_\ell^{\mathcal{E}\mathcal{E}}$), and magnetic polarization ($C_\ell^{\mathcal{B}\mathcal{B}}$) power spectra comparing a closed $\Lambda$CDM model ($\Omega_{\mathrm{tot}}=1.2$, $\Omega_\Lambda=0.8$) and a flat model ($\Omega_{\mathrm{tot}}=1$, $\Omega_\Lambda=0.6$) with $\Omega_{\mathrm{m}}=0.4$, $\Omega_{\mathrm{b}}=0.045$, and $H_0=65\;\mathrm{km\,s^{-1}\,Mpc^{-1}}$, normalized to unity at $\ell=10$.[^raw]

[^raw]: Lewis, Antony (2000). "Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models." 2000ApJ...538..473L.
