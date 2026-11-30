---
type: Source
title: "Observational probes of cosmic acceleration"
description: "Comprehensive review of Type Ia supernovae, BAO, weak lensing, galaxy cluster abundances, and secondary probes of cosmic acceleration, with Stage III and Stage IV Fisher forecasts."
tags: ["cosmology", "dark-energy", "cluster-cosmology", "weak-lensing", "bao", "supernovae", "author-selection"]
author_selection: true
aliases: ["Weinberg2013", "2013PhR...530...87W", "1201.2434"]
bibcode: "2013PhR...530...87W"
arxiv: "1201.2434"
doi: "10.48550/arXiv.1201.2434"
year: 2013
first_author: "Weinberg, David H."
journal: "Phys. Rep."
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:13:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013PhR...530...87W"
sources:
  - id: "raw"
    resource: "../../raw/2013PhR...530...87W"
    title: "Observational probes of cosmic acceleration"
    author: "human:weinberg"
    last_modified: "2013-01-01T00:00:00Z"
---

# Weinberg (2013): Observational probes of cosmic acceleration

## Summary

Weinberg et al. (2013) present a comprehensive review of observational probes of cosmic acceleration, focusing on the four primary methods—Type Ia supernovae (SN), baryon acoustic oscillations (BAO), weak gravitational lensing (WL), and galaxy cluster abundances—alongside shorter treatments of redshift-space distortions (RSD), the Alcock–Paczynski (AP) test, and direct measurements of the Hubble constant $H_0$.[^raw] The review places particular emphasis on systematic uncertainties and the requirements for controlling them to exploit Stage III and Stage IV dark energy programs, advocating a balanced multi-probe strategy to cross-check systematics and combine complementary constraints on expansion history and structure growth.[^raw]

The authors construct Fisher matrix forecasts for Stage III and Stage IV CMB+SN+BAO+WL programs parameterized by $(w_0, w_a)$ and modified-gravity growth deviations $(G_9, \Delta\gamma)$, and evaluate galaxy clusters as an add-on calibrated by stacked weak lensing.[^raw] They show that cluster cosmology is limited by mass calibration rather than cluster counts, and that lowering the cluster mass threshold from $8 \times 10^{14}\,M_\odot$ to $10^{14}\,M_\odot$ with $0.5\text{--}1.5\%$ absolute mass calibration makes clusters competitive with and complementary to the combined CMB+SN+BAO+WL program.[^raw]

## Key Claims & Measurements

- **Fiducial Stage III & IV CMB+SN+BAO+WL forecasts:** The fiducial Stage III program achieves a Dark Energy Task Force (DETF) Figure of Merit (FoM) of $131$, while the fiducial Stage IV program achieves $\mathrm{FoM} = 664$ with $\sigma(w_p) = 0.014$, $\sigma(w_a) = 0.11$, $\sigma(\Delta\gamma) = 0.034$, and $\sigma(\ln G_9) = 0.015$ (rising to $\mathrm{FoM} = 789$ and $\sigma(\Delta\gamma) = 0.026$ under optimistic WL systematics where total WL error is $2\times$ statistical).[^raw]
- **Fiducial Stage IV survey assumptions:** SN distance errors of $0.01\text{ mag}$ per $\Delta z = 0.2$ bin to $z = 0.8$ (halving SN errors to $0.005\text{ mag}$ raises the Stage IV FoM from $664$ to $1197$); BAO over $1/4$ of the sky to $z = 3$; WL over $10^4\,\mathrm{deg}^2$ with $23\text{ galaxies arcmin}^{-2}$ and $2\times 10^{-3}$ multiplicative shear and photo-$z$ calibration systematics.[^raw]
- **Aggregate Stage IV precision:** The fiducial Stage IV program reaches aggregate precisions of $0.23\%$ on $D_L$ (SN), $0.13\%$ on $D_A$ and $0.21\%$ on $H(z)$ (BAO), $0.33\%$ on $\sigma_8$ at fixed geometry from fiducial WL ($0.14\%$ optimistic), $0.20\%$ on $\sigma_8(z)\Omega_m^{0.4}$ from WL-calibrated clusters ($2\times 10^{14}\,M_\odot$ threshold), and $0.22\%$ on $f(z)\sigma_8(z)$ from RSD.[^raw]
- **Cluster mass calibration requirements:** Stacked weak lensing is identified as the only route capable of reaching the $1\text{--}3\%$ (Stage III) and $0.5\text{--}1.5\%$ (Stage IV) absolute mass calibration precision required for cluster cosmology to surpass or match the combined CMB+SN+BAO+WL program.[^raw]
- **Cluster mass threshold leverage:** At $z \approx 0.5$ in a $10^4\,\mathrm{deg}^2$ survey with stacked-WL calibration, Stage III clusters measure $\sigma_{11,\mathrm{abs}}(z)$ to $<1\%$ per $\Delta z = 0.1$ bin for thresholds of $1\text{--}2\times 10^{14}\,M_\odot$ ($\sim 1.5\%$ at $4\times 10^{14}\,M_\odot$), and Stage IV reaches $<0.5\%$ at low thresholds.[^raw] Cluster errors become competitive with the fiducial CMB+SN+BAO+WL program at thresholds of $4\text{--}8\times 10^{14}\,M_\odot$ (Stage III) and $1\text{--}4\times 10^{14}\,M_\odot$ (Stage IV), improving monotonically down to $10^{14}\,M_\odot$.[^raw]
- **Dark energy & growth gains from clusters:** Adding WL-calibrated clusters at a $10^{14}\,M_\odot$ threshold increases the DETF FoM from $131 \to 183$ ($\times 1.4$) and reduces $\sigma(\Delta\gamma)$ by a factor of $3.2$ at Stage III, and increases the FoM from $664 \to 1258$ ($\times 1.9$, or $789 \to 1363$ with optimistic WL) while reducing $\sigma(\Delta\gamma)$ by a factor of $1.6$ at Stage IV, largely by pinning $\Omega_m$.[^raw]
- **Probe complementarity for growth and $H_0$:** RSD is the strongest probe of $\Delta\gamma$ at both Stage III and Stage IV, whereas WL and clusters contribute strongly to $\Delta\gamma$ but have limited direct leverage on $(w_p, w_a)$ compared to BAO and SN.[^raw] A direct $1\%$ ($2\%$) $H_0$ measurement improves the Stage IV (Stage III) fiducial FoM by $20\%$ ($15\%$), compared to internal $w_0\text{--}w_a$ forecasts of $0.7\%$ (Stage IV) and $1.3\%$ (Stage III).[^raw]

## Key Equations & Formalism

- **Canonical scalar-field energy density and pressure:**
  $$u_\phi = \frac{1}{2\hbar c^3} \dot{\phi}^2 + V(\phi), \qquad p_\phi = \frac{1}{2\hbar c^3} \dot{\phi}^2 - V(\phi)$$
  where $\phi$ is the scalar field, $V(\phi)$ is its potential, and $p_\phi \approx -u_\phi$ when the kinetic term is subdominant.[^raw]

- **Dark energy equation-of-state parameter:**
  $$w \equiv \frac{p}{u}$$
  where $w = -1$ corresponds to a cosmological constant $\Lambda$ and $w \neq -1$ (often parameterized by $w_0, w_a$) describes dynamical dark energy.[^raw]

- **DETF Figure of Merit:**
  $$\mathrm{FoM} = \left[\sigma(w_p)\,\sigma(w_a)\right]^{-1}$$
  where $w_p$ is the equation of state at the pivot redshift and $w_a$ parameterizes its time evolution.[^raw]

- **Modified-gravity growth parameterization:**
  $$\frac{d\ln G}{d\ln a} \propto \Omega_m(a)^{\gamma + \Delta\gamma}$$
  where $G$ is the linear growth factor (with overall amplitude offset parameter $G_9$) and $\Delta\gamma$ shifts the growth index from its General Relativity value.[^raw]

- **Cluster abundance parameter combination:**
  $$\sigma_{11,\mathrm{abs}}(z)\,\Omega_m^{0.4}$$
  where $\sigma_{11,\mathrm{abs}}(z)$ is the matter fluctuation amplitude in absolute $11\,\mathrm{Mpc}$ spheres, representing the primary combination constrained by cluster counts.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $w \equiv p/u$ | Dark energy equation-of-state parameter | dimensionless ($w=-1$ for $\Lambda$) |
| $w_0, w_a$ | Time-evolving dark energy equation-of-state parameters | dimensionless |
| $w_p$ | Equation-of-state parameter at the pivot redshift | dimensionless |
| $\Omega_m$ | Matter density parameter ($\rho_m/\rho_{\rm crit}$) | dimensionless |
| $G_9$ | Overall offset parameter in the linear growth amplitude | dimensionless |
| $\Delta\gamma$ | Shift in the gravitational growth index | dimensionless |
| $\sigma_8(z)$ | RMS linear matter fluctuation amplitude in $8\,h^{-1}\,\mathrm{Mpc}$ spheres | dimensionless |
| $\sigma_{11,\mathrm{abs}}(z)$ | RMS matter fluctuation amplitude in absolute $11\,\mathrm{Mpc}$ spheres | dimensionless |
| $H_0, H(z)$ | Hubble constant and expansion rate at redshift $z$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $D_A(z), D_L(z)$ | Angular diameter distance and luminosity distance | $\mathrm{Mpc}$ |
| $f(z)$ | Logarithmic linear growth rate ($d\ln G/d\ln a$) | dimensionless |
| $\phi, V(\phi)$ | Canonical scalar field and potential | energy density units |

## Data, Mocks & Tools Used

- Fisher matrix forecasting framework constructed for Stage III and Stage IV combinations of CMB, SN, BAO, WL, cluster abundances, RSD, AP, and $H_0$ measurements, anchored to [DETF](../entities/detf.md) metrics.[^raw]
- Observational facilities and surveys reviewed as Stage III and Stage IV benchmarks include [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), [Dark Energy Survey (DES)](../entities/des.md), [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md), [Planck Collaboration / CMB](../entities/planck.md), [SRG/eROSITA (eRASS1)](../entities/erosita.md), [Chandra X-ray Observatory](../entities/chandra.md), [XMM-Newton](../entities/xmm-newton.md), [Hubble Space Telescope (HST)](../entities/hst.md), [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md), [Euclid](../entities/euclid.md), [WFIRST / Roman](../entities/wfirst.md), and [BigBOSS / DESI](../entities/desi.md).[^raw]

## Entities Mentioned

- [Dark Energy Task Force (DETF)](../entities/detf.md) — defines the standard Figure of Merit $[\sigma(w_p)\sigma(w_a)]^{-1}$ used to benchmark Stage III and Stage IV programs.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV optical imaging survey benchmark for weak lensing, supernovae, and optical cluster cosmology.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage III optical imaging survey for SN, WL, BAO, and galaxy clusters.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — optical imaging and spectroscopic survey underlying BAO, SN, and cluster measurements.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB primary anisotropy prior anchoring geometric and early-universe parameters in all Fisher forecasts.[^raw]
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray survey facility for galaxy cluster detection.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory used for cluster gas and mass-proxy follow-up.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory used for cluster surveys and mass-proxy studies.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — space-based imaging for high-redshift SN and cluster weak lensing.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Sunyaev–Zel'dovich cluster survey.[^raw]
- [Euclid](../entities/euclid.md) — Stage IV space-based WL and BAO mission.[^raw]
- [WFIRST / Roman](../entities/wfirst.md) — Stage IV space-based SN, WL, and BAO mission.[^raw]
- [BigBOSS / DESI](../entities/desi.md) — Stage IV ground-based spectroscopic BAO and RSD survey.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — forecasts cluster abundance constraints on $\sigma_{11,\mathrm{abs}}(z)\Omega_m^{0.4}$, mass-threshold dependence, and DETF FoM gains.[^raw]
- [Stacked Cluster Weak Lensing (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — identified as the only viable method to achieve $0.5\text{--}1.5\%$ absolute cluster mass calibration at Stage IV.[^raw]
- [Mass-Richness Scaling Relation](../concepts/mass-richness-relation.md) — mass–observable scatter, incompleteness, and calibration systematics limiting cluster cosmology.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — theoretical mass function sensitivity and baryonic uncertainty in cluster abundance modeling.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — noted as a key systematic that must be controlled to reach the $0.20\%$ Stage IV cluster precision.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — joint optical WL mass calibration applied to clusters selected in optical, X-ray, or SZ surveys.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — directly relevant to comparing $\sigma_8(z)\Omega_m^{0.4}$ growth constraints from clusters and WL against geometric CMB+SN+BAO predictions.[^raw]

## Limitations & Caveats

- Cluster Fisher forecasts assume errors are set solely by stacked weak lensing calibration statistics, with no marginalization over mass–observable scatter, incompleteness, contamination, miscentering, or halo mass function theory uncertainties.[^raw]
- The cluster forecast fixes the exponent $q = 0.4$ in $\sigma_{11,\mathrm{abs}}(z)\,\Omega_m^{0.4}$ and neglects volume-element variations.[^raw]
- Because reaching the $0.20\%$ aggregate Stage IV cluster precision requires tight control of contamination, incompleteness, miscentering, scatter, and baryonic effects on both the mass function and stacked lensing profiles, the forecast represents an upper bound on the cluster contribution.[^raw]
- On current data, cluster constraints on $\sigma_8\Omega_m^{0.4}$ are degenerate with the growth amplitude offset $G_9$, so $\Delta\gamma$ constraints come entirely from redshift-space distortions.[^raw]
- Achieving Stage IV weak lensing forecasts requires controlling multiplicative shear bias and photo-$z$ calibration systematics to $\sim 2\times 10^{-3}$, as well as modeling intrinsic alignments.[^raw]

## Key Figures

- `f10_onez.010.eps`, `f10_onez.040.eps`, `f10_onez.060.eps`, `f10_onez.090.eps`, `f10_onez.250.eps`, `f10_onez.259.eps` — extracted EPS figure files in the raw directory.[^raw]
- `f11_power_spectra.eps`, `f11_xi_redshift_red.eps` — power spectra and redshift-space correlation function figures.[^raw]
- `f12_alpha_bias_recon_1024h.eps`, `f12_alpha_z_recon_576b.eps` — BAO reconstruction bias and redshift-dependence figures.[^raw]
- `f13_recon.040.eps`, `f13_slice.000.eps`, `f13_slice.040.eps`, `f13_vector.040.eps` — density-field slice and BAO reconstruction vector-field figures.[^raw]
- `f14_zspace_recon1.eps` — redshift-space reconstruction figure.[^raw]

[^raw]: Weinberg, David H. (2013). "Observational probes of cosmic acceleration." 2013PhR...530...87W.
