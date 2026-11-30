---
type: Source
title: "SPT-SZ MCMF: an extension of the SPT-SZ catalogue over the DES region"
description: "Extends the SPT-SZ cluster catalog down to S/N > 4 over the DES Y3 footprint using the MCMF optical and WISE mid-IR confirmation pipeline, yielding 811 clusters at 91% purity and 95% completeness."
tags: ["cluster-cosmology", "sz-clusters", "optical-confirmation"]
aliases: ["2024MNRAS.531.3973K", "2309.09908"]
bibcode: "2024MNRAS.531.3973K"
arxiv: "2309.09908"
doi: "10.1093/mnras/stae1359"
year: 2024
first_author: "Klein, M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2024MNRAS.531.3973K"
sources:
  - id: "raw"
    resource: "../../raw/2024MNRAS.531.3973K"
    title: "SPT-SZ MCMF: an extension of the SPT-SZ catalogue over the DES region"
    author: "human:klein"
    last_modified: "2024-01-01T00:00:00Z"
---

# Klein (2024): SPT-SZ MCMF: an extension of the SPT-SZ catalogue over the DES region

## Summary
This paper presents an extension of the [SPT-SZ](../entities/spt-sz.md) Sunyaev-Zel'dovich Effect (SZE) galaxy cluster catalog down to signal-to-noise ratio $\mathrm{S/N} > 4$ over the [Dark Energy Survey (DES)](../entities/des.md) footprint using the Multi-Component Matched Filter ([MCMF](../entities/mcmf.md)) confirmation algorithm.[^raw] Applying MCMF to 1,395 unmasked SPT-SZ candidates (out of 1,518 total $\mathrm{S/N} > 4$ detections) using [DES Year 3](../entities/des-y3.md) GOLD optical photometry ($g, r, i, z$) and a high-redshift extension incorporating [WISE](../entities/wise.md) (unWISE $w1, w2$) mid-infrared photometry, the authors extract optically derived redshifts, centers, richnesses, and morphological parameters while quantifying catalog purity and completeness.[^raw]

The resulting main catalog contains 811 confirmed clusters above $\mathrm{S/N} = 4$ with 91% purity and 95% completeness relative to the original SZE selection, representing a 50% increase in total cluster count and twice as many systems at $z > 0.8$ compared to the previous SPT-SZ catalog.[^raw] By tuning the MCMF contamination estimator $f_{\mathrm{cont}}$, the authors define cleaner subsamples suited for cosmological inference—such as $\xi > 4.25$ (640 clusters, 96% purity, 96.5% completeness) and $\xi > 4.5, z > 0.25$ (480 clusters, 98% purity, 96% completeness)—and validate their $\xi$ and redshift distributions against extrapolations from the earlier $\xi > 5$ SPT-SZ cosmological analysis.[^raw]

## Key Claims & Measurements
- **Main $\mathrm{S/N} > 4$ catalog:** Out of 1,518 SPT-SZ candidates with $\mathrm{S/N} > 4$ (1,395, or 92%, falling in unmasked DES areas), MCMF confirms 811 clusters at 91% purity (9% contamination) and 95% completeness with respect to the initial SZE selection, increasing total clusters by $\approx 50\%$ and doubling the number of clusters at $z > 0.8$ relative to the previous SPT-SZ sample.[^raw]
- **Cosmology-ready subsamples:** Selecting $\xi > 4.25$ with $f_{\mathrm{cont}} < 0.125$ yields 640 clusters at 96% purity and 96.5% completeness (3.5% cleaning-induced incompleteness), a factor of two larger than the previous SPT-SZ cosmology sample; selecting $\xi > 4.5$ and $z > 0.25$ yields 480 clusters at 98% purity and 96% completeness for combined SPT + DES weak-lensing cosmology.[^raw]
- **False-detection rate and noise amplitude:** The measured cumulative number of false detections $N_{\mathrm{false}}(\xi)$ follows the functional shape expected for Gaussian noise, but with a lower normalization than predicted by previous SPT-SZ source-free image simulations; this offset is explained by a 2.3% overestimate of the noise standard deviation in those simulations (significant at $\xi \le 4.7$, negligible at $\xi > 5$).[^raw]
- **Cluster count and redshift-distribution validation:** Observed cluster number counts $N(\xi > \xi_{\mathrm{min}})$ and the $\xi > 4.25$ redshift distribution agree at the $1\sigma$ level with predictions extrapolated from the previous $\xi > 5$ SPT-SZ cosmological analysis, whereas subtracting simulation-based false-detection estimates produces an unphysical decrease in real systems at low $\xi_{\mathrm{min}}$.[^raw]
- **Combined SPT cluster census:** Combining this SPT-SZ MCMF sample with SPT-ECS and SPTpol 100d brings the total number of confirmed SPT-selected clusters to 1,343.[^raw]

## Key Equations & Formalism
- **MCMF contamination estimator** ($f_{\mathrm{cont}}$), comparing the cumulative richness distribution along random lines-of-sight $f_{\mathrm{rand}}(\lambda, z)$ to that toward SZE candidates $f_{\mathrm{obs}}(\lambda, z)$:
  $$f_{\mathrm{cont}}(\lambda_i,z_i)=\frac{\int_{\lambda_i}^{\infty} f_\mathrm{rand}(\lambda,z_i) d\lambda}{\int_{\lambda_i}^{\infty} f_\mathrm{obs}(\lambda,z_i) d\lambda}$$
  where candidates are assigned the peak with the lowest $f_{\mathrm{cont}}$ and confirmed below a threshold $f_{\mathrm{cont}}^{\mathrm{max}}$.[^raw]
- **Final catalog contamination** for a given threshold $f_{\mathrm{cont}}^{\mathrm{max}}$ and initial SZE candidate contamination $f_{\mathrm{SZE-cont}}$:
  $$f_{\mathrm{cont,cat}} = f_{\mathrm{SZE-cont}} \times f_{\mathrm{cont}}^{\mathrm{max}}$$
  where the threshold $f_{\mathrm{cont}}^{\mathrm{max}}$ sets the fraction of initial SZE contaminants retained in the confirmed catalog.[^raw]
- **Photometric redshift uncertainty scaling** calibrated empirically with spectroscopic redshifts:
  $$\sigma_z = \frac{f(z)}{\sqrt{\lambda}}$$
  where $f(z)$ is an empirically calibrated redshift-dependent scale factor and $\lambda$ is the cluster richness.[^raw]
- **High-redshift optical+mid-IR richness estimator** summing contributions across survey-coverage footprints:
  $$\lambda_{\mathrm{HZ}}(z)=\lambda_{\mathrm{DES+w1}}(z)+\lambda_{\mathrm{DES+w1+w2}}(z)+\lambda_{\mathrm{w1+w2}}(z)+\lambda_{\mathrm{w1}}(z)$$
  where each term applies the standard MCMF richness definition with color weights restricted to the available DES ($i, z$) and WISE ($w1, w2$) bands.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\xi$ | SPT-SZ detection signal-to-noise ratio (S/N) | dimensionless |
| $\xi_{\mathrm{min}}$ | Minimum SPT-SZ S/N threshold for sample selection | dimensionless |
| $\lambda(z)$ | Color- and radially-weighted, background-subtracted optical richness within $R_{500}$ | dimensionless |
| $\lambda_{\mathrm{HZ}}(z)$ | High-redshift richness combining DES ($i, z$) and WISE ($w1, w2$) coverage | dimensionless |
| $f_{\mathrm{cont}}(\lambda_i, z_i)$ | MCMF contamination estimator (random-to-candidate cumulative richness ratio) | dimensionless |
| $f_{\mathrm{cont}}^{\mathrm{max}}$ | Maximum $f_{\mathrm{cont}}$ threshold defining a confirmed cluster sample | dimensionless |
| $f_{\mathrm{SZE-cont}}$ | Initial contamination fraction of the input SZE candidate catalog | dimensionless |
| $f_{\mathrm{rand}}(\lambda, z)$ | Mean richness distribution along random lines-of-sight | dimensionless |
| $f_{\mathrm{obs}}(\lambda, z)$ | Observed richness distribution toward SPT-SZ candidates | dimensionless |
| $R_{500}$ | Cluster aperture radius estimated from S/N-to-mass relation | Mpc ($\Omega_M=0.3$, $H_0=70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) |
| $\sigma_z$ | Cluster photometric redshift uncertainty, $f(z)/\sqrt{\lambda}$ | dimensionless |
| $N_{\mathrm{cand}}$ | Cumulative number of SPT-SZ candidates above a S/N threshold | counts |
| $N_{\mathrm{false}}$ | Cumulative number of false detections above a S/N threshold | counts |

## Data, Mocks & Tools Used
- [SPT-SZ](../entities/spt-sz.md) — 2,500 deg$^2$ SZE survey (95 and 150 GHz maps) providing 1,518 cluster candidates at $\mathrm{S/N} > 4$.[^raw]
- [DES Year 3](../entities/des-y3.md) — DES Y3A2 GOLD $g, r, i, z$ photometric catalog (~5,000 deg$^2$, MOF/SOF photometry) covering 1,395 unmasked SPT-SZ candidates.[^raw]
- [DECam](../entities/decam.md) — Camera on the Blanco telescope used to acquire the DES Y3A2 optical imaging.[^raw]
- [WISE](../entities/wise.md) — unWISE ($w1, w2$) mid-IR catalog matched to DES for high-redshift ($z \gtrsim 1$) cluster confirmation.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter algorithm used for optical/IR confirmation, richness, photo-$z$, and $f_{\mathrm{cont}}$ contamination control.[^raw]

## Entities Mentioned
- [SPT-SZ](../entities/spt-sz.md) — Primary SZE cluster candidate catalog extended down to $\mathrm{S/N} > 4$.
- [Dark Energy Survey (DES)](../entities/des.md) — Optical imaging survey providing the follow-up footprint and photometry.
- [DES Year 3](../entities/des-y3.md) — Specific Y3A2 GOLD catalog release used for MCMF confirmation.
- [MCMF](../entities/mcmf.md) — Cluster confirmation and contamination-control pipeline.
- [WISE](../entities/wise.md) — Mid-IR survey (via unWISE) enabling $z > 1$ cluster confirmation.
- [DECam](../entities/decam.md) — Optical imager behind the DES Y3A2 dataset.
- [COSMOS](../entities/cosmos.md) — Reference field used to illustrate passive galaxy $z-w1$ and $w1-w2$ colors vs. redshift.
- [SPTpol](../entities/sptpol.md) — Related SPT survey (SPTpol-ECS, SPTpol 100d, SPTpol 500d) referenced for context and combined cluster counts.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used previously in targeted follow-up of SPTpol-ECS.
- [Planck](../entities/planck.md) — SZE survey previously followed up with MCMF over DES (MADPSZ).
- [ACT](../entities/act.md) — SZE survey with systematic optical follow-up over DES.
- [ROSAT](../entities/rosat.md) — X-ray survey followed up with MCMF (MARD-Y3, RASS-MCMF).
- [eROSITA](../entities/erosita.md) — X-ray survey (eFEDS) previously analyzed with MCMF.
- [SDSS](../entities/sdss.md), [KiDS](../entities/kids.md), [HSC](../entities/hsc.md), [Pan-STARRS](../entities/pan-starrs.md), [Spitzer](../entities/spitzer.md) — Optical and IR surveys cited for cluster follow-up context.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Defines clean, high-completeness SZE+optical cluster subsamples ($\xi > 4.25$, $\xi > 4.5$) for cosmological number-count and weak-lensing analyses.
- [Cluster Richness](../concepts/cluster-richness.md) — Estimates color- and radially-weighted richness $\lambda(z)$ within $R_{500}$ and its high-$z$ DES+WISE extension $\lambda_{\mathrm{HZ}}(z)$.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combines SZE S/N mass proxies with optical/mid-IR follow-up to control sample purity and completeness.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Models cluster photo-$z$ scatter as $\sigma_z = f(z)/\sqrt{\lambda}$ and extends redshift sensitivity to $z \approx 1.5$ using DES $z - w1$ colors.
- [Projection Effects](../concepts/projection-effects.md) — Uses random lines-of-sight $f_{\mathrm{rand}}(\lambda, z)$ to model chance superpositions and compute $f_{\mathrm{cont}}$.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Uses the SPT-SZ S/N-to-mass scaling relation to set $R_{500}$ apertures across hypothetical redshifts.
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Used as the projected radial weighting profile in MCMF richness estimation.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Target mass-calibration observable for the planned DES weak-lensing cosmological analysis of the $\xi > 4.5$ subsample.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Tracks cleaning-induced incompleteness from $f_{\mathrm{cont}}$ cuts and verifies redshift-independence of the selection.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlies the redshift-dependent richness distributions and predicted cluster number counts.

## Limitations & Caveats
- **DES footprint and masking:** Of 1,518 SPT-SZ candidates at $\mathrm{S/N} > 4$, 1,395 (92%) lie in unmasked DES areas suitable for optical follow-up; the remaining candidates cannot be confirmed with DES.[^raw]
- **Star-galaxy separation cutoff:** Star-galaxy separation is applied only to $i = 22.2\ \mathrm{mag}$ to preserve sensitivity to faint high-redshift cluster galaxies, relying on local background subtraction to absorb residual stellar contamination.[^raw]
- **WISE PSF blending:** The large WISE $w1$ PSF ($\sim 6''$) challenges source separation and deblending in dense cluster cores, mitigated only partially by unWISE crowded-field modeling.[^raw]
- **Random-sample $\xi$-distribution bias:** Using the full candidate $\xi$ distribution for random lines-of-sight initially biases $f_{\mathrm{cont}}$ mildly high, requiring a second iteration using the $\xi$ distribution of rejected ($f_{\mathrm{cont}} > 0.3$) systems.[^raw]
- **Fiducial cosmology:** All aperture and count calculations assume a fixed flat $\Lambda$CDM cosmology ($\Omega_M = 0.3$, $H_0 = 70\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$), and count-prediction comparisons include Poisson errors only (excluding cosmological and scaling-relation parameter uncertainties).[^raw]

## Key Figures
- `Photo-z_Unc_onredshift.pdf` — Photometric redshift uncertainty as a function of cluster redshift.[^raw]
- `SPT-SZ_Nfalse_OptSZn2-2t.pdf`, `SPT-SZ_Nfalse_OptSZn2.pdf`, `SPT-SZ_Nfalse_OptSZn23a.pdf`, `SPT-SZ_Nfalse_OptSZn2n.pdf`, `SPT-SZ_Nfalse_OptSZn2nv2.pdf` — Cumulative number of false detections $N_{\mathrm{false}}$ versus SPT-SZ S/N $\xi$ comparing MCMF measurements, Gaussian noise fits, and simulation predictions.[^raw]
- `SPT-SZ_clust_OptSZn2e.pdf`, `SPT-SZ_clust_OptSZn2enewWOrescale.pdf`, `SPT-SZ_clust_OptSZn2enewWOrescale_wlegend.pdf`, `SPT-SZ_clust_OptSZn2enewWOrescale_wlegendv2.pdf` — Observed cluster number counts versus S/N threshold $\xi_{\mathrm{min}}$ compared to cosmological predictions.[^raw]
- `SPT-SZ_clust_new_zdistwpred.pdf`, `SPT-SZ_clust_new_zdistwpred2.pdf` — Observed redshift distribution of the SPT-SZ MCMF sample compared to model predictions.[^raw]
- `SPT-SZ_completenessvspurity_n2.pdf`, `SPT-SZ_completenessvspurity_zoom.pdf`, `SPT-SZ_completenessvspurity_zoomt2.pdf` — Catalog completeness versus purity curves across S/N and $f_{\mathrm{cont}}$ selections.[^raw]

[^raw]: Klein, M. (2024). "SPT-SZ MCMF: an extension of the SPT-SZ catalogue over the DES region." 2024MNRAS.531.3973K.
