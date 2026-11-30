---
type: Source
title: "Stable clustering, the halo model and non-linear cosmological power spectra"
description: "Demonstrates the breakdown of stable clustering using $256^3$-particle scale-free N-body simulations and introduces a halo-model-based fitting formula for the nonlinear matter power spectrum accurate to better than 7%."
tags: ["cosmology", "halo-model", "nonlinear-power-spectrum"]
aliases: ["2003MNRAS.341.1311S", "astro-ph/0207664"]
bibcode: "2003MNRAS.341.1311S"
arxiv: "astro-ph/0207664"
doi: "10.1046/j.1365-8711.2003.06503.x"
year: 2003
first_author: "Smith, R. E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:56:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2003MNRAS.341.1311S"
sources:
  - id: "raw"
    resource: "../../raw/2003MNRAS.341.1311S"
    title: "Stable clustering, the halo model and non-linear cosmological power spectra"
    author: "human:smith"
    last_modified: "2003-01-01T00:00:00Z"
---

# Smith (2003): Stable clustering, the halo model and non-linear cosmological power spectra

## Summary
This paper investigates the nonlinear gravitational evolution of the matter power spectrum $P(k)$ using a suite of $256^3$-particle cosmological $N$-body simulations with scale-free power-law initial spectra ($P(k) \propto k^n$ for $-2 \le n \le 0$) in both Einstein--de Sitter ($\Omega = 1$) and low-density ($\Omega < 1$ open and $\Omega + \Lambda = 1$) cosmologies.[^raw] By transforming the measured spectra under self-similarity scaling, the authors test the "stable clustering" hypothesis of Davis & Peebles (1977) and the analytic scaling formulae of Hamilton et al. (1991; HKLM), Jain, Mo & White (1995; JMW95), and Peacock & Dodds (1996; PD96).[^raw]

The simulations show that the nonlinear power spectrum on small scales is shallower than the stable clustering prediction, preferring $\Delta_{\rm NL}^2 \propto [\Delta_{\rm L}^2]^1$ rather than $\Delta_{\rm NL}^2 \propto [\Delta_{\rm L}^2]^{3/2}$.[^raw] Moreover, small-scale nonlinear power increases as both $n$ and $\Omega$ decrease in a manner poorly reproduced by PD96 and JMW95.[^raw] Physically, this breakdown of stable clustering arises because dark matter haloes continuously merge with systems of similar mass, disrupting virial equilibrium; in lower-$\Omega$ universes, mergers are less frequent, allowing haloes more time to virialize and steepening the small-scale slope.[^raw]

To replace the PD96 prescription, the authors construct a new fitting formula that fuses HKLM scaling with the [Halo Model](../concepts/halo-model.md), separating clustering into self-halo (1-halo) and halo-halo (2-halo) terms and generalizing to curved CDM spectra via an effective spectral index $n_{\rm eff}$ and spectral curvature $C$.[^raw] Calibrated against the scale-free simulations, the Virgo/GIF CDM simulations of Jenkins et al. (1998), and 2nd-order perturbation theory on large scales ($k < 0.15\,h\,\mathrm{Mpc}^{-1}$), the formula reproduces both scale-free and CDM power spectra to an rms error better than $7\%$.[^raw]

## Key Claims & Measurements
- **$256^3$ scale-free simulation suite:** Eight Einstein--de Sitter runs ($n = -2, -1.5, -1, 0$ with glass `r1` and grid `r2` starts) achieve a factor of $512$ improvement in mass resolution over Efstathiou et al. (1988), with energy errors between $0.04\%$ ($n=-2$) and $0.50\%$ ($n=0$).[^raw]
- **Self-similarity:** Scale-free simulations with $0 \ge n \ge -2$ obey self-similar evolution under the characteristic nonlinear wavenumber scaling $k_{\rm NL}(a) \propto a^{-2/(3+n)}$.[^raw]
- **Breakdown of stable clustering:** The Einstein--de Sitter nonlinear asymptote is shallower than the stable clustering prediction $\Delta_{\rm NL}^2 \propto [\Delta_{\rm L}^2]^{3/2}$, preferring $\Delta_{\rm NL}^2 \propto [\Delta_{\rm L}^2]^1$.[^raw]
- **Density-dependent small-scale slope:** For $\Omega < 1$, the small-scale nonlinear slope steepens as $\Omega$ decreases, following $\Delta^2(k) \propto k^{3(f_1-1)+\gamma_n}$ where $f_1$ increases as $\Omega$ decreases.[^raw]
- **Accuracy of the new halo-based fit:** The proposed fitting formula reproduces both the scale-free simulation data and the Jenkins et al. (1998) CDM simulations with an rms error better than $7\%$, significantly improving upon PD96 for $n=-2$, OCDM, and $\tau$CDM.[^raw]
- **Large-scale perturbation theory agreement:** Both the new fitting formula and PD96 match 2nd-order perturbation theory on large scales ($k < 0.1\,h\,\mathrm{Mpc}^{-1}$, calibrated up to $k < 0.15\,h\,\mathrm{Mpc}^{-1}$).[^raw]

## Key Equations & Formalism
- Dimensionless matter power spectrum (contribution to fractional density variance per $\ln k$):
  $$\Delta^2(k) \equiv \frac{d\sigma^2}{d\ln k} = \frac{V}{(2\pi)^3} 4\pi k^3 P(k)$$
  where $V$ is the normalization volume and $k$ is the comoving wavenumber.[^raw]
- Stable clustering correlation-function slope for $\Omega = 1$ and $P(k) \propto k^n$:
  $$\xi(r,t) \propto r^{-\gamma}, \qquad \gamma = \frac{3(3+n)}{5+n}$$
  where $\xi(r,t)$ is the two-point matter auto-correlation function at proper separation $r$.[^raw]
- HKLM / PD94 nonlinear wavenumber mapping:
  $$\Delta^2_{\rm NL}(k_{\rm NL}) = f_{\rm NL}\left[\Delta^2_{\rm L}(k_{\rm L})\right], \qquad k_{\rm NL} = \left[1 + \Delta^2_{\rm NL}(k_{\rm NL})\right]^{1/3} k_{\rm L}$$
  mapping linear wavenumber $k_{\rm L}$ and dimensionless power $\Delta^2_{\rm L}$ to nonlinear wavenumber $k_{\rm NL}$ and power $\Delta^2_{\rm NL}$.[^raw]
- Self-similar nonlinear scale evolution for power-law initial spectra in an Einstein--de Sitter universe:
  $$k_{\rm NL}(a) \propto a^{-2/(3+n)}$$
  defined by $\sigma^2(k_{\rm NL}, a) = 1$, where $a$ is the cosmological scale factor.[^raw]
- Nonlinear asymptotic power-law slope in the $\Omega < 1$ halo-based fitting formula:
  $$\Delta^2(k) \propto k^{3(f_1 - 1) + \gamma_n}$$
  where $f_1$ is an empirical function of $\Omega$ that increases as $\Omega$ decreases.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(k)$ | Matter power spectrum | $\mathrm{Mpc}^3\,h^{-3}$ |
| $\Delta^2(k)$ | Dimensionless matter power spectrum ($d\sigma^2 / d\ln k$) | dimensionless |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $\xi(r)$ | Two-point matter auto-correlation function | dimensionless |
| $\bar{\xi}(x)$ | Volume-averaged two-point correlation function within radius $x$ | dimensionless |
| $n$ | Initial power-law spectral index ($P(k) \propto k^n$) | dimensionless |
| $n_{\rm eff}$ | Effective spectral index at the nonlinear scale | dimensionless |
| $C$ | Spectral curvature parameter for curved (CDM) spectra | dimensionless |
| $k_{\rm NL}$ | Nonlinear wavenumber where $\sigma^2(k_{\rm NL}, a) = 1$ (also $k_0$) | $h\,\mathrm{Mpc}^{-1}$ |
| $\Omega$ | Matter density parameter relative to critical density | dimensionless |
| $\Lambda$ | Cosmological constant density parameter | dimensionless |
| $a(t)$ | Cosmological scale factor | dimensionless |
| $D(t)$ | Linear density growth factor | dimensionless |

## Data, Mocks & Tools Used
- **Virgo Consortium Scale-Free Simulations** (`entities/virgo-scale-free`, candidate) — $256^3$-particle $N$-body simulations with $P(k) \propto k^n$ ($n = -2, -1.5, -1, 0$) using glass (`r1`) and grid (`r2`) initial conditions in $\Omega = 1$, open, and $\Lambda$ models.[^raw]
- **Virgo CDM Simulations (J98)** (`entities/virgo-cdm`, candidate) — Four $L = 239.5\,h^{-1}\mathrm{Mpc}$ CDM simulations from Jenkins et al. (1998) at $z = 0, 0.5, 1.0, 2.0, 3.0$ used to calibrate and validate the CDM fit.[^raw]
- **GIF Simulations** (`entities/gif-simulations`, candidate) — Smaller-box, higher-resolution CDM simulations used to test the fitting formula at $k > 0.5\,h\,\mathrm{Mpc}^{-1}$.[^raw]

## Entities Mentioned
- **Virgo Consortium** (`entities/virgo-consortium`, candidate) — Collaboration responsible for the cosmological $N$-body simulation programme.[^raw]
- **Virgo CDM Simulations (J98)** (`entities/virgo-cdm`, candidate) — Large-volume CDM simulation suite used for calibration.[^raw]
- **GIF Simulations** (`entities/gif-simulations`, candidate) — Small-box high-resolution CDM simulation suite.[^raw]

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Analytic framework decomposing nonlinear clustering into 1-halo (self-halo) and 2-halo (halo-halo) terms, fused with HKLM scaling in the new fitting formula.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Core ingredient of the halo model (Press--Schechter, Sheth--Tormen, Jenkins et al. 2001) whose merger-driven evolution breaks stable clustering.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Halo density profile parameterization cited alongside Moore et al. (1999) for small-scale 1-halo clustering.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak gravitational lensing application motivating accurate nonlinear matter power spectrum predictions where PD96 showed deficiencies.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Referenced via spectra containing baryonic features (Meiksin, White & Peacock 1999) that the formalism can accommodate.[^raw]

## Limitations & Caveats
- Fitting coefficients were calibrated over restricted scale and amplitude ranges ($k/k_\sigma > 0.3$ for scale-free runs; $k > 0.3$ and $k > 0.5\,h\,\mathrm{Mpc}^{-1}$ for large- and small-box CDM runs above the discreteness limit; $k < 0.15\,h\,\mathrm{Mpc}^{-1}$ for 2nd-order perturbation theory).[^raw]
- For the $n = -2$ open ($\Omega < 1$) model, the new fitting formula still underpredicts power in the quasi-linear regime.[^raw]
- Empirical $\Omega$-dependent functions ($f_1, f_2, f_3$) were introduced to model the cosmology dependence of low-mass halo collapse redshifts rather than deriving them analytically.[^raw]
- The formalism models two-point statistics only and does not capture phase information or higher-order shape statistics such as the bispectrum.[^raw]

## Key Figures
- `fig16.1.eps` — Ratio of evolved nonlinear power to linear power for two CDM models with $\Gamma = 0.2$ compared against 2nd-order perturbation theory and PD96.[^raw]
- `fig16.2.eps` — Same comparison to 2nd-order perturbation theory and PD96 for CDM models with $\Gamma = 0.5$.[^raw]
- `fig3.1.eps`, `fig3.2.eps`, `fig4.1.eps`, `fig4.2.eps`, `fig10.1.eps`, `fig10.2.eps`, `fig10.3.eps`, `fig11.1.eps`, `fig11.2.eps`, `fig12.1.eps`, `fig12.2.eps`, `fig13.1.eps`, `fig13.2.eps` — Additional extracted figure files present in the raw archive (captions not included in the truncated text excerpt).[^raw]

[^raw]: Smith, R. E. (2003). "Stable clustering, the halo model and non-linear cosmological power spectra." 2003MNRAS.341.1311S.
