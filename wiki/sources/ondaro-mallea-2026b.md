---
type: Source
title: "Interpreting the stacked kinetic SZ signal II: the degeneracy between satellite galaxies and baryonic feedback"
description: "Quantifies how satellite galaxies in DESI-like samples mimic baryonic feedback in stacked kinetic Sunyaev-Zel'dovich profiles using FLAMINGO simulations, biasing inferred halo gas fractions low if neglected."
tags: ["cosmology", "baryonic-feedback", "ksz-effect", "satellite-galaxies"]
aliases: ["2026arXiv261017200O", "2610.17200"]
bibcode: "2026arXiv261017200O"
arxiv: "2610.17200"
doi: "10.48550/arXiv.261017200"
year: 2026
first_author: "Ondaro-Mallea, Lurdes"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv261017200O"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv261017200O"
    title: "Interpreting the stacked kinetic SZ signal II: the degeneracy between satellite galaxies and baryonic feedback"
    author: "human:ondaro-mallea"
    last_modified: "2026-01-01T00:00:00Z"
---

# Ondaro-Mallea (2026): Interpreting the stacked kinetic SZ signal II: the degeneracy between satellite galaxies and baryonic feedback

## Summary

Stacked kinetic Sunyaev-Zel'dovich (kSZ) measurements around galaxy samples probe the diffuse ionised gas around dark matter haloes and provide constraints on baryonic feedback, but their physical interpretation depends sensitively on the presence of satellite galaxies in the stacking sample.[^raw] Using the [FLAMINGO](../entities/flamingo.md) hydrodynamical simulations, this work constructs realistic [DESI](../entities/desi.md)-like mock samples of luminous red galaxies (LRGs at $z = 0.70$), the bright galaxy sample (BGS at $z = 0.25$), and emission-line galaxies (ELGs at $z = 1.10$) to isolate the interplay between satellite galaxies and baryonic feedback in compensated aperture photometry (CAP) filtered kSZ profiles.[^raw]

Both satellite galaxies and baryonic feedback suppress and broaden the small-scale stacked optical depth profile: feedback expels gas from inner haloes to larger radii, while stacking on satellites measures the gas profile offset from the host halo centre where the gas density peaks.[^raw] Although satellites constitute only $20\text{--}30\%$ of each sample, they occupy much more massive host haloes than central galaxies and therefore contribute $50\text{--}80\%$ of the total stacked kSZ signal.[^raw] At the precision of current [DESI](../entities/desi.md)$\times$[ACT](../entities/act.md) measurements, neglecting satellites in the theoretical modelling biases inferred halo gas fractions low by up to a factor of two and overestimates baryonic feedback strength, especially for the LRG and BGS samples.[^raw]

Remaining agnostic about the satellite population removes this bias at the cost of reduced constraining power, meaning robust feedback constraints require knowing the satellite fraction to better than $10\%$, for example from galaxy-galaxy lensing and clustering of the same samples.[^raw] Furthermore, satellites trace the anisotropic gas distribution around their host haloes, an effect contributing $\approx 10\%$ of the signal that will become statistically significant in upcoming surveys and will likely require simulation-based models to capture.[^raw]

## Key Claims & Measurements

- **Satellite contribution to the stacked kSZ signal:** Although satellites represent $20\text{--}30\%$ of the mock galaxy samples ($f_{\rm sat} = 0.24$ for LRGs, $0.32$ for BGS, and $0.30$ for ELGs), they account for $50\text{--}80\%$ of the kSZ signal because their host haloes are substantially more massive than those of centrals ($\langle M_{\rm sat}\rangle/\langle M_{\rm cen}\rangle = 6.32$ for LRGs, $31.66$ for BGS, and $7.65$ for ELGs).[^raw]
- **Mock sample halo occupation properties ($\log_{10}[M_{200\mathrm{m}}/h^{-1}M_\odot]$):**
  - DESI LRG-like ($z = 0.70$): $\log\langle M\rangle = 13.20$, $\log\langle M_\star\rangle = 11.13$, $\log\langle M_{\rm cen}\rangle = 12.84$, $\log\langle M_{\rm sat}\rangle = 13.64$, mean miscentering $\langle d\rangle/\langle R_{\rm 200m}\rangle = 0.79$, and $f_{\rm sat} = 0.24$.[^raw]
  - DESI BGS-like ($z = 0.25$): $\log\langle M\rangle = 13.24$, $\log\langle M_\star\rangle = 10.57$, $\log\langle M_{\rm cen}\rangle = 12.20$, $\log\langle M_{\rm sat}\rangle = 13.70$, $\langle d\rangle/\langle R_{\rm 200m}\rangle = 0.67$, and $f_{\rm sat} = 0.32$.[^raw]
  - DESI ELG-like ($z = 1.10$): $\log\langle M\rangle = 12.41$, $\log\langle M_\star\rangle = 10.33$, $\log\langle M_{\rm cen}\rangle = 11.93$, $\log\langle M_{\rm sat}\rangle = 12.81$, $\langle d\rangle/\langle R_{\rm 200m}\rangle = 0.77$, and $f_{\rm sat} = 0.30$.[^raw]
- **Bias from neglecting satellites:** At current [DESI](../entities/desi.md)$\times$[ACT](../entities/act.md) precision, modelling the stacked kSZ signal with centrals only biases the inferred halo gas fractions $f_{\rm gas}$ low by up to a factor of two and overestimates baryonic feedback strength, particularly for LRG and BGS samples, with satellite miscentering being the dominant driver.[^raw]
- **Requirement on satellite fraction knowledge:** Avoiding bias without sacrificing constraining power requires knowing the satellite fraction $f_{\rm sat}$ to better than $10\%$ (e.g., via clustering and weak-lensing measurements of the same galaxy samples).[^raw]
- **Anisotropic gas and satellite contribution:** Satellites trace the anisotropic gas distribution around host haloes, contributing $\approx 10\%$ of the signal ($9\%$ at $\theta = 1\,\mathrm{arcmin}$ in the fiducial definition, falling to $3\%$ when satellites outside $R_{\rm 200m}$ are reclassified as centrals), which will become statistically significant in upcoming surveys.[^raw]
- **CAP-filter convergence and angular scales:** The CAP-filtered optical depth converges after integrating over $\approx 10\,h^{-1}\,\mathrm{Mpc}$ along the line of sight (well below the $\approx 50\,h^{-1}\,\mathrm{Mpc}$ velocity coherence length), while most kSZ constraining power lies at small angular scales $\theta \lessapprox 3\,\mathrm{arcmin}$ (with primary CMB anisotropies limiting S/N at $\theta \gtrapprox 3\text{--}4\,\mathrm{arcmin}$).[^raw]
- **Gaussian Process emulator accuracy:** A PCA-compressed Gaussian Process emulator trained on five central-only [FLAMINGO](../entities/flamingo.md) feedback variations ($f_{\rm gas}+2\sigma$, fiducial $f_{\rm gas}$, $f_{\rm gas}-2\sigma$, $f_{\rm gas}-4\sigma$, $f_{\rm gas}-8\sigma$) using two principal components per side achieves $1\text{--}2\%$ interpolation accuracy and $< 6\%$ extrapolation accuracy, recovering the true $f_{\rm gas}(M)$ within the $16\text{--}84\%$ ($1\sigma$) posterior interval for all three DESI-like samples.[^raw]
- **Miscentering uncertainty scaling with feedback:** At $\theta = 1\,\mathrm{arcmin}$ for the LRG-like sample, the absolute miscentering uncertainty (bracketed by satellites at the halo centre versus at $R_{\rm 200m}$) reaches $\approx 50\%$ of the signal when gas traces dark matter, decreases by a factor of $\approx 2.5$ in the extreme $f_{\rm gas}-8\sigma$ run, and is nearly independent of the underlying density profile in relative terms when normalised by each model's $\tau_{\rm gas}$.[^raw]

## Key Equations & Formalism

- **Stacked kSZ estimator:**
  $$T_{\rm ksz}(r_{\rm p}) = \left \langle T_{\rm CMB}(r_{\rm p}) \, v_{\rm stack} \right \rangle$$
  where $T_{\rm CMB}(r_{\rm p})$ is the CMB temperature map at projected distance $r_{\rm p}$ from each galaxy and $v_{\rm stack}$ is the estimated line-of-sight velocity weight.[^raw]
- **Leading-order optical depth relation:**
  $$T_{\rm ksz}(r_{\rm p}) \approx \langle \tau(r_{\rm p}) \rangle v_{\rm rms}^{h} r$$
  where $\langle \tau(r_{\rm p}) \rangle$ is the mean optical depth profile, $v_{\rm rms}^{h}$ is the rms line-of-sight velocity of host haloes, and $r$ is the cross-correlation coefficient between gas velocity and stacking velocity.[^raw]
- **Compensated aperture photometry (CAP) filter:**
  $$\tau^{\rm CAP}(r_{\rm p}) = \tau(<r_{\rm p}) - \left[ \tau(<\sqrt{2}r_{\rm p}) -\tau(<r_{\rm p}) \right]$$
  measuring the excess projected optical depth within aperture $r_{\rm p}$ relative to the adjacent annulus $[r_{\rm p}, \sqrt{2}r_{\rm p}]$.[^raw]
- **Halo gas fraction:**
  $$f_{\rm gas}(M)=\frac{M_{\rm gas}}{M}$$
  where $M_{\rm gas}$ and $M$ are the gas mass and total mass enclosed within halo radius $R$.[^raw]
- **Gaussian Process emulator kernel:**
  $$K_{ij} = \exp\left( -\frac{\lVert \mathbf{c}_i - \mathbf{c}_j \rVert^{2}}{2\ell^{2}} \right) + 10^{-10}\,\delta_{ij}$$
  where $\mathbf{c}_i$ are the two principal-component coordinates of the halo gas fraction $f_{\rm gas}(M)$ for training run $i$, $\ell$ is the length scale, and $\delta_{ij}$ is the Kronecker delta.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\rm ksz}(r_{\rm p})$ | Stacked kinetic Sunyaev-Zel'dovich temperature signal | $\mu\mathrm{K}\cdot\mathrm{km\,s^{-1}}$ or $\mu\mathrm{K}$ (velocity-weighted) |
| $T_{\rm CMB}(r_{\rm p})$ | CMB temperature fluctuation at projected separation $r_{\rm p}$ | $\mu\mathrm{K}$ |
| $v_{\rm stack}$ | Reconstructed line-of-sight galaxy/gas velocity weight | $\mathrm{km\,s^{-1}}$ |
| $\langle \tau(r_{\rm p}) \rangle$ | Mean optical depth profile around the galaxy sample | dimensionless |
| $\tau^{\rm CAP}(r_{\rm p})$ | Compensated aperture photometry filtered optical depth | dimensionless |
| $v_{\rm rms}^{h}$ | Root-mean-square line-of-sight velocity of host haloes | $\mathrm{km\,s^{-1}}$ |
| $r$ | Cross-correlation coefficient between true gas and stacking velocities | dimensionless |
| $r_{\rm p}$ | Comoving projected distance from galaxy position | $h^{-1}\,\mathrm{Mpc}$ |
| $\theta$ | Angular aperture radius on the sky | $\mathrm{arcmin}$ |
| $f_{\rm gas}(M)$ | Halo gas mass fraction $M_{\rm gas}/M$ | dimensionless |
| $M_{200\mathrm{m}}$ | Host halo mass within $R_{\rm 200m}$ | $h^{-1}\,M_\odot$ |
| $R_{\rm 200m}$ | Radius enclosing $200\times$ the mean matter density of the Universe | $h^{-1}\,\mathrm{Mpc}$ |
| $f_{\rm sat}$ | Satellite galaxy fraction in the sample | dimensionless |
| $\langle d \rangle / \langle R_{\rm 200m} \rangle$ | Mean satellite offset normalised by mean host halo radius | dimensionless |

## Data, Mocks & Tools Used

- [FLAMINGO](../entities/flamingo.md) — Fiducial ($f_{\rm gas}$) and feedback-varied ($f_{\rm gas}+2\sigma$, $f_{\rm gas}-2\sigma$, $f_{\rm gas}-4\sigma$, $f_{\rm gas}-8\sigma$) cosmological hydrodynamical simulations used to construct DESI-like galaxy mocks and kSZ profiles.[^raw]
- **HBT-HERONS** (`entities/hbt-herons`, candidate) — Fiducial history-based substructure finder used to identify subhaloes and classify centrals versus satellites within 3D `FoF` haloes.[^raw]
- **VELOCIraptor** (`entities/velociraptor`, candidate) — Alternative substructure finder tested in the appendix to verify robustness against subhalo-finder choices.[^raw]
- **SOAP** (`entities/soap`, candidate) — Spherical Overdensity and Aperture Processor used to compute host halo properties ($M_{200\mathrm{m}}$, $R_{200\mathrm{m}}$).[^raw]
- **halotools** (`entities/halotools`, candidate) — Modified version used to compute projected gas mass profiles around mock galaxies prior to CAP filtering.[^raw]
- [DESI](../entities/desi.md) — Target galaxy survey (LRG, BGS, and ELG selections) whose DR2 clustering, mean halo masses, and number densities are mimicked in the mock samples.[^raw]
- [ACT](../entities/act.md) — Reference CMB experiment providing the $\mathrm{FWHM} = 1.6\,\mathrm{arcmin}$ Gaussian beam and DESI DR2$\times$ACT measurement covariance used in the likelihood fits.[^raw]

## Entities Mentioned

- [FLAMINGO](../entities/flamingo.md) — Primary hydrodynamical simulation suite and feedback-variation ladder.[^raw]
- [DESI](../entities/desi.md) — Galaxy survey defining the LRG ($z=0.70$), BGS ($z=0.25$), and ELG ($z=1.10$) mock samples.[^raw]
- [ACT](../entities/act.md) — High-resolution CMB survey providing the beam and covariance for DESI$\times$ACT kSZ comparisons.[^raw]
- [BOSS](../entities/boss.md) — Earlier spectroscopic galaxy survey cited for foundational stacked kSZ detections.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey cited for recent low gas fraction measurements in optically selected galaxy groups and pre-eROSITA calibration context.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Primary physical process redistributing gas from inner haloes to larger radii, parametrised via the FLAMINGO $f_{\rm gas} \pm N\sigma$ variations.[^raw]
- [Miscentering](../concepts/miscentering.md) — Dominant mechanism by which satellite galaxies offset from the host halo centre suppress and broaden the small-scale stacked kSZ profile.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Characterises the host halo mass distributions of centrals and satellites for the DESI-like LRG, BGS, and ELG samples.[^raw]
- [Halo Model](../concepts/halo-model.md) — Framework separating the 1-halo small-scale gas profile from the 2-halo large-scale structure contribution.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — External probe providing the mean host halo mass constraints for the DESI LRG and BGS samples.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing measurements used in prior works to calibrate sample halo masses and constrain satellite fractions.[^raw]

## Limitations & Caveats

- **Fixed velocity prefactors:** The analysis assumes the rms host halo velocity $v_{\rm rms}^h$ and the velocity cross-correlation coefficient $r$ are known and neglects $\approx 10\%$ higher-order scale-dependent velocity non-linearities studied in the companion paper.[^raw]
- **Fixed characteristic halo mass:** Host halo masses are fixed to external observational estimates (CMB lensing or clustering HODs), isolating the small-scale satellite–feedback degeneracy rather than jointly fitting mass uncertainties.[^raw]
- **Subhalo finder and `FoF` boundary sensitivity:** Central/satellite classification depends on the substructure algorithm (`HBT-HERONS` vs. `VELOCIraptor`) and `FoF` linking across neighbouring structures; reclassifying satellites beyond $R_{\rm 200m}$ as centrals changes most summary quantities by $\lesssim 10\%$ but reduces the $\theta = 1\,\mathrm{arcmin}$ anisotropic gas contribution from $9\%$ to $3\%$.[^raw]
- **Emulator training density and extrapolation:** The GP emulator is trained on only five central-only feedback runs compressed to two PCA modes each; while interpolation errors are $1\text{--}2\%$, extrapolation at the extremes ($f_{\rm gas}+2\sigma$, $f_{\rm gas}-8\sigma$) reaches up to $\approx 6\%$.[^raw]

## Key Figures

- `HOD_obs_mocks.png` — Halo occupation distributions of the DESI-like LRG (blue), BGS (orange), and ELG (green) mock samples, showing high-mass tails dominated by satellite galaxies.[^raw]
- `paper_forward_loo_all_samples_nosat.png` — Leave-one-out validation of the GP emulator across the five feedback variations, showing $1\text{--}2\%$ interpolation accuracy (solid) and $< 6\%$ extrapolation error (dashed).[^raw]
- `paper_holdout_fgas_ratio_FIDUCIAL_all_samples_nosat.png` — End-to-end emulator recovery test holding out the fiducial run, showing posterior halo gas fractions agreeing with truth within $1\sigma$ across all three samples.[^raw]
- `kSZ_baryons_CAP_beam_obs_mocks_all_full_signal_miscentering_budget_theta1arcmin.png` — Miscentering uncertainty at $\theta = 1\,\mathrm{arcmin}$ for the LRG-like sample across feedback models, shown normalised by dark matter $\tau_{\rm dm}$ (left) and by each model's $\tau_{\rm gas}$ (right).[^raw]
- `fgas_fit_FIDUCIAL_all_samples_nosat.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_baryons_CAP_beam_obs_mocks_all_full_signal_error_budget.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_baryons_CAP_beam_obs_mocks_all_full_signal_fsat_sigma.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_baryons_log_desi_dr2_lrg_pi_until_10_sub200000_CAP_cen_sat_2panels.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_contributions_obs_mocks_CAP_beam_all.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_sat_modelling_log_desi_dr2_lrg_pi_until_10_sub200000_CAP_sat.png` — Additional figure in the raw directory (from truncated body sections).[^raw]
- `kSZ_tau_physics_reverse_CAP_beam_obs_mocks_full_signal_nosat.png` — Additional figure in the raw directory (from truncated body sections).[^raw]

[^raw]: Ondaro-Mallea, Lurdes (2026). "Interpreting the stacked kinetic SZ signal II: the degeneracy between satellite galaxies and baryonic feedback." 2026arXiv261017200O.
