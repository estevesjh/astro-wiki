---
type: Source
title: "Detection of the Baryon Acoustic Peak in the Large-Scale Correlation Function of SDSS Luminous Red Galaxies"
description: "First clear (3.4-sigma) detection of the baryon acoustic oscillation peak at 100 h^-1 Mpc in the large-scale redshift-space correlation function of 46,748 SDSS luminous red galaxies, providing a geometric standard ruler at z = 0.35."
tags: ["cosmology", "baryon-acoustic-oscillations", "large-scale-structure"]
aliases: ["2005ApJ...633..560E", "astro-ph/0501171"]
bibcode: "2005ApJ...633..560E"
arxiv: "astro-ph/0501171"
doi: "10.1086/466512"
year: 2005
first_author: "Eisenstein, Daniel J."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:39Z }
resource: "https://ui.adsabs.harvard.edu/abs/2005ApJ...633..560E"
sources:
  - id: "raw"
    resource: "../../raw/2005ApJ...633..560E"
    title: "Detection of the Baryon Acoustic Peak in the Large-Scale Correlation Function of SDSS Luminous Red Galaxies"
    author: "human:eisenstein"
    last_modified: "2005-01-01T00:00:00Z"
---

# Eisenstein (2005): Detection of the Baryon Acoustic Peak in the Large-Scale Correlation Function of SDSS Luminous Red Galaxies

## Summary

This paper measures the large-scale two-point redshift-space correlation function of a spectroscopic sample of 46,748 luminous red galaxies (LRGs) from the Sloan Digital Sky Survey (SDSS), covering $3816\;\mathrm{deg}^2$ and a comoving volume of $0.72\;h^{-3}\,\mathrm{Gpc}^3$ over $0.16 < z < 0.47$.[^raw] Because the LRG sample targets luminous early-type galaxies with $-23.2 < M_g < -21.2$ ($h=1$, passively evolved to $z=0.3$) at a sparse comoving number density $n \sim 10^{-4}\;h^3\,\mathrm{Mpc}^{-3}$, it achieves an effective volume $\sim 4$ times larger than previous redshift surveys on linear scales.[^raw]

Using the Landy-Szalay estimator and random catalogs at least 16 times larger than the data, the authors detect a well-defined acoustic peak at $100\;h^{-1}\,\mathrm{Mpc}$ separation at $3.4\,\sigma$ significance.[^raw] The location, width, and amplitude of the peak closely match predictions for the imprint of recombination-epoch baryon acoustic oscillations (BAO) on the low-redshift matter distribution, providing direct evidence for linear gravitational growth from $z \approx 1000$ to the present and for the existence of non-baryonic dark matter at recombination.[^raw]

Combining the BAO standard ruler at the sample's typical redshift $z = 0.35$ with the angular scale of cosmic microwave background (CMB) anisotropies yields a purely geometric measurement of the distance ratio $D_V(0.35)/D_M(1089)$ to better than $4\%$ precision and the absolute distance $D_V(0.35)$ to $5\%$ precision.[^raw] Together with the broadband shape of the correlation function ($\Omega_m h^2$), these measurements break the CMB angular-diameter distance degeneracy, tightly constrain spatial curvature $\Omega_K$, and provide independent geometric evidence for dark energy.[^raw]

## Key Claims & Measurements

- **Survey sample and volume:** 46,748 SDSS LRGs over $3816\;\mathrm{deg}^2$ in $0.16 < z < 0.47$, spanning $0.72\;h^{-3}\,\mathrm{Gpc}^3$ with typical redshift $z = 0.35$ and nearly constant comoving number density out to $z = 0.36$.[^raw]
- **Effective volume:** $V_{\mathrm{eff}}(k) = 0.13\;h^{-3}\,\mathrm{Gpc}^3$ at $P = 10^4\;h^{-3}\,\mathrm{Mpc}^3$ ($k \approx 0.15\;h\,\mathrm{Mpc}^{-1}$), $0.38\;h^{-3}\,\mathrm{Gpc}^3$ at $P = 4 \times 10^4\;h^{-3}\,\mathrm{Mpc}^3$ ($k \approx 0.05\;h\,\mathrm{Mpc}^{-1}$), and $0.55\;h^{-3}\,\mathrm{Gpc}^3$ at $P = 10^5\;h^{-3}\,\mathrm{Mpc}^3$ ($k \approx 0.02\;h\,\mathrm{Mpc}^{-1}$), outperforming prior surveys by a factor of $\sim 4$ on linear scales.[^raw]
- **Detection of the baryon acoustic peak:** Clear detection at $3.4\,\sigma$ significance of a peak in the LRG correlation function at $100\;h^{-1}\,\mathrm{Mpc}$ separation, consistent with $\Lambda$CDM predictions from WMAP CMB data.[^raw]
- **Distance ratio to recombination:** $R_{0.35} = D_V(0.35)/D_M(1089) = 0.0979 \pm 0.0036$ ($< 4\%$ fractional precision), ruling out an Einstein-de Sitter ($\Omega_m = 1$) universe ($R_{0.35} = 0.133$) at nominally $10\,\sigma$.[^raw]
- **Physical matter density:** From the broadband shape of the LRG correlation function alone (assuming $\Omega_b h^2 = 0.024$), $\Omega_m h^2 = 0.130(n/0.98)^{1.2} \pm 0.010$ ($8\%$ precision), in agreement with CMB measurements.[^raw]
- **Absolute distance to $z = 0.35$:** $D_V(0.35) = 1370 \pm 64\;\mathrm{Mpc}$ ($5\%$ precision), and the $H_0$-independent combination $D_V(0.35)\sqrt{\Omega_m H_0^2}/(0.35c)$ is measured to $4\%$ precision.[^raw]
- **Matter density constraint:** Independent of the CMB acoustic scale, $\Omega_m = 0.273 \pm 0.025 + 0.123(1 + w_0) + 0.137\Omega_K$, where $w_0$ is the effective dark energy equation of state over $0 < z < 0.35$.[^raw]
- **Spatial curvature and dark energy:** Including the CMB acoustic scale yields $\Omega_K = -0.010 \pm 0.009$ for a cosmological constant ($w = -1$), and a constraint on constant $w$ with precision $\sim 0.2$.[^raw]

## Key Equations & Formalism

- **Effective survey volume:**
  $$V_{\mathrm{eff}}(k) = \int d^3r \left( \frac{n(\mathbf{r}) P(k)}{1 + n(\mathbf{r}) P(k)} \right)^2$$
  where $n(\mathbf{r})$ is the comoving galaxy number density at position $\mathbf{r}$ and $P(k)$ is the power spectrum amplitude at wavenumber $k$.[^raw]
- **CMB-to-LRG distance ratio:**
  $$R_{0.35} = \frac{D_V(0.35)}{D_M(1089)} = 0.0979 \pm 0.0036$$
  where $D_V(0.35)$ is the effective distance measure to $z = 0.35$ and $D_M(1089)$ is the comoving angular diameter distance to recombination at $z = 1089$.[^raw]
- **Physical matter density from broadband clustering:**
  $$\Omega_m h^2 = 0.130\left(\frac{n}{0.98}\right)^{1.2} \pm 0.010$$
  for baseline baryon density $\Omega_b h^2 = 0.024$, where $n$ is the primordial scalar spectral index.[^raw]
- **Cosmological matter density parameterization:**
  $$\Omega_m = 0.273 \pm 0.025 + 0.123(1 + w_0) + 0.137\Omega_K$$
  where $w_0$ is the effective dark energy equation of state in the range $0 < z < 0.35$ and $\Omega_K$ is the spatial curvature density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Redshift | dimensionless |
| $k$ | Comoving wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $P(k)$ | Matter/galaxy power spectrum | $h^{-3}\,\mathrm{Mpc}^3$ |
| $n(\mathbf{r})$ | Comoving galaxy number density | $h^3\,\mathrm{Mpc}^{-3}$ |
| $V_{\mathrm{eff}}(k)$ | Effective survey volume | $h^{-3}\,\mathrm{Gpc}^3$ |
| $M_g$ | Rest-frame $g$-band absolute magnitude ($h=1$, evolved to $z=0.3$) | mag |
| $H_0$ | Hubble constant ($100\,h\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $D_V(z)$ | Effective BAO distance scale to redshift $z$ | Mpc |
| $D_M(z)$ | Comoving angular diameter distance to redshift $z$ | Mpc |
| $R_{0.35}$ | Distance ratio $D_V(0.35)/D_M(1089)$ | dimensionless |
| $\Omega_m$ | Present-day total matter density parameter | dimensionless |
| $\Omega_b h^2$ | Physical baryon density parameter | dimensionless |
| $\Omega_K$ | Spatial curvature density parameter | dimensionless |
| $w_0$ | Effective dark energy equation-of-state parameter ($0 < z < 0.35$) | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Spectroscopic Luminous Red Galaxy (LRG) sample (`lss_sample14`, 46,748 galaxies over $3816\;\mathrm{deg}^2$, $0.16 < z < 0.47$).[^raw]
- [WMAP](../entities/wmap.md) — CMB anisotropy measurements used for $\Lambda$CDM predictions, $\Omega_b h^2$ context, and the CMB acoustic scale comparison.[^raw]
- **PTHalos** (`entities/pthalo`, candidate) — Mock galaxy catalogs generated on the NYU Beowulf cluster for covariance and systematics testing.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey providing the LRG and Main galaxy samples.[^raw]
- [WMAP](../entities/wmap.md) — CMB anisotropy experiment providing baseline $\Lambda$CDM parameters and acoustic scale.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Prior wide-field galaxy redshift survey compared in effective volume and BAO sensitivity.[^raw]

## Concepts Covered

- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Detection of the $100\;h^{-1}\,\mathrm{Mpc}$ acoustic peak in the LRG correlation function and its use as a standard ruler.[^raw]
- [Redshift-space Distortions](../concepts/redshift-space-distortions.md) — Analysis of the three-dimensional redshift-space two-point correlation function $\xi(s)$.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Geometric constraints on $w_0$ and constant $w$ models from $D_V(0.35)$ and the CMB acoustic scale.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Full real-space correlation-function covariance matrix tracking off-diagonal mode coupling.[^raw]

## Limitations & Caveats

- **Pre-recombination physics assumptions:** Using the acoustic scale as an absolute standard ruler relies on standard early-Universe assumptions at $10^3 < z < 10^5$, including standard relativistic energy density, adiabatic perturbations generated at $z \gtrsim 10^5$, and the absence of late particle decays.[^raw]
- **Spectral tilt and baryon density degeneracies:** The inferred matter density $\Omega_m h^2 = 0.130(n/0.98)^{1.2} \pm 0.010$ depends on the assumed scalar spectral index $n$ and fixed $\Omega_b h^2 = 0.024$ (though $\Omega_b h^2$ uncertainties contribute $< 2\%$ to the acoustic scale error).[^raw]
- **Non-linear broadening at low redshift:** Non-linear structure formation broadens the acoustic peak at low redshift relative to $z > 0.5$, limiting the ultimate distance precision achievable at $z = 0.35$.[^raw]
- **Survey mask and completeness:** Regions with completeness below $60\%$ due to unobserved plates are excluded, and the angular mask excludes bright stars but does not model small-scale data imperfections.[^raw]

## Key Figures

- `veff.eps` — Effective volume $V_{\mathrm{eff}}(k)$ as a function of wavenumber $k$ comparing the SDSS LRG sample to SDSS Main, 2dFGRS, MX, PSCz, and 2QZ surveys.[^raw]
- `xi_jack.eps` — Large-scale LRG redshift-space correlation function with jackknife uncertainties.[^raw]
- `xir2_jack.eps` — Correlation function scaled by $r^2$ highlighting the $100\;h^{-1}\,\mathrm{Mpc}$ baryon acoustic peak.[^raw]
- `xisq_redshift.eps` — Correlation function stability across redshift subsamples.[^raw]
- `corrections.eps` — Impact of radial selection filtering and systematic corrections on the measured correlation function.[^raw]
- `DArat_cosm.eps` — Cosmological constraints from the CMB-to-LRG distance ratio.[^raw]
- `lomh_HK.eps` — Joint constraints in the $\Omega_m h^2$–$H_0$–$\Omega_K$ parameter space.[^raw]
- `lomh_Hw.eps` — Joint constraints in the $\Omega_m h^2$–$H_0$–$w$ parameter space.[^raw]
- `lomh_gamma.eps` — Matter density $\Omega_m h^2$ and shape parameter constraints.[^raw]
- `lomh_gamma.n90.eps` — Matter density and shape parameter constraints for $n = 0.90$.[^raw]
- `lomh_gamma.r18.eps` — Matter density and shape parameter constraints for alternative fitting range.[^raw]
- `lomh_omK.eps` — Constraints in the $\Omega_m h^2$–$\Omega_m$–$\Omega_K$ plane.[^raw]
- `lomh_omw.eps` — Constraints in the $\Omega_m h^2$–$\Omega_m$–$w$ plane.[^raw]
- `test_cosm_h_some.eps` — Consistency tests of cosmological parameter fits across analysis variations.[^raw]

[^raw]: Eisenstein, Daniel J. (2005). "Detection of the Baryon Acoustic Peak in the Large-Scale Correlation Function of SDSS Luminous Red Galaxies." 2005ApJ...633..560E.
