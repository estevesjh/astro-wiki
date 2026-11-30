---
type: Concept
title: "Halo Assembly Bias"
description: "Dependence of the large-scale clustering bias of dark matter halos on secondary properties tied to halo formation history—such as concentration, accretion rate, or environment—at fixed halo mass."
tags: ["physical-effect", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:36:32Z }
sources:
  - id: "busch-2017"
    resource: "../sources/busch-2017.md"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch-philipp"
    last_modified: 2017-01-01T00:00:00Z
  - id: "miyatake-2016"
    resource: "../sources/miyatake-2016.md"
    title: "Evidence of Halo Assembly Bias in Massive Clusters"
    author: "human:miyatake-hironao"
    last_modified: 2016-01-01T00:00:00Z
  - id: "miyatake-2022"
    resource: "../sources/miyatake-2022.md"
    title: "Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS"
    author: "human:miyatake-hironao"
    last_modified: 2022-01-01T00:00:00Z
  - id: "miyatake-2023"
    resource: "../sources/miyatake-2023.md"
    title: "Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model"
    author: "human:miyatake-hironao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "more-2016"
    resource: "../sources/more-2016.md"
    title: "Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters"
    author: "human:more-surhud"
    last_modified: 2016-01-01T00:00:00Z
  - id: "murata-2018"
    resource: "../sources/murata-2018.md"
    title: "Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters"
    author: "human:murata-ryoma"
    last_modified: 2018-01-01T00:00:00Z
  - id: "salcedo-2020"
    resource: "../sources/salcedo-2020.md"
    title: "Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations"
    author: "human:salcedo-andres-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "springel-2018"
    resource: "../sources/springel-2018.md"
    title: "First results from the IllustrisTNG simulations: matter and galaxy clustering"
    author: "human:springel-volker"
    last_modified: 2018-01-01T00:00:00Z
  - id: "srinivasan-2026"
    resource: "../sources/srinivasan-2026.md"
    title: "Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters"
    author: "human:srinivasan-radhakrishnan"
    last_modified: 2026-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "vitorelli-2026"
    resource: "../sources/vitorelli-2026.md"
    title: "Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test"
    author: "human:vitorelli-andre-z"
    last_modified: 2026-01-01T00:00:00Z
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zu-2017"
    resource: "../sources/zu-2017.md"
    title: "On the level of cluster assembly bias in SDSS"
    author: "human:zu-ying"
    last_modified: 2017-01-01T00:00:00Z
---

# Halo Assembly Bias

## Definition

Halo assembly bias is the dependence of the large-scale spatial clustering bias $b$ of dark matter halos on secondary halo properties correlated with mass assembly history—such as halo concentration $c$, mass accretion rate, or galaxy concentration—at fixed halo mass $M$ (typically $M_{200m}$ or $M_{500}$).[^miyatake-2016][^more-2016][^zu-2017][^srinivasan-2026] In the standard mass-only **Halo Model** (`concepts/halo-model`, candidate) paradigm, large-scale linear halo bias is determined solely by halo mass, whereas halo assembly bias produces divergent 2-halo clustering and weak-lensing amplitudes between subsamples matched in mass but separated by an internal or observational assembly-history proxy.[^miyatake-2016][^srinivasan-2026]

## Mathematical Formulation

Observational and simulation tests of halo assembly bias at fixed halo mass $M_{200m}$ quantify the difference in large-scale linear halo bias $b$ (typically at projected radii $R \gtrsim 6\text{--}10\,h^{-1}\mathrm{Mpc}$) between two subsamples split by a secondary indicator such as the average projected member-galaxy separation $\langle R_{\rm mem} \rangle$ (an observational proxy for galaxy concentration $c_{\rm gal}$), 3D halo concentration $c$, or Brightest Cluster Galaxy (BCG) ellipticity:[^miyatake-2016][^more-2016][^zu-2017][^srinivasan-2026]

$$\frac{b^{\mathrm{large-}\langle R_{\rm mem}\rangle}}{b^{\mathrm{small-}\langle R_{\rm mem}\rangle}} \neq 1 \quad \text{at fixed } M_{200m}$$

where large-$\langle R_{\rm mem} \rangle$ (low-$c_{\rm gal}$, later-forming/higher-accretion) halos are expected in $\Lambda\mathrm{CDM}$ cluster-mass regimes to have higher large-scale bias than small-$\langle R_{\rm mem} \rangle$ (high-$c_{\rm gal}$, earlier-forming/more concentrated) halos.[^miyatake-2016][^more-2016][^zu-2017] In **Stacked Cluster Weak Lensing ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) and projected clustering $w_{\rm p}(R)$, the large-scale 2-halo signal scales with $b$, while the small-scale 1-halo profile measures consistency in $M_{200m}$ and **Splashback Radius** (`concepts/splashback-radius`, candidate) $R_{\rm sp}$ (defined as the steepest logarithmic slope of the density profile).[^miyatake-2016][^more-2016][^wu-2022]

In forward-modeling halo occupation distribution (HOD) frameworks, secondary galaxy-halo dependencies beyond halo mass are parameterized via an environmental assembly-bias parameter $Q_{\mathrm{env}}$ alongside halo-profile parameters such as satellite radial-profile deviation $\Delta\gamma$,[^salcedo-2020] or via secondary **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) and mass-concentration couplings such as magnitude-gap dependence ($\gamma_{\rm cm}$, $\delta_{M\lambda}$).[^vitorelli-2026]

## How It Works

Dark matter halos of the same present-day mass follow different formation trajectories: older, earlier-forming halos develop higher central mass and galaxy concentrations, lower blue galaxy fractions ($f_{\rm blue}$), and smaller **Splashback Radius** (`concepts/splashback-radius`, candidate) values relative to $R_{200m}$, whereas younger, rapidly accreting halos exhibit lower concentrations and larger $R_{\rm sp}$.[^more-2016][^srinivasan-2026] Because halo formation history correlates with the large-scale tidal and density environment, splitting cluster-scale halos ($M_{200m} \sim 1.9 \times 10^{14}\,h^{-1}M_\odot$) by assembly-history proxies produces measurable differences in the 2-halo regime of $\Delta\Sigma(R)$, projected cluster auto-correlations $w_{\rm p}(R)$, and cluster–galaxy cross-correlations.[^miyatake-2016][^more-2016][^srinivasan-2026]

In optical cluster catalogs such as **redMaPPer cluster finder** (`entities/redmapper`, candidate), isolating true halo assembly bias from **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) and **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) is challenging.[^zu-2017][^busch-2017] Global background modeling in optical cluster finders can assign low membership probabilities ($p_m$) to unassociated foreground or background galaxies along crowded sightlines, simultaneously inflating $\langle R_{\rm mem} \rangle$ and boosting large-scale clustering and lensing signals.[^zu-2017][^busch-2017] Similarly, clusters embedded in filaments aligned along the line of sight or selected via triaxiality exhibit boosted **Cluster Richness** (`concepts/cluster-richness`, candidate) $\lambda$ and 2-halo $\Delta\Sigma(R)$ and $w_{\rm p}(R)$ profiles that mimic or overwhelm intrinsic assembly bias unless controlled through strict membership-probability cuts ($p_m > 0.80$) or multiwavelength selection.[^zu-2017][^sunayama-2020][^wu-2022][^zhou-2024]

In Sunyaev-Zel'dovich (SZ)-selected clusters, higher central concentration in earlier-forming halos can enhance SZ detectability while suppressing large-scale 2-halo bias; when BCG projected ellipticity is used as a proxy, round-BCG clusters exhibit higher projected galaxy concentrations, lower $f_{\rm blue}$, $\sim 10\%$ higher optical richness at fixed SZ $M_{500}$ and $z$, and suppressed 2-halo $\Delta\Sigma(R)$ and $\Sigma_g(R)$ profiles at $R > 6\,h^{-1}\,\mathrm{Mpc}$ compared to elliptical-BCG clusters.[^srinivasan-2026]

## Key Points

- **Intrinsic $\Lambda\mathrm{CDM}$ expectation vs. projection contamination:** In 3D $\Lambda\mathrm{CDM}$ $N$-body simulations (**BigMDPL** (`entities/bigmdpl`, candidate) and **Millennium Simulation** (`entities/millennium-simulation`, candidate)), splitting cluster-scale halos by 3D concentration yields a maximum large-scale bias ratio of $\simeq 1.24 \pm 0.02$ (or $b \sim 1.15$), whereas splitting by projected $\langle R_{\rm mem} \rangle$ within $0.65 R_\lambda$ reduces the expected observable signal to $1.10 \pm 0.02$.[^zu-2017][^busch-2017]
- **Membership-probability sensitivity:** Using a global background model with low-$p_m$ members inflates 2D bias ratios to $\sim 1.48\text{--}1.64$ via line-of-sight projections; imposing a projection-robust threshold $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ ($R_{\mathrm{mem}}^{\mathrm{Zu}}$) removes the contaminated population while retaining $>6$ members for $>98\%$ of clusters at $z \sim 0.30$ and brings SDSS weak-lensing bias ratios into agreement with $\Lambda\mathrm{CDM}$.[^zu-2017]
- **Distinction from filament-aligned projection and selection bias:** Mock red-sequence analyses show that $\sim 30\%$ of heavily projected clusters aligned with line-of-sight filaments boost 2-halo $\Delta\Sigma(R)$ by up to $\sim 1.2\times$ and $w_{\rm p}(R)$ by up to $\sim 1.4\times$,[^sunayama-2020] and **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) tests confirm that optical weak-lensing selection bias ($10\text{--}20\%$ in $\Sigma$, $20\text{--}60\%$ in $\Delta\Sigma$ at $r_p > 10\,\mathrm{pMpc}$) persists even when conditioning simultaneously on halo mass, concentration $c_{\rm vir}$, and triaxial orientation $\cos i$.[^wu-2022]
- **Empirical signature in SZ-selected clusters:** Matching **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **Atacama Cosmology Telescope (ACT)** (`entities/act`, candidate) clusters to **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) reveals a $>3\sigma$ richness boost for round-BCG clusters ($\lambda_{\rm round}/\lambda_{\rm ellip} \approx 1.10 \pm 0.03$), $\sim 30\%$ higher projected galaxy concentrations, lower $f_{\rm blue}$, identical 1-halo profiles ($R < 6\,h^{-1}\,\mathrm{Mpc}$), and a significant 2-halo excess ($R > 6\,h^{-1}\,\mathrm{Mpc}$) for elliptical-BCG clusters—demonstrating intrinsic assembly bias coupled with SZ concentration selection.[^srinivasan-2026]
- **Cluster-definition artifacts in splashback splits:** Varying the cluster limiting radius $R_c$ and redshift-space projection depth ($\Delta z_m = 60, 120, 250\,h^{-1}\,\mathrm{Mpc}$) demonstrates that apparent splashback radius shifts and strong 2D assembly bias trends in $c_{\rm gal}$-split optical samples are heavily influenced by cluster-definition boundaries and overlapping members ($18.8\%\text{--}26.7\%$ shared-member clusters).[^busch-2017]

## Measurement & Model Evolution

- **2026:** Using SZ-selected **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) and **Atacama Cosmology Telescope (ACT)** (`entities/act`, candidate) clusters matched to **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) ($0.15 \le z \le 0.7$) and split by BCG ellipticity at fixed $M_{500}$ and $z$, Srinivasan et al. (2026) measure $\lambda_{\rm round}/\lambda_{\rm ellip} \approx 1.10 \pm 0.03$ ($p = 0.0006$ KS test), $\sim 30\%$ higher galaxy concentration in round-BCG clusters, indistinguishable 1-halo profiles ($R < 6\,h^{-1}\,\mathrm{Mpc}$), and a significant 2-halo excess for elliptical-BCG clusters ($R > 6\,h^{-1}\,\mathrm{Mpc}$) attributable to halo assembly bias and concentration-enhanced SZ selection.[^srinivasan-2026] Separately, Vitorelli et al. (2026) apply individual per-cluster and forward-modelled stacked weak-lensing fits to DES Y6 WaZP clusters and DES Y3 shears, finding no significant detection of magnitude-gap concentration coupling ($\gamma_{\rm cm} = 0.007^{+0.032}_{-0.033}~\mathrm{mag}^{-1}$ joint; $0.065 \pm 0.033~\mathrm{mag}^{-1}$ stacked) once mass–richness dependence on magnitude gap ($\delta_{M\lambda}$) is included.[^vitorelli-2026]
- **2024:** Zhou et al. (2024) develop a joint optical–SZE likelihood tested on **Cardinal mock galaxy catalogs** (`entities/cardinal`, candidate) and **Dark Emulator** (`entities/dark-emulator`, candidate) over $1300\ \mathrm{deg}^2$ ($0.2 < z < 0.65$), showing that multiwavelength binning in $\lambda$ and SZE $\xi$ breaks projection/triaxiality selection degeneracies and constrains average optical lensing selection bias to $5\%$ precision.[^zhou-2024]
- **2022–2023:** Wu (2022) establishes in **Buzzard mock galaxy catalogs** (`entities/buzzard`, candidate) that correlated line-of-sight projections within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ drive optical weak-lensing selection bias, whereas halo concentration $c_{\rm vir}$ and triaxial orientation $\cos i$ leave it nearly unchanged.[^wu-2022] Miyatake et al. (2022, 2023) marginalize over galaxy-halo connection uncertainties down to quasi-nonlinear scales using **Dark Emulator** (`entities/dark-emulator`, candidate) plus HOD models in $2\times 2\mathrm{pt}$ (**HSC-Y1** (`entities/hsc-y1`, candidate) + **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate)) and $3\times 2\mathrm{pt}$ (**HSC-Y3** (`entities/hsc-y3`, candidate) + **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate), yielding $S_8 = 0.763^{+0.040}_{-0.036}$) cosmological analyses.[^miyatake-2022][^miyatake-2023]
- **2020:** Sunayama et al. (2020) show that a $\sim 30\%$ subsample of optical clusters aligned with line-of-sight filaments accounts for the full 2-halo boost ($\sim 1.2\times$ in $\Delta\Sigma$, $\sim 1.4\times$ in $w_{\rm p}$) relative to isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) predictions.[^sunayama-2020] Salcedo et al. (2020) model environmental assembly bias ($Q_{\mathrm{env}}$) within an **Abacus** (`entities/abacus`, candidate) HOD framework combining $\Delta\Sigma$, $w_{p,cg}$, and $w_{p,gg}$ over $r_p = 0.3\text{--}30.0\;h^{-1}\,\mathrm{Mpc}$, forecasting a $1.4\%$ constraint on $\sigma_8$ at fixed $\Omega_m$.[^salcedo-2020]
- **2018:** Murata et al. (2018) forward-model $P(\ln\lambda|M)$ for $8,312$ **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters using an $N$-body halo emulator under **Planck Collaboration / CMB** (`entities/planck`, candidate) cosmology, attributing excess low-mass scatter in $20 \le \lambda \lesssim 30$ clusters to projection effects or residual finder systematics.[^murata-2018] Springel et al. (2018) quantify galaxy/halo bias evolution and $20\%$ baryonic damping of the total matter power spectrum up to $k \sim 10\,h\,\mathrm{Mpc}^{-1}$ in **IllustrisTNG** (`entities/illustristng`, candidate) hydrodynamical simulations.[^springel-2018]
- **2017:** Zu (2017) demonstrates that restricting member selection to $p^{\mathrm{crit}}_{\mathrm{mem}} = 0.80$ removes line-of-sight contamination in **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 clusters, bringing the weak-lensing bias ratio into agreement with **BigMDPL** (`entities/bigmdpl`, candidate) $\Lambda\mathrm{CDM}$ expectations ($\simeq 1.24 \pm 0.02$ in 3D concentration; $1.10 \pm 0.02$ in $0.65 R_\lambda$ projected $\langle R_{\rm mem}\rangle$).[^zu-2017] Busch (2017) reproduces the 2D SDSS bias ratio ($b_{\rm lo}/b_{\rm hi} \sim 1.5$) and splashback inversions in **Millennium Simulation** (`entities/millennium-simulation`, candidate) projections ($\Delta z_m = 250\,h^{-1}\,\mathrm{Mpc}$) despite a much weaker underlying 3D assembly bias ($b \sim 1.15$).[^busch-2017]
- **2016:** Miyatake et al. (2016) report a $4.7\sigma$ joint detection of halo assembly bias in $8,648$ **Sloan Digital Sky Survey (SDSS)** (`entities/sdss`, candidate) DR8 **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters ($20 < \lambda < 100$, $0.1 \le z_\lambda \le 0.33$) split by $\langle R_{\rm mem}\rangle$, measuring $b = 2.17 \pm 0.31$ vs. $3.67^{+0.40}_{-0.37}$ (ratio $1.64^{+0.31}_{-0.26}$) at fixed $M_{200m} \simeq 1.9 \times 10^{14}\,h^{-1}M_\odot$ *(superseded by [zu-2017](../sources/zu-2017.md) and [busch-2017](../sources/busch-2017.md) regarding projection contamination of the apparent amplitude)*.[^miyatake-2016] More et al. (2016) report a $6.6\sigma$ assembly bias detection via cluster–galaxy cross-correlations alongside distinct splashback radii ($R_{\rm sp}^{\rm 3d} = 0.971_{-0.021}^{+0.025}$ vs. $1.378_{-0.026}^{+0.026}\,h^{-1}\mathrm{Mpc}$) for high- and low-$c_{\rm gal}$ subsamples *(superseded by [busch-2017](../sources/busch-2017.md) regarding projection contamination and cluster-boundary imprints on the splashback and assembly-bias signals)*.[^more-2016]

## Applications

- **Cluster cosmology & mass calibration:** Accounting for assembly bias alongside **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) and **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) prevents large-scale 2-halo bias anomalies from biasing inferred halo masses, **Mass-Richness Relation** (`concepts/mass-richness-relation`, candidate) scatter, or cosmological parameters ($\sigma_8$, $S_8$) in optical and multiwavelength **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) analyses.[^murata-2018][^salcedo-2020][^zhou-2024]
- **Multiwavelength and SZ selection audits:** Testing secondary observables such as BCG ellipticity and concentration across SZ-selected (**South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate), **Atacama Cosmology Telescope (ACT)** (`entities/act`, candidate)) and optically selected (**DES Year 3** (`entities/des-y3`, candidate)) catalogs reveals how concentration-dependent selection and assembly bias jointly shape cluster samples.[^zhou-2024][^srinivasan-2026]
- **HOD and emulator-based 2x2pt / 3x2pt inference:** Joint analyses of galaxy-galaxy lensing and clustering down to $R \sim 2\text{--}3\,h^{-1}\mathrm{Mpc}$ marginalize over assembly-bias parameters (e.g., $Q_{\mathrm{env}}$) and galaxy-halo connection nuisance parameters using $N$-body emulators (**Dark Emulator** (`entities/dark-emulator`, candidate), **Abacus** (`entities/abacus`, candidate)) to obtain robust $S_8$ constraints.[^salcedo-2020][^miyatake-2022][^miyatake-2023]

## Related Concepts

- **Splashback Radius** (`concepts/splashback-radius`, candidate) — Physical halo boundary sensitive to mass accretion rate and entangled with optical assembly-bias splits; covered in [Splashback Radius Cross-Correlates Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md).[^more-2016][^busch-2017]
- **Line-of-Sight Projection Effects** (`concepts/projection-effects`, candidate) — Foreground/background interlopers and filament alignments that mimic or amplify 2D assembly bias signals; covered in [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) and [Projection Effects Biases Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md).[^zu-2017][^busch-2017][^sunayama-2020][^wu-2022]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Correlated scatter between richness and lensing/clustering at fixed mass, distinct from intrinsic concentration/triaxiality effects; covered in [Optical Selection Bias Biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md).[^wu-2022][^zhou-2024]
- **Stacked Cluster Weak Lensing ($\Delta\Sigma$)** (`concepts/weak-lensing-deltasigma`, candidate) — Primary 1-halo mass anchor and 2-halo bias probe used to test assembly bias at fixed mass.[^miyatake-2016][^zu-2017][^srinivasan-2026]
- **Multiwavelength Calibration** (`concepts/multiwavelength-calibration`, candidate) — SZ and optical cross-matching used to break projection/orientation degeneracies and reveal intrinsic assembly bias; covered in [Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md).[^zhou-2024][^srinivasan-2026]
- **Halo Model** (`concepts/halo-model`, candidate) — 1-halo + 2-halo framework requiring secondary-parameter extensions beyond mass-only halo bias.[^miyatake-2016][^salcedo-2020]

## Source History

- [srinivasan-2026](../sources/srinivasan-2026.md) — Empirically detects halo assembly bias in the 2-halo regime ($R > 6\,h^{-1}\,\mathrm{Mpc}$) and a $\sim 10\%$ richness orientation boost in SZ-selected SPT/ACT clusters matched to DES Y3 and split by BCG ellipticity.[^srinivasan-2026]
- [vitorelli-2026](../sources/vitorelli-2026.md) — Tests magnitude-gap couplings to halo concentration ($\gamma_{\rm cm}$) and mass at fixed richness ($\delta_{M\lambda}$) via per-cluster weak-lensing fitting on mocks and DES Y6 WaZP + DES Y3 data.[^vitorelli-2026]
- [zhou-2024](../sources/zhou-2024.md) — Demonstrates a joint optical + SZE multiwavelength likelihood in Cardinal and Dark Emulator mocks to constrain optical lensing selection bias to $5\%$ precision.[^zhou-2024]
- [miyatake-2023](../sources/miyatake-2023.md) — Performs blinded $3\times 2\mathrm{pt}$ HSC-Y3 + SDSS cosmological inference ($S_8 = 0.763^{+0.040}_{-0.036}$) using Dark Emulator and an HOD galaxy-halo model.[^miyatake-2023]
- [miyatake-2022](../sources/miyatake-2022.md) — Performs blinded $2\times 2\mathrm{pt}$ HSC-Y1 + SDSS cosmological inference with Dark Emulator and HOD nuisance marginalization.[^miyatake-2022]
- [wu-2022](../sources/wu-2022.md) — Shows in Buzzard mocks that optical weak-lensing selection bias is driven by $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ line-of-sight projections rather than halo concentration or triaxial orientation.[^wu-2022]
- [sunayama-2020](../sources/sunayama-2020.md) — Identifies a $\sim 30\%$ filament-aligned cluster subsample driving 2-halo boosts in $\Delta\Sigma(R)$ ($\sim 1.2\times$) and $w_{\rm p}(R)$ ($\sim 1.4\times$) relative to Dark Emulator.[^sunayama-2020]
- [salcedo-2020](../sources/salcedo-2020.md) — Incorporates an environmental assembly-bias parameter $Q_{\mathrm{env}}$ into Abacus HOD forecasts combining $\Delta\Sigma$, $w_{p,cg}$, and $w_{p,gg}$.[^salcedo-2020]
- [springel-2018](../sources/springel-2018.md) — Quantifies halo/galaxy bias evolution and baryonic power-spectrum damping in the IllustrisTNG hydrodynamical simulations.[^springel-2018]
- [murata-2018](../sources/murata-2018.md) — Forward-models SDSS redMaPPer $P(\ln\lambda|M)$ using an $N$-body emulator and flags projection/systematics in low-richness lensing amplitudes.[^murata-2018]
- [busch-2017](../sources/busch-2017.md) — Uses Millennium Simulation projections to show that apparent 2D assembly bias ($b_{\rm lo}/b_{\rm hi} \sim 1.5$) and splashback inversions arise largely from projection contamination and cluster-definition boundaries over a weaker 3D signal ($b \sim 1.15$).[^busch-2017]
- [zu-2017](../sources/zu-2017.md) — Introduces the $p_m > 0.80$ membership cut ($R_{\mathrm{mem}}^{\mathrm{Zu}}$) to remove projection contamination in SDSS clusters, reconciling the observed bias ratio with $\Lambda\mathrm{CDM}$ BigMDPL mocks.[^zu-2017]
- [more-2016](../sources/more-2016.md) — Reports a $6.6\sigma$ cluster–galaxy cross-correlation assembly-bias detection and $c_{\rm gal}$-dependent splashback radius shifts in SDSS DR8 redMaPPer clusters.[^more-2016]
- [miyatake-2016](../sources/miyatake-2016.md) — Reports the first observational evidence ($4.7\sigma$ jointly) of halo assembly bias in $8,648$ SDSS DR8 redMaPPer clusters split by $\langle R_{\rm mem}\rangle$ at matched weak-lensing mass.[^miyatake-2016]

[^busch-2017]: Assembly bias and splashback in galaxy clusters. Busch, Philipp. 2017.
[^miyatake-2016]: Evidence of Halo Assembly Bias in Massive Clusters. Miyatake, Hironao. 2016.
[^miyatake-2022]: Cosmological inference from an emulator based halo model. II. Joint analysis of galaxy-galaxy weak lensing and galaxy clustering from HSC-Y1 and SDSS. Miyatake, Hironao. 2022.
[^miyatake-2023]: Hyper Suprime-Cam Year 3 results: Cosmology from galaxy clustering and weak lensing with HSC and SDSS using the emulator based halo model. Miyatake, Hironao. 2023.
[^more-2016]: Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters. More, Surhud. 2016.
[^murata-2018]: Constraints on the Mass-Richness Relation from the Abundance and Weak Lensing of SDSS Clusters. Murata, Ryoma. 2018.
[^salcedo-2020]: Cosmology with stacked cluster weak lensing and cluster-galaxy cross-correlations. Salcedo, Andrés N. 2020.
[^springel-2018]: First results from the IllustrisTNG simulations: matter and galaxy clustering. Springel, Volker. 2018.
[^srinivasan-2026]: Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters. Srinivasan, Radhakrishnan. 2026.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^vitorelli-2026]: Joint Fit of Galaxy Cluster Scaling Relations from Individual Weak Lensing Data: Comparison with Stacked Analysis and a Real Data Test. Vitorelli, André Z. 2026.
[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Wu, Hao-Yi. 2022.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Zhou, Conghao. 2024.
[^zu-2017]: On the level of cluster assembly bias in SDSS. Zu, Ying. 2017.
