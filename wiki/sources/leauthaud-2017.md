---
type: Source
title: "Lensing is low: cosmology, galaxy formation or new physics?"
description: "High signal-to-noise (S/N = 30) galaxy-galaxy lensing measurement of BOSS CMASS galaxies using 250 deg^2 of CFHTLenS and CS82 data, finding a lensing amplitude 20-40% lower than predictions from clustering-matched mock catalogs."
tags: ["weak-lensing", "galaxy-galaxy-lensing", "s8-tension"]
aliases: ["2017MNRAS.467.3024L", "1611.08606"]
bibcode: "2017MNRAS.467.3024L"
arxiv: "1611.08606"
doi: "10.48550/arXiv.1611.08606"
year: 2017
first_author: "Leauthaud, Alexie"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.467.3024L"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.467.3024L"
    title: "Lensing is low: cosmology, galaxy formation or new physics?"
    author: "human:leauthaud"
    last_modified: "2017-01-01T00:00:00Z"
---

# Leauthaud (2017): Lensing is low: cosmology, galaxy formation or new physics?

## Summary
This paper presents a high signal-to-noise ($S/N = 30$) galaxy-galaxy lensing measurement of the [BOSS](../entities/boss.md) DR11 "constant mass" (CMASS) spectroscopic galaxy sample ($0.43 < z < 0.7$) using $\sim 250\,\mathrm{deg}^2$ of homogeneous $i'$-band weak lensing data combined from [CFHTLenS](../entities/cfhtlens.md) and **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate).[^raw] Both lensing datasets were processed with the same *lens*fit Bayesian shape measurement pipeline and [BPZ](../entities/bpz.md) photometric redshift estimates, and the fiducial analysis assumes a flat $\Lambda$CDM cosmology with $\Omega_{\rm m} = 0.31$, $\Omega_\Lambda = 0.69$, and $H_0 = 100\,h^{-1}\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ in comoving coordinates.[^raw]

Comparing the observed excess surface mass density $\Delta\Sigma$ at $r < 10\,h^{-1}\,\mathrm{Mpc}$ against mock catalogs trained to reproduce the CMASS stellar mass function as well as projected and two-dimensional galaxy clustering reveals a persistent discrepancy: standard galaxy-halo connection models anchored to CMASS clustering predict a lensing signal 20–40% higher than observed.[^raw] Lowering $S_8 = \sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ relative to [Planck](../entities/planck.md) (2015) reconciles the lensing and clustering amplitudes, though the authors show that baryonic physics, halo assembly bias, massive neutrinos, and modifications to general relativity can also produce non-negligible shifts in $\Delta\Sigma$ on these scales.[^raw]

## Key Claims & Measurements
- The stacked galaxy-galaxy lensing signal around BOSS DR11 CMASS galaxies ($0.43 < z < 0.7$) is detected at $S/N = 30$ over $\sim 250\,\mathrm{deg}^2$ of CFHTLenS and CS82 imaging.[^raw]
- Mock catalogs matched to the CMASS stellar mass function and projected/two-dimensional clustering robustly predict a $\Delta\Sigma$ amplitude that is 20–40% larger than the observed lensing signal at $r < 10\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- Multiplicative shear calibration corrections $m(\nu_{\rm SN}, r)$ increase the measured $\Delta\Sigma$ by 3–7.5%.[^raw]
- Using 11,694 overlapping spectroscopic redshifts (207 BOSS DR12, 5,328 DEEP2, 4,942 PRIMUS, and 1,217 VVDS) with an `odds` $> 0.5$ cut, photometric redshift errors are estimated to overestimate $\Delta\Sigma$ by $\sim 3\%$ ($f_{\rm bias} = 0.97$), with $< 3\%$ of source galaxies at $z_{\rm spec} < z_L$ leaking into the background selection for $z_L = 0.7$.[^raw]
- Cross-checking CS82 against [SDSS](../entities/sdss.md) lensing for [redMaPPer](../entities/redmapper.md) v5.10 clusters ($0.1 < z < 0.3$, $\lambda > 20$) yields a mean inverse-variance weighted offset of $(2.7 \pm 7.0)\%$ over $0.1\text{--}10\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- An analytic four-parameter HOD fit to the CMASS projected correlation function $w_p^{\rm CMASS}$ at $z = 0.55$ (assuming $\Omega_{\rm m} = 0.31$, $\sigma_8 = 0.82$, and $3.2 \times 10^{-4} < \overline{n} < 3.8 \times 10^{-4}\,(h^{-1}\,\mathrm{Mpc})^{-3}$) yields $\log_{10}(M_{\rm min}) = 13.15 \pm 0.04$, $\log_{10}(M_1) = 14.26 \pm 0.05$, $\alpha_{\rm sat} = 1.07 \pm 0.09$, and $\sigma_{\log M} = 0.4540 \pm 0.06$.[^raw]
- Reweighting the stack to remove per-lens weights $w_{{\rm lens},i}$ (computing $\Delta\Sigma_{\rm noweight}$) and testing alternative fiber-collision/redshift-failure treatments (`wht`, `nn`, `zphot`, `discard`) show no systematic bias large enough to explain the 20–40% lensing offset, and no statistically significant $\Delta\Sigma_{\rm t}$ or $\Delta\Sigma_{45}$ signal is detected around random points.[^raw]

## Key Equations & Formalism
- Per-lens stacked excess surface mass density and lens weight:
  $$\Delta\Sigma_i = \frac{\sum_{j=1}^{N_S} w_{{\rm ds},ij} \times \gamma_{{\rm t},ij} \times \Sigma_{{\rm crit},ij}}{\sum_{j=1}^{N_S} w_{{\rm ds},ij}}, \qquad w_{{\rm lens},i} = \sum_{j=1}^{N_S} w_{{\rm ds},ij}$$
  where $\gamma_{{\rm t},ij}$ is the tangential shear, $\Sigma_{{\rm crit},ij}$ is the critical surface mass density, and $w_{{\rm ds},ij}$ is the lens-source pair weight summed over $N_S$ source galaxies.[^raw]
- Inverse-variance weighted and unweighted stacked $\Delta\Sigma$ estimators over $N_L$ lenses:
  $$\Delta\Sigma = \frac{\sum_{i=1}^{N_L} w_{{\rm lens},i} \times \Delta\Sigma_i}{\sum_{i=1}^{N_L} w_{{\rm lens},i}}, \qquad \Delta\Sigma_{\rm noweight} = \frac{\sum_{i=1}^{N_L} \Delta\Sigma_i}{N_L}$$
  used to verify that redshift-dependent lensing weights and small-scale obscuration/deblending do not drive the discrepancy.[^raw]
- Analytic central and satellite Halo Occupation Distribution (HOD) functions:
  $$\langle N_{\rm cen} \rangle = \frac{1}{2}\left[1 + \mathrm{erf}\left(\frac{\log_{10}(M_{\rm h}) - \log_{10}(M_{\rm min})}{\sigma_{\log M}}\right)\right], \qquad \langle N_{\rm sat} \rangle = \langle N_{\rm cen} \rangle \left(\frac{M_{\rm h}}{M_1}\right)^{\alpha_{\rm sat}}$$
  where $M_{\rm h}$ is the halo mass within $R_{200b}$ (200 times the mean matter density).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta\Sigma$ | Excess surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ (comoving) |
| $\Sigma_{\rm crit}$ | Critical surface mass density | $h\,M_\odot\,\mathrm{pc}^{-2}$ |
| $\gamma_{\rm t}$ | Tangential shear | dimensionless |
| $S_8$ | Amplitude parameter $\sigma_8\sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $w_{{\rm ds},ij}$ | Lens-source pair lensing weight | dimensionless |
| $w_{{\rm lens},i}$ | Total lensing weight for lens $i$ | dimensionless |
| $w_{\rm cp}, w_{\rm rf}$ | Fiber-collision and redshift-failure weights | dimensionless |
| $Z_B, \sigma_{95}$ | BPZ posterior peak redshift and 95% confidence width | dimensionless |
| $m(\nu_{\rm SN}, r), c_2$ | Multiplicative and additive shear calibration factors | dimensionless |
| $\lambda$ | redMaPPer cluster optical richness | dimensionless |
| $M_{\rm h}$ | Halo mass enclosed within $R_{200b}$ | $h^{-1}\,M_\odot$ |
| $M_{\rm min}, M_1, \alpha_{\rm sat}, \sigma_{\log M}$ | Analytic HOD parameters for central and satellite galaxies | $h^{-1}\,M_\odot$ / dimensionless |

## Data, Mocks & Tools Used
- [BOSS / eBOSS](../entities/boss.md) — DR11 CMASS spectroscopic LSS lens catalog ($0.43 < z < 0.7$) and DR12 redshifts for photo-$z$ validation.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — $i'$-band weak lensing shear and BPZ photo-$z$ catalogs in CFHTLS Wide fields W1, W3, and W4 ($i' \sim 25.5$).[^raw]
- **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate) — $160\,\mathrm{deg}^2$ ($129.2\,\mathrm{deg}^2$ unmasked) $i'$-band MegaCam weak lensing survey ($i' \sim 24.1$, median seeing $0.6\arcsec$, $12.3\,\mathrm{arcmin}^{-2}$ effective source density).[^raw]
- [lensfit](../entities/lensfit.md) — Bayesian galaxy shape measurement pipeline applied homogeneously to CFHTLenS and CS82.[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift estimation for CFHTLenS and CS82 source galaxies.[^raw]
- [DEEP2](../entities/deep2.md), **VVDS** (`entities/vvds`, candidate), and [PRIMUS](../entities/primus.md) — Spectroscopic redshift catalogs overlapping CS82 used to calibrate photo-$z$ biases.[^raw]
- [SDSS](../entities/sdss.md) and [redMaPPer](../entities/redmapper.md) — SDSS DR8 *ugriz* imaging for CMASS target selection and SDSS weak lensing around redMaPPer v5.10 clusters ($0.1 < z < 0.3$, $\lambda > 20$) for CS82 cross-validation.[^raw]

## Entities Mentioned
- [BOSS / eBOSS](../entities/boss.md) — Source of the CMASS spectroscopic galaxy sample and LOWZ context.[^raw]
- [CFHTLenS](../entities/cfhtlens.md) — Weak lensing source catalog and pipeline.[^raw]
- [CFHTLS](../entities/cfhtls.md) — Parent imaging survey (W1–W4) for CFHTLenS.[^raw]
- **CFHT Stripe 82 Survey (CS82)** (`entities/cs82`, candidate) — Complementary Stripe 82 weak lensing survey.[^raw]
- [SDSS](../entities/sdss.md) — Imaging survey underlying BOSS targeting and Stripe 82, plus independent lensing cross-check.[^raw]
- [Planck](../entities/planck.md) — CMB cosmology reference ($S_8$ comparison with Planck 2015).[^raw]
- [DES](../entities/des.md), [HSC](../entities/hsc.md), [Euclid](../entities/euclid.md), [WFIRST](../entities/wfirst.md), [Rubin / LSST](../entities/rubin-lsst.md), [DESI](../entities/desi.md) — Current and upcoming weak lensing and spectroscopic BAO surveys contextualizing the analysis.[^raw]
- [redMaPPer](../entities/redmapper.md) — Cluster catalog used for the CS82 vs. SDSS lensing consistency test.[^raw]
- [DEEP2](../entities/deep2.md) — Spectroscopic calibration sample ($R_{\rm AB} = 24.1$, $z > 0.7$).[^raw]

## Concepts Covered
- [Galaxy-Galaxy Lensing](../concepts/galaxy-galaxy-lensing.md) — Primary observational probe around CMASS lenses.[^raw]
- [Weak Lensing Excess Surface Mass Density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Stacked observable measured at $r < 10\,h^{-1}\,\mathrm{Mpc}$ and compared to mock predictions.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Lowering $S_8 = \sigma_8\sqrt{\Omega_{\rm m}/0.3}$ relative to Planck (2015) reconciles CMASS lensing and clustering.[^raw]
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Standard galaxy-halo formalism used to model $w_p^{\rm CMASS}$ and predict $\Delta\Sigma$.[^raw]
- **SubHalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) — Alternative galaxy-halo modeling framework discussed alongside HOD.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Candidate explanation beyond standard HOD/SHAM for the low lensing amplitude.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Baryon physics impact on $\Delta\Sigma$ at $r < 10\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — BPZ point-estimate calibration and dilution testing via spectroscopic re-weighting.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) and [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — Spectroscopic clustering probes whose theoretical systematics motivate joint lensing studies.[^raw]
- [Galaxy Bias](../concepts/galaxy-bias.md), [Halo Mass Function](../concepts/halo-mass-function.md), [Stellar Mass Function](../concepts/stellar-mass-function.md), and [Cluster Richness](../concepts/cluster-richness.md) — Modeling ingredients and redMaPPer cross-check observable.[^raw]

## Limitations & Caveats
- The measurement probes scales $r < 10\,h^{-1}\,\mathrm{Mpc}$, where non-linear galaxy-halo connection details, baryonic feedback, assembly bias, massive neutrinos, and modified gravity can all affect $\Delta\Sigma$ alongside $S_8$.[^raw]
- The fiducial analysis uses BPZ point estimates ($Z_B$) rather than integrating over full $p(z)$ distributions because photo-$z$ codes do not automatically yield accurate $p(z)$, relying instead on spectroscopic re-weighting to bound the bias at $\sim 3\%$.[^raw]
- Ignoring missing spectroscopic redshifts from fiber collisions and redshift failures (`discard` scheme) slightly underestimates the CMASS lensing signal in high-density regions, requiring nearest-neighbor weighting (`wht`).[^raw]
- Unweighted stacking ($\Delta\Sigma_{\rm noweight}$) increases variance and only partially corrects for small-scale obscuration and deblending if halos lose all background sources in a given radial bin.[^raw]

## Key Figures
- `bpz_zphot_zspec.eps` — Comparison of $z_{\rm spec}$ vs. $z_{\rm phot}$ for the CS82 source catalog colored by lensing weight $w$, illustrating the background selection cuts ($z_S > z_L + 0.1$ and $z_S > z_L + \sigma_{95}/2.0$) at $z_L = 0.43$ and $z_L = 0.7$.[^raw]
- `cs82_cfhtls_rand.eps` — Stacked tangential ($\Delta\Sigma_{\rm t}$) and cross-component ($\Delta\Sigma_{45}$) lensing signals around random points for CS82 and CFHTLenS, showing no statistically significant systematic shear.[^raw]
- `cmass_reweighted.eps` — Comparison between the fiducial weighted $\Delta\Sigma$ signal and the unweighted $\Delta\Sigma_{\rm noweight}$ stack.[^raw]
- Additional figures present in the raw archive (not detailed in the provided text excerpt): `Testfigure_lessrbins_single.eps`, `baryon_fig_4panel.eps`, `boost_factor_tests.eps`, `cfhtls_split_field2.eps`, `cmass_combined_ggsignal.eps`, `cmass_versus_boss_mocks_redshift_dsr.eps`, `combined_z_tests.eps`, `compare_all_boss_mocks_2panel.eps`, `compare_all_boss_mocks_dgp_relative.eps`, `covar_matrix_smooth_cut.eps`, `cs82_versus_cfhtls.eps`, and `dndz_BOSSvsCS82.eps`.[^raw]

[^raw]: Leauthaud, Alexie (2017). "Lensing is low: cosmology, galaxy formation or new physics?." 2017MNRAS.467.3024L.
