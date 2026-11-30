---
type: Source
title: "New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1"
description: "Joint analysis of galaxy-galaxy weak lensing, spatial clustering, and stellar mass functions in COSMOS from z = 0.2 to z = 1, revealing downsizing in pivot stellar and halo masses at a roughly constant pivot ratio M_h / M_* ~ 27."
tags: ["galaxy-evolution", "stellar-to-halo-mass", "weak-lensing"]
aliases: ["2012ApJ...744..159L", "1104.0928"]
bibcode: "2012ApJ...744..159L"
arxiv: "1104.0928"
doi: "10.1088/0004-637X/744/2/159"
year: 2012
first_author: "Leauthaud, Alexie"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:17Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012ApJ...744..159L"
sources:
  - id: "raw"
    resource: "../../raw/2012ApJ...744..159L"
    title: "New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1"
    author: "human:leauthaud"
    last_modified: "2012-01-01T00:00:00Z"
---

# Leauthaud (2012): New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1

## Summary

Using data from the [COSMOS](../entities/cosmos.md) survey, this paper presents the first joint analysis combining galaxy-galaxy weak lensing, galaxy spatial clustering, and galaxy stellar mass functions (SMFs) within a single self-consistent theoretical framework based on a modified [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) (HOD) formalism.[^raw] By simultaneously fitting all three probes from $z = 0.2$ to $z = 1.0$ while accounting for sample variance and scatter between stellar mass and halo mass, the analysis places tight constraints on the shape and redshift evolution of the stellar-to-halo mass relation (SHMR) over two to three orders of magnitude in $M_*$.[^raw]

The authors characterize the peak efficiency of accumulated stellar growth in terms of three "pivot" quantities: the pivot stellar mass $M_{*}^{\rm piv}$, the pivot halo mass $M_{h}^{\rm piv}$, and the pivot dark-to-stellar mass ratio $(M_h/M_*)^{\rm piv}$.[^raw] Using homogeneous stellar mass estimates across a single survey spanning $z=0.2$ to $z=1$, the paper reports the first detection of mass downsizing in both $M_{*}^{\rm piv}$ and $M_{h}^{\rm piv}$, while their co-evolution keeps $(M_h/M_*)^{\rm piv} \sim 27$ roughly constant with redshift.[^raw] This constancy motivates the hypothesis that star formation quenching may depend physically on $M_h/M_*$ (or a critical ratio $\eta_{\rm crit} \equiv M_*/M_h \approx 0.04$) rather than on halo mass $M_h$ alone, potentially linking quenching to disk instabilities and AGN feedback.[^raw]

## Key Claims & Measurements

- **Low-mass SHMR scaling:** At low stellar masses, halo mass scales as $M_h \propto M_*^{0.46}$, with no significant redshift evolution from $z = 0.2$ to $z = 1$.[^raw]
- **High-mass steepening:** Above $M_* > 5 \times 10^{10}~{\rm M}_\odot$, the slope of the SHMR rises sharply, making central galaxy stellar mass a poor tracer of parent halo mass.[^raw]
- **Peak stellar mass efficiency (pivot):** The dark-to-stellar mass ratio $M_h/M_*$ reaches a minimum of $(M_h/M_*)^{\rm piv} \sim 27$ at $M_* = 4.5 \times 10^{10}~{\rm M}_\odot$ and $M_h = 1.2 \times 10^{12}~{\rm M}_\odot$ (corresponding to $\eta_{\rm crit} \equiv M_*/M_h \approx 0.04$).[^raw]
- **Pivot mass downsizing:** The pivot stellar mass decreases from $M_{*}^{\rm piv} = 5.75 \pm 0.13 \times 10^{10}~{\rm M}_\odot$ at $z = 0.88$ to $M_{*}^{\rm piv} = 3.55 \pm 0.17 \times 10^{10}~{\rm M}_\odot$ at $z = 0.37$.[^raw]
- **Constant pivot ratio:** Co-evolution of $M_{h}^{\rm piv}$ and $M_{*}^{\rm piv}$ leaves $(M_h/M_*)^{\rm piv} \sim 27$ approximately constant with redshift from $z = 0.2$ to $z = 1$.[^raw]
- **COSMOS ACS weak lensing catalog:** Constructed from 575 [HST](../entities/hst.md) ACS/WFC tiles over $1.64~{\rm deg}^2$ ($1.2 \times 10^6$ objects to $I_{\rm F814W} = 26.5$), yielding $3.9 \times 10^5$ source galaxies with accurate shapes ($66~{\rm arcmin}^{-2}$) after physically motivated CTI correction (reducing CTI trails by $\sim 10\times$) and PSF modeling including `VAFACTOR`.[^raw]
- **Photometric redshift and stellar mass precision:** Multi-band photo-$z$ dispersion is $\sigma_{\Delta z/(1+z_{\rm spec})} = 0.007$ at $i^+_{\rm AB} < 22.5$ and $0.06$ at $i^+_{\rm AB} \sim 24$ (calibrated against 8812 zCOSMOS spectra); typical Chabrier-IMF stellar mass uncertainties are $0.1\text{--}0.2~{\rm dex}$.[^raw]
- **Disk stability bound at the pivot:** Applying the disk instability condition at $\eta_{\rm crit} \approx 0.04$ yields a maximum stable disk radius $r_{\rm disk} < 8~{\rm kpc}$, consistent with observed disk size distributions at $z \sim 0$ and $z > 0$.[^raw]

## Key Equations & Formalism

- **Halo mass definition ($M_{200b}$):**
  $$M_{200b} \equiv M(<r_{200b}) = 200\bar{\rho}\frac{4}{3}\pi r_{200b}^3$$
  where $r_{200b}$ is the radius enclosing a mean interior density equal to 200 times the mean matter density $\bar{\rho}$ (halo mass scales as $1/H_0$).[^raw]

- **Halo stellar mass accumulation efficiency:**
  $$\eta(M_h, z) \equiv \left(\frac{M_*}{M_h}\right) \times \left(\frac{\Omega_M}{\Omega_b}\right)$$
  measuring the integrated efficiency of converting baryons into stars as a function of halo mass $M_h$ and redshift $z$.[^raw]

- **Disk instability criterion:**
  $$V_{\rm max} / (G_N M_{\rm disk} / r_{\rm disk})^{0.5} \leqslant 1$$
  where $M_{\rm disk}$ is the disk mass, $r_{\rm disk}$ is the disk radius, $G_N$ is Newton's gravitational constant, and $V_{\rm max}$ is the maximum of the rotation curve (approximated by the halo virial velocity).[^raw]

- **Maximum stable disk radius:**
  $$r_{\rm disk} < R_h \times (M_*/M_h)$$
  derived from the disk instability criterion by equating $V_{\rm max}$ with the halo virial velocity, where $R_h$ is the halo virial radius.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_h$ | Dark matter halo mass (general; $M_{200b}$ explicitly) | $\mathrm{M}_\odot$ (scales as $1/H_0$) |
| $M_*$ | Galaxy stellar mass (Chabrier IMF) | $\mathrm{M}_\odot$ (scales as $1/H_0^2$) |
| $M_{*}^{\rm piv}$ | Pivot stellar mass at minimum $M_h/M_*$ | $\mathrm{M}_\odot$ |
| $M_{h}^{\rm piv}$ | Pivot halo mass at minimum $M_h/M_*$ | $\mathrm{M}_\odot$ |
| $(M_h/M_*)^{\rm piv}$ | Minimum dark-to-stellar mass ratio | dimensionless |
| $\eta(M_h, z)$ | Integrated stellar mass efficiency $(M_*/M_h)(\Omega_M/\Omega_b)$ | dimensionless |
| $\eta_{\rm crit}$ | Critical stellar-to-halo mass ratio $M_*/M_h \approx 0.04$ | dimensionless |
| $\Delta\Sigma$ | Excess surface mass density (g-g lensing observable) | physical Mpc units |
| $\Sigma_{\rm crit}$ | Critical surface mass density for lensing | physical units |
| $\gamma$ | Weak lensing tangential shear | dimensionless |
| $z_{\rm phot}, z_{\rm spec}$ | Photometric and spectroscopic redshifts | dimensionless |
| $r_{\rm disk}, R_h$ | Galactic disk radius and halo virial radius | kpc / physical Mpc |

## Data, Mocks & Tools Used

- [COSMOS](../entities/cosmos.md) — Primary 1.64 $\text{deg}^2$ multi-wavelength imaging and spectroscopic survey providing lensing, clustering, and stellar mass catalogs.[^raw]
- [HST](../entities/hst.md) — ACS/WFC $I_{\rm F814W}$ imaging (575 tiles) used to construct the $3.9 \times 10^5$-galaxy weak lensing source catalog via MultiDrizzle.[^raw]
- [Subaru](../entities/subaru.md) — Ground-based optical imaging contributing to the $>30$-band photometry for photometric redshifts.[^raw]
- [Spitzer](../entities/spitzer.md) — IRAC near/mid-infrared imaging enabling $z > 1$ photo-$z$ accuracy and stellar mass estimates.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observations within the panchromatic COSMOS dataset.[^raw]
- [zCOSMOS](../entities/zcosmos.md) — VLT-VIMOS spectroscopic sample (8812 galaxies in the source-catalog comparison) and Keck-DEIMOS spectra used to calibrate Le Phare photo-$z$'s.[^raw]
- **LasDamas (Consuelo)** (`entities/lasdamas`, candidate) — Simulation input acknowledged for supporting the analysis.[^raw]

## Entities Mentioned

- [COSMOS](../entities/cosmos.md) — Core survey analyzed from $z=0.2$ to $z=1.0$.
- [HST](../entities/hst.md) — ACS/WFC weak lensing imaging.
- [Subaru](../entities/subaru.md) — Optical imaging for COSMOS photo-$z$'s and future HSC outlook.
- [Spitzer](../entities/spitzer.md) — IRAC infrared imaging for COSMOS photo-$z$'s.
- [XMM-Newton](../entities/xmm-newton.md) — Multi-wavelength COSMOS coverage.
- [WMAP](../entities/wmap.md) — WMAP5 $\Lambda$CDM fiducial cosmology ($\Omega_m=0.258$, $\sigma_8=0.796$, $H_0=72\text{ km s}^{-1}\text{ Mpc}^{-1}$).
- [SDSS](../entities/sdss.md) — Low-$z$ abundance-matching comparison benchmark.
- [BOSS](../entities/boss.md) — Future high-mass spectroscopic dataset at higher redshift.
- [CFHTLS](../entities/cfhtls.md) — Future wide-field dataset for high-mass SHMR constraints.
- [HSC](../entities/hsc.md) — Upcoming deep Subaru survey for pushing SHMR constraints down to $10^8\text{--}10^9~{\rm M}_\odot$.

## Concepts Covered

- **Stellar-to-Halo Mass Relation** (`concepts/stellar-to-halo-mass-relation`, candidate) — Primary subject: shape, scatter, and redshift evolution from $z=0.2$ to $z=1$.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Galaxy-galaxy lensing $\Delta\Sigma$ probe of dark matter halos.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Modified HOD framework jointly modeling g-g lensing, clustering, and SMF.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Number density observable jointly fit with lensing and clustering.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Star formation quenching mechanisms tied to $\eta_{\rm crit} \equiv M_*/M_h$, disk instabilities, and AGN feedback.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Le Phare $>30$-band photo-$z$ precision and impact on $\Sigma_{\rm crit}$ and $\Delta\Sigma$ dilution.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Physical CTI correction and ACS PSF modeling with `VAFACTOR`.

## Limitations & Caveats

- **High-mass sample variance:** The 1.64 $\text{deg}^2$ COSMOS volume limits constraints at the high-mass end due to sample variance.[^raw]
- **Stellar mass systematics:** SED-fitting choices (stellar population templates, dust model, and universal Chabrier IMF) introduce global systematic offsets that do not affect internal COSMOS evolutionary trends but limit direct comparisons with external surveys such as SDSS.[^raw]
- **Faint-end photo-$z$ calibration:** The spectroscopic calibration sample does not reach the faintest magnitudes of the weak lensing source catalog ($I_{\rm F814W} = 26.5$), so photo-$z$ error estimates from zCOSMOS represent a lower bound on true source redshift errors.[^raw]
- **Simplified evolutionary interpretation:** Full physical interpretation of the SHMR evolution requires detailed modeling of dark matter accretion histories, merger rates, and star formation rates, deferred to future work.[^raw]

## Key Figures

- `sm_lensing_zspec_zphot1.eps` — Comparison of Le Phare photometric redshifts with 8812 zCOSMOS spectroscopic redshifts, illustrating signal dilution ($z_{\rm phot} > z_{\rm lens}$, $z_{\rm spec} < z_{\rm lens}$) and $\Sigma_{\rm crit}$ bias ($10\%$ and $20\%$ error contours for a $z=0.2$ lens) in g-g lensing.[^raw]
- `all_z.feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `compare_smf_funct_z_feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `compare_zevol_params_feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `csmf.eps` — Extracted figure file in raw directory.[^raw]
- `eta_illustration.feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `ms_mh_evol_illustration.3.eps` — Extracted figure file in raw directory.[^raw]
- `redhift_errors_from_kev.eps` — Extracted figure file in raw directory.[^raw]
- `sm_distribution.eps` — Extracted figure file in raw directory.[^raw]
- `small_compare_ratio_all_z.feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `small_compare_ratio_cos_data_only.feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `total_stellar_content_feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `vary_mhalo_ms_2.eps` — Extracted figure file in raw directory.[^raw]
- `z1_all_chains_feb18a.eps` — Extracted figure file in raw directory.[^raw]
- `z1_sm_versus_halo_mass_model.feb18a.eps` — Extracted figure file in raw directory.[^raw]

[^raw]: Leauthaud, Alexie (2012). "New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1." 2012ApJ...744..159L.
