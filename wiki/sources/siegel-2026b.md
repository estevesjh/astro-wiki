---
type: Source
title: "The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing"
description: "Joint baryonification analysis of eROSITA and HSC–XXL X-ray gas mass fractions with SDSS/DESI+ACT kSZ profiles and galaxy-galaxy lensing halo masses finds 10±2% matter power suppression at k = 1 h Mpc^-1, stronger than fiducial hydrodynamical simulations."
tags: ["cosmology", "baryonic-feedback", "weak-lensing", "ksz-effect", "xray-clusters"]
aliases: ["2026MNRAS.549ag993S", "2512.02954"]
bibcode: "2026MNRAS.549ag993S"
arxiv: "2512.02954"
doi: "10.48550/arXiv.2512.02954"
year: 2026
first_author: "Siegel, Jared"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.549ag993S"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.549ag993S"
    title: "The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing"
    author: "human:siegel"
    last_modified: "2026-01-01T00:00:00Z"
---

# Siegel (2026): The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing

## Summary
Baryonic feedback, particularly from active galactic nuclei (AGN), expels gas from dark matter haloes and suppresses the non-linear matter power spectrum on small scales, representing a leading systematic uncertainty for cosmic shear cosmology.[^raw] Because individual gas observables probe limited regimes—X-ray gas mass fractions trace the inner regions ($< R_{500}$) of low-redshift clusters while kinetic Sunyaev–Zel'dovich (kSZ) measurements probe the outskirts of higher-redshift groups—this work jointly analyses X-ray gas mass fractions from eROSITA (eRASS1) and HSC–XXL together with stacked SDSS/DESI+ACT kSZ effect profiles, anchored by weak lensing and galaxy–galaxy lensing (GGL) halo mass constraints across $13 < \log_{10} (M_{500}/\mathrm{M}_\odot~h^{-1}) < 14$ at $0 < z < 1$.[^raw]

Using the baryonification framework, the joint fit to eROSITA gas mass fractions and SDSS/DESI+ACT kSZ profiles yields a $10 \pm 2\%$ suppression of the matter power spectrum at $k = 1~h~\mathrm{Mpc}^{-1}$.[^raw] This level of gas depletion and power suppression is stronger than predicted by the fiducial models of recent hydrodynamical simulation suites such as FLAMINGO and BAHAMAS, matching only their strongest feedback variants (FLAMINGO $-8\sigma$ and BAHAMAS $\log_{10}\Delta T_{\mathrm{AGN}} = 8.0$).[^raw] In contrast, the pre-eROSITA HSC–XXL gas mass fraction scaling relation favours a more moderate suppression of $5 \pm 4\%$ at $k = 1~h~\mathrm{Mpc}^{-1}$.[^raw] Using a simulated LSST Year 1 cosmic shear forecast, the authors demonstrate that incorporating these multi-wavelength calibrated priors recovers half of the cosmological constraining power on $\Omega_{\rm m}$ and $S_8$ otherwise lost to flexible, uninformed feedback models.[^raw]

## Key Claims & Measurements
- **Joint eROSITA + kSZ matter power suppression:** Joint baryonification modelling of eRASS1 X-ray gas mass fractions and SDSS/DESI+ACT kSZ profiles constrains the matter power spectrum suppression to $10 \pm 2\%$ at $k = 1~h~\mathrm{Mpc}^{-1}$.[^raw]
- **HSC–XXL matter power suppression:** The HSC–XXL X-ray gas mass fraction scaling relation prefers a more moderate suppression of $5 \pm 4\%$ at $k = 1~h~\mathrm{Mpc}^{-1}$.[^raw]
- **eROSITA vs. HSC–XXL gas fraction offset:** At $M_{500} = 10^{14}~\mathrm{M}_\odot$, the mean gas mass from eRASS1 is approximately $40\%$ lower than the HSC–XXL scaling relation, with HSC–XXL approximated by $f_{\mathrm{gas}}(10^{13.5}~\mathrm{M}_\odot) = 0.054 \pm 0.010$ and $f_{\mathrm{gas}}(10^{14.5}~\mathrm{M}_\odot) = 0.106 \pm 0.02$.[^raw]
- **GGL mean halo masses for kSZ samples:** Adopted GGL-derived mean halo masses are $\log_{10} M_{500}/\mathrm{M}_\odot = 13.51 \pm 0.01$ (BOSS LOWZ, $0.15 < z < 0.4$), $13.29 \pm 0.02$ (BOSS CMASS, $0.4 < z < 0.8$), $13.31 \pm 0.01$ (DESI BGS, $0.1 < z < 0.4$), $12.91 \pm 0.02$ (DESI LRG M1, $\log_{10} M_*/\mathrm{M}_\odot \in (10.5, 11.2)$), and $13.15 \pm 0.01$ (DESI LRG M2, $\log_{10} M_*/\mathrm{M}_\odot \in (11.2, 11.4)$).[^raw]
- **Comparison with hydrodynamical simulations:** Predictions from recent simulation suites (BAHAMAS, SIMBA, FLAMINGO, FABLE, XFABLE) differ by $>10\%$ at $k = 1~h~\mathrm{Mpc}^{-1}$; only strong-feedback variants (BAHAMAS $\log_{10}\Delta T_{\mathrm{AGN}} = 8.0$ vs. fiducial $7.8$, and FLAMINGO $-8\sigma$) are consistent with the joint kSZ + eROSITA constraints.[^raw]
- **LSST Year 1 cosmic shear forecast:** An uninformed baryonification model degrades constraining power on $\Omega_{\rm m}$ and $S_8$ by $2\times$ relative to a fixed-no-baryon model, whereas the kSZ + eROSITA calibrated prior remains unbiased and recovers half of that lost precision.[^raw]

## Key Equations & Formalism
- **kSZ temperature fluctuation:**
  $$\frac{\Delta T_{\mathrm{kSZ}}}{T_{\mathrm{CMB}}} = \frac{\sigma_{\rm T}}{c} \int_{\rm los} e^{-\tau} n_{\rm e} v_{\rm p}\, dl$$
  where $\sigma_{\rm T}$ is the Thomson scattering cross-section, $c$ is the speed of light, $n_{\rm e}$ is the free-electron number density, $v_{\rm p}$ is the line-of-sight peculiar velocity, and $\tau = \sigma_{\rm T} \int n_{\rm e}\, dl$ is the optical depth (approximated as $e^{-\tau} \approx 1$ in the optically thin regime).[^raw]
- **Stacked kSZ estimator:**
  $$\hat{T}_{\mathrm{kSZ}}(\theta_d) = - \frac{1}{r_{v, \mathrm{bias}}} \frac{v^{\mathrm{rms}}_{\mathrm{rec}}}{c} \frac{\sum_i \mathcal{T}_i(\theta_d) \left(\frac{v_{i, \mathrm{rec}}}{c}\right) \sigma^{-2}_i}{\sum_i \left(\frac{v_{i, \mathrm{rec}}}{c}\right)^2 \sigma^{-2}_i}$$
  where $\mathcal{T}_i(\theta_d)$ is the compensated aperture photometry (CAP) filtered temperature signal within aperture $\theta_d$ (background-subtracted between $\theta_d$ and $\sqrt{2}\theta_d$) for galaxy $i$, $\sigma_i^2$ is its variance, $v_{i,\mathrm{rec}}$ is the reconstructed line-of-sight peculiar velocity, and $v^{\mathrm{rms}}_{\mathrm{rec}}$ is its root-mean-square.[^raw]
- **Velocity reconstruction bias factor:**
  $$r_{v, \mathrm{bias}} = \frac{\langle v_{\mathrm{true}} v_{\mathrm{rec}} \rangle}{v_{\mathrm{true}}^{\mathrm{rms}} v_{\mathrm{rec}}^{\mathrm{rms}}}$$
  quantifying the correlation between true and reconstructed peculiar velocities in mock catalogues (assumed to carry a conservative $10\%$ uncertainty in the modelling).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Halo mass within radius enclosing $500\times$ critical density | $\mathrm{M}_\odot$ or $\mathrm{M}_\odot~h^{-1}$ |
| $R_{500}$ | Radius enclosing mean density $500\times$ critical density | $\mathrm{Mpc}$ or $\mathrm{kpc}/h$ |
| $f_{\mathrm{gas}}$ | Hot gas mass fraction within $R_{500}$ | dimensionless |
| $P(k)/P_{\mathrm{DM~only}}(k)$ | Matter power spectrum suppression relative to dark matter-only | dimensionless |
| $k$ | Comoving wavenumber | $h~\mathrm{Mpc}^{-1}$ |
| $\Delta T_{\mathrm{kSZ}} / T_{\mathrm{CMB}}$ | Fractional CMB temperature shift from kSZ effect | dimensionless |
| $\hat{T}_{\mathrm{kSZ}}(\theta_d)$ | Stacked CAP-filtered kSZ temperature profile | $\mu\mathrm{K}$ (temperature units) |
| $\theta_d$ | Compensated aperture photometry filter radius | arcmin |
| $r_{v, \mathrm{bias}}$ | Peculiar velocity reconstruction correlation bias | dimensionless |
| $\Delta T_{\mathrm{AGN}}$ | Sub-grid AGN heating temperature jump (BAHAMAS) | $\mathrm{K}$ ($\log_{10}\Delta T_{\mathrm{AGN}}$) |
| $\Omega_{\rm m}$ | Total matter density parameter | dimensionless |
| $S_8$ | Weak lensing clustering amplitude parameter | dimensionless |

## Data, Mocks & Tools Used
- [ACT](../entities/act.md) and [Planck](../entities/planck.md) — DR5 ($90, 150~\mathrm{GHz}$) and DR6 hILC ($90, 150, 220~\mathrm{GHz}$) CMB temperature maps used for stacked kSZ measurements.[^raw]
- [SDSS](../entities/sdss.md) / [BOSS](../entities/boss.md) — DR10 LOWZ ($0.15 < z < 0.4$) and CMASS ($0.4 < z < 0.8$) spectroscopic galaxy samples for kSZ stacking.[^raw]
- [DESI](../entities/desi.md) — DR1 BGS ($0.1 < z < 0.4$) and LRG ($0.4 < z < 1.1$) spectroscopic samples for kSZ stacking.[^raw]
- [eROSITA](../entities/erosita.md) — eRASS1 X-ray cluster catalogue ($2,500$ clusters at $z < 0.2$ across four $M_{500}$–$z$ bins) for gas mass fractions.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) and [HSC](../entities/hsc.md) — HSC–XXL survey ($\sim 100$ clusters at $0 < z < 1$) providing weak-lensing-calibrated X-ray gas mass fractions.[^raw]
- [FLAMINGO](../entities/flamingo.md) and [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation suites used for velocity reconstruction validation ($r_{v,\mathrm{bias}}$) and feedback model comparison.[^raw]
- [AbacusSummit](../entities/abacussummit.md), [SIMBA](../entities/simba.md), **FABLE** (`entities/fable`, candidate), and **XFABLE** (`entities/xfable`, candidate) — Simulations used for velocity reconstruction benchmarking and feedback comparison.[^raw]
- [COSMOSIS](../entities/cosmosis.md) and [HMCode](../entities/hmcode.md) — Cosmic shear data vector and non-linear matter power spectrum modelling for the [LSST DESC](../entities/lsst-desc.md) Year 1 forecast.[^raw]

## Entities Mentioned
- [ACT](../entities/act.md) — CMB temperature maps (DR5 and DR6)
- [Planck](../entities/planck.md) — Combined with ACT for kSZ temperature maps
- [SDSS](../entities/sdss.md) — Spectroscopic survey hosting BOSS
- [BOSS](../entities/boss.md) — LOWZ and CMASS kSZ galaxy samples
- [DESI](../entities/desi.md) — DR1 BGS and LRG kSZ galaxy samples
- [eROSITA](../entities/erosita.md) — eRASS1 X-ray cluster gas mass fractions
- [XMM-Newton](../entities/xmm-newton.md) — XXL X-ray observations
- [HSC](../entities/hsc.md) — Weak lensing shear catalogue for XXL clusters
- [ROSAT](../entities/rosat.md) — Previous X-ray survey compared for completeness
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation suite (fiducial L1_m9 and $-8\sigma$ variants)
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation suite ($\log_{10}\Delta T_{\mathrm{AGN}} = 7.8$ and $8.0$)
- [Illustris](../entities/illustris.md) — Two-mode AGN feedback precursor to FABLE
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Target survey for Year 1 cosmic shear forecast
- [LSST DESC](../entities/lsst-desc.md) — Science Requirements Document specifications for forecast
- [Euclid](../entities/euclid.md) and [Roman](../entities/roman.md) — Upcoming weak lensing surveys
- [Simons Observatory](../entities/simons-observatory.md) — Future kSZ survey
- [COSMOSIS](../entities/cosmosis.md) — Cosmological parameter inference framework

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN gas expulsion and matter power suppression
- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe limited by small-scale feedback uncertainty
- [Weak Lensing / Galaxy-Galaxy Lensing](../concepts/weak-lensing-deltasigma.md) — GGL mean halo mass calibration breaking mass–feedback degeneracy
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Jointly combining X-ray gas fractions, kSZ profiles, and lensing masses
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Motivation for using weak lensing rather than hydrostatic X-ray masses
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Companion cosmic shear systematic
- [Miscentering](../concepts/miscentering.md) — Lensing shear correction and kSZ profile modelling challenge
- [Halo Model](../concepts/halo-model.md) — Framework (including HMCode) for non-linear matter power spectrum
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Uncertainty included in LSST Y1 forecast
- [S_8 Tension](../concepts/s8-tension.md) — Forecasted constraints in the $\Omega_{\rm m}$–$S_8$ plane
- **Baryonification** (`concepts/baryonification`, candidate) — Parametric framework mapping gas profiles to $P(k)/P_{\mathrm{DM~only}}(k)$
- **Kinetic Sunyaev–Zel'dovich (kSZ) Effect** (`concepts/ksz-effect`, candidate) — Stacked velocity-weighted CMB secondary anisotropy tracing gas outskirts

## Limitations & Caveats
- **eROSITA vs. HSC–XXL discrepancy:** The $\sim 40\%$ lower mean gas mass in eRASS1 relative to HSC–XXL at $M_{500} = 10^{14}~\mathrm{M}_\odot$ is not fully resolved, potentially arising from X-ray calibration differences, selection-function effects, or modelling systematics.[^raw]
- **kSZ covariance and velocity reconstruction:** Different kSZ stacks share common ACT/Planck maps and overlapping SDSS/DESI objects, yet are treated as independent; additionally, $r_{v,\mathrm{bias}}$ is assigned a $10\%$ uncertainty, and satellite/miscentering effects on the kSZ profile warrant further forward modelling.[^raw]
- **eROSITA completeness cut:** Because eRASS1 completeness drops significantly below $M_{500} \lesssim 10^{14}~\mathrm{M}_\odot$, the analysis restricts eROSITA data to massive haloes at $z < 0.2$.[^raw]
- **Cluster scaling relation tension for strong feedback:** While FLAMINGO $-8\sigma$ matches the joint kSZ + eROSITA constraints, prior work found it deviates from pre-eROSITA cluster temperature/pressure scaling relations, indicating that alternative AGN or gas-expulsion physics (e.g., cosmic ray transport) may be needed.[^raw]

## Key Figures
- `parameter_dependence.pdf` — Impact of varying individual baryonification model parameters on $P(k)/P_{\mathrm{DM~only}}(k)$, stacked kSZ effect profile for a $\log_{10}[M_{500}/\mathrm{M}_\odot~h^{-1}] = 13.1$ halo at $z = 0.3$, and $f_{\mathrm{gas}}(M_{500})$.[^raw]
- `fgas_and_pk_summary.pdf` — Comparison of group/cluster gas mass fractions and matter power spectrum suppression across hydrodynamical simulations (BAHAMAS, SIMBA, FLAMINGO, FABLE, XFABLE) and model constraints.[^raw]
- `corner_cosmo.pdf` — Simulated LSST Year 1 cosmic shear constraints on $\Omega_{\rm m}$ and $S_8$ comparing no baryon model, uninformed baryonification, and the kSZ + eROSITA calibrated prior.[^raw]
- `corner_data.pdf`, `corner_data_akino.pdf`, `corner_fb.pdf`, `corner_mock.pdf`, `corner_priors.pdf` — Posterior corner plots from the paper's baryonification fits and prior/mock analyses.[^raw]
- `goodness_of_fit.pdf`, `goodness_of_fit_akino.pdf` — Goodness-of-fit diagnostics for the joint and HSC–XXL (Akino) model fits.[^raw]
- `injection_recovery_HYDRO_FIDUCIAL_withfstarFalse.pdf`, `injection_recovery_HYDRO_FIDUCIAL_withfstarTrue.pdf`, `injection_recovery_HYDRO_STRONGEST_AGN_withfstarFalse.pdf`, `injection_recovery_HYDRO_STRONGEST_AGN_withfstarTrue.pdf` — Injection-recovery validation tests on fiducial and strongest-AGN hydrodynamical simulation mocks.[^raw]
- `modeling_uncertainties.pdf` — Summary of systematic and modelling uncertainties.[^raw]

[^raw]: Siegel, Jared (2026). "The suppression of the matter power spectrum: strong feedback from X-ray gas mass fractions, kSZ effect profiles, and galaxy─galaxy lensing." 2026MNRAS.549ag993S.
