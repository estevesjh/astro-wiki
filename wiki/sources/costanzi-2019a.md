---
type: Source
title: "Methods for cluster cosmology and application to the SDSS in preparation for DES Year 1 release"
description: "First blind cluster cosmology analysis combining SDSS DR8 redMaPPer cluster abundances and stacked weak-lensing masses to constrain S_8 and the richness-mass relation in preparation for DES Year 1."
tags: ["cluster-cosmology", "weak-lensing", "mass-richness-relation", "author-selection"]
author_selection: true
aliases: ["Costanzi2019b", "2019MNRAS.488.4779C", "1810.09456"]
bibcode: "2019MNRAS.488.4779C"
arxiv: "1810.09456"
doi: "10.48550/arXiv.1810.09456"
year: 2019
first_author: "Costanzi, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:17:54Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019MNRAS.488.4779C"
sources:
  - id: "raw"
    resource: "../../raw/2019MNRAS.488.4779C"
    title: "Methods for cluster cosmology and application to the SDSS in preparation for DES Year 1 release"
    author: "human:costanzi"
    last_modified: "2019-01-01T00:00:00Z"
---

# Costanzi (2019): Methods for cluster cosmology and application to the SDSS in preparation for DES Year 1 release

## Summary

Costanzi et al. (2019) present the first blind cosmological analysis of galaxy cluster abundances, jointly fitting cosmological parameters and the richness–mass scaling relation using [redMaPPer cluster finder](../entities/redmapper.md) clusters in [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 alongside stacked weak-lensing mass estimates.[^raw] Developed as the methodological foundation for the [DES Year 1](../entities/des-y1.md) cluster cosmology analysis, the pipeline was validated on synthetic catalogs and kept strictly blinded in cosmological parameters until all validation tests passed, with no post-unblinding modifications.[^raw]

The forward-modeling likelihood combines cluster number counts across five richness bins ($\lambda^{\rm ob} \geq 20$) in $z \in [0.1, 0.3]$ with bin-averaged weak-lensing mass estimates derived from SDSS shear measurements, explicitly accounting for the cosmological dependence of the recovered lensing masses.[^raw] The theoretical model integrates the Tinker et al. (2008) halo mass function and Tinker et al. (2010) halo bias, a log-normal intrinsic richness–mass relation, the Costanzi et al. (2019a) line-of-sight projection kernel $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$, full Poisson plus sample-variance count covariance, and observational systematics including cluster miscentering and photometric redshift uncertainties.[^raw]

Assuming a flat $\Lambda$CDM cosmology with massive neutrinos, the SDSS cluster data yield $S_8 \equiv \sigma_8 (\Omega_m / 0.3)^{0.5} = 0.79^{+0.05}_{-0.04}$, consistent with [Planck Collaboration / CMB](../entities/planck.md), [DES Year 1](../entities/des-y1.md) $3\times 2$pt, KiDS, and multi-wavelength cluster studies.[^raw] The authors demonstrate that uncertainty in the intrinsic scatter of the richness–mass relation degrades the $S_8$ posterior at a level comparable to weak-lensing mass-calibration uncertainty, highlighting the importance of future multi-wavelength scatter measurements.[^raw]

## Key Claims & Measurements

- **Cluster and shear sample:** The cosmological sample comprises $6,964$ [redMaPPer cluster finder](../entities/redmapper.md) v5.10 clusters with $\lambda^{\rm ob} \geq 20$ and $z \in [0.1, 0.3]$ ($\sigma_z / (1+z) \lesssim 0.01$) over $\sim 10,000\ \deg^2$ of SDSS DR8 BOSS imaging, paired with weak-lensing mass estimates from $39$ million source galaxies ($1.2\ \mathrm{gal/arcmin^2}$) over $\approx 9,000\ \deg^2$ achieving $7.7\%$ total mass-calibration precision.[^raw]
- **Observed counts and mean weak-lensing masses ($\Omega_m = 0.30$):** Across the five richness bins $[20, 27.9)$, $[27.9, 37.6)$, $[37.6, 50.3)$, $[50.3, 69.3)$, and $[69.3, 140)$, observed counts (and miscentering-corrected counts) are $3604\,(3711) \pm 100$, $1740\,(1788) \pm 61$, $942\,(978) \pm 41$, $461\,(476) \pm 27$, and $217\,(223) \pm 18$, with corresponding mean masses $\log(\bar{M}^{\rm WL}_{200,m} / [M_\odot/h]) = 14.111 \pm 0.024 \pm 0.026$, $14.263 \pm 0.030 \pm 0.024$, $14.380 \pm 0.033 \pm 0.026$, $14.609 \pm 0.036 \pm 0.028$, and $14.928 \pm 0.029 \pm 0.036$ (statistical then systematic errors).[^raw]
- **Systematics updates:** The weak-lensing masses incorporate an updated $3\% \pm 3\%$ multiplicative shear bias correction for unrecognized blends and revised X-ray centering priors from [Chandra X-ray Observatory](../entities/chandra.md) and [Swift](../entities/swift.md) showing a correctly centered fraction $f = 0.715 \pm 0.06$ and miscentered offset width $\tau = (0.29 \pm 0.04) R_\lambda$, yielding abundance miscentering corrections $\gamma^{\rm Misc} \approx 1.028\text{–}1.039$ ($\approx 1.3\%$ uncertainty).[^raw]
- **Baseline flat $\Lambda$CDM constraint:** With modest $H_0$ and BBN priors, SDSS clusters constrain $S_8 \equiv \sigma_8 (\Omega_m / 0.3)^{0.5} = 0.79^{+0.05}_{-0.04}$, robust to richness–mass parametrization choices and projection-effect calibration systematics.[^raw]
- **Joint external-data constraints:** Combining SDSS clusters with BAO and BBN yields $\Omega_m = 0.32 \pm 0.04$, $\sigma_8 = 0.78 \pm 0.06$, and a CMB-independent Hubble parameter $h = 0.66 \pm 0.02$; further adding [Planck Collaboration / CMB](../entities/planck.md) DR15 improves precision on $S_8$, $h$, and the mass slope $\alpha$ by a factor of $2$ and on $\log M_1$ by a factor of $4.5$, while leaving $\sum m_\nu$ nearly unchanged.[^raw]
- **Richness–mass comparison:** Posteriors on the richness–mass relation agree with Murata et al. (2018) across higher richness bins, but reject their claim of $\approx 10\%$ of $\lambda \in [20, 27.9)$ clusters having $M \leq 10^{13}\ h^{-1} M_\odot$, finding instead $M \gtrsim 2 \times 10^{13}\ h^{-1} M_\odot$ consistent with central-galaxy stellar masses.[^raw]

## Key Equations & Formalism

- **Expected cluster number counts:**
  $$\bar{N}_{i,k} = \Omega_{\rm sky} \int_{z_k^{\rm min}}^{z_k^{\rm max}} dz \, \frac{dV}{dz\,d\Omega}(z) \int_0^\infty dM \, \frac{dn(M, z)}{dM} \, \langle P(\lambda_i \mid M, z) \rangle$$
  where $\Omega_{\rm sky}$ is the survey solid angle, $dV/(dz\,d\Omega)$ is the comoving volume element, $dn/dM$ is the Tinker et al. (2008) halo mass function, and $\langle P(\lambda_i \mid M, z) \rangle$ convolves the intrinsic relation $P(\lambda^{\rm tr} \mid M, z)$ with the projection kernel $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$.[^raw]

- **Intrinsic log-normal richness–mass relation:**
  $$\langle \ln \lambda^{\rm tr} \mid M, z \rangle = \ln \lambda_0 + \alpha \ln\left( \frac{M}{M_0} \right) + \beta \ln\left( \frac{1+z}{1+z_0} \right)$$
  where $M_0 = 3 \times 10^{14}\ h^{-1} M_\odot$ and $z_0 = 0.2$ are pivot scales, $\lambda_0$ is the normalization, $\alpha$ is the mass slope, $\beta$ is the redshift evolution slope, and $\sigma_{\ln \lambda \mid M}$ is the log-normal intrinsic scatter.[^raw]

- **Number-count covariance and Gaussian likelihood:**
  $$C_{(ik),(jl)} = \bar{N}_{ik} \delta_{ij} \delta_{kl} + S_{(ik),(jl)}, \qquad S_{(ik),(jl)} = \int dz \, \frac{dV}{dz} \, \bar{n}_{ik}(z) \, \bar{n}_{jl}(z) \, \bar{b}_{ik}(z) \, \bar{b}_{jl}(z) \, \sigma_V^2(z)$$
  where $S_{(ik),(jl)}$ captures sample variance via the effective halo bias $\bar{b}_{ik}(z)$ and survey-window matter variance $\sigma_V^2(z)$, entering $\ln \mathcal{L}_{\rm NC} = -\frac{1}{2}(\mathbf{N} - \bar{\mathbf{N}})^T \mathbf{C}^{-1} (\mathbf{N} - \bar{\mathbf{N}}) - \frac{1}{2}\ln|\det \mathbf{C}|$.[^raw]

- **Stacked weak-lensing excess surface mass density:**
  $$\Delta\Sigma(R) \equiv \bar{\Sigma}(<R) - \Sigma(R) = \Sigma_{\rm crit}\, \gamma_t(R), \qquad \Delta\Sigma_{\rm cluster}(R) = (1 - f_{\rm misc}) \Delta\Sigma_{\rm cent}(R) + f_{\rm misc} \Delta\Sigma_{\rm misc}(R) + \Delta\Sigma_{\rm 2h}(R)$$
  where $\Sigma_{\rm crit}$ is the critical surface mass density, $\gamma_t(R)$ is the tangential shear, $f_{\rm misc}$ is the miscentered fraction, and $\Delta\Sigma_{\rm cent}$, $\Delta\Sigma_{\rm misc}$, and $\Delta\Sigma_{\rm 2h}$ represent centered NFW, miscentered, and 2-halo terms.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$, $\lambda^{\rm ob}$ | Observed optical cluster richness | dimensionless ($\geq 20$) |
| $\lambda^{\rm tr}$ | True intrinsic cluster richness | dimensionless |
| $M_{200,m}$ | Halo mass within $200\times$ mean matter density | $M_\odot / h$ |
| $R_\lambda$ | redMaPPer cluster richness radius | $h^{-1}\ \mathrm{Mpc}$ |
| $S_8$ | Clustering amplitude $\sigma_8(\Omega_m / 0.3)^{0.5}$ | dimensionless |
| $\sigma_{\ln \lambda \mid M}$ | Intrinsic log-normal scatter in richness at fixed mass | dimensionless |
| $\Delta\Sigma(R)$ | Excess surface mass density | $M_\odot / \mathrm{pc}^2$ (comoving) |
| $\gamma^{\rm Misc}$ | Miscentering correction factor $N^{\rm cent}/N^{\rm miscent}$ | dimensionless |
| $f_{\rm misc}$ | Fraction of miscentered clusters | dimensionless ($1 - 0.715$) |
| $\tau$ | Width of 2D Gaussian miscentering offset distribution | units of $R_\lambda$ |
| $\bar{N}_{i,k}$ | Expected cluster counts in richness bin $i$ and redshift bin $k$ | dimensionless |
| $C_{(ik),(jl)}$ | Number-count covariance matrix (Poisson + sample variance) | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 BOSS footprint ($\sim 10,000\ \deg^2$ for clusters, $\approx 9,000\ \deg^2$ for shapes) providing the primary cluster and weak-lensing shear catalogs.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — v5.10 photometric cluster catalog ($6,964$ clusters with $\lambda \geq 20$, $z \in [0.1, 0.3]$).[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) and [Swift](../entities/swift.md) — X-ray imaging subsamples used to calibrate the redMaPPer centered fraction and miscentering offset distribution.[^raw]
- **ZEBRA** (`entities/zebra`, candidate) — Photometric redshift estimator for the SDSS weak-lensing source catalog.[^raw]
- **Aemulus** (`entities/aemulus`, candidate) — Simulation suite acknowledged for numerical simulation data products.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational survey for cluster counts and weak-lensing mass calibration.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Cluster selection and richness estimation algorithm.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) and [DES Year 1](../entities/des-y1.md) — Target survey for which the pipeline was developed and benchmarked ($3\times 2$pt comparison).[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — CMB anisotropy constraints (DR15 and Planck 2018) compared and combined with SDSS clusters.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray data used for miscentering calibration.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Millimeter-wave cluster cosmology benchmark.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) and [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Forthcoming wide-area cluster surveys motivated in the introduction.[^raw]
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) and [Euclid](../entities/euclid.md) — Ongoing/forthcoming lensing and cluster surveys noted in the introduction.[^raw]

## Concepts Covered

- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — End-to-end blind Bayesian likelihood combining number counts and stacked weak-lensing masses.[^raw]
- [Optical richness estimator (lambda)](../concepts/cluster-richness.md) — Probabilistic red-sequence richness $\lambda$ used as the primary mass proxy.[^raw]
- [Stacked cluster weak lensing excess surface mass density (DeltaSigma)](../concepts/weak-lensing-deltasigma.md) — Bin-averaged NFW mass calibration incorporating shear, photo-$z$, triaxiality, and blend-bias systematics.[^raw]
- [Mass-observable / richness-mass scaling relation P(lambda|M,z)](../concepts/mass-richness-relation.md) — Log-normal intrinsic scaling relation and the impact of $\sigma_{\ln \lambda \mid M}$ on $S_8$ constraints.[^raw]
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — Forward-modeled via the $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ projection kernel.[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — X-ray-calibrated miscentering fraction and radial offset corrections to both lensing masses and number counts.[^raw]
- [Halo mass function dn/dM](../concepts/halo-mass-function.md) — Tinker et al. (2008) mass function evaluated at $M_{200,m}$.[^raw]
- [1-halo + 2-halo + halo-matter correlation model](../concepts/halo-model.md) — Sample-variance covariance and 2-halo lensing profile modeling.[^raw]
- [S_8 / sigma_8 cosmological tension across probes](../concepts/s8-tension.md) — Consistency check of $S_8 = 0.79^{+0.05}_{-0.04}$ against CMB and cosmic-shear probes.[^raw]
- [Optical cluster selection bias (b_sel / DeltaSigma boost)](../concepts/optical-selection-bias.md) — Selection effects and scatter–cosmology degeneracy in optical cluster samples.[^raw]
- [Cluster finder percolation / masking and blending](../concepts/percolation.md) — Probabilistic galaxy assignment across overlapping clusters and shear blend-bias correction.[^raw]

## Limitations & Caveats

- **Richness-scatter degeneracy:** Uncertainty in the intrinsic scatter $\sigma_{\ln \lambda \mid M}$ of the richness–mass relation degrades the $S_8$ constraint at a level comparable to the $7.7\%$ weak-lensing mass-calibration uncertainty.[^raw]
- **Limited redshift lever arm:** The narrow volume-limited redshift range $z \in [0.1, 0.3]$ limits sensitivity to dark energy evolution and $\sum m_\nu$, even under optimistic $1\%$ mass-calibration priors.[^raw]
- **Blended-source shear bias:** Unrecognized galaxy blends in SDSS imaging required an additional $3\% \pm 3\%$ multiplicative shear bias correction that increases the recovered weak-lensing masses and systematic error budget.[^raw]
- **Unmodeled richness-bin mass-scatter dependence:** Weak-lensing mass estimates in individual richness bins retain a weak dependence on assumed mass scatter, $\log \langle M \mid \lambda, \sigma \rangle = \log M + 0.06\,\sigma_{\ln M \mid \lambda}^2$, treated via a $0.007 \pm 0.007$ systematic correction.[^raw]

## Key Figures

- `NC_5lbin_1zbin_v6.png` — Observed vs. best-fit forward-modeled cluster number counts (left) and mean weak-lensing masses (right) across the five richness bins in $z \in [0.1, 0.3]$, with residuals in the lower panels.[^raw]
- `Plo_ltr_z02_v2.pdf` — Projection kernel $P(\lambda^{\rm ob} \mid \lambda^{\rm tr})$ at $z = 0.2$, illustrating asymmetric upward richness boosts from line-of-sight projections.[^raw]
- `P_m_delta_lob_band.pdf` — Posterior halo mass distributions $P(M \mid \lambda^{\rm ob})$ across observed richness bins, showing the low-mass tail induced by projection effects.[^raw]
- `single_probe_comparison_v3.pdf` — $68\%$ and $95\%$ confidence contours in the $(S_8, \Omega_m, h)$ plane comparing SDSS clusters, BAO, and Planck DR15/2018.[^raw]
- `combined_probe_comparison_v3.pdf` — $68\%$ and $95\%$ confidence contours for SDSS clusters + BAO and SDSS clusters + BAO + Planck DR15 compared against Planck alone.[^raw]
- `S8_vs_sigintr.pdf`, `S8_vs_sigintr_w_sigprior.pdf`, `S8s_comparison_v3.pdf`, `M_l_rel_SDSS161.pdf`, `lob_M_relations_v6.pdf`, `SDSSMock_test.pdf`, `SDSS_ref_model.pdf`, `chisq_test.pdf`, `sigMock_vs_Theo_v4.pdf`, `skewnorm_approx.pdf` — Additional figure files in the raw LaTeX archive corresponding to the paper's scatter–$S_8$ degeneracy, richness–mass relation, mock validation, and model-comparison plots.[^raw]

[^raw]: Costanzi, M. (2019). "Methods for cluster cosmology and application to the SDSS in preparation for DES Year 1 release." 2019MNRAS.488.4779C.
