---
type: Source
title: "A prescription for the conditional mass function of dark matter haloes"
description: "Proposes a local, normalization-preserving rescaling of any unconditional halo mass function using an effective collapse threshold to accurately predict the conditional mass function in overdense and underdense regions."
tags: ["cosmology", "halo-mass-function", "large-scale-structure"]
aliases: ["2008MNRAS.386.2181R", "0803.1954"]
bibcode: "2008MNRAS.386.2181R"
arxiv: "0803.1954"
doi: "10.48550/arXiv.0803.1954"
year: 2008
first_author: "Rubiño-Martín, José Alberto"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008MNRAS.386.2181R"
sources:
  - id: "raw"
    resource: "../../raw/2008MNRAS.386.2181R"
    title: "A prescription for the conditional mass function of dark matter haloes"
    author: "human:rubino-martin"
    last_modified: "2008-01-01T00:00:00Z"
---

# Rubiño-Martín (2008): A prescription for the conditional mass function of dark matter haloes

## Summary

This paper presents an analytical prescription for constructing the conditional mass function (CMF) of dark matter haloes by rescaling any existing unconditional mass function (UMF), including Press-Schechter (PS), Sheth-Tormen (ST), Warren et al. (WA), and Betancort-Rijo & Montero-Dorta (BM).[^raw] Unlike standard excursion-set rescaling, which applies the mean properties of the conditioning region uniformly, this method performs the rescaling locally as a function of the Lagrangian distance $q$ from the center of a spherical conditioning region of radius $Q$ and linear density contrast $\delta_0$ (or $\delta_1$), and then averages over the volume.[^raw]

To ensure self-consistency, the author imposes a normalization condition requiring that integrating the CMF over all values of the constraint weighted by its probability distribution recovers the UMF.[^raw] Standard local rescaling violates this condition by more than $20\%$ at high masses, exceeding the $\sim 5\%$ precision of numerical UMF fits.[^raw] Replacing the standard spherical collapse threshold $\delta_c$ with an effective parameter $\delta_{\rm eff}$ uniquely determined by the normalization condition (with no free parameters) brings the rescaled CMFs from ST, BM, and WA into close agreement with each other and with N-body simulations of cosmic voids.[^raw]

## Key Claims & Measurements

- **Cosmological baseline:** All calculations assume a flat $\Lambda$CDM model with $\Omega_{\rm m} = 0.3$, $h = 0.7$ ($\Gamma = \Omega_{\rm m} h = 0.21$), $\sigma_8 = 0.9$, $n_{\rm S} = 1$, and the Bond & Efstathiou (1984) CDM transfer function.[^raw]
- **Normalization discrepancy in standard rescaling:** Standard rescaling fails to recover the UMF upon integration over the conditioning density field by more than $20\%$ at high masses, compared to the $\sim 5\%$ accuracy of numerical UMF fits.[^raw]
- **Effective collapse threshold $\delta_{\rm eff}$:** Enforcing the normalization condition yields $\delta_{\rm eff} = 1.25$ for the ST UMF, whereas for the BM UMF $\delta_{\rm eff}$ remains within $5\%$ of the theoretical spherical-collapse value $\delta_c \approx 1.686$ ($\delta_{\rm eff} \gtrsim 1.6$).[^raw]
- **Comparison with simulated voids (Gottlöber et al. 2003):** Against five simulated voids in two sets—two with $R_{\rm void} = 10$ ($Q_{\rm void} = 4.6$, $\delta = -0.900$, $\delta_l = -5.092$) and three with $R_{\rm void} = 8$ ($Q_{\rm void} = 4.1$, $\delta = -0.867$, $\delta_l = -3.995$)—the normalized local rescaling of ST, BM, and WA all reproduce the simulated halo mass functions with no free parameters.[^raw]
- **Comparison with EPS and ST02 in voids:** Using $\delta_{\rm eff} = \delta_c \approx 1.69$ overestimates the void CMF (especially at high masses for ST and WA), the extended Press-Schechter (EPS) prescription overestimates it by nearly a factor of two, and the Sheth & Tormen (2002, ST02) prescription systematically underestimates it by $\sim 40\%$ at low masses.[^raw]
- **Accumulated void CMF fit:** The statistical clustering term $1 + \delta_{\rm ns}(m, Q, \delta_l) = A(m, Q) \exp[-b(m, Q)\delta_l^2]$ provides a good fit to the CMF integral for halo masses $m \gtrsim 3 \times 10^{-3}\,m_*$ (where $\sigma(m_*) = 1$).[^raw]

## Key Equations & Formalism

- **Unconditional mass function and mass variance:**
  $$n(m,z) = -\frac{\overline{\rho}}{m}\frac{dF(m,z)}{dm}, \qquad \sigma^2(m,z) = \frac{b(z)}{2\pi^2} \int_0^{+\infty} |\delta_k|^2 W^2(kr) k^2\,dk$$
  where $\overline{\rho}$ is the mean matter density, $F(m,z)$ is the collapsed mass fraction above $m$, $b(z)$ is the linear growth factor normalized to unity at $z=0$, and $W(x) = 3(\sin x - x\cos x)/x^3$ is the real-space top-hat window function for $m = 4\pi \overline{\rho} r^3 / 3$.[^raw]

- **Standard excursion-set rescaling:**
  $$\delta_c \rightarrow \delta_c - \delta_0, \qquad \sigma^2 \rightarrow \sigma^2 - \sigma_0^2$$
  where $\delta_c$ is the linear collapse threshold ($\delta_c = 1.686$ in Einstein-de Sitter), and $\delta_0, \sigma_0^2$ are the linear overdensity and mass variance on the conditioning scale.[^raw]

- **Conditional Gaussian density distribution at distance $q$:**
  $$P(\delta_2 \mid \delta_1, q, Q) = (2\pi)^{-1/2} \left( \sigma_2^2 - \frac{\sigma_{12}^2}{\sigma_1^2} \right)^{-1/2} \exp\left[ -\frac{1}{2} \frac{(\delta_2 - \delta_1 \sigma_{12}/\sigma_1^2)^2}{\sigma_2^2 - \sigma_{12}^2/\sigma_1^2} \right]$$
  giving the conditional distribution of the linear density perturbation $\delta_2$ on scale $Q_2$ at Lagrangian distance $q$ from the center of a sphere of radius $Q$ with mean linear overdensity $\delta_1$ (with cross-covariance $\sigma_{12}$).[^raw]

- **Lagrangian-to-Eulerian void CMF relation:**
  $$N_{\rm cE}(m \mid Q, \delta_l) = \left[1 + \delta_{\rm ns}(m, Q, \delta_l)\right]\left[1 + \delta(\delta_l)\right] N(m), \qquad 1 + \delta_{\rm ns}(m, Q, \delta_l) = \frac{1}{N(m)}\left[\frac{3}{Q^3}\int_0^Q N_c(m \mid Q, \delta_l, q)\,q^2\,dq\right]$$
  where $N(m)$ is the unconditional cumulative halo number density, $N_c(m \mid Q, \delta_l, q)$ is the local cumulative Lagrangian CMF, and $\delta(\delta_l)$ is the actual fractional mass density fluctuation.[^raw]

- **Analytical parameterization for void statistics:**
  $$1 + \delta_{\rm ns}(m, Q, \delta_l) = A(m, Q)\,e^{-b(m, Q)\delta_l^2}$$
  valid for $m \gtrsim 3 \times 10^{-3}\,m_*$, with coefficients $A(m, Q)$ and $b(m, Q)$ calibrated for cosmology ($\sigma_8$, $\Gamma$) and redshift $z$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $n(m,z)$ | Unconditional differential halo mass function | comoving number density per unit mass |
| $n_c(m,z \mid Q, \delta_0, q)$ | Local Lagrangian conditional mass function | comoving number density per unit mass |
| $N(m,z)$ | Unconditional cumulative halo number density above mass $m$ | comoving number density |
| $N_{\rm cE}(m \mid Q, \delta_l)$ | Volume-averaged Eulerian cumulative CMF | comoving number density |
| $\sigma(m,z)$ | RMS linear density fluctuation on mass scale $m$ | dimensionless |
| $\delta_c$ | Linear spherical-collapse density threshold | dimensionless ($\approx 1.686$) |
| $\delta_{\rm eff}$ | Effective collapse threshold satisfying CMF normalization | dimensionless |
| $Q, q$ | Lagrangian conditioning sphere radius and radial offset | comoving length |
| $R, r$ | Eulerian conditioning sphere radius and radial offset | comoving length |
| $\delta_0, \delta_1, \delta_l$ | Linear density contrast within the conditioning sphere | dimensionless |
| $\delta_{\rm ns}(m, Q, \delta_l)$ | Statistical protohalo clustering fluctuation inside conditioning sphere | dimensionless |
| $m_*$ | Characteristic nonlinear mass scale defined by $\sigma(m_*) = 1$ | mass |

## Data, Mocks & Tools Used

- None from the canonical entity vocabulary; the paper compares analytical predictions against N-body void halo catalogs from Gottlöber et al. (2003) and computes linear power spectra using the Bond & Efstathiou (1984) CDM transfer function.[^raw]

## Entities Mentioned

- None from the canonical entity vocabulary (only generic N-body simulations, friends-of-friends and spherical overdensity halo finders, and the Gottlöber et al. 2003 void simulations are referenced).[^raw]

## Concepts Covered

- [Halo Mass Function](../concepts/halo-mass-function.md) — Core object of study; the paper compares PS, ST, WA, and BM UMFs and derives a general local rescaling to obtain the CMF.[^raw]
- **Conditional Mass Function** (`concepts/conditional-mass-function`, candidate) — Primary subject; introduces local $q$-dependent rescaling and normalization via $\delta_{\rm eff}$.[^raw]
- **Excursion Set Formalism** (`concepts/excursion-set-formalism`, candidate) — Reviews EPS and ellipsoidal moving-barrier (ST02) conditional mass functions as baselines.[^raw]
- **Void Statistics** (`concepts/void-statistics`, candidate) — Applies the normalized CMF to compute the void probability function $P_0(r)$ and halo mass functions inside cosmic voids.[^raw]

## Limitations & Caveats

- The method assumes that on scales $m \ll m(Q)$, the constrained field behaves locally as an isotropic uniform Gaussian field with rescaled mean and variance.[^raw]
- The UMF is assumed to arise from a "rigid" barrier $B(m)$ whose shape depends only on $\delta_c / \sigma$, neglecting the finite width of the ellipsoidal collapse barrier and any explicit rescaling of the deformation tensor eigenvalues.[^raw]
- The analytical fit $1 + \delta_{\rm ns} = A(m,Q)e^{-b(m,Q)\delta_l^2}$ is only validated for masses $m \gtrsim 3 \times 10^{-3}\,m_*$.[^raw]
- The normalization procedure requires the underlying UMF to have appropriate asymptotic behavior at both high and low masses, which excludes fits that cannot be extrapolated in mass (such as Jenkins et al. 2001).[^raw]
- In overdense regions ($\delta_1 = 1$), central regions where the local density exceeds $\delta_{\rm eff}$ do not contribute to the average, causing larger scatter among different UMF prescriptions than in underdense regions.[^raw]

## Key Figures

- `fig_gott_a_st.eps` — Comparison of the ST-based CMF ($\delta_{\rm eff} = 1.25$, $1.686$, $1.15$) and ST02 against two Gottlöber et al. (2003) simulated voids with $R_{\rm void} = 10$ ($Q_{\rm void} = 4.6$, $\delta_l = -5.092$).[^raw]
- `fig_gott_b_st.eps` — Same comparison as `fig_gott_a_st.eps` for three simulated voids with $R_{\rm void} = 8$ ($Q_{\rm void} = 4.1$, $\delta_l = -3.995$).[^raw]
- `fig_gott_a_bm.eps` — Comparison of the BM-based CMF against the $R_{\rm void} = 10$ simulated voids, showing $\delta_{\rm eff}$ closer to $1.686$.[^raw]
- `fig_gott_b_bm.eps` — Comparison of the BM-based CMF against the $R_{\rm void} = 8$ simulated voids.[^raw]
- `fig_gott_a_wa.eps` — Comparison of the WA-based CMF against the $R_{\rm void} = 10$ simulated voids, showing $\delta_{\rm eff} = 1.69$ overpredicts the mass function at all masses.[^raw]
- `fig_gott_b_wa.eps` — Comparison of the WA-based CMF against the $R_{\rm void} = 8$ simulated voids.[^raw]
- `compara_cmf_1.eps`, `compara_cmf_2.eps`, `compara_cmf_final_1.eps`, `compara_cmf_final_2.eps`, `example_calibramf1.eps`, `example_cmf_1.eps`, `example_cmf_2.eps`, `fig3a.eps`, `fig3b.eps` — Additional figures present in the raw archive (from sections omitted in the truncated excerpt).[^raw]

[^raw]: Rubiño-Martín, José Alberto (2008). "A prescription for the conditional mass function of dark matter haloes." 2008MNRAS.386.2181R.
