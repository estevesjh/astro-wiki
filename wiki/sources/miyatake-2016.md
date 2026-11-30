---
type: Source
title: "Evidence of Halo Assembly Bias in Massive Clusters"
description: "First significant observational detection of halo assembly bias in massive galaxy clusters using SDSS redMaPPer weak lensing and projected clustering."
tags: ["cluster-cosmology", "assembly-bias", "weak-lensing", "author-selection"]
author_selection: true
aliases: ["2016PhRvL.116d1301M", "1506.06135"]
bibcode: "2016PhRvL.116d1301M"
arxiv: "1506.06135"
doi: "10.48550/arXiv.1506.06135"
year: 2016
first_author: "Miyatake, Hironao"
journal: "Phys. Rev. L"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:15:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016PhRvL.116d1301M"
sources:
  - id: "raw"
    resource: "../../raw/2016PhRvL.116d1301M"
    title: "Evidence of Halo Assembly Bias in Massive Clusters"
    author: "human:miyatake"
    last_modified: "2016-01-01T00:00:00Z"
---

# Miyatake (2016): Evidence of Halo Assembly Bias in Massive Clusters

## Summary
This Letter presents the first significant observational evidence for halo assembly bias in massive cluster-sized dark matter halos using a sample of $8,648$ [redMaPPer cluster finder](../entities/redmapper.md) (v5.10) galaxy clusters identified from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 photometric catalog over $20 < \lambda < 100$ and $0.1 \le z_\lambda \le 0.33$.[^raw] By splitting the sample at the median of the average projected member-galaxy separation from the cluster center, $\langle R_{\rm mem} \rangle$, in 14 bins of redshift and richness, the authors construct two subsamples with nearly identical redshift and richness distributions: $4,235$ large-$\langle R_{\rm mem} \rangle$ clusters and $4,413$ small-$\langle R_{\rm mem} \rangle$ clusters.[^raw]

Using [Stacked Cluster Weak Lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) measurements at small radii ($R \lesssim 10~h^{-1}{\rm Mpc}$) modeled with a six-parameter [Halo Model](../concepts/halo-model.md) (assuming a flat $\Lambda$CDM cosmology with $\Omega_{\rm m} = 0.27$ and $h = 0.7$), the two subsamples are shown to have consistent average halo masses of $M_{200m} \simeq 1.9 \times 10^{14}~h^{-1}M_\odot$.[^raw] However, on large scales ($R \gtrsim 10~h^{-1}{\rm Mpc}$), both the weak lensing 2-halo term and the projected cluster auto-correlation function $w_p(R)$ reveal a factor of $\sim 1.4\text{--}1.6$ difference in linear halo bias between the two subsamples, ruling out a mass-only bias hypothesis at $2.5\sigma$ from weak lensing alone, $4.4\sigma$ from clustering alone, and $4.7\sigma$ jointly.[^raw]

## Key Claims & Measurements
- **Sample construction:** $8,648$ SDSS DR8 redMaPPer v5.10 clusters ($20 < \lambda < 100$, $0.1 \le z_\lambda \le 0.33$) split into $4,235$ large-$\langle R_{\rm mem} \rangle$ and $4,413$ small-$\langle R_{\rm mem} \rangle$ clusters, with a bootstrapped pair ratio of $\langle R_{\rm mem} \rangle$ of $1.18^{+0.14}_{-0.09}$ (16th and 84th percentiles).[^raw]
- **Consistent 1-halo masses:** Halo model fits to $\Delta\Sigma(R)$ yield $M_{200m} = 1.87^{+0.12}_{-0.14} \times 10^{14}~h^{-1}M_\odot$ for the small-$\langle R_{\rm mem} \rangle$ subsample and $M_{200m} = 1.88^{+0.16}_{-0.18} \times 10^{14}~h^{-1}M_\odot$ for the large-$\langle R_{\rm mem} \rangle$ subsample.[^raw]
- **Nuisance parameter bounds:** At 68% confidence, the centered fraction is $q_{\rm cen} > 0.7$ and the central galaxy stellar mass is $M_\ast < 2.6 \times 10^{12}~h^{-1}M_\odot$ for both subsamples.[^raw]
- **Weak lensing halo bias difference:** The linear halo bias parameters are $b = 2.17 \pm 0.31$ (small-$\langle R_{\rm mem} \rangle$) and $b = 3.67^{+0.40}_{-0.37}$ (large-$\langle R_{\rm mem} \rangle$), giving a bias ratio $b^{{\rm large-}\langle R_{\rm mem} \rangle} / b^{{\rm small-}\langle R_{\rm mem} \rangle} = 1.64^{+0.31}_{-0.26}$, a $2.5\sigma$ deviation from unity (whereas the Tinker et al. 2010 mass-bias relation predicts at most $1.13$ within the 95% C.L. mass bounds).[^raw]
- **Projected clustering bias ratio:** Fitting $\zeta_0$ to $\zeta(R) = \sqrt{w_p^{{\rm large-}\langle R_{\rm mem} \rangle} / w_p^{{\rm small-}\langle R_{\rm mem} \rangle}}$ yields $\zeta_0 = 1.40 \pm 0.09$ ($4.4\sigma$ from unity), and $\zeta_0 = 1.34 \pm 0.12$ when restricted to $R > 10~h^{-1}{\rm Mpc}$.[^raw]
- **Joint lensing and clustering significance:** Combining the clustering ratio with the three outermost weak lensing bins yields $\zeta_0 = 1.41 \pm 0.09$, a $4.7\sigma$ detection of assembly bias; explaining a bias ratio of $1.4$ ($1.6$) by halo mass alone would require a factor of $3$ ($4$) difference in halo mass.[^raw]

## Key Equations & Formalism
- Average projected member-galaxy separation from the most probable central galaxy:
  $$\langle R_{\rm mem} \rangle = \frac{\sum_i p_{{\rm mem},i} R_{{\rm mem},i}}{\sum_i p_{{\rm mem},i}}$$
  where $p_{{\rm mem},i}$ is the membership probability and $R_{{\rm mem},i}$ is the projected separation of the $i$-th member galaxy from the cluster center.[^raw]
- Six-parameter halo model for the excess surface mass density profile:
  $$\Delta\Sigma(R; M_{200m}, c_{200m}, q_{\rm cen}, \alpha_{\rm off}, M_\ast, b) = q_{\rm cen}\Delta\Sigma^{\rm NFW}(R; M_{200m}, c_{200m}) + (1 - q_{\rm cen})\Delta\Sigma^{\rm NFW,off}(R; M_{200m}, c_{200m}, \alpha_{\rm off}) + \Delta\Sigma^\ast(R; M_\ast) + \Delta\Sigma^{\rm 2-halo}(R; b)$$
  where $\Delta\Sigma^{\rm NFW}$ is a smoothly truncated NFW profile ($\tau_{200m} = 2.6$), $q_{\rm cen}$ is the fraction of correctly centered clusters, $\alpha_{\rm off}$ sets the Gaussian miscentering scale relative to $R_{200m}$, $\Delta\Sigma^\ast \equiv M_\ast / (\pi R^2)$ is the central stellar point-mass term, and $\Delta\Sigma^{\rm 2-halo}(R) = b \int (k\,{\rm d}k / 2\pi)\bar{\rho}_{\rm m} P^L_m(k; z_{\rm cl}) J_2(kR)$ at $z_{\rm cl} = 0.24$.[^raw]
- Projected cluster auto-correlation function:
  $$w_p(R) = 2 \int_0^{\Pi_{\rm max} = 100~h^{-1}{\rm Mpc}} {\rm d}\Pi\,\xi(R, \Pi)$$
  where $R$ and $\Pi$ are the projected and line-of-sight pair separations and $\xi(R, \Pi)$ is computed with the Landy & Szalay estimator using discrete summation with $\Delta\Pi = 1~h^{-1}{\rm Mpc}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | Cluster optical richness | dimensionless |
| $z_\lambda$ | Cluster photometric redshift estimate | dimensionless |
| $p_{\rm mem}$ | Galaxy cluster membership probability | dimensionless |
| $\langle R_{\rm mem} \rangle$ | Probability-weighted mean projected separation of members | $h^{-1}{\rm Mpc}$ |
| $\Delta\Sigma(R)$ | Excess surface mass density at projected radius $R$ | $h\,M_\odot\,{\rm pc}^{-2}$ (comoving) |
| $M_{200m}$ | Halo mass within $200\times$ mean matter density | $h^{-1}M_\odot$ |
| $c_{200m}$ | Halo NFW concentration parameter | dimensionless |
| $q_{\rm cen}$ | Fraction of correctly centered clusters | dimensionless |
| $\alpha_{\rm off}$ | Ratio of Gaussian off-centering scale to $R_{200m}$ | dimensionless |
| $M_\ast$ | Central galaxy point-mass stellar contribution | $h^{-1}M_\odot$ |
| $b$ | Linear halo bias parameter | dimensionless |
| $w_p(R)$ | Projected cluster auto-correlation function | $h^{-1}{\rm Mpc}$ |
| $\zeta_0$ | Constant fit to $\sqrt{w_p^{{\rm large-}\langle R_{\rm mem}\rangle}/w_p^{{\rm small-}\langle R_{\rm mem}\rangle}}$ | dimensionless |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometric galaxy catalog and Reyes et al. (2012) re-Gaussianization shape catalog used for weak lensing measurements, with covariance estimated from $83$ jackknife regions ($63$ North, $20$ South).[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — v5.10 cluster and member catalog providing $\lambda$, $z_\lambda$, $p_{\rm cen}$, and $p_{\rm mem}$.[^raw]
- **ZEBRA** (`entities/zebra`, candidate) — Photometric redshift code used to estimate source galaxy redshifts for the SDSS DR8 shape catalog.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of the DR8 imaging, cluster catalog, and background galaxy shape catalog.[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — Algorithm used to identify the $8,648$ clusters and assign member probabilities.[^raw]
- **ZEBRA** (`entities/zebra`, candidate) — Source galaxy photo-$z$ estimator.[^raw]

## Concepts Covered
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Primary phenomenon tested and detected at $4.7\sigma$ jointly using $\langle R_{\rm mem} \rangle$ as an assembly-history proxy.[^raw]
- [Stacked Cluster Weak Lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Used to verify equal 1-halo masses and measure the 2-halo bias ratio.[^raw]
- [Optical Richness ($\lambda$)](../concepts/cluster-richness.md) — Used to select the $20 < \lambda < 100$ sample and bin clusters prior to splitting on $\langle R_{\rm mem} \rangle$.[^raw]
- [Halo Model](../concepts/halo-model.md) — Six-parameter 1-halo + miscentering + central stellar + 2-halo decomposition fitted to $\Delta\Sigma(R)$ via MCMC.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Modeled via $q_{\rm cen}$ and a truncated Gaussian off-centering kernel parameterized by $\alpha_{\rm off}$.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Discussed as a potential systematic; disfavored as the cause because projection tends to increase rather than decrease $\langle R_{\rm mem} \rangle$ and cannot explain a $3\text{--}4\times$ mass difference.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Highlighted as a cosmological implication: clustering-based halo mass estimates are sensitive to the cluster selection function.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Broader context for how assembly bias and selection effects impact precision cosmology.[^raw]

## Limitations & Caveats
- The concentration parameter $c_{200m}$ exhibits strong degeneracies with the off-centering parameters ($q_{\rm cen}$, $\alpha_{\rm off}$), preventing a clean measurement of concentration differences between the two subsamples.[^raw]
- The observed clustering bias ratio ($1.40 \pm 0.09$) is somewhat larger than the $\sim 1.25$ difference found in $\Lambda$CDM $N$-body simulations split by halo concentration (Wechsler et al. 2006), though the observables (member galaxy distribution vs. concentration) and mildly non-linear scales differ.[^raw]
- A quantitative comparison with $\Lambda$CDM predictions requires running the same redMaPPer cluster finder on realistic simulated galaxy catalogs to forward-model the cluster selection function, line-of-sight projections, and photo-$z$ uncertainties.[^raw]

## Key Figures
- `lensing_signal.pdf` — Weak lensing excess surface mass density $\Delta\Sigma(R)$ profiles and best-fit halo model components for the large- and small-$\langle R_{\rm mem} \rangle$ subsamples, plus their ratio showing divergence at $R \gtrsim 15~h^{-1}{\rm Mpc}$.[^raw]
- `lensing_contour.pdf` — Marginalized MCMC posterior contours for $M_{200m}$, $c_{200m}$, and linear halo bias $b$ for both subsamples, demonstrating consistent masses but distinct biases.[^raw]
- `ratio.pdf` — Ratio of the projected auto-correlation function $w_p(R)$ of each subsample relative to the parent sample, overlaid with the 2-halo bias-ratio posteriors from weak lensing.[^raw]

[^raw]: Miyatake, Hironao (2016). "Evidence of Halo Assembly Bias in Massive Clusters." 2016PhRvL.116d1301M.
