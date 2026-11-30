---
type: Source
title: "Baryonic Features in the Matter Transfer Function"
description: "Physically motivated fitting formulae and scaling relations for the linear matter transfer function in adiabatic CDM-plus-baryon cosmologies, isolating acoustic oscillations, Silk damping, and intermediate-scale power suppression."
tags: ["cosmology", "baryon-acoustic-oscillations", "matter-transfer-function"]
aliases: ["1998ApJ...496..605E", "astro-ph/9709112"]
bibcode: "1998ApJ...496..605E"
arxiv: "astro-ph/9709112"
doi: "10.1086/305424"
year: 1998
first_author: "Eisenstein, Daniel J."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:48:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/1998ApJ...496..605E"
sources:
  - id: "raw"
    resource: "../../raw/1998ApJ...496..605E"
    title: "Baryonic Features in the Matter Transfer Function"
    author: "human:eisenstein"
    last_modified: "1998-01-01T00:00:00Z"
---

# Eisenstein (1998): Baryonic Features in the Matter Transfer Function

## Summary
Eisenstein and Hu (1998) develop analytic scaling relations and fitting formulae for the linear matter transfer function $T(k)$ in adiabatic cold dark matter (CDM) plus baryon cosmologies.[^raw] Anchored to the exact small-scale analytic solutions of Hu & Sugiyama (1996) and calibrated against numerical Boltzmann integrations from CMBfast, their formulation separates the physical effects of acoustic oscillations, Compton drag, velocity overshoot, baryon infall, adiabatic damping, Silk damping, and CDM growth suppression.[^raw]

The authors demonstrate that while baryonic acoustic oscillations are prominent when the baryon fraction satisfies $\Omega_b/\Omega_0 \gtrsim \Omega_0 h^2 + 0.2$, the primary effect in lower-baryon-fraction cosmologies is a sharp suppression of power below the sound horizon at the drag epoch.[^raw] They show that this transition around the sound horizon cannot be accurately modeled by a constant rescaling of the shape parameter $\Gamma$, and instead provide an improved scale-dependent effective shape parameter $\Gamma_{\rm eff}(k)$ alongside a simpler, 1%-accurate fitting form $T_0$ for the zero-baryon transfer function.[^raw]

## Key Claims & Measurements
- The full CDM-plus-baryon transfer function fitting formula achieves fractional accuracy better than $10\%$ in fully baryonic models and better than $\sim 5\%$ in cosmologies with $\Omega_b/\Omega_0 \lesssim 0.5$ across the large-scale structure regime.[^raw]
- The zero-baryon transfer function $T_0$ agrees with numerical CMBfast calculations to $1\%$ throughout the CMB and large-scale structure regimes.[^raw]
- Baryonic acoustic oscillations produce $>20\%$ modulation in power when $\Omega_b/\Omega_0 \gtrsim \Omega_0 h^2 + 0.2$, whereas for $\Omega_b/\Omega_0 \lesssim \Omega_0 h^2 + 0.2$ the oscillatory modulation is $\lesssim 20\%$ in power and the dominant effect is a sharp suppression below the sound horizon $s$.[^raw]
- The drag epoch $z_d$ is phenomenologically reduced by a factor of $0.96$ relative to Hu & Sugiyama (1996), and the Silk damping wavenumber $k_{\rm Silk}$ incorporates a $\pm 20\%$ phenomenological correction relative to that work; for $\Omega_b h^2 \lesssim 0.03$, the drag epoch follows photon last scattering, making the sound and Silk scales in the matter transfer function larger than those in the CMB.[^raw]
- A constant shift in the shape parameter $\Gamma$ fails to reproduce the steepening of the bend from $T \approx 1$ to $T \propto k^{-2}$ near the sound horizon $s/\pi$, a signature within the sensitivity of surveys such as [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) and [2dF Galaxy Redshift Survey](../entities/2df.md).[^raw]

## Key Equations & Formalism
- **Equality redshift and wavenumber** (for three massless neutrino species and $T_{\rm CMB} = 2.7\Theta_{2.7}\,{\rm K}$):
  $$z_{\rm eq} = 2.50\times 10^4\,\Omega_0 h^2\,\Theta_{2.7}^{-4}, \qquad k_{\rm eq} = (2\Omega_0 H_0^2 z_{\rm eq})^{1/2} = 7.46\times 10^{-2}\,\Omega_0 h^2\,\Theta_{2.7}^{-2}\,{\rm Mpc}^{-1}$$
  where $\Omega_0 = \Omega_b + \Omega_c$ is the total matter density parameter and $h \equiv H_0/(100\,{\rm km\,s^{-1}\,Mpc^{-1}})$.[^raw]
- **Sound horizon at the Compton drag epoch $z_d$**:
  $$s = \int_0^{t(z_d)} c_s (1+z)\,dt = \frac{2}{3 k_{\rm eq}}\sqrt{\frac{6}{R_{\rm eq}}}\ln\frac{\sqrt{1+R_d}+\sqrt{R_d+R_{\rm eq}}}{1+\sqrt{R_{\rm eq}}}$$
  where $c_s = 1/\sqrt{3(1+R)}$, $R = 31.5\,\Omega_b h^2\,\Theta_{2.7}^{-4}\,(z/10^3)^{-1}$ is the baryon-to-photon momentum density ratio, and $R_d \equiv R(z_d)$, $R_{\rm eq} \equiv R(z_{\rm eq})$.[^raw]
- **Silk damping wavenumber**:
  $$k_{\rm Silk} = 1.6\,(\Omega_b h^2)^{0.52}(\Omega_0 h^2)^{0.73}\left[1 + (10.4\,\Omega_0 h^2)^{-0.95}\right]\,{\rm Mpc}^{-1}$$
  characterizing photon-baryon diffusion damping on small scales.[^raw]
- **Small-scale CDM and baryon transfer functions**:
  $$T(k) = \frac{\Omega_b}{\Omega_0}T_b(k) + \frac{\Omega_c}{\Omega_0}T_c(k), \qquad T_c \rightarrow \alpha_c\frac{\ln(1.8\beta_c q)}{14.2 q^2}, \qquad T_b \rightarrow \alpha_b\frac{\sin(ks)}{ks}{\cal D}(k)$$
  where $q = k/(13.41 k_{\rm eq})$, $\alpha_c$ and $\beta_c$ parameterize CDM growth suppression, $\alpha_b$ is the baryon velocity-overshoot amplitude, and ${\cal D}(k)$ encodes Silk damping.[^raw]
- **Scale-dependent effective shape parameter (non-oscillatory approximation)**:
  $$\Gamma_{\rm eff}(k) = \Omega_0 h\left(\alpha_\Gamma + \frac{1-\alpha_\Gamma}{1 + (0.43 k s)^4}\right), \qquad \alpha_\Gamma = 1 - 0.328\ln(431\,\Omega_0 h^2)\frac{\Omega_b}{\Omega_0} + 0.38\ln(22.3\,\Omega_0 h^2)\left(\frac{\Omega_b}{\Omega_0}\right)^2$$
  approximating the suppressed transfer function as $T(k) \approx T_0(q_{\rm eff})$ away from strong acoustic oscillations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T(k)$ | Linear matter transfer function | dimensionless, $T(k\to 0)=1$ |
| $T_0$ | Zero-baryon transfer function | dimensionless |
| $T_c, T_b$ | CDM and baryon sector transfer functions | dimensionless |
| $k$ | Comoving wavenumber | ${\rm Mpc}^{-1}$ |
| $k_{\rm eq}$ | Particle horizon wavenumber at matter-radiation equality | ${\rm Mpc}^{-1}$ |
| $k_{\rm Silk}$ | Silk damping wavenumber | ${\rm Mpc}^{-1}$ |
| $s$ | Comoving sound horizon at the drag epoch | ${\rm Mpc}$ |
| $z_{\rm eq}, z_d$ | Redshifts of matter-radiation equality and Compton drag epoch | dimensionless |
| $R, R_d$ | Baryon-to-photon momentum density ratio ($3\rho_b/4\rho_\gamma$), and value at $z_d$ | dimensionless |
| $\Omega_0, \Omega_b, \Omega_c$ | Present total matter, baryon, and CDM density parameters | dimensionless |
| $\Theta_{2.7}$ | CMB temperature scaled to $2.7\,{\rm K}$ ($T_{\rm CMB}/2.7\,{\rm K}$) | dimensionless |
| $q$ | Wavenumber scaled by equality scale, $k/(13.41 k_{\rm eq})$ | dimensionless |
| $\Gamma_0, \Gamma_{\rm eff}$ | Zero-baryon shape parameter ($\Omega_0 h$) and scale-dependent effective shape | dimensionless |
| $\alpha_c, \alpha_b, \alpha_\Gamma$ | CDM, baryon, and $\Gamma$ suppression factors | dimensionless |

## Data, Mocks & Tools Used
- [CMBfast](../entities/cmbfast.md) — numerical Boltzmann code used to compute exact linear transfer functions for calibrating and validating the fitting formulae.[^raw]
- [COBE](../entities/cobe.md) — FIRAS CMB temperature measurement ($T_{\rm CMB} = 2.728 \pm 0.004\,{\rm K}$ at 95% confidence) and 4-year anisotropy power-spectrum normalization $\delta_H$ (with $7\%$ $1\sigma$ statistical uncertainty).[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — upcoming galaxy redshift survey expected to be sensitive to baryon-induced deviations from a single-$\Gamma$ transfer function.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — upcoming galaxy redshift survey cited alongside SDSS for precision tests of the intermediate-scale transfer function shape.[^raw]
- [CMBfast](../entities/cmbfast.md) — reference Boltzmann solver for 1%-accurate numerical transfer functions.[^raw]
- [COBE](../entities/cobe.md) — satellite mission providing $T_{\rm CMB}$ and large-scale power-spectrum normalization.[^raw]

## Concepts Covered
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — pre-recombination acoustic waves in the photon-baryon fluid frozen at the drag epoch $z_d$ with phase $ks$ via velocity overshoot.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — cosmological constant $\Lambda$ enters late-time growth factor $D_1(z)$ and COBE normalization $\delta_H$, while leaving the transfer function shape unaffected.[^raw]
- **Matter Transfer Function** (`concepts/matter-transfer-function`, candidate) — linear-theory ratio of late-time to primordial density perturbations separating CDM and baryon sectors.[^raw]
- **Silk Damping** (`concepts/silk-damping`, candidate) — small-scale exponential damping of baryon perturbations due to photon diffusion and Compton drag prior to decoupling.[^raw]

## Limitations & Caveats
- The fitting formulae fix the CMB temperature to the COBE FIRAS value ($\Theta_{2.7}$) and assume three massless neutrino species; variations in $\Theta_{2.7}$ or massive neutrinos are not included in the fits.[^raw]
- Near $k \gtrsim k_{\rm Silk}$, strong Silk damping slightly raises the freeze-out redshift of acoustic oscillations, reducing $s$ by a few percent; this phase shift is neglected in the fitting formula.[^raw]
- The non-oscillatory $\Gamma_{\rm eff}(k)$ approximation omits the acoustic wiggles and the power contributed by the square of the oscillatory term $T(k)^2$, so it is not accurate for $\Omega_b/\Omega_0 \gtrsim 0.5$.[^raw]
- The small-scale asymptote $\Gamma_{\rm eff} = \alpha_\Gamma \Omega_0 h$ reflects an overall amplitude suppression rather than a pure shape shift and should not be conflated with $\Gamma$ fitted from unnormalized redshift-survey power spectra without COBE normalization.[^raw]
- The full fitting formula is accurate to $5\text{--}10\%$ rather than the $\sim 1\%$ precision of full Boltzmann codes such as CMBfast, which should be used when percent-level accuracy is required.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Eisenstein, Daniel J. (1998). "Baryonic Features in the Matter Transfer Function." 1998ApJ...496..605E.
