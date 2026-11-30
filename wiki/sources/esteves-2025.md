---
type: Source
title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
description: "Introduces the Copacabana Bayesian algorithm for photometric cluster membership assignment using radial, photo-z, and colour PDFs, and validates the stellar-mass proxy mu_star on Buzzard DES Y3 simulations."
tags: ["cluster-cosmology", "membership-assignment", "stellar-mass", "author-selection"]
author_selection: true
aliases: ["2025MNRAS.536..931E", "2401.12049"]
bibcode: "2025MNRAS.536..931E"
arxiv: "2401.12049"
doi: "10.48550/arXiv.2401.12049"
year: 2025
first_author: "Esteves, J. H."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:23:22Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.536..931E"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.536..931E"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves"
    last_modified: "2025-01-01T00:00:00Z"
---

# Esteves (2025): Copacabana: a probabilistic membership assignment method for galaxy clusters

## Summary
Optical and near-infrared cluster cosmology relies on well-calibrated mass proxies, yet standard richness estimators ($\lambda$) depend on red-sequence galaxy counts whose formation, evolution, and projection systematics remain major sources of uncertainty.[^raw] To address this, Esteves (2025) introduces **CO**lor **P**robabilistic **A**ssignment of **C**lusters **A**nd **BA**yesia**N** **A**nalysis (Copacabana), a Bayesian algorithm that assigns membership probabilities to *all* galaxies (both red and blue populations) around a cluster centre using photometric redshifts, colours, and projected radial probability density functions (PDFs), independent of cluster-finder selection.[^raw]

Copacabana models the cluster radial profile as a projected Navarro–Frenk–White (NFW) profile with an aperture $R_{200c}^{\rm HOD}$ inferred purely from photometric data via a Halo Occupation Distribution (HOD) model, estimates the field photo-$z$ and colour distributions locally in an annulus of $4$–$6\ {\rm Mpc}$ using Kernel Density Estimation (KDE), and performs background-subtracted colour modeling.[^raw] Using these probabilities, the paper computes the probability-weighted total stellar mass proxy $\mu_\star$ and validates both membership recovery and the $\mu_\star$–$M_{200c}$ scaling relation on Buzzard DES Year 3 (Y3) simulations across SDSS-, DES-, and LSST-like photometric redshift uncertainties (assuming $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$).[^raw]

## Key Claims & Measurements
- **Membership classification performance:** In the best scenario at $R_{200c}$, Copacabana achieves $81\%$ membership accuracy with $64\%$ purity and $93\%$ completeness; using a smaller cluster aperture improves performance to $89\%$ accuracy, $79\%$ purity, and $94\%$ completeness.[^raw]
- **HOD-based aperture precision:** The photometrically derived $R_{200c}^{\rm HOD}$ aperture estimator achieves $30\%$ precision on Buzzard simulations, with accuracy independent of photometric redshift quality or halo mass.[^raw]
- **Stellar mass proxy ($\mu_\star$) accuracy:** Using $\mu_\star$ (the membership-probability-weighted sum of galaxy stellar masses), Copacabana reaches an accuracy of $0.06\ {\rm dex}$ in the measurement of the $\mu_\star$–$M_{200c}$ scaling relation for LSST-like photo-$z$ precision.[^raw]
- **$\mu_\star$ uncertainty vs. photo-$z$ and aperture:** For LSST-like photo-$z$ uncertainties ($\sigma_{z,0} = 0.01$), the $\mu_\star$ uncertainty is $0.09\ {\rm dex}$ at $R_{200c}$ and decreases to $\sim 0.05\ {\rm dex}$ in a smaller aperture; photo-$z$ precision has the largest impact on membership probabilities, followed by aperture size.[^raw]
- **Scaling relation scatter:** Copacabana obtains a scatter of $0.19\ {\rm dex}$ in $\mu_\star$ for a DES-like photo-$z$ sample, comparable to typical richness $\lambda$ scatter ($0.20\ {\rm dex}$) and X-ray temperature ($0.21\ {\rm dex}$), and lower than X-ray luminosity ($0.30\ {\rm dex}$).[^raw]
- **Intrinsic $\mu_{\star,\text{true}}$–$M_{200c}$ scatter:** When true members inside $R_{200c}$ are known without photo-$z$ errors, the intrinsic scatter at the lowest redshift bins is $\sigma \approx 0.05\ {\rm dex}$ (rising at $z > 0.32$ due to the Buzzard simulation box-resolution switch at $z = 0.32$–$0.33$).[^raw]
- **Aperture impact on scaling-relation slope:** While $R_{200c}$ minimizes the intrinsic scatter of $\mu_\star$–$M_{200c}$, the recovered slope at $R_{200c}$ can be up to $20\%$ shallower than the true slope; a smaller aperture recovers a slope very close to the true relation and is insensitive to survey photo-$z$ uncertainties.[^raw]

## Key Equations & Formalism
- **Bayesian membership probability:**
  $$P(\text{member}|R,z_p,c) = \frac{P(R, z_p, c|\text{member}) \times P(\text{member})}{P(\text{member})P(R, z_p, c|\text{member}) + P(\text{field}) P(R, z_p, c|\text{field})}$$
  where $P(R, z_p, c|\text{member}) = P(R|\text{member})P(z_p|\text{member})P(c|z_p,\text{member})$ assumes independence among cluster-centric radius $R$, photometric redshift $z_p$, and colour $c$, and $P(\text{member}) = n_{\rm C}/(n_{\rm C}+n_{\rm F}) = 1 - P(\text{field})$.[^raw]
- **Cluster photometric redshift likelihood:**
  $$P(z_p|\text{member}) = \frac{1}{\sqrt{2 \pi \delta z^2}} \exp\left[-\frac{(z_{\rm cls} - z_p)^2}{2 \delta z^2}\right]$$
  where $z_{\rm cls}$ is the cluster redshift and $\delta z$ is the cluster redshift uncertainty (with field $P(z_p|\text{field})$ estimated via Gaussian KDE with Scott's rule bandwidth $h = (4\hat{\sigma}/3n)^{1/5}$).[^raw]
- **Background-subtracted cluster colour distribution:**
  $$N_{\rm cls} P(c|\text{member}) = N_{\rm total}{\rm KDE}(c|h_{\rm eff},\text{total}) - N_{\rm bkg}^{\prime}{\rm KDE}(c|h,\text{field})$$
  where KDEs are weighted by photo-$z$ membership weights $P_{z_0} = \int_{z_-}^{z_+} \Pi(z)\,dz$ with $z_\pm = z_{\rm cls} \pm 2\sigma_{z,0}(1+z_{\rm cls})$, $h_{\rm eff}$ uses Scott's rule divided by $10$ with $n_{\rm eff} = (\sum \text{weights})^2 / \sum \text{weights}^2$, and $c(z)$ switches from $(g-i)$ at $z \le 0.35$ to $(r-z)$ at $z > 0.35$.[^raw]
- **Projected NFW radial filter:**
  $$\Sigma(R) = \begin{cases} \frac{2\rho_s R_s}{r^2-1} \left[ 1 - \frac{2}{\sqrt{r^2-1}} \arctan\sqrt{\frac{r-1}{r+1}} \right] & r > 1 \\ \frac{2\rho_s R_s}{3} & r = 1 \\ \frac{2\rho_s R_s}{r^2-1} \left[ 1 - \frac{2}{\sqrt{1-r^2}} \operatorname{arctanh}\sqrt{\frac{1-r}{r+1}} \right] & r < 1 \end{cases}$$
  where $r = R/R_s$, $R_s = R_{200c}/c_{200}$ with fixed $c_{200} = 3.59$, and $P(R|\text{member}) = \Sigma(R, R_{200}, c_{200}) / \int_0^{R_{200}} 2\pi R'\Sigma(R')\,dR'$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $P(\text{member}\|R,z_p,c)$ | Posterior galaxy cluster membership probability | dimensionless, $\in [0, 1]$ |
| $\mu_\star$ | Probability-weighted sum of cluster galaxy stellar masses | $M_\odot$ |
| $R_{200c}$ | Cluster radius enclosing $200\times$ critical density | $\text{Mpc}$ |
| $R_{200c}^{\rm HOD}$ | Photometric $R_{200c}$ estimated via HOD density profile | $\text{Mpc}$ |
| $M_{200c}$ | Halo mass enclosed within $R_{200c}$ | $M_\odot$ |
| $z_p$ | Galaxy photometric redshift | dimensionless |
| $z_{\rm cls}$ | Cluster redshift | dimensionless |
| $\sigma_{z,0}$ | Survey photometric redshift precision parameter | dimensionless ($\sigma_{z,0} = 0.01$ LSST, $0.05$ SDSS) |
| $c$ | Galaxy colour index ($(g-i)$ for $z \le 0.35$, $(r-z)$ for $z > 0.35$) | $\text{mag}$ |
| $c_{200}$ | NFW halo concentration parameter (fixed at $3.59$) | dimensionless |
| $\lambda$ | Optical cluster richness (red-sequence weighted count) | dimensionless |
| $h$ | Gaussian KDE bandwidth (Scott's rule) | same as KDE variable |

## Data, Mocks & Tools Used
- [Buzzard](../entities/buzzard.md) — DES Y3 mock galaxy catalogs used to validate Copacabana membership probabilities, $R_{200c}^{\rm HOD}$ recovery, and the $\mu_\star$–$M_{200c}$ scaling relation.[^raw]
- **Copacabana** (`entities/copacabana`, candidate) — Bayesian photometric cluster membership assignment code (`ccopa`) introduced and validated in this work.[^raw]

## Entities Mentioned
- [Buzzard](../entities/buzzard.md) — Primary mock galaxy catalog for validation across redshifts and photo-$z$ models.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Optical survey providing the DES-like photo-$z$ benchmark and DES Science Verification concentration prior ($c_{200} = 3.59$).[^raw]
- [DES Year 3](../entities/des-y3.md) — Simulation configuration for the Buzzard DES Y3 mocks.[^raw]
- [DES Year 1](../entities/des-y1.md) — Referenced for redMaPPer mass–richness scaling relations.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Optical survey providing the $\sigma_{z,0} = 0.05$ photo-$z$ uncertainty regime.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming survey providing the $\sigma_{z,0} = 0.01$ photo-$z$ uncertainty benchmark.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder contrasted with Copacabana's all-galaxy membership approach.[^raw]
- [AMICO](../entities/amico.md) — Cluster finder noted for using a fixed aperture corresponding to $M_{200,c} = 10^{13.5}\ M_\odot$.[^raw]
- [BAHAMAS simulations](../entities/bahamas.md) — Hydrodynamical simulations compared against Buzzard for the intrinsic $\mu_{\star,\text{true}}$–$M_{200c}$ scatter ($\sim 0.05\ {\rm dex}$ at $z=0$).[^raw]

## Concepts Covered
- **Photometric Membership Assignment** (`concepts/photometric-membership-assignment`, candidate) — Core Bayesian formulation combining radial, photo-$z$, and colour PDFs for all cluster-field galaxies.
- **Stellar Mass Proxy** (`concepts/stellar-mass-proxy`, candidate) — Definition and calibration of $\mu_\star$ as a low-scatter alternative to red-sequence richness.
- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Tinker et al. (2012) HOD density profile used to infer $R_{200c}^{\rm HOD}$ from photometric galaxy counts.
- [Cluster Richness](../concepts/cluster-richness.md) — Contrasted with $\mu_\star$ in terms of red-sequence dependence and mass-observable scatter ($0.20\ {\rm dex}$ vs. $0.19\ {\rm dex}$).
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Analogous observable–mass scaling relation framework used to evaluate $\mu_\star$–$M_{200c}$ slope and scatter.
- [Projection Effects](../concepts/projection-effects.md) — Addressed via local $4$–$6\ {\rm Mpc}$ background subtraction and photo-$z$/colour likelihoods.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Discussed as a leading systematic in richness-based cosmology that selection-independent membership assignment avoids.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating science goal for unbiased mass proxies across $z \sim 0$–$1$ and $M \sim 10^{13}$–$10^{15}\ M_\odot$.

## Limitations & Caveats
- **Independence assumption:** The likelihood $P(R, z_p, c|\text{member})$ assumes independence between radial distance, photo-$z$, and colour, neglecting the radial colour gradient (galaxies are redder near the cluster centre).[^raw]
- **Fixed NFW concentration and background annulus:** The radial filter fixes $c_{200} = 3.59$ and uses a fixed $4$–$6\ {\rm Mpc}$ local background annulus rather than scaling the annulus with $R_{200c}$ (to avoid circular dependence on the $R_{200c}^{\rm HOD}$ estimate); additionally, an NFW radial filter may not apply to low-mass galaxy groups.[^raw]
- **Photo-$z$ and aperture tradeoffs:** Larger photo-$z$ errors degrade membership probabilities and scaling-relation parameter recovery, while shrinking the aperture improves membership purity/accuracy and stabilizes the recovered slope at the cost of higher intrinsic $\mu_{\star,\text{true}}$–$M_{200c}$ scatter.[^raw]
- **Simulation resolution artifact:** A discontinuity in the Buzzard $\mu_\star$–$M_{200c}$ scatter and parameter evolution occurs around $z \approx 0.3$–$0.33$ due to the simulation box-resolution switch.[^raw]

## Key Figures
- `fig_new_0.pdf` — Copacabana methodology/overview figure in the source manuscript.[^raw]
- `fig_new_1.pdf` — Membership validation diagnostic plot in the source manuscript.[^raw]
- `fig_new_3.pdf` — Photometric membership performance / comparison plot in the source manuscript.[^raw]
- `fig_new_5.pdf` — Additional Copacabana validation figure in the source manuscript.[^raw]
- `fig_33_ir.pdf` — Supplementary diagnostic figure in the source manuscript.[^raw]
- `hod_model_buzzard_diff_mag_cuts_fixed.png` — HOD model validation on Buzzard across magnitude cuts for the $R_{200c}^{\rm HOD}$ estimator.[^raw]
- `fig_mor_new_1.pdf` — Mass–observable ($\mu_\star$–$M_{200c}$) scaling relation diagnostic.[^raw]
- `fig_mor_new_2.pdf` — Mass–observable scaling relation comparison across photo-$z$ samples/apertures.[^raw]
- `fig_mor_new_3.pdf` — Mass–observable scaling relation parameter evolution with redshift.[^raw]
- `fig_mor_new_4.pdf` — Mass–observable scaling relation scatter/slope diagnostic.[^raw]
- `fig_mor_4_update.pdf` — Updated mass–observable scaling relation scatter/slope comparison.[^raw]

[^raw]: Esteves, J. H. (2025). "Copacabana: a probabilistic membership assignment method for galaxy clusters." 2025MNRAS.536..931E.
