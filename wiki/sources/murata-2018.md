---
type: Source
title: "Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters"
description: "Forward-models the optical mass-richness distribution P(ln lambda | M) for 8,312 SDSS redMaPPer clusters using an N-body halo emulator and joint abundance plus stacked weak-lensing measurements under a Planck cosmology."
tags: ["cluster-cosmology", "mass-richness-relation", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2018ApJ...854..120M", "1707.01907"]
bibcode: "2018ApJ...854..120M"
arxiv: "1707.01907"
doi: "10.3847/1538-4357/aaaab8"
year: 2018
first_author: "Murata, Ryoma"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:58Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...854..120M"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...854..120M"
    title: "Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters"
    author: "human:murata"
    last_modified: "2018-01-01T00:00:00Z"
---

# Murata (2018): Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters

## Summary
This paper constrains the optical mass-richness scaling relation for galaxy clusters in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 [redMaPPer cluster finder](../entities/redmapper.md) v6.3 catalog within a fixed [Planck Collaboration / CMB](../entities/planck.md) cosmological model.[^raw] Unlike previous backward-modeling studies that parameterize $P(\ln M|\lambda)$, the authors develop a forward-modeling framework that parameterizes the log-normal probability distribution of optical richness given halo mass, $P(\ln \lambda|M)$, and convolves it with theoretical halo mass functions and lensing profiles.[^raw]

To predict cluster abundances and stacked weak-lensing profiles across the 1-halo, transition, and 2-halo regimes without relying on analytical NFW mass-concentration approximations, the authors employ a simulation-calibrated halo emulator built from high-resolution $N$-body simulations.[^raw] Statistical covariances across the $\Omega_{\mathrm{tot}} = 10,401\ \mathrm{deg}^2$ survey footprint are estimated using 108 full-sky ray-tracing mock catalogs of redMaPPer clusters and source galaxies.[^raw]

Applying the method to 8,312 clusters ($20 \le \lambda \le 100$, $0.10 \le z_\lambda \le 0.33$), a four-parameter log-normal $P(\ln\lambda|M)$ model simultaneously reproduces the measured abundances in eight richness bins and stacked lensing profiles in four richness bins.[^raw] However, reproducing the low-richness lensing amplitudes ($20 \le \lambda \lesssim 30$) requires a large scatter at low halo mass that implies an unphysical $\simeq 10\%$ contribution from low-mass halos ($M \lesssim 10^{13}\ h^{-1}M_\odot$), which the authors attribute to line-of-sight projection effects or residual redMaPPer systematics rather than true cluster-scale halos.[^raw]

## Key Claims & Measurements
- **Sample and survey footprint:** Analyzes 8,312 SDSS DR8 redMaPPer v6.3 clusters with $20 \le \lambda \le 100$ and $0.10 \le z_\lambda \le 0.33$ (mean redshift $0.24$, median redshift $0.25$) over $\Omega_{\mathrm{tot}} = 10,401\ \mathrm{deg}^2$, combined with $\sim 39$ million background source galaxies from the SDSS shape catalog.[^raw]
- **Fiducial mean mass-richness relation (68% CL):** For $\langle \ln\lambda \rangle(M) = A + B\ln(M/M_{\rm pivot})$ with $M_{\rm pivot} = 3 \times 10^{14}\ h^{-1}M_\odot$ and $M \equiv M_{\rm 200m}$, the joint abundance and lensing fit yields $A = 3.207^{+0.044}_{-0.046}$ and $B = 0.993^{+0.041}_{-0.055}$ ($\chi^2_{\rm min} = 75.6$).[^raw]
- **Fiducial richness scatter (68% CL):** For $\sigma_{\ln\lambda|M} = \sigma_0 + q\ln(M/M_{\rm pivot})$, the fit yields $\sigma_0 = 0.456^{+0.047}_{-0.039}$ and $q = -0.169^{+0.035}_{-0.026}$, demonstrating a negative mass dependence that increases scatter for lower-mass halos.[^raw]
- **Extended nonlinear model test:** Adding quadratic terms $C[\ln(M/M_{\rm pivot})]^2$ and $p[\ln(M/M_{\rm pivot})]^2$ yields $C$ and $p$ consistent with zero within 68% CL and improves the fit by only $\Delta\chi^2_{\rm min} = 0.4$ ($\chi^2_{\rm min} = 75.2$).[^raw]
- **Low-mass halo contamination:** The fiducial best-fit model predicts a $\simeq 10\%$ contribution of halos with $M \lesssim 10^{13}\ h^{-1}M_\odot$ to the $20 \le \lambda \le 100$ sample; restricting the sample to $30 \le \lambda \le 100$ significantly reduces this low-mass contribution.[^raw]
- **Consistency with backward modeling:** Transforming $P(\ln\lambda|M)$ via Bayes' theorem to $P(\ln M|\lambda)$ yields median and mean mass-richness relations consistent with the backward-modeling lensing-only results of Simet et al. (2017).[^raw]

## Key Equations & Formalism
- **Log-normal forward mass-richness model** (mean and mass-dependent scatter):
  $$\langle \ln \lambda \rangle(M) = A + B \ln\left(\frac{M}{M_{\rm pivot}}\right), \qquad \sigma_{\ln\lambda|M} = \sigma_0 + q \ln\left(\frac{M}{M_{\rm pivot}}\right)$$
  where $M \equiv M_{\rm 200m}$ is the spherical overdensity mass relative to $200$ times the present-day mean matter density, and $M_{\rm pivot} = 3 \times 10^{14}\ h^{-1}M_\odot$.[^raw]
- **Extended quadratic model** (tested for nonlinear $\ln\lambda$–$\ln M$ curvature):
  $$\langle \ln \lambda\rangle (M) = A+B \ln\left(\frac{M}{M_{\rm pivot}}\right)+ C \left[\ln\left(\frac{M}{M_{\rm pivot}}\right)\right]^2, \qquad \sigma_{\ln\lambda|M}=\sigma_0 + q\ln\left(\frac{M}{M_{\rm pivot}}\right) +p\left[\ln\left(\frac{M}{M_{\rm pivot}}\right)\right]^2$$
  where $C$ and $p$ parameterize quadratic departures from linearity in $\ln M$.[^raw]
- **Optical richness and aperture definition**:
  $$\frac{\lambda}{S} = \sum_{\mathrm{gals}} p_{\mathrm{mem}}, \qquad R_{\rm aperture}(\lambda, z) = 1.0 \times \left(\frac{\lambda}{100}\right)^{0.2}(1+z)~~[h^{-1}{\rm Mpc}]$$
  where $p_{\mathrm{mem}}$ is the galaxy membership probability, $S$ corrects for masks and depth variations, and $R_{\rm aperture}$ is the comoving richness-estimation radius.[^raw]
- **Detection-efficiency-corrected cluster abundance**:
  $$\widehat{N}_{\lambda_\alpha} = \sum_{l;\, \lambda_l \in \lambda_\alpha} \frac{\Omega_{\rm tot}}{\Omega_{\rm eff}(z_l, \lambda_l)}, \qquad \Omega_{\rm eff}(\lambda, z_\lambda) = \frac{\Omega_{\rm tot}}{w_{\rm rand}(\lambda, z_\lambda)}$$
  where $w_{\mathrm{rand}}(\lambda, z_\lambda) = n_{\rm samp}(\lambda, z_\lambda) / n_{\rm keep}(\lambda, z_\lambda)$ is estimated from injected random points passing $f_{\rm mask} \le 0.2$ and $\lambda/S \ge 20$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $z_\lambda$ | Cluster photometric redshift | dimensionless |
| $M \equiv M_{\rm 200m}$ | Spherical overdensity halo mass ($200\,\bar{\rho}_{\rm m0}$) | $h^{-1}M_\odot$ |
| $M_{\rm pivot}$ | Pivot halo mass ($3 \times 10^{14}$) | $h^{-1}M_\odot$ |
| $P(\ln\lambda\|M)$ | Forward probability distribution of $\ln\lambda$ given $M$ | dimensionless |
| $A, B$ | Intercept and slope of $\langle\ln\lambda\rangle(M)$ | dimensionless |
| $\sigma_0, q$ | Intercept and slope of $\sigma_{\ln\lambda\|M}$ | dimensionless |
| $C, p$ | Quadratic mass-dependence parameters in extended model | dimensionless |
| $p_{\rm cen}$ | Centering probability of the most probable central galaxy | dimensionless |
| $p_{\rm mem}$ | Galaxy cluster membership probability | dimensionless |
| $S$ | Mask and depth scale correction factor for richness | dimensionless |
| $\Omega_{\rm tot}, \Omega_{\rm eff}$ | Total ($10,401$) and effective survey area | $\mathrm{deg}^2$ |
| $w_{\rm rand}(\lambda, z_\lambda)$ | Inverse detection efficiency weight from random catalog | dimensionless |
| $\widehat{N}_{\lambda_\alpha}$ | Detection-efficiency-corrected cluster count in bin $\alpha$ | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 $ugriz$ photometric catalog ($\Omega_{\mathrm{tot}} = 10,401\ \mathrm{deg}^2$) and shape catalog ($\sim 39$ million source galaxies) for cluster finding and weak-lensing measurements.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — v6.3 cluster catalog (8,312 clusters, $20 \le \lambda \le 100$, $0.10 \le z_\lambda \le 0.33$) and 1 million random points.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Fiducial flat $\Lambda$CDM cosmology ($\Omega_{\rm b0}h^2=0.02225$, $\Omega_{\rm c0}h^2=0.1198$, $\Omega_\Lambda=0.6844$, $\ln(10^{10}A_s)=3.094$, $n_s=0.9645$).[^raw]
- [Dark Quest / N-body Halo Emulator](../entities/dark-emulator.md) — Simulation-calibrated interpolator for the halo mass function and halo-matter cross-correlation / stacked lensing profiles.[^raw]
- **Full-Sky Ray-Tracing Mock Catalogs** (`entities/takahashi-fullsky-mocks`, candidate) — 108 mock realizations of SDSS redMaPPer clusters and source galaxies used to compute the joint covariance matrix.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and weak-lensing shape dataset.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Optical cluster-finding algorithm and catalog.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Source of fiducial cosmological parameters and SZ cluster context.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited as an ongoing wide-area survey for cluster cosmology.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Cited as a future wide-area cluster survey.[^raw]
- [Hyper Suprime-Cam (HSC) Survey](../entities/hsc.md) — Cited for ongoing deep cluster cosmology and high-redshift catalogs.[^raw]
- [Euclid](../entities/euclid.md) — Cited as an upcoming space-based cluster survey.[^raw]
- [WFIRST](../entities/wfirst.md) — Cited as an upcoming space-based cluster survey.[^raw]

## Concepts Covered
- [Mass-richness relation](../concepts/mass-richness-relation.md) — Forward-modeled via $P(\ln\lambda|M)$ with mass-dependent scatter $\sigma_{\ln\lambda|M}$.[^raw]
- [Optical richness](../concepts/cluster-richness.md) — Sum of membership probabilities $\lambda/S = \sum p_{\rm mem}$ within richness-dependent aperture $R_{\rm aperture}(\lambda, z)$.[^raw]
- [Stacked cluster weak lensing](../concepts/weak-lensing-deltasigma.md) — Jointly fitted in four richness bins alongside abundances to calibrate halo masses.[^raw]
- [Halo mass function](../concepts/halo-mass-function.md) — Emulated from $N$-body simulations and convolved with $P(\ln\lambda|M)$ to predict abundances and invert via Bayes' theorem.[^raw]
- [Halo model](../concepts/halo-model.md) — 1-halo, transition, and 2-halo mass profiles modeled directly via the simulation-calibrated halo emulator.[^raw]
- [Projection effects](../concepts/projection-effects.md) — Proposed as the primary physical explanation for the large low-mass scatter and $\simeq 10\%$ low-mass halo contamination at $20 \le \lambda \lesssim 30$.[^raw]
- [Halo assembly bias](../concepts/assembly-bias.md) — Discussed as a potential secondary-parameter systematic violating the mass-only assumption.[^raw]
- [Cluster miscentering](../concepts/miscentering.md) — Tracked via the centering probability $p_{\rm cen}$ of the most probable central galaxy ($\langle p_{\rm cen} \rangle \approx 0.86$–$0.89$).[^raw]
- [Cluster cosmology](../concepts/cluster-cosmology.md) — Motivating framework for calibrating mass-observable relations.[^raw]

## Limitations & Caveats
- **Fixed cosmology:** All constraints are derived under a fixed *Planck* cosmology; if the true cosmology differs, the inferred mass-richness parameters and low-mass halo fraction could shift.[^raw]
- **Statistical isotropy assumption:** The model projects 3D $N$-body halo mass functions and halo-matter cross-correlations along the line of sight assuming isotropy, which breaks down when line-of-sight projection effects merge multiple halos within $R_{\rm aperture}$.[^raw]
- **Mass-only dependence:** The forward model assumes cluster observables depend solely on halo mass $M$, neglecting potential secondary dependencies such as halo assembly bias or concentration.[^raw]
- **Unphysical low-mass tail at $20 \le \lambda \lesssim 30$:** The best-fit model requires a $\simeq 10\%$ contribution from halos with $M \lesssim 10^{13}\ h^{-1}M_\odot$, which cannot physically host massive clusters, signaling residual projection or selection systematics in the low-richness redMaPPer sample.[^raw]
- **Slight tension between single-probe fits:** Best-fit parameters from abundance alone and lensing alone exhibit slight mutual inconsistency when fitted separately.[^raw]

## Key Figures
- `footprint.pdf` — Sky distribution of the 8,312 SDSS redMaPPer clusters ($10,401\ \mathrm{deg}^2$) and the $\sim 39$ million SDSS source galaxies in RA and Dec.[^raw]
- `C_ij.pdf` — Joint covariance / correlation matrix estimated from the 108 full-sky ray-tracing mock catalogs.[^raw]
- `abundancehist.pdf` — Measured SDSS redMaPPer cluster abundances across the eight richness bins compared to model predictions.[^raw]
- `lenshist.pdf` — Measured stacked weak-lensing profiles across the four richness bins.[^raw]
- `boostfactor.pdf` — Boost factor measurements applied to the stacked weak-lensing profiles.[^raw]
- `full_default.pdf` — Joint fit of the fiducial four-parameter forward model to the abundance and lensing measurements.[^raw]
- `full_abundance_alone.pdf` — Abundance-only fit to the cluster counts.[^raw]
- `full_lens_alone.pdf` — Lensing-only fit to the stacked weak-lensing profiles.[^raw]
- `MCMC_combine_default.pdf` — Posterior parameter constraints on $(A, B, \sigma_0, q)$ from the fiducial joint abundance and lensing MCMC analysis.[^raw]
- `MCMC_combine_alone.pdf` — Comparison of MCMC posterior contours from abundance alone, lensing alone, and their combination.[^raw]
- `MCMC_combine_onehalo_twohalo.pdf` — MCMC posterior comparison isolating 1-halo versus 2-halo lensing scale contributions.[^raw]
- `P_M_givenlambda.pdf` — Inferred backward distribution $P(\ln M|\lambda)$ obtained via Bayes' theorem from the forward-modeled $P(\ln\lambda|M)$ and the halo mass function.[^raw]
- `massdist_full.pdf` — Underlying halo mass distributions in each richness bin for the fiducial model.[^raw]
- `joint_all.pdf` — Halo mass distribution in each richness bin showing the $\simeq 10\%$ low-mass ($M \lesssim 10^{13}\ h^{-1}M_\odot$) contribution in the fiducial $20 \le \lambda \le 100$ fit.[^raw]
- `joint_sub.pdf` — Joint-fit results and halo mass distributions when restricting the sample to $30 \le \lambda \le 100$.[^raw]

[^raw]: Murata, Ryoma (2018). "Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters." 2018ApJ...854..120M.
