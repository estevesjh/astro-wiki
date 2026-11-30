---
type: Source
title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
description: "First systematic comparison of the stacked kinetic Sunyaev-Zel'dovich (kSZ) effect across FLAMINGO, ANTILLES, BAHAMAS, SIMBA, and (X)FABLE against DESI Y1 + ACT measurements, demonstrating that fiducial AGN feedback models are disfavoured by >3 sigma while strong-feedback variants and SIMBA agree within <2 sigma."
tags: ["cosmology", "baryonic-feedback", "kinetic-sunyaev-zeldovich"]
aliases: ["2026MNRAS.550g1314B", "2510.15822"]
bibcode: "2026MNRAS.550g1314B"
arxiv: "2510.15822"
doi: "10.48550/arXiv.2510.15822"
year: 2026
first_author: "Bigwood, Leah"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.550g1314B"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.550g1314B"
    title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
    author: "human:bigwood"
    last_modified: "2026-01-01T00:00:00Z"
---

# Bigwood (2026): The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT

## Summary

This paper presents the first systematic study of the kinetic Sunyaev-Zel'dovich (kSZ) effect across a broad suite of cosmological hydrodynamical simulations—including [FLAMINGO](../entities/flamingo.md), **ANTILLES** (`entities/antilles`, candidate), [BAHAMAS](../entities/bahamas.md), [SIMBA](../entities/simba.md), and **FABLE** (`entities/fable`, candidate) (along with XFABLE and strong-feedback variants)—and confronts them directly with [DESI](../entities/desi.md) Year 1 + [ACT](../entities/act.md) stacked kSZ measurements.[^raw] Because hydrodynamical simulations are typically calibrated to the galaxy stellar mass function and X-ray cluster gas fractions, they diverge widely in their predictions for gas expulsion beyond the virial radius and the resulting suppression of the matter power spectrum; the kSZ effect provides a complementary benchmark directly proportional to the free electron number density at extended radii.[^raw]

To ensure a like-for-like comparison between simulations and observations, the authors establish a methodology that selects simulated galaxy samples by stellar mass to match the mean halo mass and satellite fraction of the observed [DESI](../entities/desi.md) samples via joint fits to galaxy-galaxy lensing measurements, while naturally incorporating miscentering and mitigating cosmic variance in smaller-volume boxes ($<200~h^{-1}\,\mathrm{Mpc}$) by rescaling radial velocity RMS to match the larger [FLAMINGO](../entities/flamingo.md) volume.[^raw] They find that fiducial feedback models are in $>3\sigma$ tension with DESI + ACT BGS and stellar-mass-binned LRG kSZ data (with the exception of SIMBA), whereas strong-feedback variants and SIMBA reproduce the observations within $<2\sigma$, and demonstrate using the 400-box ANTILLES hypercube that the kSZ amplitude $T_{\mathrm{ksz}}(\theta=3~\mathrm{arcmin})$ tightly predicts the baryonic suppression of the matter power spectrum.[^raw]

## Key Claims & Measurements

- **Tension with fiducial feedback models:** Fiducial hydrodynamical simulations are disfavoured at $>3\sigma$ by [DESI](../entities/desi.md) Y1 + [ACT](../entities/act.md) BGS and stellar-mass-binned LRG kSZ measurements, with the exception of [SIMBA](../entities/simba.md).[^raw]
- **Agreement with strong-feedback models:** Strong-feedback variants—specifically [BAHAMAS](../entities/bahamas.md) 8.0, [FLAMINGO](../entities/flamingo.md) $f_{\mathrm{gas}}-8\sigma$, and [FLAMINGO](../entities/flamingo.md) jets $f_{\mathrm{gas}}-4\sigma$—as well as [SIMBA](../entities/simba.md), reproduce the observed DESI + ACT kSZ signal within $<2\sigma$.[^raw]
- **Matter power spectrum suppression & baryon fractions ($z=0$):** Across the studied suites at $M_{500}=10^{13.25}\,\mathrm{M}_\odot$, the normalized baryon fraction $f_{\rm b}/(\Omega_{\rm b}/\Omega_{\rm m})$ spans $0.142\text{--}0.690$ in **ANTILLES** (`entities/antilles`, candidate) ($SP(1\,h/\mathrm{Mpc}) = 0.776\text{--}0.983$), $0.316$ in [BAHAMAS](../entities/bahamas.md) ($SP=0.903$), $0.255$ in BAHAMAS 8.0 ($SP=0.947$), $0.420$ in [FLAMINGO](../entities/flamingo.md) ($SP=0.976$), $0.329$ in FLAMINGO jets $f_{\mathrm{gas}}-4\sigma$ ($SP=0.933$), $0.316$ in SIMBA ($SP=0.935$), $0.590$ in FABLE ($SP=0.991$), and $0.650$ in XFABLE ($SP=0.947$).[^raw]
- **Halo mass dependence:** None of the simulations reproduce the halo mass dependence measured in the DESI + ACT spectroscopic LRG sample at $\log_{10}(M_{500}/\mathrm{M}_\odot) > 13.4$, although strong-feedback variants more closely follow the trend seen in DESI + ACT photometric LRG kSZ measurements.[^raw]
- **Predictive power for matter power suppression:** Within the 400-simulation **ANTILLES** (`entities/antilles`, candidate) suite, $T_{\mathrm{ksz}}(\theta=3~\mathrm{arcmin})$ correlates strongly with the $z=0$ matter power spectrum suppression $SP(k=1\,h/\mathrm{Mpc})$ and $SP(k=0.3\,h/\mathrm{Mpc})$, maintaining $\lesssim 5\%$ scatter around the binned median relation at lower halo masses ($12 < \log_{10}(M_{500}[\mathrm{M}_\odot]) < 13.5$) and outperforming $f_{\rm b}$ at $k=0.3\,h/\mathrm{Mpc}$.[^raw]

## Key Equations & Formalism

- **Matter power spectrum suppression:**
  $$SP(k) = \frac{P(k)}{P_{\mathrm{DM\,only}}(k)}$$
  where $P(k)$ is the total matter power spectrum in a hydrodynamical simulation and $P_{\mathrm{DM\,only}}(k)$ is that of its dark-matter-only counterpart.[^raw]
- **Normalized halo baryon fraction:**
  $$\frac{f_{\rm b}}{\Omega_{\rm b}/\Omega_{\rm m}}$$
  where $f_{\rm b}$ is the total baryon fraction within a halo of mass $M_{500}$ and $\Omega_{\rm b}/\Omega_{\rm m}$ is the universal baryon fraction.[^raw]
- **Hot gas mass fraction:**
  $$f_{\mathrm{gas}} = \frac{M_{\mathrm{gas}}(< R_{500})}{M_{500}}$$
  where $M_{\mathrm{gas}}$ is the hot gas mass enclosed within a spherical aperture of radius $R_{500}$ centered on the particle with the minimum gravitational potential energy in the halo.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\mathrm{ksz}}(\theta)$ | Stacked kinetic Sunyaev-Zel'dovich temperature decrement profile | $\mu\mathrm{K}$ (evaluated at aperture $\theta = 3~\mathrm{arcmin}$) |
| $SP(k)$ | Baryonic suppression of the matter power spectrum, $P(k)/P_{\mathrm{DM\,only}}(k)$ | dimensionless |
| $k$ | Comoving Fourier wavenumber | $h\,\mathrm{Mpc}^{-1}$ |
| $M_{500}$ | Halo mass within a sphere of mean density $500\times$ critical density | $\mathrm{M}_\odot$ |
| $R_{500}$ | Halo radius enclosing mass $M_{500}$ | $\mathrm{Mpc}$ |
| $M_{\mathrm{gas}}$ | Hot gas mass within spherical aperture $R_{500}$ | $\mathrm{M}_\odot$ |
| $f_{\rm b}$ | Total halo baryon mass fraction | dimensionless (often normalized by $\Omega_{\rm b}/\Omega_{\rm m}$) |
| $\Omega_{\rm b}/\Omega_{\rm m}$ | Universal baryon-to-matter density ratio | dimensionless |
| $m_{\rm gas}$ | Baryonic (gas) particle mass in simulation | $\mathrm{M}_\odot$ |
| $\dot{M}_{\mathrm{BH}}$ | Black hole accretion rate (Eddington-limited Bondi-Hoyle-Lyttleton) | $\mathrm{M}_\odot\,\mathrm{yr}^{-1}$ |
| $\alpha$ | Bondi-Hoyle accretion boost factor | dimensionless |
| $v_w, \eta_w$ | Stellar feedback kinetic wind velocity and mass loading factor | $\mathrm{km\,s}^{-1}$, dimensionless |

## Data, Mocks & Tools Used

- [DESI](../entities/desi.md) — Year 1 spectroscopic LRG and BGS galaxy samples cross-matched with CMB maps for kSZ stacking and velocity reconstruction.[^raw]
- [ACT](../entities/act.md) — High-resolution CMB temperature maps used for DESI + ACT stacked kSZ measurements.[^raw]
- [FLAMINGO](../entities/flamingo.md) — $(1000\,\mathrm{Mpc})^3$ hydrodynamical simulation suite (fiducial, $f_{\mathrm{gas}}-8\sigma$, and jets $f_{\mathrm{gas}}-4\sigma$ variants) in a [DES Y3](../entities/des-y3.md) $3\times2\mathrm{pt}$ cosmology.[^raw]
- **ANTILLES** (`entities/antilles`, candidate) — 400-box $(100~h^{-1}\,\mathrm{Mpc})^3$ parameter hypercube varying subgrid feedback in a [WMAP](../entities/wmap.md) 9-year cosmology.[^raw]
- [BAHAMAS](../entities/bahamas.md) — $(400~h^{-1}\,\mathrm{Mpc})^3$ fiducial and strong-feedback (BAHAMAS 8.0) simulations run with [OWLS](../entities/owls.md) / [GADGET-3](../entities/gadget-3.md) in a [WMAP](../entities/wmap.md) 9-year cosmology.[^raw]
- [SIMBA](../entities/simba.md) — $(100~h^{-1}\,\mathrm{Mpc})^3$ simulation with bipolar kinetic AGN jets and X-ray feedback in a [Planck](../entities/planck.md) 2015 cosmology.[^raw]
- **FABLE** (`entities/fable`, candidate) — $(100~h^{-1}\,\mathrm{Mpc})^3$ FABLE and XFABLE simulations combining thermal and kinetic AGN feedback in a [Planck](../entities/planck.md) 2018 cosmology.[^raw]

## Entities Mentioned

- [DESI](../entities/desi.md) — Spectroscopic survey providing BGS and LRG samples for kSZ stacking.[^raw]
- [ACT](../entities/act.md) — CMB experiment providing high-resolution maps for kSZ measurements.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Large-volume simulation suite used for fiducial/strong-feedback comparisons and cosmic-variance velocity calibration.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation suite (fiducial and BAHAMAS 8.0).[^raw]
- **ANTILLES** (`entities/antilles`, candidate) — 400-simulation feedback hypercube used to map $T_{\mathrm{ksz}}$ to $SP(k)$.[^raw]
- [SIMBA](../entities/simba.md) — Simulation suite with kinetic + X-ray AGN feedback.[^raw]
- **FABLE** (`entities/fable`, candidate) — Simulation suite (FABLE and XFABLE) with thermal + kinetic AGN feedback.[^raw]
- [OWLS](../entities/owls.md) — Hydrodynamical code version underlying BAHAMAS.[^raw]
- [GADGET-3](../entities/gadget-3.md) — N-body/SPH code used for BAHAMAS.[^raw]
- [eROSITA](../entities/erosita.md) — X-ray survey showing more gas-depleted galaxy groups than earlier X-ray calibrations.[^raw]
- [DES](../entities/des.md) / [DES Y3](../entities/des-y3.md) — Weak lensing survey informing cosmology and prior joint kSZ + cosmic shear constraints.[^raw]
- [KiDS](../entities/kids.md) — Weak lensing survey referenced via joint DES+KiDS feedback systematics.[^raw]
- [Planck](../entities/planck.md) — CMB mission providing cosmological parameters for SIMBA and (X)FABLE.[^raw]
- [WMAP](../entities/wmap.md) — CMB mission providing WMAP 9-year cosmology for BAHAMAS and ANTILLES.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB experiment forecasted to boost kSZ signal-to-noise by over an order of magnitude with DESI.[^raw]

## Concepts Covered

- **Kinetic Sunyaev-Zel'dovich Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) — Primary observable tracing free electron density profiles in halos and their outskirts.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Subgrid stellar and AGN feedback redistributing gas and suppressing the non-linear matter power spectrum.[^raw]
- **Matter Power Spectrum Suppression** (`concepts/matter-power-spectrum-suppression`, candidate) — Ratio $SP(k) = P(k)/P_{\mathrm{DM\,only}}(k)$ benchmarked against $T_{\mathrm{ksz}}$ and $f_{\rm b}$.[^raw]
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Projected surface mass density used to calibrate halo masses and satellite fractions for like-for-like sample selection.[^raw]
- [Miscentering](../concepts/miscentering.md) — Positional offset effects naturally captured through self-consistent simulated galaxy selection.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Stage-III/IV weak lensing probe limited on small scales by baryonic feedback uncertainties.[^raw]
- **Thermal Sunyaev-Zel'dovich Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — Complementary probe of halo gas thermodynamics via Compton-$Y$ and cross-correlations.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Traditional calibration target for subgrid feedback models in simulations.[^raw]

## Limitations & Caveats

- **Small-box cosmic variance & $SP(k)$ convergence:** Power spectrum suppression in FLAMINGO-like simulations is only converged for volumes larger than $(200~h^{-1}\,\mathrm{Mpc})^3$, making $SP(k)$ potentially unreliable in $(100~h^{-1}\,\mathrm{Mpc})^3$ boxes; additionally, $SP(k)$ at $z=0.75$ could not be computed for SIMBA due to a missing dark-matter-only output.[^raw]
- **Satellite fraction uncertainty:** Residual uncertainties remain in the true satellite fractions of the observed DESI BGS and LRG samples, although the GGL-selected simulation samples are broadly consistent with literature values.[^raw]
- **High-mass LRG trend mismatch:** None of the simulations reproduce the halo mass dependence observed in DESI + ACT spectroscopic LRGs at $\log_{10}(M_{500}/\mathrm{M}_\odot) > 13.4$.[^raw]

## Key Figures

- `Tksz_BGS_LRGs.pdf` — Simulated kSZ profiles compared against DESI + ACT BGS and LRG measurements.[^raw]
- `Tksz_stellar_mass_ggl.pdf` — Simulated kSZ signals for galaxy-galaxy-lensing-matched stellar-mass samples.[^raw]
- `Tksz_halo_mass.pdf` — Dependence of the simulated kSZ signal on halo mass.[^raw]
- `Tksz_redshift_dep_LRG_BGS.pdf` — Redshift dependence of the kSZ signal across LRG and BGS selections.[^raw]
- `Tksz_spk_scatter.pdf` — Correlation and scatter between kSZ amplitude and matter power spectrum suppression $SP(k)$.[^raw]
- `Tksz_scatter_k03.pdf` — Relation between $T_{\mathrm{ksz}}$ and $SP(k=0.3\,h/\mathrm{Mpc})$ at $z=0$.[^raw]
- `Tksz_scatter_k05.pdf` — Relation between $T_{\mathrm{ksz}}$ and $SP(k=0.5\,h/\mathrm{Mpc})$ at $z=0$.[^raw]
- `Tksz_scatter_k03_z075.pdf` — Relation between $T_{\mathrm{ksz}}$ and $SP(k=0.3\,h/\mathrm{Mpc})$ at $z=0.75$.[^raw]
- `Tksz_scatter_k05_z075.pdf` — Relation between $T_{\mathrm{ksz}}$ and $SP(k=0.5\,h/\mathrm{Mpc})$ at $z=0.75$.[^raw]
- `Tksz_scatter_fb.pdf` — Correlation between $T_{\mathrm{ksz}}$ and halo baryon fraction $f_{\rm b}$.[^raw]
- `Pk-fb_scatter_k03_z075.pdf` — Relation between $SP(k=0.3\,h/\mathrm{Mpc})$ and $f_{\rm b}$ at $z=0.75$.[^raw]
- `Pk-fb_scatter_k05_z075.pdf` — Relation between $SP(k=0.5\,h/\mathrm{Mpc})$ and $f_{\rm b}$ at $z=0.75$.[^raw]
- `2halo_example.pdf` — Illustration of 2-halo contribution in the kSZ/lensing modeling.[^raw]
- `Emu-Pk.pdf` — Emulator prediction of matter power spectrum suppression $SP(k)$ from kSZ profiles.[^raw]
- `Emu-err.pdf` — Emulator recovery error across $k$.[^raw]

[^raw]: Bigwood, Leah (2026). "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT." 2026MNRAS.550g1314B.
