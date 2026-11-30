---
type: Source
title: "Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing"
description: "Jointly models ACT+Planck kinetic Sunyaev-Zeldovich profiles and DES Y3+KiDS-1000 galaxy-galaxy lensing around BOSS CMASS galaxies to disentangle baryons from dark matter on 0.3-50 Mpc/h scales and constrain baryonic feedback."
tags: ["cosmology", "baryonic-feedback", "galaxy-galaxy-lensing", "kinetic-sunyaev-zeldovich"]
aliases: ["2026MNRAS.546ag031S", "2505.20413"]
bibcode: "2026MNRAS.546ag031S"
arxiv: "2505.20413"
doi: "10.48550/arXiv.2505.20413"
year: 2026
first_author: "Sunseri, James"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:18:35Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026MNRAS.546ag031S"
sources:
  - id: "raw"
    resource: "../../raw/2026MNRAS.546ag031S"
    title: "Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing"
    author: "human:sunseri"
    last_modified: "2026-01-01T00:00:00Z"
---

# Sunseri (2026): Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing

## Summary
This paper presents the first joint analytic halo-model analysis of stacked kinetic Sunyaev-Zeldovich (kSZ) effect measurements and galaxy-galaxy lensing (GGL) around Baryon Oscillation Spectroscopic Survey (BOSS) CMASS galaxies.[^raw] By combining GGL excess surface mass density ($\Delta\Sigma$) profiles measured from DES Y3 and KiDS-1000 background sources with velocity-reconstructed stacked kSZ temperature profiles from ACT DR5 and Planck CMB maps, the authors break parameter degeneracies that affect single-probe fits and simultaneously constrain halo mass and the gas density profile.[^raw]

The joint kSZ+GGL fit constrains the baryon density profile across comoving scales from $0.3$ to $50\;\mathrm{Mpc}/h$, enabling an empirical determination of how baryons suppress $\Delta\Sigma$ at small scales.[^raw] Using the public modelling code `glasz` (built on `pyccl` and `Mop-c-GT`), the authors compare their inferred outer baryon density slope $\beta$ and $\Delta\Sigma$ suppression against hydrodynamical simulations, finding evidence for enhanced baryonic feedback relative to Battaglia et al. (2016) AGN models and IllustrisTNG-300, and showing closer agreement with the stronger feedback in Illustris.[^raw]

## Key Claims & Measurements
- Jointly fitting kSZ and GGL measurements constrains the baryon density profile on comoving scales $r \approx 0.3\text{--}50\;\mathrm{Mpc}/h$, alleviating degeneracies present when fitting either probe alone.[^raw]
- Omitting baryons from a GGL-only model shifts inferred halo mass estimates by $\sim 20\%$ relative to a joint kSZ+GGL model that includes baryons.[^raw]
- The best-fit joint kSZ+GGL model yields a suppression of $\Delta\Sigma$ from baryons that increases gradually from $0\%$ at $10\;\mathrm{Mpc}/h$ to $15\%$ at $R \lesssim 1\;\mathrm{Mpc}/h$ (in comoving units), matching the stronger feedback of Illustris more closely than IllustrisTNG-300.[^raw]
- The inferred outer power-law slope $\beta$ of the baryon density profile is shallower than predictions from Battaglia et al. (2016) AGN hydrodynamical simulations (explored for fiducial baryon radius $r_{\rm b} = 10 \times r_{200}$ and $r_{\rm b} = 20 \times r_{200}$), consistent with enhanced baryonic feedback.[^raw]
- Assuming baryons are fully traced by ionized gas ($\rho_{\rm b}(r) \approx \rho_{\rm gas}(r)$) neglects the $\lesssim 10\%$ of baryons in stars and cold non-ionized gas, introducing at most a $\sim 1.5\%$ error in total matter density given the $\sim 15\%$ cosmic baryon fraction.[^raw]
- Overlap areas with BOSS CMASS are estimated as $777\;\mathrm{deg}^2$ for DES Y3, $409\;\mathrm{deg}^2$ for KiDS-1000, and $5737\;\mathrm{deg}^2$ for ACT DR5 (with the Planck $f_{\rm sky} = 60\%$ galactic mask).[^raw]

## Key Equations & Formalism
- **Excess surface mass density and inverse critical surface mass density:**
  $$\Delta \Sigma(R) = \frac{\langle \gamma_t(\theta) \rangle}{\overline{\Sigma_{\rm crit}^{-1}}}, \qquad \Sigma_{\rm crit}^{-1} (z_l, z_s) = \frac{4\pi G}{c^2} \frac{\chi (z_l) [\chi (z_l) - \chi(z_s)]}{\chi (z_s) a(z_l)}$$
  where $\langle \gamma_t(\theta) \rangle$ is the mean tangential shear at angular separation $\theta = R / \chi(z_l)$, $\chi$ is the line-of-sight comoving distance, and $a(z_l)$ is the scale factor at the lens redshift $z_l$.[^raw]
- **GGL weighted estimator:**
  $$\Delta\Sigma = \frac{\sum_{ls} w_{\mathrm{sys}, l} w_{ls} \Sigma_{\mathrm{crit}}(z_l, z_s) e_t}{\sum_{ls} w_{\mathrm{sys}, l} w_{ls}}, \qquad w_{\rm ls} = w_s \left(\Sigma_{\mathrm{crit}}^{-1} (z_l, z_s) \right)^2$$
  where $w_{\mathrm{sys}, l}$ is the lens systematic weight, $w_s$ is the source weight, and $e_t$ is the tangential ellipticity.[^raw]
- **Kinetic Sunyaev-Zeldovich temperature fluctuation:**
  $$\frac{\delta T_{\rm kSZ}}{T_{\rm CMB}} = \frac{\sigma_T}{c} \int_{\rm LoS} \frac{d\chi}{1 + z} n_{\rm e}(\chi) v_{\rm p} e^{-\tau}$$
  where $\sigma_T$ is the Thomson cross-section, $n_{\rm e}$ is the physical electron number density, $v_{\rm p}$ is the line-of-sight peculiar velocity, and $\tau$ is the Thomson optical depth.[^raw]
- **Compensated aperture photometry (CAP) filter and velocity-weighted kSZ stacking estimator:**
  $$\mathcal{T}(\theta_{\rm d}) = \int d^2 \theta\, \delta T(\theta) W_{\theta_{\rm d}}(\theta), \qquad \hat{T}_{\rm kSZ}(\theta_d) = -\frac{1}{r_v} \frac{v^{\rm rec}_{\rm rms}}{c} \frac{\sum_i \mathcal{T}_i (\theta_d) \left(\frac{v^{\rm rec}_i}{c} \right) \frac{1}{\sigma_i^2}}{\sum_i \left(\frac{v^{\rm rec}_i}{c} \right) \frac{1}{\sigma_i^2}}$$
  where $W_{\theta_{\rm d}}(\theta)$ is $+1$ for $\theta < \theta_{\rm d}$, $-1$ for $\theta_{\rm d} \leq \theta \leq \sqrt{2}\theta_{\rm d}$, and $0$ otherwise; $v^{\rm rec}_i$ is the reconstructed radial velocity of galaxy $i$; $v^{\rm rec}_{\rm rms}$ is its RMS; $r_v$ is a velocity-reconstruction bias factor; and $\sigma_i$ is the CAP filter noise.[^raw]
- **Two-component halo-model matter density decomposition:**
  $$\rho_{\rm m}(r) = \rho_{\rm b}(r) + \rho_{\rm dm}(r), \qquad \rho(r) = \rho^{\rm 1h}(r) + \rho^{\rm 2h}(r)$$
  where total matter density $\rho_{\rm m}(r)$ is separated into baryon ($\rho_{\rm b}(r) \approx \rho_{\rm gas}(r)$) and dark matter ($\rho_{\rm dm}(r)$) profiles, each summed over 1-halo ($\rho^{\rm 1h}$) and 2-halo ($\rho^{\rm 2h}$) terms.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma(R)$ | Differential (excess) surface mass density | $\mathrm{M_\odot\,pc^{-2}}$ (or comoving $h\,\mathrm{M_\odot\,pc^{-2}}$) |
| $\langle \gamma_t(\theta) \rangle$ | Mean tangential shear | dimensionless |
| $\Sigma_{\rm crit}^{-1}(z_l, z_s)$ | Inverse critical surface mass density | $\mathrm{pc^2\,M_\odot^{-1}}$ |
| $\delta T_{\rm kSZ} / T_{\rm CMB}$ | Fractional CMB temperature shift from kSZ effect | dimensionless |
| $n_{\rm e}(\chi)$ | Physical electron number density | $\mathrm{cm^{-3}}$ |
| $v_{\rm p}$ | Line-of-sight peculiar velocity | $\mathrm{km\,s^{-1}}$ |
| $\theta_{\rm d}$ | Compensated aperture photometry disk radius | $\mathrm{arcmin}$ ($1\text{--}6\;\mathrm{arcmin}$) |
| $\mathcal{T}(\theta_{\rm d})$ | CAP-filtered integrated CMB temperature | $\mathrm{\mu K\,arcmin^2}$ |
| $\rho_{\rm m}(r), \rho_{\rm b}(r), \rho_{\rm dm}(r)$ | Total matter, baryon, and dark matter density profiles | $\mathrm{M_\odot\,Mpc^{-3}}$ |
| $\beta$ | Outer power-law slope of the baryon density profile | dimensionless |
| $r_{\rm b}$ | Baryon profile boundary radius (fiducial $10 \times r_{200}$) | $\mathrm{Mpc}/h$ |
| $x_{\rm c}$ | Core scale parameter of the baryon profile | dimensionless |
| $M_{\rm halo}$ | Halo mass | $\mathrm{M_\odot}$ |

## Data, Mocks & Tools Used
- [BOSS](../entities/boss.md) — DR12 CMASS spectroscopic lens galaxies split into C1 ($0.43 < z < 0.54$) and C2 ($0.54 < z < 0.70$) for GGL, and DR10 CMASS galaxies for stacked kSZ measurements.[^raw]
- [DES Y3](../entities/des-y3.md) — $4143\;\mathrm{deg}^2$ $grizY$ weak-lensing source shapes ($5.59\;\mathrm{arcmin}^{-2}$) across tomographic bins [3,4] (for C1) and [4] (for C2), with $777\;\mathrm{deg}^2$ BOSS overlap.[^raw]
- [KiDS](../entities/kids.md) — KiDS-1000 ($777\;\mathrm{deg}^2$, $6.22\;\mathrm{arcmin}^{-2}$) weak-lensing source shapes combined inverse-variance-weighted with DES Y3 ($409\;\mathrm{deg}^2$ BOSS overlap).[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — ACT DR5 coadded 98 GHz (FWHM $2.1'$) and 150 GHz (FWHM $1.3'$) CMB temperature maps ($5737\;\mathrm{deg}^2$ BOSS overlap) for kSZ stacking.[^raw]
- [Planck](../entities/planck.md) — Combined with ACT DR5 maps and used for the $f_{\rm sky} = 60\%$ galactic mask.[^raw]
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation benchmark for $\Delta\Sigma$ baryonic suppression.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — TNG-300 hydrodynamical simulation benchmark for gas density profiles and $\Delta\Sigma$ suppression.[^raw]
- **glasz** (`entities/glasz`, candidate) — Publicly released joint kSZ+GGL analytic halo-model code developed in this work.[^raw]
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — `pyccl` backend used by `glasz`.[^raw]
- **Mop-c-GT** (`entities/mop-c-gt`, candidate) — Modelling package upon which `glasz` is built.[^raw]

## Entities Mentioned
- [BOSS](../entities/boss.md) — Spectroscopic lens galaxy sample (CMASS DR10 and DR12).
- [DES Y3](../entities/des-y3.md) — Background weak-lensing source survey.
- [Dark Energy Survey (DES)](../entities/des.md) — Parent imaging survey for DES Y3.
- [KiDS](../entities/kids.md) — Background weak-lensing source survey (KiDS-1000).
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Referenced weak-lensing imaging survey.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment providing DR5 (and future DR6) kSZ maps.
- [Planck](../entities/planck.md) — CMB satellite data coadded with ACT DR5 and galactic mask.
- [Illustris](../entities/illustris.md) — Hydrodynamical simulation comparison.
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation comparison.
- [DESI](../entities/desi.md) — Referenced for newer DESI-Y1 + ACT DR6 kSZ measurements.
- [Simons Observatory](../entities/simons-observatory.md) — Future CMB survey expected to improve kSZ measurements.
- [Euclid](../entities/euclid.md) — Upcoming weak-lensing survey.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming weak-lensing survey.
- [Roman Space Telescope](../entities/roman.md) — Upcoming weak-lensing survey.
- **glasz** (`entities/glasz`, candidate) — Public joint kSZ+GGL modelling code.
- **Core Cosmology Library (CCL)** (`entities/ccl`, candidate) — Cosmology library (`pyccl`).
- **Mop-c-GT** (`entities/mop-c-gt`, candidate) — SZ profile modelling package.

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Constrained via outer gas profile slope $\beta$ and small-scale $\Delta\Sigma$ suppression.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Primary GGL observable $\Delta\Sigma(R)$ modelled jointly with kSZ.
- [Halo Model](../concepts/halo-model.md) — Analytic 1-halo + 2-halo framework for $\rho_{\rm b}(r)$ and $\rho_{\rm dm}(r)$.
- [Miscentering](../concepts/miscentering.md) — Satellite miscentering identified as a neglected systematic that could bias $\beta$ high by $\sim 0.2\text{--}0.4$.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Proposed future extension to include satellite galaxies self-consistently.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — SOM-calibrated tomographic source redshift distributions in DES Y3 and KiDS-1000.
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Velocity reconstruction analogy to BAO displacement reconstruction.
- [Cosmic Shear](../concepts/cosmic-shear.md) — Weak-lensing cosmology context affected by small-scale baryonic feedback.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Context where baryon-aware halo mass calibration is critical.
- **Kinetic Sunyaev-Zeldovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich-effect`, candidate) — Primary gas-density probe via velocity-weighted CMB stacking.
- [Galaxy-Galaxy Lensing (GGL)](../concepts/galaxy-galaxy-lensing.md) — Primary total-matter probe cross-correlating spectroscopic lenses with background source shapes.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Jackknife (DES Y3, 75 regions) and bootstrap (KiDS-1000 and 10,000 kSZ realizations) covariances.

## Limitations & Caveats
- The model neglects satellite galaxies and therefore ignores miscentering, which in simulations can underestimate the kSZ amplitude by up to $\sim 20\%$ for CMASS-like galaxies ($11.5 < \log M_* < 12.1$) and may overestimate the inferred outer slope $\beta$ by $\sim 0.2\text{--}0.4$.[^raw]
- The transition between 1-halo and 2-halo profiles is modelled as a simple sum rather than taking the maximum or a full HOD treatment, and validation against hydrodynamical simulations is left for future work before applying the model to cosmological inference.[^raw]
- Baryons are approximated as purely ionized gas ($\rho_{\rm b}(r) \approx \rho_{\rm gas}(r)$), neglecting the $\lesssim 10\%$ stellar and cold-gas fraction (up to $\sim 1.5\%$ error in total matter density).[^raw]
- Inferred $\beta$ values depend on the assumed outer baryon radius boundary $r_{\rm b}$ (e.g., $r_{\rm b} = 10 \times r_{200}$ vs. $20 \times r_{200}$).[^raw]

## Key Figures
- `survey_footprints.png` — Equatorial sky footprints of BOSS CMASS, DES Y3, KiDS-1000, and ACT DR5 (masked with Planck $f_{\rm sky}=60\%$) alongside lens and tomographic source redshift distributions.[^raw]
- `scalings_v2.png` — Outer power-law slope $\beta$ vs. halo mass $M_{\rm halo}$ comparing joint kSZ+GGL fits ($r_{\rm b} = 10\times r_{200}$ and $20\times r_{200}$, free $x_{\rm c}$) against Battaglia et al. (2016) gravitational-only and AGN-feedback scaling relations.[^raw]
- `band_plot.png` — Best-fit kSZ+GGL baryon (gas) density profile and inferred small-scale $\Delta\Sigma$ suppression compared against Illustris, IllustrisTNG-300, and Battaglia et al. (2016) AGN models.[^raw]
- `model_fit.png` — Joint kSZ+GGL model fit illustrating degeneracy breaking compared to single-probe fits.[^raw]
- `b_vs_nb_single.png` — Comparison of halo mass estimates with and without baryons included in the GGL model, showing the $\sim 20\%$ mass shift.[^raw]
- `model_plot_1column_cbar_right.png` — Model parameter visualization included in the raw paper bundle.[^raw]
- `rb_impact.png` — Impact of the baryon radius parameter $r_{\rm b}$ included in the raw paper bundle.[^raw]

[^raw]: Sunseri, James (2026). "Disentangling the halo: joint model for measurements of the kinetic Sunyaev─Zeldovich effect and galaxy─galaxy lensing." 2026MNRAS.546ag031S.
