---
type: Source
title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
description: "Forward-modeling optical cluster selection in Planck-cosmology AbacusSummit simulations using an HOD and weighted counts-in-cylinders richness proxy resolves the 5.6-sigma DES-Y1 cluster tension with Planck."
tags: ["cluster-cosmology", "weak-lensing", "projection-effects", "author-selection"]
author_selection: true
aliases: ["2024PhRvL.133v1002S", "2310.03944"]
bibcode: "2024PhRvL.133v1002S"
arxiv: "2310.03944"
doi: "10.1103/PhysRevLett.133.221002"
year: 2024
first_author: "Salcedo, Andrés N."
journal: "Phys. Rev. L"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:22:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024PhRvL.133v1002S"
sources:
  - id: "raw"
    resource: "../../raw/2024PhRvL.133v1002S"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo"
    last_modified: "2024-01-01T00:00:00Z"
---

# Salcedo (2024): Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck

## Summary

The [DES Year 1](../entities/des-y1.md) analysis of [redMaPPer](../entities/redmapper.md) galaxy cluster abundances and weak lensing produced $\Omega_{\rm m}$ and $\sigma_8$ constraints in $5.6\sigma$ tension with [Planck](../entities/planck.md) and $2.4\sigma$ tension with the [DES](../entities/des.md) $3\times2\mathrm{pt}$ analysis, pointing toward unmodeled systematics in optical cluster selection.[^raw] Salcedo et al. (2024) test this hypothesis by building a simulation-based forward-modeling framework that explicitly incorporates optical cluster selection and [Projection Effects](../concepts/projection-effects.md) into weak lensing predictions at fixed *Planck* cosmology.[^raw]

Using six realizations of the [AbacusSummit](../entities/abacussummit.md) $N$-body suite in a fiducial *Planck* cosmology, the authors populate cleaned **CompaSO** (`entities/compaso`, candidate) halos with galaxies via a Halo Occupation Distribution (HOD) and assign cluster richness proxies using weighted counts-in-cylinders with percolation.[^raw] Abundance matching the cumulative halo number density to the observed DES-Y1 cluster number density maps cylinder counts $N_{\rm cyl}$ to richness $\lambda$, and a Gaussian process emulator predicts stacked [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) profiles $\Delta\Sigma(r_p)$ across HOD parameters.[^raw]

The fiducial HOD model simultaneously fits the DES-Y1 cluster abundances and weak lensing profiles across all three redshift bins and four richness bins with an acceptable $\chi^2/\mathrm{d.o.f.} = 145.66/129$ ($p = 0.150$), resolving the DES-Y1 cluster tension with *Planck*.[^raw] In contrast, a standard Gaussian richness–mass model without selection-induced projection tails fails to fit the data in a *Planck* cosmology ($\chi^2/\mathrm{d.o.f.} = 185.57/129$, $p = 0.001$).[^raw]

## Key Claims & Measurements

- **DES-Y1 Data Vector:** The analysis uses 6504 [redMaPPer](../entities/redmapper.md) clusters over $1321\,\mathrm{deg}^2$ of [DES Year 1](../entities/des-y1.md) imaging in three redshift bins ($0.20 < z < 0.35$, $0.35 < z < 0.50$, $0.50 < z < 0.65$) and four richness bins ($\lambda \in [20, 30), [30, 45), [45, 60), [60, \infty)$), with $\Delta\Sigma$ measured in 11 logarithmically spaced radial bins over $0.2 < r_p < 30.0\,h^{-1}\,\mathrm{physical\ Mpc}$.[^raw]
- **Planck-Cosmology Fit Quality:** At fixed *Planck* cosmology ($\Omega_m = 0.314$, $h = 0.6736$, $\sigma_8 = 0.8080$, $n_s = 0.9649$), the fiducial HOD forward model without redshift evolution yields $\chi^2/\mathrm{d.o.f.} = 145.66/129$ ($p = 0.150$, PTE $= 15\%$), and allowing linear redshift evolution yields $\chi^2/\mathrm{d.o.f.} = 140.65/126$ ($p = 0.176$).[^raw]
- **Failure of Gaussian Richness–Mass Model:** Repeating the analysis with a power-law richness–mass relation plus Poisson and intrinsic lognormal scatter $\sigma$ yields $\sigma = 0.13^{+0.06}_{-0.05}$, $\log_{10} M_1 = 13.93^{+0.06}_{-0.06}$, and $\alpha = 1.30^{+0.10}_{-0.12}$ (no evolution), which is rejected at $p = 0.001$ ($\chi^2/\mathrm{d.o.f.} = 185.57/129$; with evolution, $\chi^2/\mathrm{d.o.f.} = 179.59/126$, $p = 0.001$).[^raw]
- **HOD Posterior Constraints:** For the fiducial joint fit with no redshift evolution (fixing $\log M_0 = 11.7$ and $\sigma_{\log M} = 0.1$), the posterior medians and $68\%$ confidence intervals are $\log_{10} M_{\min} = 12.47^{+0.09}_{-0.10}$, $\log_{10} N_{14} = 0.45^{+0.08}_{-0.07}$, and $\alpha = 1.40^{+0.27}_{-0.20}$.[^raw]
- **Scale- and Richness-Dependent Lensing Bias:** Selection-induced projection effects produce unimodal halo mass distributions with long low-mass tails in each richness bin (no bimodality) and boost $\Delta\Sigma$ by $15\%\text{--}40\%$ on large scales, with larger bias at lower richness, in qualitative agreement with [Buzzard](../entities/buzzard.md) results.[^raw]
- **Inferred Mass–Richness Relation:** The best-fit model predicts minimal redshift evolution and a mass–richness relation with amplitude $\langle \log M_h | \lambda = 40, z = 0.35 \rangle = 14.25 \pm 0.027$ and slope $d\log M_h / d\log \lambda = 1.52 \pm 0.132$, which remains in tension with To et al. (2021b) even when restricting to $r_p \ge 2.0\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- **Low Halo Occupancy & High Projection Fraction:** The best-fit model implies a halo occupancy of only $N_{14} \approx 3$ galaxies at $10^{14}\,h^{-1}\,M_\odot$ (rising to $15$ at $10^{14.5}\,h^{-1}\,M_\odot$), such that $\approx 80\%$ of cluster richness originates from halos along the line of sight (though applying the spectroscopic estimator of Myles et al. 2021 to the mocks yields $\approx 30\%$, comparable to [SDSS](../entities/sdss.md)).[^raw]
- **Emulator Precision:** The Gaussian process emulator achieves a systematic uncertainty of $\lesssim 2\%$ on $\Delta\Sigma$, well below the $10\%\text{--}20\%$ statistical errors in the DES-Y1 lensing data.[^raw]

## Key Equations & Formalism

- **Halo Occupation Distribution (HOD):**
  $$\langle N_\mathrm{cen} | M \rangle = \frac{1}{2} \left[ 1 + \mathrm{erf} \left( \frac{\log_{10} M - \log_{10} M_{\min}}{\sigma_{\log M}} \right) \right], \quad \langle N_\mathrm{sat} | M \rangle = \begin{cases} \left( \dfrac{M - M_0}{M_1} \right)^\alpha & \text{if } N_\mathrm{cen}=1, \\ 0 & \text{otherwise}, \end{cases}$$
  where central occupations follow a Bernoulli draw, satellite occupations follow a Poisson draw distributed as an NFW profile, and results are parameterized via $N_{14}$, the mean galaxy count in a $10^{14}\,h^{-1}\,M_\odot$ halo.[^raw]
- **Weighted Counts-in-Cylinders and Aperture:**
  $$w(d_\mathrm{los}, d_{\rm cyl}) = \begin{cases} 1 - \left(\dfrac{d_\mathrm{los}}{d_{\rm cyl}}\right)^2 & \text{if } |d_\mathrm{los}| < d_{\rm cyl}, \\ 0 & \text{otherwise}, \end{cases} \qquad R_\lambda = \left( \frac{N_{\rm cyl}}{100} \right)^{0.2} \, \left[ h^{-1} \, \mathrm{physical} \, \mathrm{Mpc} \right],$$
  where $d_\mathrm{los}$ is the line-of-sight separation from the halo center, $d_{\rm cyl}$ is the cylinder depth, and $N_{\rm cyl}$ is the sum of weights $w$ within $R_\lambda$ after percolation.[^raw]
- **Abundance Matching:**
  $$n_{\rm halos}(N_{\rm cyl}) = n_{\rm clusters}(\lambda),$$
  equating the cumulative number density of simulated halos above $N_{\rm cyl}$ to the observed cumulative cluster number density above $\lambda$.[^raw]
- **Excess Surface Mass Density:**
  $$\Delta \Sigma (r_p) = \rho_m \left[ \frac{2}{r^2_p} \int_0^{r_p} r' w_{p,cm}(r') d r' - w_{p,cm}(r_p)\right], \qquad w_{p,cm}(r_p) = 2 \int_0^{\pi_{\max}} \xi_{cm}(r_p, \pi)\,d\pi,$$
  where $\rho_m = \Omega_m \rho_\mathrm{crit}$, $\xi_{cm}(r_p, \pi)$ is the cluster–matter cross-correlation, and $\pi_{\max} = 100.0\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- **Cluster Miscentering Distribution:**
  $$P(x|\tau) = \frac{x}{\tau^2} \exp\left( - \frac{x}{\tau} \right),$$
  where $x = r_\mathrm{offset} / R_\lambda$, applied to a fraction $f_\mathrm{offset} = 0.165$ of clusters with $\tau = 0.166$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer optical cluster richness | dimensionless |
| $N_{\rm cyl}$ | Weighted counts-in-cylinders richness proxy | dimensionless |
| $R_\lambda$ | Cluster richness-scaled projected aperture radius | $h^{-1}\,\mathrm{physical\ Mpc}$ |
| $d_\mathrm{los}, d_{\rm cyl}$ | Line-of-sight galaxy separation and cylinder depth | $h^{-1}\,\mathrm{Mpc}$ |
| $M_{\rm h}$ | Cleaned CompaSO halo mass | $h^{-1}\,M_\odot$ |
| $M_{\min}, M_0, M_1, \alpha, \sigma_{\log M}$ | HOD central and satellite occupation parameters | $M_{\min}, M_0, M_1$ in $h^{-1}\,M_\odot$; $\alpha, \sigma_{\log M}$ dimensionless |
| $N_{14}$ | Mean number of galaxies in a $10^{14}\,h^{-1}\,M_\odot$ halo | dimensionless |
| $\epsilon_{\min}, \epsilon_{14}, \epsilon_\alpha$ | Linear redshift-evolution coefficients for HOD parameters | dimensionless |
| $\Delta\Sigma(r_p)$ | Stacked excess surface mass density lensing profile | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving/physical per DES-Y1 convention) |
| $w_{p,cm}(r_p), \xi_{cm}(r_p, \pi)$ | Projected and 3D cluster–matter cross-correlation functions | $w_{p,cm}$ in $h^{-1}\,\mathrm{Mpc}$; $\xi_{cm}$ dimensionless |
| $f_\mathrm{offset}, \tau, r_\mathrm{offset}$ | Miscentered cluster fraction, Gamma scale parameter, and offset radius | $f_\mathrm{offset}, \tau$ dimensionless; $r_\mathrm{offset}$ in $h^{-1}\,\mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- [DES Year 1](../entities/des-y1.md) — source of the 6504-cluster [redMaPPer](../entities/redmapper.md) catalog and weak lensing $\Delta\Sigma$ measurements over $1321\,\mathrm{deg}^2$.[^raw]
- [Metacalibration](../entities/metacalibration.md) — DES-Y1 source galaxy shape catalog used for cluster shear profiles.[^raw]
- [BPZ](../entities/bpz.md) — DES-Y1 photometric redshift catalog used for source redshifts.[^raw]
- [AbacusSummit](../entities/abacussummit.md) — six $2.0\,h^{-1}\,\mathrm{Gpc}$, $6192^3$-particle $N$-body realizations at fiducial [Planck](../entities/planck.md) cosmology ($z = 0.3, 0.4, 0.5$ snapshots).[^raw]
- **CompaSO** (`entities/compaso`, candidate) — cleaned halo catalogs providing halo masses $M_{\rm h}$ and subhalo center-of-mass centers.[^raw]
- [Corrfunc](../entities/corrfunc.md) — computes real-space cluster–matter cross-correlations $\xi_{cm}(r_p, \pi)$.[^raw]
- [emcee](../entities/emcee.md) — MCMC sampler used to sample posterior distributions of HOD and Gaussian model parameters.[^raw]

## Entities Mentioned

- [Dark Energy Survey (DES)](../entities/des.md) — parent photometric survey for DES-Y1 cluster and $3\times2\mathrm{pt}$ analyses.[^raw]
- [DES Year 1](../entities/des-y1.md) — primary observational dataset for cluster abundances and weak lensing.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder used to select the DES-Y1 and SDSS cluster samples.[^raw]
- [Planck](../entities/planck.md) — CMB cosmology ($\Omega_m = 0.314$, $\sigma_8 = 0.8080$) adopted as the fixed fiducial simulation cosmology.[^raw]
- [Buzzard](../entities/buzzard.md) — synthetic galaxy catalog against which scale- and richness-dependent lensing selection bias predictions are compared.[^raw]
- [SDSS](../entities/sdss.md) — spectroscopic survey reference for redMaPPer projection fraction comparisons.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future survey context for applying simulation-based forward modeling.[^raw]
- [Euclid](../entities/euclid.md) — future survey context for cluster cosmology.[^raw]
- [Roman Space Telescope](../entities/roman.md) — future survey context for cluster cosmology.[^raw]

## Concepts Covered

- [Cluster Cosmology](../concepts/cluster-cosmology.md) — joint modeling of cluster abundances and weak lensing mass calibration.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — resolution of the $5.6\sigma$ DES-Y1 cluster tension with *Planck* $\Omega_m$–$\sigma_8$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — $15\%\text{--}40\%$ large-scale boost in $\Delta\Sigma$ due to correlated richness–lensing scatter.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — line-of-sight overdensities modeled via quadratic-weighted counts-in-cylinders.[^raw]
- [Percolation](../concepts/percolation.md) — exclusive galaxy-to-cluster assignment prioritizing more massive systems.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — forward-modeled and emulated stacked shear observable $\Delta\Sigma(r_p)$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — inferred unimodal mass distributions with low-mass tails and $\langle \log M_h | \lambda=40, z=0.35\rangle = 14.25 \pm 0.027$.[^raw]
- [Miscentering](../concepts/miscentering.md) — Gamma-distributed radial offsets applied with $f_\mathrm{offset} = 0.165$ and $\tau = 0.166$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function used for abundance-matching snapshot halo masses to median cluster redshifts.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer $\lambda$ mapped empirically to cylinder proxy $N_{\rm cyl}$.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — five-parameter central/satellite galaxy occupation model used to paint mock galaxies onto AbacusSummit halos.[^raw]

## Limitations & Caveats

- Cosmological parameters are held fixed at the fiducial *Planck* values rather than varied jointly with the HOD parameters.[^raw]
- Several model nuisance parameters are fixed rather than marginalized: $\log M_0 = 11.7$, $\sigma_{\log M} = 0.1$, the cylinder depth $d_{\rm cyl}$ (fixed to the DES-Y1 projection kernel width because it was poorly constrained when free), and miscentering parameters ($f_\mathrm{offset} = 0.165$, $\tau = 0.166$).[^raw]
- The best-fit HOD predicts a surprisingly low halo occupancy ($N_{14} \approx 3$ at $10^{14}\,h^{-1}\,M_\odot$, with $\approx 80\%$ of cluster richness from line-of-sight halos) and remains in tension with the mass–richness relation of To et al. (2021b) even for $r_p \ge 2.0\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- The likelihood assumes richness bins are uncorrelated (shape-noise-dominated approximation) and relies on a Gaussian process emulator with $\lesssim 2\%$ systematic uncertainty.[^raw]

## Key Figures

- `fig1.pdf` — Comparison of DES-Y1 cluster weak lensing profiles $\Delta\Sigma(r_p)$ in three redshift bins ($0.20 < z < 0.35$, $0.35 < z < 0.50$, $0.50 < z < 0.65$) with the posterior mean model and 200 MCMC samples at *Planck* cosmology.[^raw]
- `fig2.pdf` — Best-fit halo mass distributions per richness bin at $z \in [0.20, 0.35)$ showing unimodal low-mass tails (left) and scale-dependent weak lensing selection bias compared to Wu et al. (2022) (right).[^raw]
- `fig1SM.pdf` — Supplemental Material figure referenced in the text.[^raw]
- `fig2SM.pdf` — Supplemental Material figure referenced in the text.[^raw]

[^raw]: Salcedo, Andrés N. (2024). "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck." 2024PhRvL.133v1002S.
