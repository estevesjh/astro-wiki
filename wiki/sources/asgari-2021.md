---
type: Source
title: "KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics"
description: "Presents flat $\Lambda$CDM cosmic shear constraints from the fourth Kilo-Degree Survey data release (KiDS-1000) using COSEBIs, two-point correlation functions, and band powers, finding $S_8 = 0.759^{+0.024}_{-0.021}$ in $3\sigma$ tension with Planck."
tags: ["weak-lensing", "cosmic-shear", "s8-tension"]
aliases: ["2021A&A...645A.104A", "2007.15633"]
bibcode: "2021A&A...645A.104A"
arxiv: "2007.15633"
doi: "10.48550/arXiv.2007.15633"
year: 2021
first_author: "Asgari, Marika"
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:09:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021A&A...645A.104A"
sources:
  - id: "raw"
    resource: "../../raw/2021A&A...645A.104A"
    title: "KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics"
    author: "human:asgari"
    last_modified: "2021-01-01T00:00:00Z"
---

# Asgari (2021): KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics

## Summary

This paper presents cosmological constraints from a cosmic shear analysis of the fourth data release of the Kilo-Degree Survey (KiDS-1000), which more than doubles the survey area with nine-band optical and near-infrared photometry relative to previous KiDS analyses.[^raw] Galaxies are divided into five tomographic redshift bins selected as a "gold" sample with spectroscopic-redshift representation and re-weighted via an unsupervised machine learning approach for redshift calibration, while multiplicative shear biases are calibrated per tomographic bin using COSMOS-emulated image simulations.[^raw]

The cosmological inference is performed independently using three cosmic shear two-point statistics: Complete Orthogonal Sets of E/B-Integrals (COSEBIs), real-space shear two-point correlation functions ($\xi_\pm$), and angular band power spectra derived from $\xi_\pm$.[^raw] COSEBIs and band powers offer E/B-mode separation (exact for COSEBIs, approximate for band powers), substantial data compression, and compact Fourier-space kernels that avoid small-scale non-linear modelling uncertainties (such as baryonic feedback) and large-scale non-Gaussianity.[^raw] Across all three statistics, the inferred $S_8$ constraints are in excellent agreement, dominated by statistical uncertainties, and reveal a $3\sigma$ tension in $S_8$ ($3.4\sigma$ in $\Sigma_8$) with the *Planck* Legacy cosmic microwave background (CMB) results under a spatially flat $\Lambda$CDM model.[^raw]

## Key Claims & Measurements

- **Fiducial $S_8$ constraint (COSEBIs, PJ-HPD):** $S_8 = \sigma_8 (\Omega_{\rm m}/0.3)^{0.5} = 0.759^{+0.024}_{-0.021}$ using the multivariate posterior maximum with projected credible interval (PJ-HPD).[^raw]
- **Marginal $S_8$ constraint (COSEBIs, M-HPD):** $S_8 = 0.758^{+0.017}_{-0.026}\;(68\%\;{\rm CI})$ using the mode and highest posterior density of the marginal posterior; M-HPD and PJ-HPD credible interval sizes agree to within $5\%$.[^raw]
- **Tension with *Planck* CMB:** The fiducial KiDS-1000 result is in $3\sigma$ tension with *Planck* 2018 in $S_8$, increasing to $3.4\sigma$ in the optimal summary parameter $\Sigma_8$ (corresponding to a 7 in 10,000 chance of a statistical fluctuation under Gaussian assumptions).[^raw]
- **Optimal $\Sigma_8 = \sigma_8 (\Omega_{\rm m}/0.3)^\alpha$ slopes:** Fitting along the $\Omega_{\rm m}$--$\sigma_8$ degeneracy yields best-fit exponents $\alpha = 0.51$ for $\xi_\pm$, $\alpha = 0.54$ for COSEBIs, and $\alpha = 0.58$ for band powers, with nearly identical constraining power on $\Sigma_8$ across all three statistics.[^raw]
- **Precision gains over prior surveys:** Marginal $S_8$ errors are reduced by $54\%$ relative to KiDS-DR3 (Wright et al. 2020b), by $14\%$ relative to DES-Y1 (Troxel et al. 2018a), and by $32\%$ relative to HSC (Hikage et al. 2019).[^raw]
- **Comparison with KiDS-DR3 point estimate:** Although the marginal posterior mode of $S_8$ increased by $0.05$ compared to Wright et al. (2020b), the multivariate maximum posterior agrees within $3 \times 10^{-3}$, showing the shift is driven by posterior shape differences.[^raw]
- **Data compression and goodness of fit:** The COSEBIs and band power data vectors are $66\%$ and $46\%$ smaller than the 2PCFs ($\xi_\pm$) data vector, respectively, with goodness-of-fit $p$-values of $0.16$ (COSEBIs), $0.03$ (2PCFs), and $0.01$ (band powers).[^raw]
- **Internal consistency:** Tomographic data splits pass Bayesian internal consistency tests except for the second tomographic bin, which exhibits higher amplitude than expected for its mean redshift (up to $3\sigma$ tension); excluding this low-redshift bin leaves the cosmological constraints unchanged.[^raw]

## Key Equations & Formalism

- **General linear two-point shear statistic:** All three summary statistics are linear transformations of the observed cosmic shear angular power spectrum $C_{\epsilon\epsilon}(\ell)$:
  $$S_x = \int_0^{\infty}\mathrm{d}\ell\,\ell\, C_{\epsilon\epsilon}(\ell)\,W_x(\ell)$$
  where $W_x(\ell)$ is a filter/weight function depending on the angular multipole $\ell$ and statistic argument $x$.[^raw]
- **Cosmic shear and intrinsic alignment decomposition:**
  $$C_{\epsilon\epsilon}(\ell) = C_{\rm GG}(\ell) + C_{\rm GI}(\ell) + C_{\rm II}(\ell)$$
  summing the pure gravitational lensing (GG), gravitational-intrinsic cross-correlation (GI), and intrinsic-intrinsic (II) angular power spectra.[^raw]
- **Modified Limber approximation for tomographic bins $i, j$:**
  $$C_{\rm XY}^{(ij)}(\ell) = \int_0^{\chi_\mathrm{hor}}\mathrm{d}\chi\:\frac{W_{\rm X}^{(i)}(\chi)W_{\rm Y}^{(j)}(\chi)}{f_{\rm K}^2(\chi)} P_{\rm m} \left(\frac{\ell+1/2}{f_\mathrm{K}(\chi)},\chi\right)$$
  where X, Y $\in \{\mathrm{G}, \mathrm{I}\}$, $\chi$ is radial comoving distance, $f_{\rm K}(\chi)$ is comoving angular diameter distance, $\chi_{\rm hor}$ is the horizon, $W_{\rm X/Y}^{(i)}(\chi)$ are lensing/IA kernels, and $P_{\rm m}(k, \chi)$ is the matter power spectrum.[^raw]
- **Shear two-point correlation functions (2PCFs):**
  $$\xi_\pm(\theta) = \langle\gamma_\mathrm{t} \gamma_\mathrm{t} \rangle (\theta) \pm \langle\gamma_\mathrm{\times} \gamma_\mathrm{\times} \rangle (\theta)$$
  defined from the tangential ($\gamma_\mathrm{t}$) and cross ($\gamma_\times$) shear components at angular separation $\theta$.[^raw]
- **Weighted 2PCF estimator with multiplicative shear calibration:**
  $$\hat\xi^{(ij)}_\pm(\bar{\theta})=\frac{\sum_{ab} w_a w_b \left[\epsilon^{\rm obs}_{{\rm t},a}\epsilon^{\rm obs}_{{\rm t},b} \pm\epsilon^{\rm obs}_{\times,a}\epsilon^{\rm obs}_{\times,b}\right] \Delta^{(ij)}_{ab}(\bar{\theta}) }{\sum_{ab} w_a w_b (1+m_a)(1+m_b) \Delta^{(ij)}_{ab}(\bar{\theta}) }$$
  where $w_a$ are shear precision weights, $\epsilon^{\rm obs}_{{\rm t},\times}$ are observed ellipticities, $m_a$ is the multiplicative bias correction, and $\Delta^{(ij)}_{ab}(\bar{\theta})$ selects galaxy pairs in angular bin $\bar{\theta}$ and tomographic bins $i, j$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_8$ | Lensing amplitude parameter, $\sigma_8 (\Omega_{\rm m}/0.3)^{0.5}$ | dimensionless |
| $\Sigma_8$ | Generalized degeneracy parameter, $\sigma_8 (\Omega_{\rm m}/0.3)^\alpha$ | dimensionless |
| $\Omega_{\rm m}$ | Present-day total matter density parameter | dimensionless |
| $\sigma_8$ | Linear-theory RMS matter fluctuation in $8\,h^{-1}\,{\rm Mpc}$ spheres | dimensionless |
| $C_{\epsilon\epsilon}(\ell)$ | Observed cosmic shear angular power spectrum | dimensionless |
| $\ell$ | Angular Fourier multipole | dimensionless |
| $\chi$ | Radial comoving distance | ${\rm Mpc}$ / $h^{-1}\,{\rm Mpc}$ |
| $f_{\rm K}(\chi)$ | Comoving angular diameter distance | ${\rm Mpc}$ / $h^{-1}\,{\rm Mpc}$ |
| $P_{\rm m}(k,\chi)$ | Non-linear matter power spectrum | $(h^{-1}\,{\rm Mpc})^3$ |
| $\xi_\pm(\theta)$ | Real-space shear two-point correlation functions | dimensionless |
| $\gamma_{\rm t}, \gamma_\times$ | Tangential and cross components of gravitational shear | dimensionless |
| $m_a$ | Multiplicative shear calibration bias for galaxy $a$ | dimensionless |

## Data, Mocks & Tools Used

- [KiDS](../entities/kids.md) — Fourth Data Release (KiDS-1000) nine-band optical and near-infrared shear and photometric catalogue across five tomographic bins.[^raw]
- [COSMOS](../entities/cosmos.md) — Source galaxy morphology basis for image simulations used to calibrate multiplicative shear biases per tomographic bin.[^raw]
- [CosmoSIS](../entities/cosmosis.md) — Likelihood and cosmological parameter inference pipeline.[^raw]
- [ChainConsumer](../entities/chainconsumer.md) — Used for plotting posterior chains and credible intervals.[^raw]

## Entities Mentioned

- [KiDS](../entities/kids.md) — Primary survey dataset (KiDS-1000).
- [KiDS-DR3](../entities/kids-dr3.md) — Previous KiDS data release (KV450 / DR3) used for precision and $S_8$ comparisons.
- [Planck](../entities/planck.md) — Planck 2018 Legacy CMB results compared against KiDS-1000 for $S_8$ tension.
- [DES](../entities/des.md) — Concurrent Stage-III weak lensing survey.
- [DES-Y1](../entities/des-y1.md) — DES Year 1 cosmic shear constraints compared in $S_8$.
- [HSC](../entities/hsc.md) — Hyper Suprime-Cam survey cosmic shear constraints compared in $S_8$.
- [COSMOS](../entities/cosmos.md) — Emulated galaxy population for shear calibration image simulations.
- [CosmoSIS](../entities/cosmosis.md) — Cosmological inference framework.
- [Euclid Mission](../entities/euclid.md) — Forthcoming Stage-IV space weak lensing survey.
- [Vera C. Rubin Observatory](../entities/rubin-lsst.md) — Forthcoming Stage-IV ground-based LSST weak lensing survey.
- [Nancy Grace Roman Space Telescope](../entities/roman.md) — Forthcoming Stage-IV space weak lensing survey (formerly WFIRST).

## Concepts Covered

- [Cosmic Shear](../concepts/cosmic-shear.md) — Primary cosmological probe, comparing COSEBIs, 2PCFs ($\xi_\pm$), and band powers.
- [S8 Tension](../concepts/s8-tension.md) — $3\sigma$ ($S_8$) to $3.4\sigma$ ($\Sigma_8$) discrepancy between KiDS-1000 and *Planck* 2018.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — GI and II terms in $C_{\epsilon\epsilon}(\ell)$ and sensitivity to IA modelling flexibility.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Small-scale matter power spectrum uncertainty mitigated by compact COSEBIs/band power kernels.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Five-bin tomographic redshift distributions calibrated via spectroscopic gold-sample re-weighting.
- [Covariance Estimation](../concepts/covariance-estimation.md) — Mock-validated covariance models and non-Gaussian likelihood sensitivity on large scales for 2PCFs.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Flat $\Lambda$CDM baseline and discussion of cosmological extensions.
- [Bayesian Inference](../concepts/bayesian-inference.md) — Posterior sampling in $S_8$, M-HPD vs. PJ-HPD intervals, and Bayesian internal consistency tests.

## Limitations & Caveats

- **Second tomographic bin tension:** Bayesian internal consistency tests reveal up to $3\sigma$ tension when isolating bin combinations involving the second tomographic bin, which shows a higher lensing amplitude than expected for its mean redshift (though excluding it does not alter cosmological constraints).[^raw]
- **Lower $p$-values for high-$\ell$ statistics:** While COSEBIs achieve a goodness-of-fit $p$-value of $0.16$, 2PCFs ($p = 0.03$) and band powers ($p = 0.01$) show lower $p$-values, potentially indicating minor non-linear/IA modelling limitations or an unlucky noise realisation at higher angular frequencies.[^raw]
- **2PCF scale mixing:** Real-space $\xi_\pm$ have broad Fourier-space kernels that mix E- and B-modes, include ambiguous modes, increase sensitivity to small-scale baryonic feedback, and introduce non-Gaussianity in the likelihood at large angular separations.[^raw]
- **Flat $\Lambda$CDM assumption:** Fiducial constraints assume a spatially flat $\Lambda$CDM cosmology; non-flat or extended models are deferred to companion analyses.[^raw]

## Key Figures

- `cosebis_C.pdf` — Fiducial COSEBIs data vector and best-fit model across tomographic bin combinations.[^raw]
- `bp_C.pdf` — Band power spectra measurements and best-fit model across tomographic bins.[^raw]
- `Integ2PCFS_vs_COSEBIs_vs_BP.pdf` — Comparison of cosmological constraints across 2PCFs ($\xi_\pm$), COSEBIs, and band powers.[^raw]
- `Sig_8_fit_omega_m_sigma_8_bp_blindC.pdf` — Posterior constraints in the $\Omega_{\rm m}$--$\sigma_8$ plane and $\Sigma_8$ degeneracy fit.[^raw]
- `all_S8.pdf` — Summary of $S_8$ constraints across statistics and systematic/modelling variants.[^raw]
- `compare_S8.pdf` — Comparison of KiDS-1000 $S_8$ constraints with external surveys and *Planck*.[^raw]
- `S8_interval_CS_allChains.pdf` — Credible interval comparison (M-HPD vs. PJ-HPD) across analysis chains.[^raw]
- `S8_interval_CS_survey.pdf` — Survey-level $S_8$ credible interval comparison.[^raw]
- `S8_interval_CS_survey2.pdf` — Extended survey-level $S_8$ credible interval comparison.[^raw]
- `S8_covaraince_test.png` — Validation of $S_8$ constraints against covariance matrix variations.[^raw]
- `K1K_zbin2_vs_all_others_joint_chain.pdf` — Joint posterior constraints comparing tomographic bin 2 against all other bins.[^raw]
- `TPDs_zbin2_vs_all_others.pdf` — Translated posterior distributions (TPDs) for internal consistency testing of tomographic bin 2.[^raw]
- `a_ia_deltaz_out_1_deltaz_out_2_deltaz_out_3_deltaz_out_4_deltaz_out_5_compare_blindC.pdf` — Posterior comparison of intrinsic alignment amplitude $A_{\rm IA}$ and tomographic redshift shift nuisance parameters $\Delta z_1$--$\Delta z_5$.[^raw]
- `corr_paper_egretta_En+aPeeE+xiP+xiM_obs_tot_both_thres20.png` — Comparison of COSEBIs ($E_n$), band powers ($P_{\rm EE}$), and 2PCFs ($\xi_\pm$) measurements.[^raw]
- `cterm.pdf` — Modelling and impact of residual constant additive shear bias ($c$-term) on the two-point statistics.[^raw]

[^raw]: Asgari, Marika (2021). "KiDS-1000 cosmology: Cosmic shear constraints and comparison between two point statistics." 2021A&A...645A.104A.
