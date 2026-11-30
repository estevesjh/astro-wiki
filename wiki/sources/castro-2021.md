---
type: Source
title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
description: "Quantifies baryonic effects on the halo mass function, linear halo bias, and Euclid-like cluster cosmology forecasts using the Magneticum hydrodynamical and dark-matter-only simulation suite."
tags: ["cluster-cosmology", "baryonic-effects", "halo-mass-function", "author-selection"]
author_selection: true
aliases: ["2021MNRAS.500.2316C", "2009.01775"]
bibcode: "2021MNRAS.500.2316C"
arxiv: "2009.01775"
doi: "10.48550/arXiv.2009.01775"
year: 2021
first_author: "Castro, Tiago"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:03Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.500.2316C"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.500.2316C"
    title: "On the impact of baryons on the halo mass function, bias, and cluster cosmology"
    author: "human:castro"
    last_modified: "2021-01-01T00:00:00Z"
---

# Castro (2021): On the impact of baryons on the halo mass function, bias, and cluster cosmology

## Summary
This paper investigates how baryonic astrophysical processes—such as radiative cooling, star formation, supernova feedback, and active galactic nuclei (AGN) feedback—modify the halo mass function (HMF), linear halo bias (HB), and cosmological parameter inference from galaxy clusters.[^raw] Using paired full-hydrodynamical (Hydro) and dark-matter-only (DMO) runs from the [Magneticum](../entities/magneticum.md) simulation suite across $0 \le z \le 2$ for halos with $M > 10^{13}\,M_\odot/h$, the authors measure halo abundances and power spectra ($P_{hh}$, $P_{hm}$, $P_{mm}$) for spherical overdensities $\Delta \in \{200\text{m}, 200\text{c}\}$.[^raw]

The authors demonstrate that baryonic physics affects the HMF and linear halo bias only indirectly, by altering the masses of individual halos rather than directly changing their large-scale clustering.[^raw] At low redshift, Hydro halos are on average less massive than their DMO counterparts due to AGN feedback heating and expelling gas, whereas at $z \simeq 2$ the trend reverses at the low-mass end due to rapid gas cooling and star formation.[^raw] Using Fisher-matrix forecasts for a Euclid-like cluster survey combining Cluster Counts and Cluster Power Spectrum (CC+CPS), the paper shows that neglecting baryonic effects biases $(\Omega_m, \sigma_8)$ significantly at a $3\sigma$ detection threshold, while applying a deterministic Hydro-to-DMO mass correction largely restores consistency.[^raw]

## Key Claims & Measurements
- **Simulation coverage:** Four paired Hydro and DMO boxes from [Magneticum](../entities/magneticum.md) (`4/uhr`, `2/hr`, `2b/hr`, `0/mr`) spanning $L_{\rm box} = 48$ to $2688\ {\rm Mpc}/h$ in a WMAP7 cosmology ($\Omega_m = 0.272$, baryon fraction $16.8\%$, $H_0 = 70.4\ {\rm km\,s^{-1}\,Mpc^{-1}}$, $n_s = 0.963$, $\sigma_8 = 0.809$), analyzing halos with $>10^4$ DM particles across $z \in \{0.00, 0.14, 0.29, 0.47, 0.90, 1.18, 1.98\}$.[^raw]
- **Negligible direct clustering effect:** Comparing the halo power spectrum of matched Hydro and DMO halos shows that the direct baryonic effect on large-scale clustering is smaller than $0.3\%$ on linear scales and fully consistent with a null effect.[^raw]
- **Redshift-dependent halo mass shift:** At low redshift, Hydro halos are lighter than their DMO counterparts (driven by gas mass fraction and AGN feedback), making Hydro halos less abundant and more biased at fixed mass; at $z \simeq 2$, the trend inverts ($M_{\rm Hydro}/M_{\rm DMO} > 1$) at the low-mass end, driven by stellar content, rapid gas cooling, and adiabatic contraction.[^raw]
- **Euclid-like $3\sigma$ CC+CPS forecast bias:** Analyzing synthetic Hydro data with an uncorrected DMO HMF and bias model yields an Index of Inconsistency of $\sqrt{2\,\text{IOI}} = 8.1\sigma$ on $(\Omega_m, \sigma_8)$, with $\text{FoM} = 137 \times 10^3$ (Hydro) vs. $114 \times 10^3$ (DMO).[^raw]
- **Effectiveness of mass correction ($3\sigma$):** Applying the median Hydro-to-DMO mass-shift correction reduces the cosmological parameter tension from $8.1\sigma$ to $\sqrt{2\,\text{IOI}} = 1.1\sigma$ ($\text{FoM} = 120 \times 10^3$), though it induces tension in the scaling-relation nuisance parameters.[^raw]
- **Cluster Counts only ($3\sigma$) and $5\sigma$ selection:** For Cluster Counts alone at $3\sigma$, the FoM drops by a factor of $4$ and $\sqrt{2\,\text{IOI}}$ is $7.0\sigma$; at a $5\sigma$ threshold (CC+CPS), statistical uncertainties dominate and $\sqrt{2\,\text{IOI}}$ drops to $1.1\sigma$ (DMO, $\text{FoM} = 17.0 \times 10^3$) and $1.0\sigma$ (corrected DMO, $\text{FoM} = 15.6 \times 10^3$) against Hydro ($\text{FoM} = 19.4 \times 10^3$).[^raw]

## Key Equations & Formalism
- **Halo Mass Function (HMF):**
  $$\frac{{\rm d}n(M,z)}{{\rm d}M}\,{\rm d}M = \frac{\rho_{\rm mc}}{M}\,f(M,z)\,{\rm d}M$$
  where $n(M,z)$ is the comoving number density of halos of mass $M$ at redshift $z$, $\rho_{\rm mc}$ is the mean matter density at $z=0$, and $f(M,z)$ is the multiplicity function.[^raw]
- **Tinker et al. (2008) Multiplicity Function:**
  $$f(\sigma, z) = A\left[\left(\frac{\sigma}{b}\right)^{-a} + \sigma^{-c}\right] e^{-d/\sigma^2}$$
  where $\sigma$ is the rms linear density fluctuation on mass scale $M$, and each parameter $X \in \{A, a, b, c, d\}$ evolves as $X(z) = X_0 (1+z)^{X_z}$.[^raw]
- **Linear Halo Bias and Power Spectra:**
  $$P_{hh}(k, M, z) = b^2(M, z)\,P_{mm}(k, z) + P_{\rm SN}, \qquad P_{hm}(k, M, z) = b(M, z)\,P_{mm}(k, z)$$
  where $b(M,z)$ is the linear halo bias, $P_{mm}$ is the linear matter power spectrum, and $P_{\rm SN}$ is the shot-noise term.[^raw]
- **Peak-Background Split (PBS) Bias for the Adopted HMF:**
  $$b(\sigma, z) = \frac{-c + \delta_c(z) + 2\,d/\sigma^2 + (c - a)\,\sigma^c / \left[\sigma^c + (\sigma/b)^a\right]}{\delta_c(z)}$$
  where $\delta_c(z)$ is the linear density contrast for spherical collapse.[^raw]
- **Index of Inconsistency (IOI):**
  $$\sqrt{2\,\text{IOI}} \equiv \sqrt{\delta^T (C_{\rm hydro} + C_{\rm other})^{-1} \delta}$$
  where $\delta$ is the difference between the best-fit $(\Omega_m, \sigma_8)$ vectors of the DMO (uncorrected or corrected) and Hydro forecasts, and $C_{\rm hydro}, C_{\rm other}$ are their marginalized posterior covariance matrices.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Halo spherical-overdensity mass ($\Delta \in \{200\text{m}, 200\text{c}\}$) | $M_\odot$ or $M_\odot/h$ |
| $n(M,z)$ | Comoving halo number density | $({\rm Mpc}/h)^{-3}$ |
| $f(\sigma, z)$ | Halo multiplicity function | dimensionless |
| $\sigma_R(z)$ | RMS linear matter density fluctuation in top-hat sphere of radius $R$ | dimensionless |
| $\nu$ | Peak height ($\delta_c(z)/\sigma_R(M,z)$) | dimensionless |
| $\delta_c(z)$ | Linear spherical-collapse overdensity threshold | dimensionless |
| $b(M,z)$ | Linear halo bias | dimensionless |
| $P_{hh}, P_{hm}, P_{mm}$ | Halo-halo, halo-matter, and matter power spectra | $({\rm Mpc}/h)^3$ |
| $P_{\rm SN}$ | Halo shot-noise power spectrum | $({\rm Mpc}/h)^3$ |
| $M_{\rm Hydro}/M_{\rm DMO}$ | Ratio of matched Hydro to DMO halo mass | dimensionless |
| $\sqrt{2\,\text{IOI}}$ | Index of Inconsistency between forecast posteriors | $\sigma$-units |
| $\text{FoM}$ | Cosmological Figure of Merit on $(\Omega_m, \sigma_8)$ | units of $10^3$ |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — Paired Hydro and DMO simulation boxes (`4/uhr`, `2/hr`, `2b/hr`, `0/mr`) used to measure HMF, linear bias, and matched halo mass shifts.[^raw]
- [P-Gadget3](../entities/p-gadget3.md) — TreePM+SPH hydrodynamical code used to run the Magneticum simulations.[^raw]
- [SUBFIND](../entities/subfind.md) — Friends-of-Friends ($b=0.16$) and Spherical Overdensity halo finder used to construct cluster catalogs.[^raw]
- **PYLIANS** (`entities/pylians`, candidate) — Python library used to construct $256^3$ density grids and compute $P_{hh}$, $P_{hm}$, and $P_{mm}$.[^raw]
- [CLOUDY](../entities/cloudy.md) — Photo-ionization code providing metallicity-dependent cooling tables for the simulations.[^raw]

## Entities Mentioned
- [Magneticum](../entities/magneticum.md) — Primary cosmological hydrodynamical simulation suite analyzed.
- [Euclid](../entities/euclid.md) — Next-generation cluster survey specifications used for Fisher forecasts ($3\sigma$ and $5\sigma$ S/N thresholds).
- **WMAP7** (`entities/wmap7`, candidate) — Reference cosmological parameter set adopted for the analyzed Magneticum subset.
- [P-Gadget3](../entities/p-gadget3.md) — Simulation code powering Magneticum.
- [SUBFIND](../entities/subfind.md) — Halo identification algorithm.
- **PYLIANS** (`entities/pylians`, candidate) — Power spectrum analysis library.
- [CLOUDY](../entities/cloudy.md) — Cooling-table code.

## Concepts Covered
- [Halo Mass Function](../concepts/halo-mass-function.md) — Calibrated and compared between Hydro and DMO simulations using the Tinker et al. (2008) form.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Euclid-like CC+CPS Fisher forecasts assessing baryonic biases on $(\Omega_m, \sigma_8)$.
- **Baryonic Effects** (`concepts/baryonic-effects`, candidate) — Impact of radiative cooling, star formation, and AGN feedback on halo masses, abundances, and bias.
- **Linear Halo Bias** (`concepts/halo-bias`, candidate) — Measured via $P_{hh}$ and $P_{hm}$ and modeled via Peak-Background Split and Tinker et al. (2010) fits.

## Limitations & Caveats
- The calibrated baryonic impact on HMF and halo bias is specific to the sub-resolution star formation and AGN feedback models implemented in [Magneticum](../entities/magneticum.md); different simulation suites can yield different amplitudes.[^raw]
- The mass-shift correction applied in the cosmological forecasts uses only the median $M_{\rm Hydro}/M_{\rm DMO}$ relation rather than the full distribution, which restores $(\Omega_m, \sigma_8)$ consistency at the cost of inducing tension in the scaling-relation nuisance parameters.[^raw]
- Box `4/uhr` and Box `2b/hr` Hydro runs stopped at $z=0.137$ and $z=0.2$, respectively, and Box `2` was excluded from HMF calibration because its cooling tables differed slightly (producing a $5\%$ increase in expected cluster counts relative to Box `2b`).[^raw]

## Key Figures
- `bfr.pdf` — Baryon fraction relation across halo mass and redshift.[^raw]
- `bhmd.pdf` — Baryonic halo mass difference ($M_{\rm Hydro}/M_{\rm DMO}$) as a function of mass and redshift.[^raw]
- `bhmd_corr.pdf` — Correlation of the Hydro-to-DMO halo mass difference with halo baryon/gas/stellar mass fractions.[^raw]
- `bias_ratio_mean.pdf` — Mean Hydro-to-DMO linear halo bias ratio.[^raw]
- `bk_1.pdf` — Scale-dependent halo bias $b(k)$ measurement.[^raw]
- `euclid-selection.pdf` — Mass threshold selection function for the Euclid-like survey at $3\sigma$ and $5\sigma$.[^raw]
- `euclid3_6x6.pdf` — $6\times 6$ CC+CPS Fisher forecast contours for the $3\sigma$ Euclid-like sample comparing Hydro, DMO, and mass-corrected DMO fits.[^raw]
- `euclid5_6x6.pdf` — $6\times 6$ CC+CPS Fisher forecast contours for the $5\sigma$ Euclid-like sample.[^raw]
- `hmf_200c.pdf` — Halo mass function for $\Delta = 200\text{c}$ in Hydro and DMO runs.[^raw]
- `hmf_200m.pdf` — Halo mass function for $\Delta = 200\text{m}$ in Hydro and DMO runs.[^raw]
- `hmf_ratio.pdf` — Ratio of Hydro to DMO halo mass functions.[^raw]
- `hmf_trig.png` — Triangle plot of HMF parameter posteriors for $\Delta = 200\text{m}$.[^raw]
- `hmf_trig_crit.png` — Triangle plot of HMF parameter posteriors for $\Delta = 200\text{c}$.[^raw]
- `ks-test.pdf` — Kolmogorov-Smirnov test validating the Gaussian approximation for power-spectrum distributions.[^raw]
- `matched-M200c.png` — Matched halo mass comparison ($M_{\rm 200c}$) between Hydro and DMO simulations.[^raw]

[^raw]: Castro, Tiago (2021). "On the impact of baryons on the halo mass function, bias, and cluster cosmology." 2021MNRAS.500.2316C.
