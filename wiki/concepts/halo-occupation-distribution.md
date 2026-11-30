---
type: Concept
title: "Halo Occupation Distribution (HOD)"
description: "An empirical statistical model that specifies how galaxies populate dark matter halos as a function of halo mass and optional secondary or spatial parameters for forward-modeling clustering, weak lensing, and optical cluster selection."
tags: ["model", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:37:31Z }
sources:
  - id: "esteves-2025"
    resource: "../sources/esteves-2025.md"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves-j-h"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "salcedo-2020"
    resource: "../sources/salcedo-2020.md"
    title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
    author: "human:salcedo-andres-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "salcedo-2024"
    resource: "../sources/salcedo-2024.md"
    title: "Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck"
    author: "human:salcedo-andres-n"
    last_modified: 2024-01-01T00:00:00Z
  - id: "salcedo-2025"
    resource: "../sources/salcedo-2025.md"
    title: "Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling"
    author: "human:salcedo-andres-n"
    last_modified: 2025-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
---

# Halo Occupation Distribution (HOD)

## Definition
The **Halo Occupation Distribution (HOD)** is an empirical galaxy–halo connection model used to populate dark matter halos in $N$-body simulations (or couple with emulator-based halo models) with galaxies, enabling self-consistent predictions of galaxy clustering, galaxy–galaxy lensing, stacked cluster weak lensing, and optical cluster selection.[^salcedo-2020][^miyatake-2022][^salcedo-2024][^euclid-2026] In cluster cosmology and large-scale structure analyses, HOD prescriptions map host halo mass (and optional secondary or spatial parameters) onto galaxy populations—such as red-sequence galaxies or luminosity-limited tracer samples—so that observational selection, **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate), and **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) can be forward-modeled directly from simulations.[^salcedo-2024][^lee-2025][^salcedo-2025][^euclid-2026]

## Mathematical Formulation
In the supporting analyses, the HOD specifies galaxy occupation statistics on dark matter halos defined by spherical overdensity masses (such as $M_{200b}$, $M_{\rm 200m}$, or $M_{200c}$) and can be extended beyond a baseline 5-parameter mass-only formulation with a satellite radial-profile deviation parameter $\Delta\gamma$ and an environmental **Halo Assembly Bias** (`concepts/assembly-bias`, candidate) parameter $Q_{\mathrm{env}}$.[^salcedo-2020][^lee-2025][^esteves-2025] When paired with an optical cluster-finding proxy such as counts-in-cylinders richness $N_{\rm cyl}$ or a photometric aperture estimator $R_{200c}^{\rm HOD}$, the HOD links underlying halo properties to observables including the stacked excess surface mass density $\Delta\Sigma(r_p)$, projected cluster–galaxy cross-correlations $w_{p,cg}(r_p)$, and projected galaxy auto-correlations $w_{p,gg}(r_p)$, as well as cosmological summaries such as $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5}$ and $S_8(\alpha=0.17) \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.17}$.[^salcedo-2020][^miyatake-2022][^esteves-2025][^lee-2025]

## How It Works
In simulation-based forward-modeling workflows, dark matter halos are extracted from $N$-body simulations (using halo finders such as `ROCKSTAR` or cleaned **CompaSO** (`entities/compaso`, candidate) catalogs) and populated with galaxies according to the HOD parameters.[^salcedo-2020][^salcedo-2024] Separate HODs can be assigned to distinct galaxy samples—for example, red-sequence cluster member candidates and **redMaGiC** (`entities/redmagic`, candidate)-like clustering tracers—within the same cosmological realization.[^zeng-2023]

Once mock galaxies are placed in halos, synthetic optical clusters are identified via **Cluster Finder Percolation** (`concepts/percolation`, candidate) and counts-in-cylinders algorithms (with uniform, quadratic, or Gaussian line-of-sight projection kernels) or via neural-network emulators of survey richness estimators such as `RICH-CL`.[^salcedo-2024][^lee-2025][^salcedo-2025][^euclid-2026] Abundance matching the cumulative number density of mock cylinder counts $N_{\rm cyl}$ to the observed cluster number density maps $N_{\rm cyl}$ to **Optical Richness** (`concepts/cluster-richness`, candidate) $\lambda$, while particle-level dark matter fields yield **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) profiles $\Delta\Sigma$ that self-consistently capture selection, projection, **Cluster Miscentering** (`concepts/miscentering`, candidate), and baryonic corrections.[^salcedo-2024][^salcedo-2025][^euclid-2026] In emulator-based **Halo Model** (`concepts/halo-model`, candidate) analyses, an HOD is instead coupled with **Dark Emulator** (`entities/dark-emulator`, candidate) and marginalized over nuisance parameters to predict nonlinear galaxy clustering and galaxy–galaxy lensing directly across cosmological parameters.[^miyatake-2022]

## Key Points
- **Self-consistent modeling of optical selection:** Populating $N$-body halos with HOD galaxies and running counts-in-cylinders percolation reproduces non-Gaussian projection tails and line-of-sight filament alignment that standard analytical lognormal **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) models miss.[^salcedo-2024][^salcedo-2025]
- **Breaking parameter degeneracies with cross-correlations:** Combining $\Delta\Sigma(r_p)$, $w_{p,cg}(r_p)$, and $w_{p,gg}(r_p)$ in an HOD framework jointly constrains the galaxy HOD and mass-observable scatter $\sigma_{\ln M_c}$, breaking the $\sigma_8\text{--}\sigma_{\ln M_c}$ degeneracy to reach percent-level $\sigma_8$ precision without cluster number counts.[^salcedo-2020]
- **Testing projection kernels and large-scale bias:** HOD mock catalogs reveal that projection effects boost the 3D cluster–matter correlation function $\xi_{\mathrm{cm}}(r)$ out to $\sim 100\,h^{-1}\mathrm{Mpc}$ (shifting cluster linear bias from $b_h = 3.89$ to $b_c = 4.06$ at $M_{\mathrm{200m}} \ge 2 \times 10^{14}\,h^{-1}M_\odot$), and allow spectroscopic redshift distributions $\mathcal{P}(z)$ and $\lambda(z)$ to discriminate between uniform, Gaussian, and quadratic projection kernels.[^zeng-2023][^lee-2025]
- **Aperture estimation without cluster-finder selection:** Photometrically inferred HOD models can also provide cluster apertures $R_{200c}^{\rm HOD}$ (with $30\%$ precision on **Buzzard** (`entities/buzzard`, candidate) mocks, independent of photo-$z$ quality or halo mass) for Bayesian membership assignment and stellar-mass proxy calibration.[^esteves-2025]
- **Robustness on mildly nonlinear scales:** In $2\times2\mathrm{pt}$ analyses down to $R \simeq 2\text{--}3\,h^{-1}\mathrm{Mpc}$, marginalizing over HOD and nuisance parameters (~20 parameters) isolates cosmological information on $S_8$ from galaxy–halo connection uncertainties.[^miyatake-2022]

## Measurement & Model Evolution
- **2026 (`euclid-2026`):** `CosmoPostProcess` calibrates an HOD on **Flagship2** (`entities/flagship2`, candidate) mocks and runs it on **PICCOLO** (`entities/piccolo`, candidate) $N$-body simulations alongside a neural-network `RICH-CL` richness emulator, optical centering, and **Magneticum** (`entities/magneticum`, candidate)-calibrated baryonic corrections (agreeing with hydrodynamical references within $2\%$ over $r \in [0.1, 5]\,h^{-1}\,\mathrm{Mpc}$) to quantify Euclid DR1 weak-lensing selection bias ($20\text{--}40\%$ enhancement near $R \simeq 1\,h^{-1}\,\mathrm{Mpc}$).[^euclid-2026]
- **2025 (`salcedo-2025`):** Extends the `AbacusSummit` HOD + counts-in-cylinders forward model to 53 simulations varying $\Lambda\mathrm{CDM}$ parameters and lowers the **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) threshold to $\lambda \geq 10$ (24,616 clusters, down to $0.2\,h^{-1}\,\mathrm{Mpc}$), yielding $\Omega_m = 0.254^{+0.026}_{-0.020}$, $\sigma_8 = 0.826^{+0.030}_{-0.034}$, and $S_8 = 0.758 \pm 0.20$ ($\chi^2/\mathrm{dof} = 190.51/188$) and reducing **Planck** (`entities/planck`, candidate) tension to $2.58\sigma$ *(superseding the fixed-cosmology DES-Y1 fit of [salcedo-2024](../sources/salcedo-2024.md))*.[^salcedo-2025]
- **2025 (`lee-2025`):** Populates **Uchuu** (`entities/uchuu`, candidate) halos ($M_{\rm 200m} \geq 10^{11}\,h^{-1}M_\odot$ at $z=0.1$) with red HOD galaxies and tests uniform, quadratic, and Gaussian counts-in-cylinders kernels against **SDSS** (`entities/sdss`, candidate) `redMaPPer` data, ruling out a uniform kernel and favoring a quadratic kernel of depth $q_{\rm proj} \approx 180\,h^{-1}\mathrm{Mpc}$.[^lee-2025]
- **2025 (`esteves-2025`):** Introduces a photometrically inferred HOD aperture $R_{200c}^{\rm HOD}$ within the Copacabana membership algorithm, reaching $0.06\ {\rm dex}$ accuracy on the $\mu_\star$–$M_{200c}$ scaling relation for **Rubin/LSST** (`entities/rubin-lsst`, candidate)-like photo-$z$ uncertainties and $0.19\ {\rm dex}$ scatter for DES-like photo-$z$ errors.[^esteves-2025]
- **2024 (`salcedo-2024`):** Uses an HOD on **CompaSO** (`entities/compaso`, candidate) halos in six *Planck*-cosmology **AbacusSummit** (`entities/abacussummit`, candidate) boxes with weighted counts-in-cylinders and a Gaussian process $\Delta\Sigma(r_p)$ emulator to fit 6,504 DES-Y1 `redMaPPer` clusters ($\lambda \geq 20$) with $\chi^2/\mathrm{d.o.f.} = 145.66/129$ ($p = 0.150$), outperforming a Gaussian richness–mass model ($\chi^2/\mathrm{d.o.f.} = 185.57/129$, $p = 0.001$) *(later superseded by the full cosmological and $\lambda \ge 10$ analysis in [salcedo-2025](../sources/salcedo-2025.md))*.[^salcedo-2024]
- **2023 (`zeng-2023`):** Applies separate HODs for `redMaGiC`-like galaxies and `redMaPPer`-like clusters ($\pm 30\,h^{-1}\mathrm{Mpc}$ cylinders) on 20 **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) boxes ($z=0.3$), forecasting $10\%$ self-calibration of $b_c$ and $b_g$ and $4.1\%$ ($12.4\%$) precision on $\Omega_m$ ($\sigma_8$) for a DES-like survey ($5000\,\mathrm{deg}^2$).[^zeng-2023]
- **2023 (`sunayama-2023`):** Validates an estimator for the projection-induced anisotropic 2-halo boost $\alpha_0(\pi_{\max}, d_{\rm proj})$ on 19 HOD-populated $N$-body mocks ($d_{\rm proj} = 30, 60, 120\,h^{-1}\mathrm{Mpc}$) and constrains $\alpha \approx 20\%$ ($\alpha = 55 \pm 15\%$ for $30 \le \lambda \le 40$) in SDSS DR8 `redMaPPer` $\times$ BOSS DR12 LOWZ.[^sunayama-2023]
- **2022 (`miyatake-2022`):** Pairs an HOD with **Dark Emulator** (`entities/dark-emulator`, candidate) for a blinded $2\times2\mathrm{pt}$ analysis of **HSC-Y1** (`entities/hsc-y1`, candidate) lensing ($S/N \sim 15$) and SDSS/BOSS clustering over $0.15 < z < 0.7$, achieving $\sigma(S_8) \simeq 0.05$.[^miyatake-2022]
- **2020 (`salcedo-2020`):** Extends a 5-parameter HOD with $\Delta\gamma$ and $Q_{\mathrm{env}}$ on `Abacus` simulations to show that $\Delta\Sigma + w_{p,cg} + w_{p,gg}$ yields a $1.4\%$ ($0.0139$) constraint on $\sigma_8$ and $12.5\%$ ($0.1245$) on $\sigma_{\ln M_c}$ *(forecast framework subsequently superseded by data forward-modeling in [salcedo-2024](../sources/salcedo-2024.md) and [salcedo-2025](../sources/salcedo-2025.md))*.[^salcedo-2020]

## Applications
- **Simulation-based cluster cosmology forward-modeling:** Predicting DES-Y1 `redMaPPer` cluster abundances and $\Delta\Sigma(r_p)$ profiles down to $\lambda \geq 10$ and $0.2\,h^{-1}\,\mathrm{Mpc}$ to resolve tensions with *Planck* CMB constraints.[^salcedo-2024][^salcedo-2025]
- **Calibrating weak-lensing selection bias:** Quantifying projection-induced enhancements, miscentering suppression, and baryonic feedback coupling for Euclid DR1 and DES-like cluster surveys.[^zeng-2023][^euclid-2026]
- **Validating optical cluster mocks and projection estimators:** Testing counts-in-cylinders projection kernels against SDSS spectroscopic members and validating anisotropic 2-halo boost estimators.[^sunayama-2023][^lee-2025]
- **Nonlinear $2\times2\mathrm{pt}$ galaxy clustering and weak lensing:** Marginalizing over galaxy–halo connection uncertainties when combining HSC-Y1 galaxy–galaxy lensing with SDSS/BOSS clustering.[^miyatake-2022]
- **Photometric cluster membership and stellar-mass proxies:** Inferring cluster apertures $R_{200c}^{\rm HOD}$ for Bayesian membership assignment and $\mu_\star$ mass-proxy calibration in DES and Rubin/LSST-like data.[^esteves-2025]

## Related Concepts
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Primary science application using HOD-populated mocks to infer $(\Omega_m, \sigma_8, S_8)$ from abundances and lensing.[^salcedo-2024][^salcedo-2025]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Forward-modeled via HOD galaxy catalogs combined with counts-in-cylinders or richness emulators.[^zeng-2023][^euclid-2026]
- **Projection Effects** (`concepts/projection-effects`, candidate) — Directly tested in HOD mocks via cylinder kernels and anisotropic 2-halo clustering ratios.[^sunayama-2023][^lee-2025]
- **Stacked Cluster Weak Lensing** (`concepts/weak-lensing-deltasigma`, candidate) — Predicted around HOD-selected cluster halos and combined with cross-correlations to constrain $\sigma_8$.[^salcedo-2020][^salcedo-2024]
- **Halo Assembly Bias** (`concepts/assembly-bias`, candidate) — Modeled in extended HODs via environmental parameters such as $Q_{\mathrm{env}}$.[^salcedo-2020]
- **Halo Model** (`concepts/halo-model`, candidate) — Emulator-backed framework paired with an HOD for nonlinear $2\times2\mathrm{pt}$ inference.[^miyatake-2022]
- [projection-effects-biases-weak-lensing-deltasigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — Mechanism quantified by HOD forward models and `CosmoPostProcess`.[^salcedo-2024][^euclid-2026]
- [des-y1-tensions-with-planck](../relationships/des-y1-tensions-with-planck.md) — Tension alleviated when DES-Y1 clusters are forward-modeled with an HOD and counts-in-cylinders selection.[^salcedo-2024][^salcedo-2025]

## Source History
- [salcedo-2020](../sources/salcedo-2020.md) — Introduced an extended 5-parameter HOD ($\Delta\gamma$, $Q_{\mathrm{env}}$) on `Abacus` simulations to break the $\sigma_8\text{--}\sigma_{\ln M_c}$ degeneracy with $\Delta\Sigma$, $w_{p,cg}$, and $w_{p,gg}$.[^salcedo-2020]
- [miyatake-2022](../sources/miyatake-2022.md) — Coupled an HOD with `Dark Emulator` for blinded HSC-Y1 $\times$ SDSS $2\times2\mathrm{pt}$ cosmological inference on mildly nonlinear scales.[^miyatake-2022]
- [sunayama-2023](../sources/sunayama-2023.md) — Built HOD mock cluster catalogs across 19 $N$-body boxes to validate observational measurements of the projection-induced anisotropic boost $\alpha$.[^sunayama-2023]
- [zeng-2023](../sources/zeng-2023.md) — Used dual HODs on `Abacus Cosmos` to show large-scale 3D selection bias and forecast $10\%$ self-calibration of cluster and galaxy biases.[^zeng-2023]
- [salcedo-2024](../sources/salcedo-2024.md) — Demonstrated that an HOD + counts-in-cylinders forward model on `AbacusSummit` fits DES-Y1 `redMaPPer` clusters at fixed *Planck* cosmology.[^salcedo-2024]
- [esteves-2025](../sources/esteves-2025.md) — Used an HOD-derived photometric aperture $R_{200c}^{\rm HOD}$ inside Copacabana for Bayesian cluster membership assignment and $\mu_\star$ calibration.[^esteves-2025]
- [lee-2025](../sources/lee-2025.md) — Populated `Uchuu` halos with red HOD galaxies to constrain the SDSS `redMaPPer` counts-in-cylinders projection kernel shape and depth.[^lee-2025]
- [salcedo-2025](../sources/salcedo-2025.md) — Extended the `AbacusSummit` HOD forward model to full $\Lambda\mathrm{CDM}$ cosmological inference down to $\lambda \geq 10$ on DES-Y1 clusters.[^salcedo-2025]
- [euclid-2026](../sources/euclid-2026.md) — Calibrated a `Flagship2`-based HOD within `CosmoPostProcess` to forward-model Euclid DR1 weak-lensing selection bias, miscentering, and baryonic effects.[^euclid-2026]

[^esteves-2025]: Copacabana: a probabilistic membership assignment method for galaxy clusters. Esteves, J. H. 2025.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^lee-2025]: Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters. Lee, Andy. 2025.
[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. Miyatake, Hironao. 2022.
[^salcedo-2020]: Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations. Salcedo, Andrés N. 2020.
[^salcedo-2024]: Consistency of Dark Energy Survey Year 1 Galaxy Clusters with Planck. Salcedo, Andrés N. 2024.
[^salcedo-2025]: Cosmological Constraints from Dark Energy Survey Year 1 Cluster Lensing and Abundances with Simulation-based Forward-Modeling. Salcedo, Andrés N. 2025.
[^sunayama-2023]: Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters. Sunayama, Tomomi. 2023.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Zeng, Chenxiao. 2023.
