---
type: Source
title: "CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters"
description: "Joint weak-lensing shear and magnification analysis of 20 CLASH galaxy clusters (16 X-ray-regular and 4 high-magnification) using Subaru/Suprime-Cam wide-field imaging to measure individual and stacked mass profiles and test the LambdaCDM concentration-mass relation."
tags: ["cluster-lensing", "weak-lensing", "clash"]
aliases: ["2014ApJ...795..163U", "1404.1375"]
bibcode: "2014ApJ...795..163U"
arxiv: "1404.1375"
doi: ""
year: 2014
first_author: "Keiichi Umetsu"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:38Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014ApJ...795..163U"
sources:
  - id: "raw"
    resource: "../../raw/2014ApJ...795..163U"
    title: "CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters"
    author: "human:umetsu"
    last_modified: "2014-01-01T00:00:00Z"
---

# Keiichi Umetsu (2014): CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters

## Summary
This paper presents a joint weak-lensing shear and magnification analysis of 20 galaxy clusters at $0.19 \lesssim z \lesssim 0.69$ targeted by the Cluster Lensing And Supernova survey with Hubble (CLASH), comprising 16 X-ray-regular clusters and 4 high-magnification clusters.[^raw] Using wide-field multi-color imaging obtained primarily with Suprime-Cam on the Subaru Telescope, the authors reconstruct model-free projected mass density profiles for individual clusters from a joint likelihood analysis of shear and count-depletion magnification measurements, breaking the mass-sheet degeneracy inherent to shape-only weak lensing.[^raw]

From a stacked tangential-shear analysis of the 16 X-ray-selected clusters, the ensemble-averaged lensing signal is detected at high significance and fitted with Navarro-Frenk-White (NFW), truncated NFW, and Einasto density profiles.[^raw] The authors further stack the individual shear-and-magnification projected mass profiles to compare the ensemble-averaged total mass distribution against halo-model predictions incorporating the surrounding large-scale structure as a two-halo term, finding consistency with $\Lambda$CDM expectations once the CLASH X-ray selection function and projection effects are accounted for.[^raw]

## Key Claims & Measurements
- **Stacked shear detection:** For the 16 X-ray-selected clusters ($\langle\langle z_{\rm l}\rangle\rangle \simeq 0.35$), the stacked tangential-shear signal $\langle\langle\Delta\Sigma_+\rangle\rangle$ is detected with a total signal-to-noise ratio of $\simeq 25$ over $200$ to $3500\text{\,kpc\,}h^{-1}$.[^raw]
- **NFW concentration–mass constraint:** Fitting the stacked shear profile with an NFW model yields a mean concentration $c_{200{\rm c}} = 4.01^{+0.35}_{-0.32}$ at an effective halo mass $M_{200{\rm c}} = 1.34^{+0.10}_{-0.09} \times 10^{15}\,M_\odot\,h_{70}^{-1}$ (corresponding to an Einstein radius $\theta_{\rm Ein} = 15'' \pm 4''$ at $z_s = 2$, $c_{\rm vir} = 5.0 \pm 0.4$, halo bias $b_{\rm h} \simeq 9.0$, and peak height $\simeq 3.8\sigma$), in agreement with $\Lambda$CDM predictions when accounting for X-ray selection and projection effects.[^raw]
- **Einasto shape parameter:** The stacked shear profile yields a best-fit Einasto shape parameter $\alpha_{\rm E} = 0.191^{+0.071}_{-0.068}$, consistent with the NFW-equivalent value of $\sim 0.18$.[^raw]
- **Individual cluster mass calibration:** Model-free projected mass profiles $\Sigma$ and spherical NFW mass estimates at several characteristic radii are derived for all 20 CLASH clusters from joint shear+magnification likelihoods, subject to a $\pm 8\%$ systematic uncertainty in overall mass calibration.[^raw]
- **Stacked total mass profile (1h + 2h):** The ensemble-averaged projected mass profile $\langle\langle\Sigma\rangle\rangle$ of the 16 X-ray-selected clusters agrees with shear-based halo-model predictions ($\Sigma_{\rm 1h} + \Sigma_{\rm 2h}$) and matches the outer profile ($R \gtrsim 1\text{\,Mpc\,}h^{-1}$) of four strong-lensing-selected clusters ($c_{\rm vir} = 7.68^{+0.42}_{-0.40}$), while diverging at $R \lesssim 400\text{\,kpc\,}h^{-1}$ due to concentration/projection differences.[^raw]
- **Magnification systematics:** Count-slope flattening from $s_{\rm eff} \sim 0.15$ to $\sim 0.1$ at $\delta m \sim 0.6$ ($\mu \sim 1.7$ in the innermost bin $[0.9', 1.2']$) introduces a $7\%$ correction, subdominant to the $\sim 54\%$ median depletion uncertainty ($\sim 14\%$ combined); background density $\overline{n}_\mu$ estimated at $[10', \theta_{\rm max}]$ has $\kappa = (8 \pm 4)\times 10^{-3}$ ($\sim 1\%$ low bias), within the $(2\text{--}8)\%$ individual prior range.[^raw]

## Key Equations & Formalism
- **Critical surface mass density:**
  $$\Sigma_{\rm c} = \frac{c^2}{4\pi G}\frac{D_{\rm s}}{D_{\rm l} D_{\rm ls}} \equiv \frac{c^2}{4\pi G D_{\rm l}}\beta^{-1}$$
  where $D_{\rm l}$, $D_{\rm s}$, and $D_{\rm ls}$ are proper angular diameter distances between observer–lens, observer–source, and lens–source, respectively, and $\beta = D_{\rm ls}/D_{\rm s}$ is the geometric lensing strength.[^raw]
- **Azimuthally averaged tangential shear identity:**
  $$\gamma_{+}(\theta) = \kappa(<\theta) - \kappa(\theta) \equiv \frac{\Delta\Sigma_+(\theta)}{\Sigma_{\rm c}}, \qquad \gamma_{\times}(\theta) = 0$$
  where $\kappa(\theta) = \Sigma(\theta)/\Sigma_{\rm c}$ is the convergence at radius $\theta$, $\kappa(<\theta)$ is the mean convergence interior to $\theta$, and $\Delta\Sigma_+(\theta)$ is the differential surface mass density.[^raw]
- **Reduced shear and magnification:**
  $$g(\boldsymbol{\theta}) = \frac{\gamma(\boldsymbol{\theta})}{1-\kappa(\boldsymbol{\theta})}, \qquad \mu(\boldsymbol{\theta}) = \frac{1}{[1-\kappa(\boldsymbol{\theta})]^2 - |\gamma(\boldsymbol{\theta})|^2}$$
  where $g(\boldsymbol{\theta})$ is invariant under the mass-sheet transformation $\kappa \to \lambda\kappa + 1 - \lambda$, $\gamma \to \lambda\gamma$, while $\mu \to \lambda^2\mu$ breaks the degeneracy.[^raw]
- **Source-averaged reduced shear approximation:**
  $$\langle g_+\rangle \approx \frac{\langle W\rangle_{g}\left[\kappa_\infty(<\theta) - \kappa_\infty(\theta)\right]}{1 - \kappa_\infty(\theta)\langle W^2\rangle_{g}/\langle W\rangle_{g}} = \frac{\langle\gamma_+\rangle}{1 - f_{W,g}\langle\kappa\rangle}$$
  where $\langle W\rangle_g = \langle\beta\rangle_g / \beta_\infty$ is the mean relative lensing strength of the shear source population and $f_{W,g} \equiv \langle W^2\rangle_g / \langle W\rangle_g^2$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Sigma_{\rm c}$ | Critical surface mass density for lensing | $M_\odot\,\mathrm{Mpc}^{-2}$ |
| $\beta$ | Geometric lensing distance ratio $D_{\rm ls}/D_{\rm s}$ | dimensionless |
| $\kappa$ | Lensing convergence $\Sigma / \Sigma_{\rm c}$ | dimensionless |
| $\gamma_+, \gamma_\times$ | Tangential and $45^\circ$-rotated shear components | dimensionless |
| $\Delta\Sigma_+$ | Differential (excess) surface mass density | $M_\odot\,h\,\mathrm{Mpc}^{-2}$ |
| $g$ | Reduced gravitational shear $\gamma / (1-\kappa)$ | dimensionless |
| $\mu$ | Gravitational lensing magnification factor | dimensionless |
| $\langle W\rangle$ | Source-averaged relative lensing strength $\langle\beta\rangle / \beta_\infty$ | dimensionless |
| $c_{200{\rm c}}, M_{200{\rm c}}$ | Halo concentration and mass within $r_{200{\rm c}}$ | dimensionless; $M_\odot\,h_{70}^{-1}$ |
| $\alpha_{\rm E}$ | Einasto density profile shape parameter | dimensionless |
| $\overline{n}_\mu, s_{\rm eff}$ | Unlensed background count density and effective count slope | $\mathrm{arcmin}^{-2}$; dimensionless |

## Data, Mocks & Tools Used
- [Subaru Telescope](../entities/subaru.md) — wide-field multi-color Suprime-Cam imaging used for weak-lensing shear and magnification measurements of the 20 CLASH clusters.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — 16-band WFC3/ACS imaging from the CLASH survey defining the parent cluster sample and complementary strong-lensing context.[^raw]
- [CLASH](../entities/clash.md) — 524-orbit HST multi-cycle treasury survey from which the 16 X-ray-regular and 4 high-magnification clusters were drawn.[^raw]
- **imcat** (`entities/imcat`, candidate) — weak-lensing shape measurement software acknowledged in the analysis.[^raw]
- **glafic** (`entities/glafic`, candidate) — gravitational lensing package acknowledged in the analysis.[^raw]

## Entities Mentioned
- [Subaru Telescope](../entities/subaru.md) — primary wide-field imaging facility (Suprime-Cam) for the weak-lensing dataset.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — space-based observatory conducting the CLASH treasury survey.[^raw]
- [CLASH](../entities/clash.md) — Cluster Lensing And Supernova survey with Hubble.[^raw]

## Concepts Covered
- [Stacked Cluster Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — stacked tangential-shear profile $\langle\langle\Delta\Sigma_+\rangle\rangle$ measured across $200\text{--}3500\text{\,kpc\,}h^{-1}$.[^raw]
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — fiducial halo density profile used to fit individual and stacked cluster masses and the $c$–$M$ relation.[^raw]
- [Halo Model](../concepts/halo-model.md) — one-halo plus two-halo ($\Sigma_{\rm 1h} + \Sigma_{\rm 2h}$) modeling of the stacked total projected mass profile.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — triaxiality/asphericity and line-of-sight projection effects accounted for when comparing observed $c_{200{\rm c}}$ with $\Lambda$CDM predictions and strong-lensing-selected samples.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — testing $\Lambda$CDM halo structure and concentration–mass predictions using massive galaxy clusters.[^raw]

## Limitations & Caveats
- **Overall mass calibration uncertainty:** Individual NFW cluster mass estimates are subject to a $\pm 8\%$ systematic uncertainty in overall mass calibration.[^raw]
- **Inner radial bound for stacked shear:** Miscentering effects on $\Delta\Sigma_+$ vanish at $R \gtrsim 10\sigma_{\rm off} \sim 110\text{\,kpc\,}h^{-1}$, requiring the stacked shear analysis to be restricted to $R_{\rm min} = 200\text{\,kpc\,}h^{-1}$ and excluding the strong-lensing core.[^raw]
- **Count-depletion noise:** Individual magnification count-depletion measurements have a $\sim 54\%$ median statistical uncertainty ($\sim 14\%$ when combining all clusters), making magnification constraints noisier than shear alone.[^raw]
- **Fiducial cosmology dependence:** Results assume a flat $\Lambda$CDM cosmology with $\Omega_{\rm m} = 0.27$, $\Omega_\Lambda = 0.73$, and $h = 0.7$.[^raw]

## Key Figures
- `f1_a209.pdf`, `f1_a2261.pdf`, `f1_a383.pdf`, `f1_a611.pdf`, `f1_macsj0329.pdf`, `f1_macsj0416.pdf`, `f1_macsj0429.pdf`, `f1_macsj0647.pdf`, `f1_macsj0717.pdf`, `f1_macsj0744.pdf`, `f1_macsj1115.pdf`, `f1_macsj1149.pdf`, `f1_macsj1206.pdf`, `f1_macsj1720.pdf` — per-cluster weak-lensing diagnostic figures for individual CLASH clusters in the sample.[^raw]
- `f10.pdf` — comparison of the stacked projected total mass density profile $\langle\langle\Sigma\rangle\rangle$ of the 16 CLASH X-ray-selected clusters against the four strong-lensing-selected clusters from Umetsu et al. (2011).[^raw]

[^raw]: Keiichi Umetsu (2014). "CLASH: Weak-Lensing Shear-and-Magnification Analysis of 20 Galaxy Clusters." 2014ApJ...795..163U.
