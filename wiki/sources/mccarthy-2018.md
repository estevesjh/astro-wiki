---
type: Source
title: "The BAHAMAS project: the CMB-large-scale structure tension and the roles of massive neutrinos and galaxy formation"
description: "Uses calibrated BAHAMAS cosmological hydrodynamical simulations with massive neutrinos to show that residual baryonic feedback uncertainties cannot resolve the primary CMB–LSS tension, whereas a non-minimal summed neutrino mass of 0.2–0.4 eV can reconcile it when allowing the Planck CMB lensing amplitude A_Lens to vary."
tags: ["cosmology", "s8-tension", "baryonic-feedback"]
aliases: ["2018MNRAS.476.2999M", "1712.02411"]
bibcode: "2018MNRAS.476.2999M"
arxiv: "1712.02411"
doi: "10.1093/mnras/sty377"
year: 2018
first_author: "McCarthy, Ian G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:05Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.476.2999M"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.476.2999M"
    title: "The BAHAMAS project: the CMB-large-scale structure tension and the roles of massive neutrinos and galaxy formation"
    author: "human:mccarthy"
    last_modified: "2018-01-01T00:00:00Z"
---

# McCarthy (2018): The BAHAMAS project: the CMB-large-scale structure tension and the roles of massive neutrinos and galaxy formation

## Summary

This study revisits the tension in the $\sigma_8$–$\Omega_{\rm m}$ plane between primary cosmic microwave background (CMB) constraints from [Planck](../entities/planck.md) and a wide range of large-scale structure (LSS) probes using self-consistent cosmological hydrodynamical simulations from the [BAHAMAS](../entities/bahamas.md) project.[^raw] By calibrating stellar and active galactic nucleus (AGN) feedback prescriptions to match the observed galaxy stellar mass function and galaxy group and cluster gas fractions, the simulations self-consistently capture the back reaction of baryons on the total matter distribution without relying on dark matter-only halo model or HALOFIT approximations.[^raw]

The authors extend [BAHAMAS](../entities/bahamas.md) to include massive neutrinos and construct synthetic light-cone maps for the thermal Sunyaev-Zel'dovich (tSZ) effect, cosmic shear, CMB lensing, and their cross-correlations, comparing the same physical model directly against observational auto- and cross-power spectra.[^raw] They show that calibrating feedback to cluster gas fractions breaks degeneracies with cosmology and renders residual baryonic modelling uncertainties sub-dominant for current LSS datasets, meaning baryonic physics alone cannot reconcile the primary CMB–LSS tension under a minimal neutrino mass.[^raw]

Finally, the paper demonstrates that invoking a non-minimal summed neutrino mass ($M_\nu \approx 0.2\text{--}0.4\,\mathrm{eV}$) can resolve the tension across tSZ, cosmic shear, and cross-correlation probes, provided internal tensions in the [Planck](../entities/planck.md) primary CMB dataset are accounted for by allowing the CMB lensing amplitude parameter $A_{\rm Lens}$ to vary rather than fixing $A_{\rm Lens} = 1$.[^raw]

## Key Claims & Measurements

- Current LSS probes—including cosmic shear, tSZ cluster counts and power spectra, galaxy clustering plus galaxy-galaxy lensing, and CMB lensing—consistently prefer lower values of $\sigma_8$ at fixed $\Omega_{\rm m}$ (or lower $\Omega_{\rm m}$ at fixed $\sigma_8$) at the $\approx 1\text{--}3\sigma$ level compared to [Planck](../entities/planck.md) 2015 primary CMB constraints, clustering around $S_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^{1/2} = 0.77$.[^raw]
- After calibrating AGN and stellar feedback to match the galaxy stellar mass function and group/cluster gas fractions, residual uncertainties in baryonic physics modelling are sub-dominant for current LSS data and insufficient to reconcile the primary CMB–LSS tension under minimal neutrino mass.[^raw]
- Adopting [WMAP](../entities/wmap.md) 9-yr primary CMB parameters for the remaining cosmological parameters, LSS tests prefer $M_\nu \la 0.3\,\mathrm{eV}$, with a joint constant-$M_\nu$ fit yielding $M_\nu = 0.27 \pm 0.05\,\mathrm{eV}$ (reduced $\chi^2 = 0.70$, excluding the discrepant [Planck](../entities/planck.md) 2015 tSZ power spectrum).[^raw]
- Adopting [Planck](../entities/planck.md) 2015 primary CMB parameters with marginalization over $A_{\rm Lens}$, LSS tests are compatible with $M_\nu \la 0.5\,\mathrm{eV}$ and yield a joint fit of $M_\nu = 0.40 \pm 0.05\,\mathrm{eV}$ (reduced $\chi^2 = 1.35$, excluding the [Planck](../entities/planck.md) 2015 tSZ power spectrum).[^raw]
- When $A_{\rm Lens}$ is fixed to unity in the fiducial [Planck](../entities/planck.md)+BAO analysis, $M_\nu < 0.21\,\mathrm{eV}$ (95% confidence), which is too low to resolve the CMB–LSS tension.[^raw]
- When $A_{\rm Lens}$ is allowed to vary, [Planck](../entities/planck.md) data prefer $A_{\rm Lens} = 1.2 \pm 0.1$, and [Planck](../entities/planck.md)+BAO yields $M_\nu = 0.20^{+0.13}_{-0.12}\,\mathrm{eV}$ (68% C.L.), consistent with the LSS-preferred non-minimal neutrino mass.[^raw]

## Key Equations & Formalism

- Lensing-weighted matter clustering amplitude parameter used to summarize joint $\sigma_8$–$\Omega_{\rm m}$ constraints across LSS probes:
  $$S_8 \equiv \sigma_8 \left(\frac{\Omega_{\rm m}}{0.3}\right)^{1/2}$$
  where $\sigma_8$ is the linearly-evolved present-day rms mass density fluctuation in spheres of radius $8\,h^{-1}\,\mathrm{Mpc}$ and $\Omega_{\rm m}$ is the present-day matter density parameter.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Present-day matter density parameter | dimensionless |
| $\sigma_8$ | Linearly-evolved rms mass density fluctuation in spheres of radius $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $S_8$ | Lensing amplitude parameter, $\sigma_8 (\Omega_{\rm m}/0.3)^{1/2}$ | dimensionless |
| $M_\nu$ | Summed mass of the three active neutrino species | $\mathrm{eV}$ |
| $A_{\rm Lens}$ | Amplitude scale factor of the CMB lensing power spectrum | dimensionless |
| $H_0$ | Present-day Hubble constant | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ |
| $\ell$ | Angular multipole | dimensionless |
| $\chi^2$ | Chi-squared goodness-of-fit statistic | dimensionless |

## Data, Mocks & Tools Used

- [BAHAMAS](../entities/bahamas.md) — calibrated cosmological hydrodynamical simulation suite extended with massive neutrinos and light-cone synthetic tSZ, cosmic shear, and CMB lensing maps.[^raw]
- [Planck](../entities/planck.md) — 2015 primary CMB (TT+lowTEB), cluster counts, Compton-$y$ tSZ power spectrum/PDF/bispectrum, and CMB lensing autocorrelation/cross-correlation data.[^raw]
- [WMAP](../entities/wmap.md) — 9-yr primary CMB cosmological parameter baseline for simulation runs.[^raw]
- [CFHTLenS](../entities/cfhtlens.md), [DES](../entities/des.md) ([DES Y1](../entities/des-y1.md)), and [KiDS](../entities/kids.md) — cosmic shear and weak lensing constraints.[^raw]
- [ACT](../entities/act.md) and [SPT-SZ](../entities/spt-sz.md) — tSZ 1-point PDF and cluster count constraints.[^raw]
- [SDSS](../entities/sdss.md) and [BOSS](../entities/boss.md) — galaxy clustering and galaxy-galaxy lensing constraints.[^raw]

## Entities Mentioned

- [BAHAMAS](../entities/bahamas.md) — primary simulation suite used for synthetic LSS observables.[^raw]
- [Planck](../entities/planck.md) — primary CMB, tSZ, cluster counts, and CMB lensing datasets.[^raw]
- [WMAP](../entities/wmap.md) — 9-yr primary CMB baseline.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — cosmic shear and galaxy-galaxy lensing survey.[^raw]
- [DES](../entities/des.md) / [DES Y1](../entities/des-y1.md) — cosmic shear survey (allowing $M_\nu$ to vary).[^raw]
- [KiDS](../entities/kids.md) — cosmic shear survey.[^raw]
- [ACT](../entities/act.md) — tSZ 1-point PDF constraints.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — tSZ cluster count constraints.[^raw]
- [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) — galaxy clustering and galaxy-galaxy lensing datasets.[^raw]
- [EAGLE](../entities/eagle.md) — high-resolution galaxy formation simulation cited for feedback calibration methodology.[^raw]
- [Euclid](../entities/euclid.md), [LSST](../entities/rubin-lsst.md), and [eROSITA](../entities/erosita.md) — upcoming surveys expected to tighten LSS constraints and require hydrodynamical emulation.[^raw]

## Concepts Covered

- [S8 Tension](../concepts/s8-tension.md) — central topic evaluating the discrepancy between primary CMB and LSS $\sigma_8$–$\Omega_{\rm m}$ constraints.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — stellar and AGN feedback effects on matter distribution and back reaction on dark matter.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak galaxy lensing auto- and cross-correlations compared against synthetic maps.[^raw]
- [CMB Lensing](../concepts/cmb-lensing.md) — CMB lensing autocorrelation, tSZ cross-correlations, and the $A_{\rm Lens}$ internal tension.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — tSZ cluster counts and hot gas properties in groups and clusters.[^raw]
- [Halo Model](../concepts/halo-model.md) and [Halo Mass Function](../concepts/halo-mass-function.md) — standard analytic/DMO modelling approaches contrasted with self-consistent hydrodynamical simulations.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — empirical galaxy clustering modelling approach contrasted with hydrodynamical simulations.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — geometric probe combined with primary CMB to constrain $H_0$ and $M_\nu$.[^raw]
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) and [Photometric Redshifts](../concepts/photometric-redshifts.md) — cosmic shear observational nuisance parameters not marginalized over in this analysis.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — future LSS test planned for larger-volume simulations.[^raw]

## Limitations & Caveats

- Only a single cosmological parameter ($M_\nu$) was varied in the simulations, while other cosmological parameters were fixed to best-fit [WMAP](../entities/wmap.md) 9-yr or [Planck](../entities/planck.md) 2015 primary CMB values due to simulation expense.[^raw]
- Quoted uncertainties on $M_\nu$ are underestimates because the analysis did not marginalize over other cosmological parameters or observational nuisance parameters such as [intrinsic alignments](../concepts/intrinsic-alignments.md) and [photometric redshift](../concepts/photometric-redshifts.md) errors.[^raw]
- Uncertainties in the [Planck](../entities/planck.md) 2013/2015 tSZ power spectrum measurements are noted as likely larger than quoted in the original papers.[^raw]
- LSS data alone cannot distinguish between a non-minimal neutrino mass and a minimal neutrino mass with lower $\sigma_8$ and/or $\Omega_{\rm m}$; the preference for massive neutrinos arises from combining LSS with primary CMB constraints.[^raw]
- Galaxy-galaxy lensing + galaxy clustering, [redshift-space distortions](../concepts/redshift-space-distortions.md), cluster number counts, and lensing peak counts were deferred to future work requiring larger simulation volumes.[^raw]

## Key Figures

- `f1.eps` — Summary of recent LSS constraints in the $\sigma_8$–$\Omega_{\rm m}$ plane compared with [Planck](../entities/planck.md) 2015 and [WMAP](../entities/wmap.md) 9-yr primary CMB constraints across cosmic shear, tSZ effect tests, galaxy clustering plus galaxy-galaxy lensing, and CMB lensing, with a reference curve $S_8 = 0.77$.[^raw]
- `f2.eps`, `f10.eps`, `f11.eps`, `f12a.eps`, `f12b.eps`, `f13.eps`, `f14a.eps`, `f14b.eps`, `f15.eps`, `f16a.eps`, `f16b.eps`, `f17.eps`, `f18a.eps`, `f18b.eps` — Additional figures extracted in the raw directory (captions in truncated middle sections of the source text).[^raw]

[^raw]: McCarthy, Ian G. (2018). "The BAHAMAS project: the CMB-large-scale structure tension and the roles of massive neutrinos and galaxy formation." 2018MNRAS.476.2999M.
