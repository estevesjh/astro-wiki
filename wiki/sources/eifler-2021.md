---
type: Source
title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
description: "Simulates the joint cosmological constraining power of the WFIRST (Roman) High Latitude Survey across weak lensing, galaxy clustering, galaxy clusters, BAO/RSD, and SNIa, finding a combined dark energy FoM > 300 without external datasets."
tags: ["cosmology", "weak-lensing", "multi-probe", "author-selection"]
author_selection: true
aliases: ["2021MNRAS.507.1746E", "2004.05271"]
bibcode: "2021MNRAS.507.1746E"
arxiv: "2004.05271"
doi: "10.48550/arXiv.2004.05271"
year: 2021
first_author: "Eifler, Tim"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:19:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2021MNRAS.507.1746E"
sources:
  - id: "raw"
    resource: "../../raw/2021MNRAS.507.1746E"
    title: "Cosmology with the Roman Space Telescope - multiprobe strategies"
    author: "human:eifler"
    last_modified: "2021-01-01T00:00:00Z"
---

# Eifler (2021): Cosmology with the Roman Space Telescope - multiprobe strategies

## Summary
This paper simulates the cosmological constraining power of the Wide-Field Infrared Survey Telescope (WFIRST, now the Nancy Grace Roman Space Telescope) High Latitude Survey (HLS) on dark energy and modified gravity using a joint multi-probe likelihood framework.[^raw] The 1.6-year HLS Reference survey covers $2000\;\mathrm{deg}^2$ with four-band near-infrared imaging to depth $\sim 26.5$ in Y, J, and H (the High Latitude Imaging Survey, HLIS) alongside slitless grism spectroscopy beyond $z=3$ (the High Latitude Spectroscopic Survey, HLSS).[^raw]

To model correlated large-scale structure probes consistently, the authors construct a joint multi-probe covariance matrix under the Limber approximation across five imaging-based probes—cosmic shear, photometric galaxy clustering, galaxy-galaxy lensing, galaxy cluster number counts, and cluster weak lensing—and sample the cosmological and nuisance parameter space with `emcee`.[^raw] Spectroscopic BAO and redshift-space distortion (RSD) constraints from H$\alpha$+[N$_{\rm II}$] and [O$_{\rm III}$] emission-line galaxies are computed via Fisher matrices and combined a posteriori, while WFIRST Type Ia supernovae (SNIa) enter as an independent prior.[^raw]

Without external datasets, the WFIRST reference survey achieves a cumulative dark energy Figure of Merit (FoM) of $300.11$ when combining all probes, demonstrating substantial gains over individual probes ($9.8$ for cosmic shear, $23.46$ for 3x2pt, $3.86$ for clusters, $8.19$ for RSD+BAO, and $24.62$ for SNIa).[^raw] The study also explores HLSS survey-strategy tradeoffs between area, depth, observation time, and $S/N$ thresholds, finding that wider surveys optimize aggregate low-$z$ constraints while deeper surveys boost high-$z$ constraining power by a factor of $2$–$3$.[^raw]

## Key Claims & Measurements
- **HLS Reference survey footprint and galaxy densities:** Over $2000\;\mathrm{deg}^2$ combining WFIRST NIR photometry with ground-based LSST optical bands ($S/N > 5$ in all LSST bands except $u$, where $50\%$ meet $S/N > 5$), CANDELS-calibrated ETC simulations yield $\bar{n}_{\mathrm{source}} = 51\;\mathrm{galaxies/arcmin^2}$ ($S/N > 18$ in $J+H$, $\sigma_\epsilon < 0.2$, $R > 0.4$) and $\bar{n}_{\mathrm{lens}} = 66\;\mathrm{galaxies/arcmin^2}$ ($S/N > 10$ in all 4 WFIRST bands, $z_{\min} = 0.25$).[^raw]
- **Dark energy Figure of Merit (FoM) progression:** Individual probe FoMs are $9.8$ (cosmic shear), $23.46$ (3x2pt), $3.86$ (clusters), $8.19$ (RSD+BAO), and $24.62$ (SNIa); cumulatively combining them yields $9.8 \to 23.46 \to 31.56 \to 89.54 \to 300.11$ without external datasets.[^raw]
- **Photometric redshift scenarios:** Two Gaussian photo-$z$ scatter levels are modeled across 10 equal-number tomographic bins for both lens and source samples: $\sigma_z = 0.01$ (optimistic) and $\sigma_z = 0.05$ (pessimistic).[^raw]
- **Scale cuts and binning:** All two-point functions use 25 logarithmic $l$-bins across $l \in [30, 15000]$, with cosmic shear cut at $l_{\max} = 4000$ (20 bins, 55 tomographic pairs), clustering and galaxy-galaxy lensing cut at $R_{\min} = 2\pi / k_{\max} = 21\;\mathrm{Mpc}/h$, clusters binned in 4 redshift bins ($z \in [0.4, 1.2]$) and 4 richness bins ($\lambda \in [40, 220]$), and cluster weak lensing evaluated over $4000 < l < 15000$ (5 bins, 1-halo regime).[^raw]
- **Spectroscopic HLSS trade space:** At fixed $0.6\;\mathrm{yr}$ HLSS time, a $2\times$ wider / $0.5\times$ deeper survey outperforms a $0.5\times$ wider / $2\times$ deeper survey on aggregate constraints ($0.3\%$ vs. $0.4\%$ on BAO scale $s$, and $0.7\%$ vs. $1.1\%$ on $f\sigma_8$), whereas the deeper survey improves high-$z$ constraints by a factor of $2$–$3$.[^raw]
- **Extended HLSS and $S/N$ sensitivity:** Lowering the spectroscopic detection threshold from $S/N = 6.5$ to $5$ (and $5$ to $3.5$) improves high-$z$ constraints by a factor of $\sim 2$ per step; an extended 2-year HLSS at half depth covers $13,559\;\mathrm{deg}^2$.[^raw]

## Key Equations & Formalism
- **Lens and source galaxy number densities:**
  $$\bar{n}_{\mathrm{source}} = \frac{N_{\mathrm{source}}}{\Omega_{\mathrm{s}}} = 51\;\mathrm{galaxies/arcmin^2}, \qquad \bar{n}_{\mathrm{lens}} = \frac{N_{\mathrm{lens}}}{\Omega_{\mathrm{s}}} = 66\;\mathrm{galaxies/arcmin^2}$$
  where $N_{\mathrm{source}}$ and $N_{\mathrm{lens}}$ are the total source and lens galaxy counts across the WFIRST survey area $\Omega_{\mathrm{s}} = 2000\;\mathrm{deg}^2$.[^raw]

- **Multi-probe Bayesian posterior:**
  $$P(\boldsymbol{p}_{\mathrm{co}}, \boldsymbol{p}_{\mathrm{nu}} \mid \boldsymbol{D}) \propto P_{\mathrm{prior}}(\boldsymbol{p}_{\mathrm{co}}, \boldsymbol{p}_{\mathrm{nu}})_{\mathrm{SNIa}} \; \mathcal{L}(\boldsymbol{D} \mid \boldsymbol{p}_{\mathrm{co}}, \boldsymbol{p}_{\mathrm{nu}})_{\mathrm{HLS}}$$
  where $\boldsymbol{p}_{\mathrm{co}}$ and $\boldsymbol{p}_{\mathrm{nu}}$ are the cosmological and nuisance parameters, $\boldsymbol{D}$ is the multi-probe HLS data vector, and $P_{\mathrm{prior}}$ encodes the WFIRST SNIa forecast prior.[^raw]

- **Spectroscopic BAO and RSD Fisher matrix:**
  $$F_{ij} = \int_{k_{\rm min}}^{k_{\rm max}} \frac{\partial\ln P_g(\mathbf{k})}{\partial p_i} \frac{\partial\ln P_g(\mathbf{k})}{\partial p_j}\, V_{\rm eff}(\mathbf{k})\, \frac{{\rm d}^3 \mathbf{k}}{2\, (2\pi)^3}, \qquad V_{\rm eff}(k,\mu) = \left[ \frac{n P_g(k,\mu)}{n P_g(k,\mu)+1} \right]^2 V_{\rm survey}$$
  where $P_g(\mathbf{k})$ is the redshift-space galaxy power spectrum, $n$ is the spatially constant galaxy number density, and $V_{\rm survey}$ is the survey volume.[^raw]

- **Observed galaxy power spectrum for RSD/BAO forecasts:**
  $$P_{g}(k^{\rm ref}_{\perp},k^{\rm ref}_{\parallel}) = b^2 \left( 1+\beta\, \mu^2 \right)^2 \left[ \frac{G(z)}{G(z=0)}\right]^2 \, P_m(k, z=0)\, e^{-k^2\mu^2\sigma_{r,z}^2} + P_{\rm shot}$$
  where $b$ is the linear ELG bias ($b_{\mathrm{ELG}}(z)D(z) = 0.84$), $\beta$ is the Kaiser RSD parameter, $\mu$ is the cosine of the angle to the line of sight, $G(z)$ is the growth factor, $\sigma_{r,z} = \sigma_{r,v}(1+z)/H(z)$ with $\sigma_{r,v} = 0.001$ models grism redshift uncertainty, and $P_{\rm shot} = n^{-1}$ is the shot noise.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{s}}$ | WFIRST HLS survey area | $\mathrm{deg}^2$ ($2000\;\mathrm{deg}^2$ baseline) |
| $\bar{n}_{\mathrm{source}}, \bar{n}_{\mathrm{lens}}$ | Angular number density of source and lens galaxies | $\mathrm{galaxies/arcmin^2}$ |
| $\sigma_\epsilon$ | Intrinsic galaxy ellipticity dispersion | dimensionless ($< 0.2$ cut) |
| $R$ | Weak lensing galaxy resolution factor | dimensionless ($> 0.4$ cut) |
| $\sigma_z$ | Gaussian photometric redshift scatter | dimensionless ($0.01$ opt. / $0.05$ pess.) |
| $l$ | Angular Fourier multipole | dimensionless ($30 \le l \le 15000$) |
| $R_{\min}$ | Minimum comoving transverse scale cut | $\mathrm{Mpc}/h$ ($21\;\mathrm{Mpc}/h$) |
| $\lambda$ | Optical galaxy cluster richness | dimensionless ($40 \le \lambda \le 220$) |
| $P_g(k, \mu)$ | 3D spectroscopic galaxy power spectrum | $(\mathrm{Mpc}/h)^3$ |
| $s$ | Isotropic BAO distance-scale parameter | dimensionless |
| $f\sigma_8$ | Growth-rate amplitude parameter | dimensionless |
| $\sigma_{r,v}$ | Grism spectroscopic redshift velocity uncertainty | dimensionless ($0.001$ fiducial) |

## Data, Mocks & Tools Used
- **WFIRST Exposure Time Calculator (ETC v0.13)** (`entities/wfirst-etc`, candidate) — Used to compute survey depth, area, and weak-lensing source catalogs from input galaxy detections.[^raw]
- **CANDELS** (`entities/candels`, candidate) — Deep NIR galaxy catalog used as the input population for WFIRST HLS source and lens redshift distributions.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Assumed to provide optical ground-based photometry ($S/N > 5$ cuts in non-$u$ bands) complementing WFIRST NIR bands.[^raw]
- [emcee](../entities/emcee.md) — Affine-invariant MCMC ensemble sampler used for joint cosmological and nuisance parameter inference.[^raw]

## Entities Mentioned
- **Wide-Field Infrared Survey Telescope (WFIRST / Roman)** (`entities/roman-wfirst`, candidate) — Primary space mission modeled in this multi-probe HLS forecast.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage 4 ground-based optical survey providing complementary photometry.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Stage 3 photometric survey providing context and cluster cosmology methodology references.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Reference flat $\Lambda$CDM cosmology (Planck 2015 baseline model 2.6) and early-Universe benchmark.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — CMB experiment referenced in the context of high- vs. low-redshift tensions.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Predecessor space observatory to WFIRST.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced via BOSS spectroscopic survey context.[^raw]
- [DESI](../entities/desi.md) — Stage 4 spectroscopic survey providing the ELG linear bias model $b_{\mathrm{ELG}}(z)D(z) = 0.84$.[^raw]
- [Euclid](../entities/euclid.md) — Stage 4 space-based cosmology mission preceding/complementing WFIRST.[^raw]
- [KiDS](../entities/kids.md), [HSC](../entities/hsc.md), [ACT](../entities/act.md), [PFS](../entities/pfs.md), **SPHEREx** (`entities/spherex`, candidate), [4MOST](../entities/4most.md), [Simons Observatory](../entities/simons-observatory.md), [CMB-S4](../entities/cmb-s4.md), [Spitzer](../entities/spitzer.md), [JWST](../entities/jwst.md) — Contemporary and upcoming missions referenced in the survey landscape.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Included via 1-point cluster number counts ($0.4 < z < 1.2$, $40 < \lambda < 220$) combined with cluster weak lensing.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Calibrated internally using 1-halo cluster weak lensing ($4000 < l < 15000$), with redshift-dependent scatter parameterization.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Used to bin galaxy clusters into four $\lambda$ intervals between $40$ and $220$.[^raw]
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Modeled in Fourier space as the cluster-source weak lensing power spectrum to calibrate cluster masses.[^raw]
- [Halo Model](../concepts/halo-model.md) — Underpins the 1-halo cluster lensing regime and discussion of HOD extensions for small-scale galaxy bias.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Highlighted as an important future extension for cluster cosmology and external dataset synergies.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Motivated as emerging low- vs. high-redshift $\Lambda$CDM tension driving Stage 4 multi-probe strategies.[^raw]
- **3x2pt Analysis** (`concepts/3x2pt-analysis`, candidate) — Joint analysis of cosmic shear, galaxy-galaxy lensing, and photometric galaxy clustering (FoM $= 23.46$).[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Modeled via 3D spectroscopic $P(k,\mu)$ Fisher forecasts for distance scale $s$.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Modeled via 3D spectroscopic $P(k,\mu)$ Fisher forecasts for growth rate $f\sigma_8$.[^raw]

## Limitations & Caveats
- **Independent spectroscopic and SNIa treatment:** Spectroscopic clustering (BAO+RSD) is forecasted via Fisher matrices and combined a posteriori rather than inside a unified 2D+3D joint covariance matrix, and SNIa enter as an independent prior neglecting potential lensing magnification in overdense regions.[^raw]
- **Omitted lensing systematics:** Baryonic feedback and intrinsic galaxy alignments are deferred to future work (including the companion WFIRST+LSST 3x2pt study), rather than marginalized in this forecast.[^raw]
- **Conservative scale cuts and linear bias:** Photometric clustering and galaxy-galaxy lensing exclude scales below $R_{\min} = 21\;\mathrm{Mpc}/h$ due to nonlinear galaxy bias uncertainties; spectroscopic forecasts assume linear ELG bias and perfect BAO reconstruction ($k_* = \infty$) for RSD.[^raw]
- **Limitations of the FoM metric:** Compressing multi-dimensional posteriors into a single dark energy FoM is sensitive to scale cuts, binning, priors, and covariance modeling choices.[^raw]

## Key Figures
- `WFIRST_timeline.pdf` — Example 5-year WFIRST survey timeline showing SN, microlensing, HLIS, HLSS, and guest observer allocations from the 2015 SDT report.[^raw]
- `cov_explanation.pdf` — Visualization of the multi-probe HLIS covariance matrix under the Limber approximation, highlighting auto- and cross-probe blocks across cosmic shear, galaxy-galaxy lensing, clustering, cluster counts, and cluster weak lensing.[^raw]
- `dndzda.pdf` — Spectroscopic galaxy redshift distributions across survey depths and $S/N$ cutoffs.[^raw]
- `grs_default_all_sn_ha_oiii_combined_bao_s.pdf` — Combined H$\alpha$+[N$_{\rm II}$] and [O$_{\rm III}$] fractional error on BAO scale $s$ for the default 0.6-year HLSS across $S/N$ cutoffs.[^raw]
- `grs_default_all_sn_ha_oiii_combined_rsd.pdf` — Combined H$\alpha$+[N$_{\rm II}$] and [O$_{\rm III}$] fractional error on $f\sigma_8$ for the default 0.6-year HLSS across $S/N$ cutoffs.[^raw]
- `grs_all_depth_5_ha_oiii_combined_bao_s.pdf` — Combined BAO scale $s$ fractional error comparing survey depth/area tradeoffs at $S/N = 5$ for the 0.6-year HLSS.[^raw]
- `grs_all_depth_5_ha_oiii_combined_rsd.pdf` — Combined $f\sigma_8$ fractional error comparing survey depth/area tradeoffs at $S/N = 5$ for the 0.6-year HLSS.[^raw]
- `grs_2p0_years_double_all_sn_ha_oiii_combined_bao_s.pdf` — Combined BAO scale $s$ fractional error for the extended 2-year, half-depth ($13,559\;\mathrm{deg}^2$) HLSS across $S/N$ cutoffs.[^raw]
- `grs_2p0_years_double_all_sn_ha_oiii_combined_rsd.pdf` — Combined $f\sigma_8$ fractional error for the extended 2-year, half-depth ($13,559\;\mathrm{deg}^2$) HLSS across $S/N$ cutoffs.[^raw]
- `plot_3x2_photosys_opti_vs_pessi_v2.pdf` — Comparison of 3x2pt cosmological constraints under optimistic vs. pessimistic photometric redshift systematics.[^raw]
- `plot_3x2_shearsys_opti_vs_pessi_v2.pdf` — Comparison of 3x2pt cosmological constraints under optimistic vs. pessimistic shear calibration systematics.[^raw]
- `plot_3x2_sys_opti_vs_pessi_v2.pdf` — Combined optimistic vs. pessimistic systematics comparison for 3x2pt dark energy constraints.[^raw]
- `plot_3x2_sys_opti_vs_pessi_v2_om_s8.pdf` — Optimistic vs. pessimistic 3x2pt constraints in the $\Omega_m$–$\sigma_8$ plane.[^raw]
- `plot_3x2_sys_MG_opti_vs_pessi_v2_mu_Sigma.pdf` — Optimistic vs. pessimistic 3x2pt modified gravity constraints in the $\mu$–$\Sigma$ parameter plane.[^raw]
- `plot_GRS1_v2.pdf` — Galaxy redshift survey (GRS) forecast summary plot.[^raw]

[^raw]: Eifler, Tim (2021). "Cosmology with the Roman Space Telescope - multiprobe strategies." 2021MNRAS.507.1746E.
