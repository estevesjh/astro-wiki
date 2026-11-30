---
type: Source
title: "DESI 2024 V: Full-Shape galaxy clustering from galaxies and quasars"
description: "Presents the DESI Data Release 1 Full-Shape galaxy and quasar clustering analysis across over 4.7 million redshifts using both Full-Modelling and ShapeFit template-fitting perturbation theory methods."
tags: ["cosmology", "large-scale-structure", "full-shape-clustering"]
aliases: ["2025JCAP...09..008A", "2411.12021"]
bibcode: "2025JCAP...09..008A"
arxiv: "2411.12021"
doi: "10.48550/arXiv.2411.12021"
year: 2025
first_author: "Adame, A. G."
journal: "JCAP"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025JCAP...09..008A"
sources:
  - id: "raw"
    resource: "../../raw/2025JCAP...09..008A"
    title: "DESI 2024 V: Full-Shape galaxy clustering from galaxies and quasars"
    author: "human:adame"
    last_modified: "2025-01-01T00:00:00Z"
---

# Adame (2025): DESI 2024 V: Full-Shape galaxy clustering from galaxies and quasars

## Summary

This paper presents the Full-Shape two-point clustering analysis of galaxies and quasars from the [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) Data Release 1 (DR1), comprising observations taken on the Mayall Telescope at Kitt Peak between May 14, 2021, and June 14, 2022.[^raw] While the full DR1 large-scale structure (LSS) catalogue contains over 5.7 million unique object spectra (a factor of $\sim 3$ increase over [SDSS](../entities/sdss.md) DR16), the lower-redshift emission line galaxy bin (`ELG1`, $0.8 < z < 1.1$) is excluded from the Full-Shape analysis after failing pre-unblinding tests due to uncorrected fibre-collision systematics, leaving over 4.7 million unique redshifts across six tracer samples spanning $0.1 < z < 2.1$.[^raw]

Cosmological information is extracted from the redshift-space power spectrum multipoles using one-loop effective field theory (EFT) / perturbation theory models, cross-checked across Lagrangian and Eulerian perturbation theory resummation schemes.[^raw] The analysis is performed under both a direct Full-Modelling approach (fitting cosmological parameters alongside $\sim 10$ bias, counterterm, and stochastic nuisance parameters) and a template-fitting ShapeFit compression approach, and is combined with DESI DR1 galaxy, quasar, and Ly$\alpha$ [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) measurements.[^raw]

## Key Claims & Measurements

- **Sample sizes and effective volumes:** Across the six included DESI DR1 Full-Shape samples, the tracer counts, effective redshifts, reference power spectrum monopole amplitudes $P_0(k = 0.14\,h\,\mathrm{Mpc}^{-1})$, and effective volumes $V_{\rm eff}$ are:[^raw]
  - `BGS` ($0.1 < z < 0.4$): $N_{\rm tracer} = 300{,}017$, $z_{\rm eff} = 0.295$, $P_0 \sim 9.2 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 1.7\,\mathrm{Gpc}^3$.[^raw]
  - `LRG1` ($0.4 < z < 0.6$): $N_{\rm tracer} = 506{,}905$, $z_{\rm eff} = 0.510$, $P_0 \sim 8.9 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 2.6\,\mathrm{Gpc}^3$.[^raw]
  - `LRG2` ($0.6 < z < 0.8$): $N_{\rm tracer} = 771{,}875$, $z_{\rm eff} = 0.706$, $P_0 \sim 8.9 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 4.0\,\mathrm{Gpc}^3$.[^raw]
  - `LRG3` ($0.8 < z < 1.1$): $N_{\rm tracer} = 859{,}824$, $z_{\rm eff} = 0.919$, $P_0 \sim 8.4 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 5.0\,\mathrm{Gpc}^3$.[^raw]
  - `ELG2` ($1.1 < z < 1.6$): $N_{\rm tracer} = 1{,}415{,}687$, $z_{\rm eff} = 1.317$, $P_0 \sim 2.9 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 2.7\,\mathrm{Gpc}^3$.[^raw]
  - `QSO` ($0.8 < z < 2.1$): $N_{\rm tracer} = 856{,}652$, $z_{\rm eff} = 1.491$, $P_0 \sim 5.0 \times 10^3\,(h^{-1}\mathrm{Mpc})^3$, $V_{\rm eff} = 1.5\,\mathrm{Gpc}^3$.[^raw]
- **Survey operations:** DESI DR1 comprises 2,744 dark-time tiles (LRG, ELG, QSO) and 2,275 bright-time tiles (BGS) observed using 5,000 robotic fibre positioners across 10 spectrographs.[^raw]
- **Counterterm prior calibration:** Requiring the $1\sigma$ counterterm power spectrum contribution to remain at or below $X = 0.5$ (50%) of the linear galaxy power spectrum at $k_{\rm max} = 0.20\,h^{-1}\mathrm{Mpc}$ yields a $1\sigma$ Gaussian prior width of $\alpha_{0,2} = 12.5\,\mathrm{Mpc}^2\,h^{-2}$.[^raw]
- **Fiducial ShapeFit reference cosmology:** Under the baseline [Planck](../entities/planck.md)-$\Lambda$CDM fiducial model with $r_d = 99.0792\,\mathrm{Mpc}/h$, the fiducial growth-rate amplitude $f\sigma_{s8}(z_{\rm eff})$ spans from $0.4723$ (`BGS`, $z_{\rm eff}=0.295$) and $0.4733$ (`LRG1`, $z_{\rm eff}=0.510$) down to $0.3750$ (`QSO`, $z_{\rm eff}=1.491$).[^raw]
- **Systematic robustness:** Omitting the imaging systematic correction has a negligible effect on the combined all-tracer posterior (driven mainly by BGS, LRGs, and QSO), and switching the physical baryon density $\Omega_b h^2$ prior from Big Bang Nucleosynthesis (BBN) to Planck has a minor impact on $H_0$.[^raw]

## Key Equations & Formalism

- **Observed redshift with peculiar velocity:**
  $$z_{\rm obs} \simeq z_{\rm cosmo} + \frac{v_{\rm pec}}{c}$$
  where $z_{\rm obs}$ is the observed redshift, $z_{\rm cosmo}$ is the cosmological redshift, $v_{\rm pec}$ is the line-of-sight peculiar velocity, and $c$ is the speed of light.[^raw]
- **Leading-order galaxy density and counterterm contributions in redshift space:**
  $$\delta^{(1)}(k,\mu) = (b + f\mu^2)\delta_L(k), \qquad \delta_{\rm CT}(k,\mu) = \frac{1}{2}(b\alpha_0 + f\mu^2\alpha_2 + \ldots) k^2 \delta_L(k)$$
  where $\delta_L(k)$ is the real-space linear matter (cold dark matter + baryon) density field, $b$ is the linear galaxy bias, $f$ is the logarithmic growth rate, $\mu$ is the cosine of the angle between the pair separation vector and the line of sight, and $\alpha_0, \alpha_2$ are the monopole and quadrupole counterterms.[^raw]
- **Gaussian prior bound on counterterms:**
  $$\frac{X}{k_{\rm max}^2} \geq |\alpha_{0,2}|$$
  where $X = 0.5$ is the fractional threshold relative to the linear signal at $k_{\rm max} = 0.20\,h^{-1}\mathrm{Mpc}$, yielding $\alpha_{0,2} = 12.5\,\mathrm{Mpc}^2\,h^{-2}$.[^raw]
- **Debiased precision matrix with external systematic covariance:**
  $$\hat{\mathbf{D}} = \frac{1}{n_S - 1} (\mathbf{X} + \mathbf{C}_e)^{-1} \mathbf{X} \left\{ \mathrm{tr}\!\left[(\mathbf{X} + \mathbf{C}_e)^{-1} \mathbf{X}\right] \cdot \mathbb{I} + (\mathbf{X} + \mathbf{C}_e)^{-1} \mathbf{X} \right\}, \qquad \hat{\mathbf{\Psi}} = (\mathbb{I} - \hat{\mathbf{D}})(\mathbf{X} + \mathbf{C}_e)^{-1}$$
  where $\mathbf{X}$ is the sample covariance estimated from $n_S$ mock realisations and $\mathbf{C}_e$ is an exact external (e.g., systematic) covariance matrix; when $\mathbf{C}_e = 0$, this reduces to the Hartlap correction $\mathbf{D} = \frac{N_{\rm bins} + 1}{n_S - 1}\mathbb{I}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm eff}$ | Effective redshift of a tracer sample | dimensionless |
| $V_{\rm eff}$ | Effective survey volume of a tracer sample | $\mathrm{Gpc}^3$ |
| $P_0(k)$ | Power spectrum monopole amplitude | $(h^{-1}\mathrm{Mpc})^3$ |
| $D_M(z)$ | Comoving angular diameter distance | $\mathrm{Mpc}$ (or $\mathrm{Mpc}/h$) |
| $D_H(z)$ | Hubble distance $c/H(z)$ | $\mathrm{Mpc}$ (or $\mathrm{Mpc}/h$) |
| $D_V(z)$ | Isotropic BAO volume-averaged distance | $\mathrm{Mpc}$ (or $\mathrm{Mpc}/h$) |
| $r_d$ | Sound horizon scale at the drag epoch | $\mathrm{Mpc}/h$ |
| $f\sigma_{s8}(z)$ | Growth rate times cold+baryon fluctuation amplitude at $8\,h^{-1}\mathrm{Mpc}$ | dimensionless |
| $b$ | Linear galaxy bias | dimensionless |
| $f$ | Logarithmic growth rate of structure | dimensionless |
| $\mu$ | Cosine of angle between pair separation and line of sight | dimensionless |
| $\alpha_0, \alpha_2$ | EFT redshift-space counterterm parameters | $\mathrm{Mpc}^2\,h^{-2}$ |
| $\mathbf{X}, \mathbf{C}_e$ | Sample covariance ($n_S$ mocks) and external systematic covariance | $[(h^{-1}\mathrm{Mpc})^3]^2$ |
| $\hat{\mathbf{\Psi}}$ | Debiased inverse total covariance (precision) matrix | $[(h^{-1}\mathrm{Mpc})^3]^{-2}$ |

## Data, Mocks & Tools Used

- [DESI](../entities/desi.md) — DR1 LSS galaxy and quasar catalogues (`BGS`, `LRG1`, `LRG2`, `LRG3`, `ELG2`, `QSO`) from the `iron` spectroscopic processing run.[^raw]
- [DECaLS](../entities/decals.md) — Photometric targeting across both Galactic caps, split into DES and non-DES regions for QSOs.[^raw]
- **BASS / MzLS** (`entities/bass-mzls`, candidate) — Photometric targeting in the North Galactic Cap at $\mathrm{Dec} > 32.375^\circ$.[^raw]
- **fiberassign** (`entities/fiberassign`, candidate) — DESI focal-plane fibre-assignment software used to filter random catalogues to the observed footprint and tile/fibre selection.[^raw]
- [AbacusSummit](../entities/abacussummit.md) — N-body mock catalogues used to validate Full-Modelling and ShapeFit pipelines (`AbacusSummit_v4_2_complete_corrected_thetacut_25mocks`).[^raw]
- **velocileptors** (`entities/velocileptors`, candidate) — Perturbation theory code used for EPT/LPT (`reptvelocileptors`) Full-Shape modelling.[^raw]

## Entities Mentioned

- [DESI](../entities/desi.md) — Primary spectroscopic survey providing the DR1 galaxy and quasar samples.[^raw]
- [SDSS](../entities/sdss.md) — Earlier spectroscopic survey used for baseline comparisons (DR16).[^raw]
- [BOSS / eBOSS](../entities/boss.md) — Predecessor spectroscopic surveys where EFT Full-Shape methods were previously applied.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Historical spectroscopic survey cited for early BAO and RSD validations.[^raw]
- [DECaLS](../entities/decals.md) — Legacy imaging survey providing target photometry.[^raw]
- [DES](../entities/des.md) — Footprint sub-region within DECaLS for QSO target selection.[^raw]
- [Planck](../entities/planck.md) — CMB experiment providing the fiducial $\Lambda$CDM cosmology and $\Omega_b h^2$ comparison prior.[^raw]

## Concepts Covered

- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Line-of-sight clustering anisotropy used to constrain $f\sigma_8$.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Standard ruler combined with Full-Shape measurements to break degeneracies.[^raw]
- **Alcock-Paczynski Effect** (`concepts/alcock-paczynski-effect`, candidate) — Geometric distortion along vs. across the line of sight constraining $D_M(z)H(z)$.[^raw]
- **Effective Field Theory of Large-Scale Structure** (`concepts/effective-field-theory-lss`, candidate) — One-loop perturbation theory with symmetry-constrained bias and counterterms $\alpha_0, \alpha_2$.[^raw]
- **ShapeFit** (`concepts/shapefit`, candidate) — Extended template-fitting compression extracting BAO distances, $f\sigma_{s8}$, and power spectrum shape.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Galaxy-halo connection model tested in best-fit ShapeFit checks.[^raw]
- [Covariance Estimation](../concepts/covariance-estimation.md) — Debiased precision matrix estimator combining mock sample covariance with external systematic covariance.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — Parameter estimation and prior-volume / projection effects with $\sim 10$ nuisance parameters.[^raw]

## Limitations & Caveats

- **Exclusion of `ELG1` ($0.8 < z < 1.1$):** Uncorrected systematic effects associated with fibre collisions caused `ELG1` to fail pre-unblinding tests for Full-Shape clustering, so it is omitted from the Full-Shape analysis (though retained in the DR1 BAO analysis).[^raw]
- **Prior and projection effects:** Perturbation theory models require $\sim 10$ nuisance parameters (bias, non-linear counterterms, stochasticity); when data constraining power is limited, prior choices and parameterisations can induce projection effects in marginalised posteriors, particularly for extensions beyond $\Lambda$CDM.[^raw]
- **Counterterm scale cutoff:** Gaussian priors on counterterms are calibrated to limit their contribution to $\leq 50\%$ of the linear signal at $k_{\rm max} = 0.20\,h^{-1}\mathrm{Mpc}$.[^raw]

## Key Figures

- `FSanalysis.pdf` — Overview of the DESI DR1 Full-Shape analysis pipeline.[^raw]
- `Fit_Y1_unblinded_SF_fs8_final.pdf` — Unblinded DESI DR1 ShapeFit $f\sigma_8(z)$ measurements across tracer bins.[^raw]
- `Omegam_H0_sample_all.pdf` — Joint constraints in the $(\Omega_m, H_0)$ plane across all DESI DR1 samples.[^raw]
- `Omegam_sigma8_sample_all.pdf` — Joint constraints in the $(\Omega_m, \sigma_8)$ plane across all DESI DR1 samples.[^raw]
- `SDSS_DESI_compare_baseline_FS_new.pdf` — Comparison of baseline Full-Shape cosmological constraints between SDSS and DESI DR1.[^raw]
- `AbacusSummit_v4_2_complete_corrected_thetacut_25mocks_FM_MAP.pdf` — Full-Modelling MAP validation on 25 AbacusSummit mocks with theta-cut correction.[^raw]
- `AbacusSummit_v4_2_complete_corrected_thetacut_25mocks_SF_MAP.pdf` — ShapeFit MAP validation on 25 AbacusSummit mocks with theta-cut correction.[^raw]
- `Y1cutsky_velocileptors_EPT_LPT_FM_H0.pdf` — Comparison of `velocileptors` EPT and LPT Full-Modelling $H_0$ constraints on Y1 cutsky mocks.[^raw]
- `Y1cutsky_velocileptors_EPT_LPT_SF.pdf` — Comparison of `velocileptors` EPT and LPT ShapeFit constraints on Y1 cutsky mocks.[^raw]
- `HOD_bestfit_shapefit.pdf` — HOD best-fit ShapeFit validation.[^raw]
- `ELG2_NN.pdf` — Neural-network imaging systematic mitigation check for the `ELG2` sample.[^raw]
- `fsigma8_noMG_muvalues_v3c.pdf` — $f\sigma_8$ constraints without modified gravity across redshift bins.[^raw]
- `joint_fit_Abacus_complete_LCDM_priors.pdf` — Joint $\Lambda$CDM prior sensitivity test on AbacusSummit mocks.[^raw]
- `paper_desi-reptvelocileptors-fs-bao-all-nolya_schoneberg2024-bbn_planck2018-ns10.pdf` — Combined DESI Full-Shape + BAO (without Ly$\alpha$) constraints with BBN and $n_s$ priors.[^raw]
- `paper_desi-reptvelocileptors-fs-bao-all-nolya_schoneberg2024-bbn_planck2018-ns10_kmin.pdf` — $k_{\rm min}$ sensitivity test for combined DESI Full-Shape + BAO constraints.[^raw]

[^raw]: Adame, A. G. (2025). "DESI 2024 V: Full-Shape galaxy clustering from galaxies and quasars." 2025JCAP...09..008A.
