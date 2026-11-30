---
type: Source
title: "Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing"
description: "Joint analysis of ACT DR6 CMB lensing convergence and DESI kSZ profiles around LRG and BGS galaxies, providing direct halo mass calibration and >=4-sigma evidence for stronger baryonic feedback than TNG300."
tags: ["cosmology", "baryonic-feedback", "cmb-lensing", "ksz"]
aliases: ["2025PhRvD.112l3507H", "2507.14136"]
bibcode: "2025PhRvD.112l3507H"
arxiv: "2507.14136"
doi: "10.48550/arXiv.2507.14136"
year: 2025
first_author: "Hadzhiyska, Boryana"
journal: "Phys. Rev. D"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:45Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025PhRvD.112l3507H"
sources:
  - id: "raw"
    resource: "../../raw/2025PhRvD.112l3507H"
    title: "Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing"
    author: "human:hadzhiyska"
    last_modified: "2025-01-01T00:00:00Z"
---

# Hadzhiyska (2025): Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing

## Summary
This paper constrains the host halo masses and projected matter density profiles of photometric [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) galaxy samples—Main Luminous Red Galaxies (LRGs), Extended LRGs, and the Bright Galaxy Sample (BGS)—by stacking [Atacama Cosmology Telescope (ACT)](../entities/act.md) DR6 CMB lensing convergence ($\kappa$) maps. Unlike optical galaxy-galaxy lensing, CMB lensing avoids intrinsic alignments, shape noise, and shear calibration biases, providing an independent mass calibration interpreted through a five-parameter [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) model built on **AbacusSummit** simulations.[^raw]

By converting the measured $\kappa(\theta)$ profiles into compensated aperture photometry (CAP) density profiles, the authors directly compare total matter distributions against previously published kinematic Sunyaev-Zel'dovich (kSZ) gas density profiles around the same DESI LRG samples. Because the external CMB lensing mass calibration fixes the kSZ optical depth normalization without a free amplitude parameter, the joint comparison isolates the spatial distribution of ionized gas relative to dark matter, demonstrating that all baryons are recovered at large apertures ($2$–$3$ virial radii) while inner halo regions exhibit strong baryon depletion due to feedback.[^raw]

## Key Claims & Measurements
- **Mean host halo masses:** Using ACT DR6 $\kappa(\theta)$ stacks and the AbacusHOD halo model, the mean halo masses are constrained to $\log(M_{\rm halo}/(M_\odot/h)) \approx 13.18$, $13.03$, and $13.02$ for the Main LRG, Extended LRG, and BGS samples, respectively.[^raw]
- **Recovery of missing baryons at large radii:** Gas profiles inferred from kSZ and total matter profiles from CMB lensing agree at large apertures ($2$–$3$ virial radii, or $\sim 2$–$3~\mathrm{Mpc}/h$), recovering the full expected baryon budget.[^raw]
- **Inner-halo baryon depletion:** At small apertures, kSZ gas profiles lie systematically below the CMB lensing dark matter profiles, yielding a discrepancy between gas and dark matter of $\mathrm{SNR} = \sqrt{\Delta \chi^2} \approx 8.2$ (compared to $\mathrm{SNR} \approx 6$ when fitting with a free amplitude parameter).[^raw]
- **Gas fraction and tension with TNG300:** The inferred cumulative gas fraction for the LRG sample is $\sim 0.3$, matching X-ray group-scale measurements and increasing for the most massive groups ($\log(M_{\rm halo}/(M_\odot/h)) \approx 13.5$). At fixed radius, the observed gas fractions are systematically lower than [IllustrisTNG](../entities/illustristng.md) (TNG300) predictions by $\gtrsim 4\sigma$, providing independent evidence for stronger baryonic feedback in the real Universe.[^raw]
- **Redshift evolution of Extended LRGs:** Across four redshift bins ($z_1$–$z_4$), the Extended LRG mean halo mass decreases mildly with redshift from $\log \bar{M}_{\rm h} = 13.11^{+0.07}_{-0.04}$ ($z_1$) to $13.09^{+0.04}_{-0.03}$ ($z_2$), $13.05^{+0.05}_{-0.03}$ ($z_3$), and $12.92^{+0.06}_{-0.03}$ ($z_4$), with satellite fractions $f_{\rm sat} \approx 0.06$–$0.08$.[^raw]
- **Stellar-to-halo mass relation (SHMR):** Across four stellar mass bins (all galaxies, $\log(M_\ast/M_\odot) > 11, 11.25, 11.5$), CMB lensing halo masses agree with TNG300, whereas TNG300 overpredicts galaxy stellar masses relative to DESI observations, suggesting insufficient quenching in the simulation.[^raw]

## Key Equations & Formalism
- **Radially averaged CMB lensing convergence profile:**
  $$\hat{\kappa}(\theta_d) = \mathcal{N}^{-1}(\theta_d) \int d^2\theta \, W(\theta, \theta_d)\,\kappa(\theta)$$
  where $W(\theta, \theta_d)$ is a top-hat annular window centered at angular separation $\theta_d$ (8 linear bins from $0$ to $10.5\ {\rm arcmin}$ with $\Delta\theta = 1.5\ {\rm arcmin}$) and $\mathcal{N}(\theta_d) = \int d^2\theta\, W(\theta, \theta_d)$ is the annulus area.[^raw]
- **Real-space convergence profile and Limber cross-power spectrum:**
  $$\kappa(\theta) = \int \frac{\ell\, d\ell}{2\pi} J_0(\ell \theta) C^{g\kappa}_\ell, \qquad C_\ell^{g \kappa} = \int_0^{\chi_\ast} \frac{d \chi}{\chi^2} W^\kappa(\chi) W^g(\chi) P^{g m}\left(k = \frac{\ell + 0.5}{\chi}, z(\chi)\right)$$
  where $J_0$ is the zeroth-order Bessel function, $\chi$ is comoving distance, $\chi_\ast$ is the comoving distance to last scattering ($z_\ast = 1089.3$), and $P^{gm}(k,z)$ is the 3D galaxy-matter cross-power spectrum.[^raw]
- **CMB lensing and galaxy kernels:**
  $$W^\kappa(\chi) = \frac{3 H_0^2 \Omega_m}{2 c^2} \frac{\chi}{a(\chi)}\left( 1 - \frac{\chi}{\chi_\ast} \right), \qquad W^g(\chi) = H(z(\chi)) n_g(z(\chi))$$
  where $H(z)$ is the Hubble parameter, $a(\chi)$ is the scale factor, $\Omega_m$ is the matter density parameter, and $n_g(z)$ is the normalized lens galaxy redshift distribution.[^raw]
- **Five-parameter HOD occupation functions:**
  $$\langle N_{\mathrm{cen}}(M) \rangle = \frac{1}{2} \left[1 + \mathrm{erf}\left(\frac{\log M - \log M_{\mathrm{cut}}}{2\,\sigma_{\log M}}\right)\right], \qquad \langle N_{\mathrm{sat}}(M) \rangle = \langle N_{\mathrm{cen}}(M) \rangle \left(\frac{M - \kappa M_{\rm cut}}{M_1}\right)^{\alpha} \quad (M > \kappa M_{\rm cut})$$
  where $M_{\rm cut}$, $\sigma_{\log M}$, $\kappa$, $M_1$, and $\alpha$ govern central and satellite galaxy occupation in halos of virial mass $M$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\kappa(\theta)$ | CMB lensing convergence profile | dimensionless |
| $\theta_d$ | Angular aperture / annular separation | arcmin |
| $T_{\rm kSZ}(\theta_d)$ | CAP-filtered kSZ temperature profile | $\mu\mathrm{K}\cdot\mathrm{arcmin}^2$ / CAP units |
| $r$ | Reconstructed velocity cross-correlation coefficient | dimensionless ($r=0.3$ Main, $r=0.25$ Extended) |
| $C_\ell^{g\kappa}$ | Galaxy–CMB convergence angular cross-power spectrum | dimensionless |
| $P^{gm}(k,z)$ | 3D galaxy–matter cross-power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $W^\kappa(\chi), W^g(\chi)$ | CMB lensing and galaxy window kernels | $h/\mathrm{Mpc}$ |
| $M_{\rm halo}, \bar{M}_{\rm h}$ | Host halo virial mass (CompaSO definition) | $M_\odot/h$ |
| $M_{\rm cut}, M_1$ | HOD central threshold and satellite mass scale | $M_\odot/h$ |
| $\sigma_{\log M}$ | Scatter in central galaxy occupation transition | dex |
| $\alpha, \kappa$ | HOD satellite power-law slope and cutoff factor | dimensionless |
| $f_{\rm sat}$ | Satellite galaxy fraction | dimensionless |
| $M_\ast$ | Galaxy stellar mass | $M_\odot$ |

## Data, Mocks & Tools Used
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Photometric Main LRG, Extended LRG, and BGS galaxy samples selected from Legacy Imaging Surveys DR9 ([DECaLS](../entities/decals.md), MzLS, BASS).[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Public DR6 CMB lensing convergence ($\kappa$) maps and masks ($\ell < 3000$ low-pass filtered, profile-hardened QE).[^raw]
- [Planck Collaboration](../entities/planck.md) — Legacy CMB lensing release and *Planck* 2018 fiducial cosmological parameters ($\Omega_b h^2 = 0.02237$, $\Omega_c h^2 = 0.12$, $h = 0.6736$).[^raw]
- [AbacusSummit](../entities/abacussummit.md) — `base` ($6912^3$ particles, $2\ {\rm Gpc}/h$ box, $M_{\rm part} = 2.1\times 10^9\ M_\odot/h$) and `huge` $N$-body simulations at $z=0.3, 0.5, 0.8$ with **CompaSO** (`entities/compaso`, candidate) virial halo catalogs.[^raw]
- **AbacusHOD** (`entities/abacushod`, candidate) — Five-parameter HOD modeling via `abacusutils`.[^raw]
- **ThumbStack** (`entities/thumbstack`, candidate) & **pyrecon** (`entities/pyrecon`, candidate) — CAP filtering, velocity reconstruction, and velocity-weighted kSZ stacking from prior DESI LRG kSZ measurements.[^raw]
- **pixell** (`entities/pixell`, candidate) — Tangential cutout reprojection (`reproject`) for $\kappa$ map stacking.[^raw]

## Entities Mentioned
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Target galaxy survey for Main LRG, Extended LRG, and BGS samples.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB lensing DR6 convergence maps.
- [DECaLS](../entities/decals.md) — Optical imaging component of the DESI Legacy Imaging Surveys.
- [Planck Collaboration](../entities/planck.md) — Fiducial cosmology and CMB lensing legacy dataset.
- [IllustrisTNG](../entities/illustristng.md) — TNG300 hydrodynamical simulation benchmark for gas fractions and SHMR.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future galaxy survey referenced for joint $\kappa$ + kSZ tests.
- [Euclid Mission](../entities/euclid.md) — Future galaxy survey referenced for small-scale baryon tests.
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming high-resolution CMB experiment.
- [CMB-S4](../entities/cmb-s4.md) — Upcoming CMB experiment.
- [AbacusSummit](../entities/abacussummit.md) — Cosmological $N$-body simulation suite.

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN/supernova gas expulsion probed by comparing kSZ gas profiles to CMB lensing mass profiles.
- [CMB Lensing](../concepts/cmb-lensing.md) — Galaxy–CMB convergence cross-correlation used to calibrate halo masses without optical shear systematics.
- [Halo Model](../concepts/halo-model.md) — Simulation-based modeling of the 3D galaxy–matter cross-power spectrum $P^{gm}(k,z)$.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Five-parameter central/satellite occupation model fitted to $\kappa(\theta)$.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlying halo abundance driving redshift evolution of halo masses.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Stellar mass overprediction in TNG300 relative to DESI SHMR observations.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — DESI DR9 photometric redshifts and their impact on velocity reconstruction correlation $r$.
- [S8 Tension](../concepts/s8-tension.md) — Cosmological parameter bias motivation for empirical baryonic feedback constraints.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak lensing observable affected by small-scale baryonic suppression.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Optical lensing systematic avoided by CMB lensing.
- [Assembly Bias](../concepts/assembly-bias.md) — Noted as a potential extension to improve BGS HOD fits.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Standard $\Lambda$CDM cosmological probe mentioned in introduction.

## Limitations & Caveats
- **Velocity reconstruction correlation uncertainty:** The kSZ stacking relies on photometric redshift velocity reconstruction with $r = 0.3$ (Main LRG) and $r = 0.25$ (Extended LRG), carrying a $\sim 10\%$ uncertainty pending spectroscopic calibration.[^raw]
- **Vanilla HOD limitations for BGS:** The five-parameter HOD model provides a slightly worse fit to the BGS sample, likely because BGS includes a broader mix of galaxy types (including star-forming galaxies) and may require assembly bias or separate central/satellite biasing.[^raw]
- **Fixed fiducial cosmology:** The **AbacusSummit** halo model analysis is performed at fixed *Planck* 2018 cosmological parameters rather than marginalizing over cosmology.[^raw]
- **2D stack visualization filtering:** The 2D $\kappa$ stacks apply an approximate simulation-derived transfer function for the $L > 3000$ cutoff, while 2D kSZ stacks are high-pass filtered, making the 2D images qualitative illustrations only.[^raw]

## Key Figures
- `kappas_stacked.png` — 2D stacked ACT DR6 CMB lensing convergence $\kappa$ images across four redshift bins for the Main LRG sample (with $L>3000$ transfer-function correction for visualization).[^raw]
- `StackedMaps_ksz_uniformweight.png` — Corresponding 2D stacked kSZ signal images for the Main LRG sample, illustrating a more extended gas distribution than dark matter.[^raw]
- `corr.pdf` — Correlation matrix / covariance visualization for the stacked measurements.[^raw]
- `fgas_main.pdf`, `fgas_extended.pdf`, `fgas_mass_main.pdf` — Cumulative gas fraction profiles for Main LRG, Extended LRG, and high-mass Main LRG subsamples compared against TNG300 and X-ray constraints.[^raw]
- `kSZ_kappa_main.pdf`, `kSZ_kappa_extended.pdf`, `kSZ_kappa_mass_main.pdf` — Joint comparison of CAP-filtered kSZ gas profiles and CMB lensing dark matter profiles for Main LRG, Extended LRG, and high-mass Main LRG samples.[^raw]
- `kSZ_mass_main.pdf`, `kSZ_sims.pdf` — kSZ profile comparisons across mass bins and hydrodynamical simulations.[^raw]
- `kappa_stacked.png` — Stacked CMB lensing convergence map.[^raw]
- `mass_main.pdf`, `mass_extended.pdf` — Halo mass constraints and $\kappa(\theta)$ fits for Main and Extended LRG samples.[^raw]
- `shmr_extended.pdf` — Stellar-to-halo mass relation (SHMR) for the Extended LRG sample compared with TNG300.[^raw]

[^raw]: Hadzhiyska, Boryana (2025). "Missing baryons recovered: A measurement of the gas fraction in galaxies and groups with the kinematic Sunyaev-Zel'dovich effect and CMB lensing." 2025PhRvD.112l3507H.
