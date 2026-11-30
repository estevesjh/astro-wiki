---
type: Source
title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and galaxy-galaxy lensing using the MAGLIM lens sample"
description: "Fiducial DES Year 3 2x2pt cosmological constraints on LambdaCDM and wCDM using the 10.7-million-galaxy MagLim lens sample and Metacalibration source shapes."
tags: ["cosmology", "galaxy-clustering", "galaxy-galaxy-lensing"]
aliases: ["2022PhRvD.106j3530P", "2105.13546"]
bibcode: "2022PhRvD.106j3530P"
arxiv: "2105.13546"
doi: "10.1103/PhysRevD.106.103530"
year: 2022
first_author: "Porredon, A."
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:12:46Z }
resource: "https://ui.adsabs.harvard.edu/abs/2022PhRvD.106j3530P"
sources:
  - id: "raw"
    resource: "../../raw/2022PhRvD.106j3530P"
    title: "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and galaxy-galaxy lensing using the MAGLIM lens sample"
    author: "human:porredon"
    last_modified: "2022-01-01T00:00:00Z"
---

# Porredon (2022): Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and galaxy-galaxy lensing using the MAGLIM lens sample

## Summary

This paper presents the Dark Energy Survey Year 3 ([DES Year 3](../entities/des-y3.md)) cosmological constraints from the combination of galaxy clustering and galaxy-galaxy lensing ($2\times2\mathrm{pt}$) using the $\mathrm{MagLim}$ lens galaxy sample.[^raw] The $\mathrm{MagLim}$ sample was previously optimized for forecasted $w\mathrm{CDM}$ constraints by balancing galaxy number density against photometric redshift accuracy, comprising 10.7 million galaxies across $z_{\min} = 0.2$ to $z_{\max} = 1.05$ split into 6 tomographic bins.[^raw] For the weak lensing source sample, the analysis uses the [Metacalibration](../entities/metacalibration.md) shape catalog containing more than 100 million galaxies divided into 4 tomographic bins.[^raw]

After validating the modeling pipeline on simulated theory data vectors and N-body simulations, the fiducial cosmological constraints are derived using the first 4 tomographic bins of $\mathrm{MagLim}$ in both $\Lambda\mathrm{CDM}$ and $w\mathrm{CDM}$ models.[^raw] The fiducial results are consistent with [DES Year 1](../entities/des-y1.md) $2\times2\mathrm{pt}$ constraints and sit low with respect to [Planck Collaboration / CMB](../entities/planck.md) TT+TE+EE measurements in the $\Omega_{\mathrm{m}}$–$S_8$ plane at the $1\sigma$ level, matching the trend seen in other weak lensing surveys such as [Kilo-Degree Survey (KiDS)](../entities/kids.md) and [Hyper Suprime-Cam (HSC)](../entities/hsc.md).[^raw]

Internal consistency and model robustness are verified across angular scale splits (below and above $30\,\mathrm{Mpc}/h$), leave-one-out tomographic bin removals, and modeling variations including non-linear alignment (NLA) intrinsic alignments, removing the shear-ratio (SR) likelihood, fixing neutrino mass, applying non-linear galaxy bias, and sampling full-shape source $n(z)$ uncertainties with **Hyperrank** (`entities/hyperrank`, candidate).[^raw] Extending the analysis to smaller scales with a non-linear galaxy bias model yields substantial gains in constraining power, and the $\mathrm{MagLim}$ $2\times2\mathrm{pt}$ measurements are combined with cosmic shear in the companion DES-Y3 $3\times2\mathrm{pt}$ key paper.[^raw]

## Key Claims & Measurements

- **Sample sizes:** The $\mathrm{MagLim}$ lens sample contains 10.7 million galaxies over $0.2 \le z \le 1.05$ in 6 tomographic bins (with the first 4 bins used for fiducial cosmology), paired with more than 100 million source shapes in 4 tomographic bins from the [Metacalibration](../entities/metacalibration.md) catalog.[^raw]
- **Fiducial $\Lambda\mathrm{CDM}$ constraints (68% C.L.):** $S_8 = 0.778^{+0.037}_{-0.031}$ and $\Omega_{\mathrm{m}} = 0.320^{+0.041}_{-0.034}$.[^raw]
- **Fiducial $w\mathrm{CDM}$ constraints (68% C.L.):** $S_8 = 0.777^{+0.049}_{-0.051}$, $\Omega_{\mathrm{m}} = 0.320^{+0.044}_{-0.046}$, and dark energy equation of state $w = -1.031^{+0.218}_{-0.379}$.[^raw]
- **Non-linear galaxy bias extension:** Extending the analysis to smaller scales with a non-linear galaxy bias model improves constraining power by $31\%$ in the $\Omega_{\mathrm{m}}$–$S_8$ plane in $\Lambda\mathrm{CDM}$ and by $41\%$ in the $w$–$\Omega_{\mathrm{m}}$ plane in $w\mathrm{CDM}$.[^raw]
- **Comparison with CMB:** Fiducial $\Lambda\mathrm{CDM}$ constraints in the $\Omega_{\mathrm{m}}$–$S_8$ plane are low relative to [Planck Collaboration / CMB](../entities/planck.md) (TT+TE+EE) at the $1\sigma$ level.[^raw]
- **Internal consistency & robustness:** Results remain consistent across small-scale ($< 30\,\mathrm{Mpc}/h$) and large-scale ($> 30\,\mathrm{Mpc}/h$) splits, when excluding any single $\mathrm{MagLim}$ tomographic bin (with bin 3 causing the largest shift), and under model variations (NLA, no shear ratio, $w\mathrm{CDM}$, fixed neutrino mass, non-linear bias at linear-bias scale cuts, and **Hyperrank** (`entities/hyperrank`, candidate) source $n(z)$ marginalization).[^raw]

## Key Equations & Formalism

*(Note: The middle sections of the paper containing the full $2\times2\mathrm{pt}$ correlation function and likelihood equations were truncated in the provided excerpt; only the relations explicitly stated in the available text are recorded below.)*

- **NLA intrinsic alignment subspace of TATT:**
  $$a_2 = \eta_2 = b_{\mathrm{TA}} = 0$$
  where $a_2$, $\eta_2$, and $b_{\mathrm{TA}}$ are higher-order tidal alignment and tidal torquing (TATT) parameters set to zero to recover the non-linear alignment (NLA) model.[^raw]
- **Point-mass contribution to tangential shear ($\gamma_t$):**
  $$\gamma_t^{\mathrm{PM}}(\theta) \propto \theta^{-2}$$
  where $\theta$ is the angular separation; this term is marginalized over in the baseline analysis and becomes negligible in the large-scale ($>30\,\mathrm{Mpc}/h$) split.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Clustering amplitude parameter | dimensionless |
| $\Omega_{\mathrm{m}}$ | Matter energy density parameter | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\gamma_t$ | Galaxy-galaxy lensing tangential shear | dimensionless |
| $\theta$ | Angular separation | angle |
| $z_{\min}, z_{\max}$ | Redshift range of $\mathrm{MagLim}$ lens sample ($0.2$ to $1.05$) | dimensionless |
| $n(z)$ | Galaxy redshift distribution | dimensionless |
| $a_2, \eta_2, b_{\mathrm{TA}}$ | TATT intrinsic alignment model parameters (zero in NLA) | dimensionless |

## Data, Mocks & Tools Used

- [DES Year 3](../entities/des-y3.md) — $\mathrm{MagLim}$ lens galaxy sample (10.7 million galaxies) and $2\times2\mathrm{pt}$ data vector.[^raw]
- [Metacalibration](../entities/metacalibration.md) — weak lensing source shape catalog ($>100$ million galaxies in 4 tomographic bins).[^raw]
- [Buzzard](../entities/buzzard.md) — mock galaxy catalogs and N-body simulations used for pipeline validation (reflected in figure filenames).[^raw]
- [DNF](../entities/dnf.md) — photometric redshift estimator compared in redshift distribution validation figures.[^raw]
- **Hyperrank** (`entities/hyperrank`, candidate) — method for sampling full-shape source $n(z)$ realizations in the likelihood analysis.[^raw]
- [redMaGiC](../entities/redmagic.md) — complementary DES-Y3 lens galaxy sample used in parallel $2\times2\mathrm{pt}$ analyses.[^raw]

## Entities Mentioned

- [DES Year 3](../entities/des-y3.md) — primary survey dataset and $2\times2\mathrm{pt}$ analysis.[^raw]
- [DES Year 1](../entities/des-y1.md) — earlier DES $2\times2\mathrm{pt}$ analysis compared against DES-Y3.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB TT+TE+EE constraints compared in the $\Omega_{\mathrm{m}}$–$S_8$ plane.[^raw]
- [Kilo-Degree Survey (KiDS)](../entities/kids.md) — weak lensing survey showing a similar low-$S_8$ trend relative to CMB.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — weak lensing survey showing a similar low-$S_8$ trend relative to CMB.[^raw]
- [Euclid Mission](../entities/euclid.md) — future Stage IV photometric survey cited as a beneficiary of DES-Y3 methodological advances.[^raw]
- [Nancy G. Roman Space Telescope](../entities/roman.md) — future Stage IV survey cited in conclusions.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — future Stage IV survey cited in conclusions.[^raw]
- [Metacalibration](../entities/metacalibration.md) — source shape catalog.[^raw]
- [redMaGiC](../entities/redmagic.md) — complementary DES-Y3 lens sample.[^raw]
- [Buzzard](../entities/buzzard.md) — N-body mock catalogs used in validation.[^raw]
- [DNF](../entities/dnf.md) — photometric redshift estimation code.[^raw]

## Concepts Covered

- [S_8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — DES-Y3 $S_8$ measurement and $1\sigma$ offset relative to Planck CMB.[^raw]
- [Dark energy equation of state (w0, wa) & cosmic acceleration](../concepts/dark-energy-equation-of-state.md) — $w\mathrm{CDM}$ constraint on $w = -1.031^{+0.218}_{-0.379}$.[^raw]
- [Intrinsic galaxy alignments in weak lensing](../concepts/intrinsic-alignments.md) — TATT baseline vs. NLA subspace robustness test.[^raw]
- [Photometric redshift estimation and calibration](../concepts/photometric-redshifts.md) — SOMPZ / DNF characterization and **Hyperrank** full-shape $n(z)$ marginalization.[^raw]
- [Cosmic shear 2-point correlation and power spectra](../concepts/cosmic-shear.md) — combined with $2\times2\mathrm{pt}$ in the companion DES-Y3 $3\times2\mathrm{pt}$ analysis.[^raw]

## Limitations & Caveats

- Fiducial cosmological constraints are restricted to the first 4 of the 6 $\mathrm{MagLim}$ tomographic bins.[^raw]
- Neutrino mass is unconstrained within the prior range in the baseline analysis, introducing prior volume effects (assessed by comparing to the fixed neutrino mass variation).[^raw]
- Failing to apply observational systematics weights that correct for correlations with survey property maps biases the galaxy clustering measurements.[^raw]
- Small-scale galaxy-galaxy lensing ($\gamma_t$) is sensitive to a $\theta^{-2}$ point-mass contribution requiring marginalization, and extending to smaller scales requires non-linear galaxy bias modeling.[^raw]

## Key Figures

- `table_2x2.pdf` — comparison of $\mathrm{MagLim}$ $2\times2\mathrm{pt}$ 68% C.L. marginalized $\Lambda\mathrm{CDM}$ constraints on $S_8$ and $\Omega_{\mathrm{m}}$ across internal consistency splits and model robustness variations.[^raw]
- `nz_sources_lenses.pdf` — redshift distributions $n(z)$ of the $\mathrm{MagLim}$ lens tomographic bins and [Metacalibration](../entities/metacalibration.md) source bins.[^raw]
- `lcdm_S8_planck_desy1_comp.pdf` — comparison of $\Lambda\mathrm{CDM}$ $S_8$ and $\Omega_{\mathrm{m}}$ constraints with [Planck Collaboration / CMB](../entities/planck.md) and [DES Year 1](../entities/des-y1.md).[^raw]
- `wcdm_S8_desy1_comp.pdf` — comparison of $w\mathrm{CDM}$ constraints with [DES Year 1](../entities/des-y1.md).[^raw]
- `lcdm_S8_unblinding_comp.pdf` — unblinding comparison of $\Lambda\mathrm{CDM}$ $S_8$ constraints.[^raw]
- `NLbias_lcdm_S8.pdf` — $\Lambda\mathrm{CDM}$ constraints using the non-linear galaxy bias model.[^raw]
- `NLbias_wcdm.pdf` — $w\mathrm{CDM}$ constraints using the non-linear galaxy bias model.[^raw]
- `gt_maglim_2x2bf.pdf` — $\mathrm{MagLim}$ tangential shear ($\gamma_t$) measurements and $2\times2\mathrm{pt}$ best-fit model.[^raw]
- `buzzard_validation_lcdm_S8.pdf` — validation of $\Lambda\mathrm{CDM}$ $S_8$ recovery on [Buzzard](../entities/buzzard.md) simulations.[^raw]
- `buzardv2p0_maglim_nz_DNFZM_ztrue.pdf` — comparison of [DNF](../entities/dnf.md) and true redshift distributions for $\mathrm{MagLim}$ in [Buzzard](../entities/buzzard.md) v2.0.[^raw]
- `maglim_vipers_validation.png` — validation plot comparing $\mathrm{MagLim}$ against VIPERS.[^raw]
- `nz_SOMPZ_DNF_PDFs_comp.pdf` — comparison of SOMPZ and [DNF](../entities/dnf.md) redshift PDFs.[^raw]
- `nz_clustz_DNF_PDFs_comp.pdf` — comparison of clustering-redshift and [DNF](../entities/dnf.md) redshift PDFs.[^raw]
- `shift_width_nzPDFs_wrt_multigaussian_wz_fixnu_bias.pdf` — impact of $n(z)$ shift and width parameterization on bias parameters.[^raw]
- `shift_width_nzPDFs_wrt_multigaussian_wz_fixnu_cosmo.pdf` — impact of $n(z)$ shift and width parameterization on cosmological parameters.[^raw]

[^raw]: Porredon, A. (2022). "Dark Energy Survey Year 3 results: Cosmological constraints from galaxy clustering and galaxy-galaxy lensing using the MAGLIM lens sample." 2022PhRvD.106j3530P.
