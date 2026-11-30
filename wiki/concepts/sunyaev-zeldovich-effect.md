---
type: Concept
title: "Sunyaev-Zel'dovich Effect"
description: "Millimeter-wave distortion of the cosmic microwave background by hot intracluster gas electrons used to detect galaxy clusters, measure integrated thermal pressure, and probe cosmic distances and cosmology."
tags: ["physical-effect", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:28:46Z }
sources:
  - id: "benson-2013"
    resource: "../sources/benson-2013.md"
    title: "Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey"
    author: "human:benson-b-a"
    last_modified: 2013-01-01T00:00:00Z
  - id: "bocquet-2015"
    resource: "../sources/bocquet-2015.md"
    title: "Mass Calibration and Cosmological Analysis of the SPT-SZ Galaxy Cluster Sample Using Velocity Dispersion σ<SUB> v </SUB> and X-Ray Y <SUB>X</SUB> Measurements"
    author: "human:bocquet-s"
    last_modified: 2015-01-01T00:00:00Z
  - id: "bonamente-2006"
    resource: "../sources/bonamente-2006.md"
    title: "Determination of the Cosmic Distance Scale from Sunyaev-Zel'dovich Effect and Chandra X-Ray Measurements of High-Redshift Galaxy Clusters"
    author: "human:bonamente-massimiliano"
    last_modified: 2006-01-01T00:00:00Z
  - id: "huang-2020"
    resource: "../sources/huang-2020.md"
    title: "Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey"
    author: "human:huang-n"
    last_modified: 2020-01-01T00:00:00Z
  - id: "marinacci-2018"
    resource: "../sources/marinacci-2018.md"
    title: "First results from the IllustrisTNG simulations: radio haloes and magnetic fields"
    author: "human:marinacci-federico"
    last_modified: 2018-01-01T00:00:00Z
  - id: "rossetti-2017"
    resource: "../sources/rossetti-2017.md"
    title: "The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias"
    author: "human:rossetti-m"
    last_modified: 2017-01-01T00:00:00Z
  - id: "schaye-2023"
    resource: "../sources/schaye-2023.md"
    title: "The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys"
    author: "human:schaye-joop"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sehgal-2013"
    resource: "../sources/sehgal-2013.md"
    title: "The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect"
    author: "human:neelima-sehgal"
    last_modified: 2013-01-01T00:00:00Z
---

# Sunyaev-Zel'dovich Effect

## Definition
The Sunyaev-Zel'dovich effect (SZE) is a millimeter-wave signal produced by hot electrons in the intracluster medium (ICM) of galaxy clusters, appearing in both thermal and kinematic forms.[^schaye-2023][^bonamente-2006] Because the thermal SZE temperature decrement $\Delta T_{\rm CMB}$ scales linearly with the line-of-sight integral of electron density and temperature, it traces the projected thermal pressure of galaxy clusters independently of redshift dimming and serves as an observable for cluster detection, mass estimation, and cosmological inference.[^huang-2020][^bocquet-2015][^bonamente-2006]

## Mathematical Formulation
In joint SZE and X-ray modeling, the thermal SZE decrement depends linearly on the line-of-sight electron pressure integral, in contrast to the density-squared dependence of X-ray thermal bremsstrahlung surface brightness:
$$\Delta T_{\rm CMB} \propto \int n_e T_e\,d\ell, \qquad S_X \propto \int n_e^2 \Lambda_{ee}\,d\ell$$
where $n_e$ is the electron number density, $T_e$ is the electron temperature, $\Lambda_{ee}$ is the X-ray cooling function, and $\ell$ is the line-of-sight coordinate.[^bonamente-2006]

In millimeter-wave cluster surveys and simulations, the integrated SZ signal is commonly quantified by the integrated Compton parameter $Y_{500}$ (or matched-filter estimate $\tilde{Y}_{500}$) within $R_{500}$ or by the matched-filter detection significance $\xi$, which is linked to cluster mass $M_{500}$ and redshift $z$ via an SZE significance–mass scaling relation parameterized by normalization $A_{\textrm{SZ}}$, mass slope $B_{\textrm{SZ}}$, and redshift evolution $C_{\textrm{SZ}}$.[^huang-2020][^marinacci-2018][^bocquet-2015][^sehgal-2013]

## How It Works
Multi-frequency millimeter-wave surveys such as [SPT-SZ](../entities/spt-sz.md), [SPTpol](../entities/sptpol.md), [ACT](../entities/act.md), and [Planck](../entities/planck.md) apply matched filters—sometimes adopting a universal pressure profile—to millimeter-wave intensity maps (for example, at 95 and 150 GHz for [SPTpol](../entities/sptpol.md), or 148 and 218 GHz for [ACT](../entities/act.md)) to isolate cluster SZE signals from CMB fluctuations and noise.[^huang-2020][^sehgal-2013] Optical and near-infrared follow-up (e.g., with [Spitzer Space Telescope](../entities/spitzer.md)/IRAC and Magellan) confirms SZ-selected candidates and provides photometric or spectroscopic redshifts.[^huang-2020]

Because the SZE selection depends on integrated gas pressure rather than X-ray surface brightness ($n_e^2$), SZ-selected cluster samples exhibit substantially less bias toward centrally concentrated cool-core systems than X-ray-selected catalogs, and remain approximately mass-limited out to high redshift ($z > 1$).[^huang-2020][^rossetti-2017] In addition, combining interferometric SZE visibilities with spatially resolved X-ray imaging and spectroscopy eliminates the unknown cluster path length between $\Delta T_{\rm CMB}$ and $S_X$, directly yielding cluster angular diameter distances $D_A(z)$.[^bonamente-2006]

## Key Points
- **Density-linear pressure probe:** Combining $\Delta T_{\rm CMB} \propto \int n_e T_e\,d\ell$ with X-ray surface brightness $S_X \propto \int n_e^2 \Lambda_{ee}\,d\ell$ enables direct $D_A(z)$ and $H_0$ measurements independent of the extragalactic distance ladder.[^bonamente-2006]
- **High-redshift sensitivity:** Deeper millimeter-wave maps (such as [SPTpol](../entities/sptpol.md) 100 deg$^2$ reaching $11.2\,\mu\text{K-arcmin}$ at 95 GHz and $6.5\,\mu\text{K-arcmin}$ at 150 GHz) push SZ cluster selection to lower masses and higher redshifts, achieving a median redshift $z_{\rm{med}} = 0.60$ with 18% of redshift-confirmed clusters at $z > 1$ (versus $z_{\rm{med}} = 0.55$ and 8% at $z > 1$ in [SPT-SZ](../entities/spt-sz.md)).[^huang-2020]
- **Cool-core selection contrast:** In [Planck](../entities/planck.md) PSZ1-cosmo, only $29 \pm 4\%$ of SZ-selected clusters are cool cores ($c > 0.075$), compared to $59 \pm 5\%$ in the X-ray-selected ME-MACS sample; X-ray cool-core bias explains most of this discrepancy, raising a simulated intrinsic 29% fraction to 48% under ME-MACS-like selection.[^rossetti-2017]
- **Optical vs. X-ray SZ stacking:** [ACT](../entities/act.md) stacked $\tilde{Y}_{500}$ fluxes agree with $Y_{500c}$–$M_{500c}$ expectations and [Planck](../entities/planck.md) measurements for 52 X-ray-selected [MCXC](../entities/mcxc.md) clusters, whereas 474 optically selected [MaxBCG](../entities/maxbcg.md) clusters yield a significantly lower stacked SZ signal than both model expectations and [Planck](../entities/planck.md), likely reflecting combined effects of [Miscentering](../concepts/miscentering.md), mass–richness normalization, false detections, radio/IR contamination, or intrinsic SZ/X-ray calibration differences.[^sehgal-2013]
- **Hydrodynamical simulation benchmarks:** Modern cosmological simulations ([FLAMINGO](../entities/flamingo.md) and [IllustrisTNG](../entities/illustristng.md)) reproduce observed low-redshift cluster SZE scaling relations, the $Y_{500}$–radio-power relation, and the cross-correlation between thermal SZE and **CMB Lensing** (`concepts/cmb-lensing`, candidate).[^schaye-2023][^marinacci-2018]

## Measurement & Model Evolution
- **2023:** The [FLAMINGO](../entities/flamingo.md) hydrodynamical suite generates on-the-fly full-sky lightcones and HEALPix maps for both thermal and kinematic SZE, reproducing observed low-redshift cluster SZE scaling relations and the thermal SZE–**CMB Lensing** (`concepts/cmb-lensing`, candidate) cross-correlation while modeling baryonic feedback suppression.[^schaye-2023]
- **2020:** [SPTpol](../entities/sptpol.md) 100 deg$^2$ (95 and 150 GHz, $11.2$ and $6.5\,\mu\text{K-arcmin}$) produces a deeper SZ cluster catalog with nearly four times the surface density of confirmed clusters relative to [SPT-SZ](../entities/spt-sz.md), reaching $z_{\rm{med}} = 0.60$ and 18% at $z > 1$ with 8 predicted false detections matching the unconfirmed candidate count.[^huang-2020]
- **2018:** [IllustrisTNG](../entities/illustristng.md) (TNG300, 280 clusters above $10^{14}\,{\rm M}_\odot$) reproduces observed scaling relations between total diffuse synchrotron radio power and cluster $Y_{500}$, $M_{500}$, and X-ray luminosity.[^marinacci-2018]
- **2017:** [Planck](../entities/planck.md) PSZ1-cosmo (169 clusters, $z = 0.04\text{--}0.87$, median $M_{500} = 6.2 \times 10^{14}\,M_\odot$) shows a unimodal lognormal X-ray concentration distribution with a $29 \pm 4\%$ cool-core fraction versus $59 \pm 5\%$ in ME-MACS, demonstrating X-ray cool-core bias rather than strong SZ cool-core anti-selection.[^rossetti-2017]
- **2015:** [SPT-SZ](../entities/spt-sz.md) 720 deg$^2$ analysis of 100 clusters ($\xi > 5$, $z > 0.3$) jointly calibrates the SZE scaling relation ($A_{\textrm{SZ}} = 4.70^{+0.82}_{-1.24}$, $B_{\textrm{SZ}} = 1.58 \pm 0.12$, $C_{\textrm{SZ}} = 0.91 \pm 0.35$) using 63 velocity dispersions and 16 X-ray $Y_{\textrm X}$ measurements, yielding $\sigma_8(\Omega_{\textrm m}/0.27)^{0.3} = 0.809 \pm 0.036$ and $\sigma_8 = 0.71 \pm 0.06$ (for $\sum m_\nu = 0.06\text{ eV}$), *superseded by* [huang-2020](../sources/huang-2020.md) for survey depth and high-$z$ reach while superseding [benson-2013](../sources/benson-2013.md).[^bocquet-2015]
- **2013:** [ACT](../entities/act.md) 148/218 GHz stacking over $965~\mathrm{deg}^2$ validates $\tilde{Y}_{500}$ recovery on 52 [MCXC](../entities/mcxc.md) X-ray clusters while uncovering a low stacked SZ signal for 474 [MaxBCG](../entities/maxbcg.md) optical clusters in $510~\mathrm{deg}^2$.[^sehgal-2013] In the same year, [SPT-SZ](../entities/spt-sz.md) 178 deg$^2$ (18 clusters at $z > 0.3$, 14 with [Chandra X-ray Observatory](../entities/chandra.md) or [XMM-Newton](../entities/xmm-newton.md) $Y_X$ data) shows that adding external $Y_X$–$M_{500}$ calibration tightens $\sigma_8$ constraints by $\sim 1.4\times$ (*superseded by* [bocquet-2015](../sources/bocquet-2015.md)).[^benson-2013]
- **2006:** Joint **OVRO** (`entities/ovro`, candidate) and **BIMA** (`entities/bima`, candidate) 26–36 GHz SZE visibilities and [Chandra X-ray Observatory](../entities/chandra.md) spectroscopy of high-redshift clusters ($0.14 \le z \le 0.89$) measure $D_A(z)$ and $H_0$ in agreement with the [Hubble Space Telescope (HST)](../entities/hst.md) Key Project ($H_0 = 72 \pm 8\text{ km s}^{-1}\text{ Mpc}^{-1}$).[^bonamente-2006]

## Applications
- **SZ cluster abundance cosmology:** Number counts of $\xi$-selected clusters from [SPT-SZ](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) combined with X-ray $Y_X$ and velocity-dispersion mass calibration constrain $\sigma_8$, $\Omega_{\textrm m}$, $w$, $\sum m_\nu$, $N_{\mathrm{eff}}$, and $f_{\mathrm{NL}}$.[^huang-2020][^bocquet-2015][^benson-2013]
- **Direct cosmic distance ladder-free $H_0$:** Joint SZE and X-ray modeling of the ICM provides angular diameter distances $D_A(z)$ across $0.14 \le z \le 0.89$.[^bonamente-2006]
- **Cross-survey mass & selection diagnostics:** Stacking SZE maps on optical and X-ray cluster catalogs tests [Mass-Richness Relation](../concepts/mass-richness-relation.md), [Miscentering](../concepts/miscentering.md), and selection biases, while comparing SZ and X-ray samples isolates cool-core bias.[^rossetti-2017][^sehgal-2013]
- **Hydrodynamical feedback & multiwavelength calibration:** Full-sky SZE maps and thermal SZE–**CMB Lensing** (`concepts/cmb-lensing`, candidate) cross-correlations in [FLAMINGO](../entities/flamingo.md), along with radio–$Y_{500}$ scaling in [IllustrisTNG](../entities/illustristng.md), benchmark [Baryonic Feedback](../concepts/baryonic-feedback.md) and cluster astrophysics.[^schaye-2023][^marinacci-2018]

## Related Concepts
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — uses SZ-selected cluster counts and mass-observable calibration to constrain cosmological parameters.[^bocquet-2015][^benson-2013]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — combines SZE observables with X-ray $Y_X$, optical richness, and spectroscopic velocity dispersions.[^huang-2020][^bocquet-2015][^benson-2013]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — tested via stacked SZ fluxes on optically selected [MaxBCG](../entities/maxbcg.md) clusters.[^sehgal-2013]
- [Miscentering](../concepts/miscentering.md) — positional offsets between BCGs and SZ gas peaks reduce high-resolution stacked SZ fluxes.[^sehgal-2013]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — alters cluster gas fractions, SZE scaling relations, and thermal SZE–**CMB Lensing** (`concepts/cmb-lensing`, candidate) correlations in [FLAMINGO](../entities/flamingo.md).[^schaye-2023]
- [Multiwavelength X-Ray & SZ Overview](../overviews/multiwavelength-xray-sz.md) — synthesizes X-ray and SZ cluster calibration across surveys.

## Source History
- [schaye-2023](../sources/schaye-2023.md) — introduces [FLAMINGO](../entities/flamingo.md) full-sky thermal/kinematic SZE lightcone maps and validates low-$z$ SZE scaling relations and thermal SZE–CMB lensing cross-correlations.
- [huang-2020](../sources/huang-2020.md) — presents the [SPTpol](../entities/sptpol.md) 100 deg$^2$ SZ-selected cluster catalog extending to lower masses and higher redshifts ($z_{\rm{med}} = 0.60$).
- [marinacci-2018](../sources/marinacci-2018.md) — demonstrates that [IllustrisTNG](../entities/illustristng.md) MHD clusters reproduce observed radio power–$Y_{500}$ scaling relations.
- [rossetti-2017](../sources/rossetti-2017.md) — compares cool-core fractions between [Planck](../entities/planck.md) SZ-selected and ME-MACS X-ray-selected clusters.
- [bocquet-2015](../sources/bocquet-2015.md) — jointly constrains cosmology and SZE scaling parameters ($A_{\textrm{SZ}}$, $B_{\textrm{SZ}}$, $C_{\textrm{SZ}}$) on 100 [SPT-SZ](../entities/spt-sz.md) clusters.
- [benson-2013](../sources/benson-2013.md) — constrains $\Lambda$CDM and extensions from 18 [SPT-SZ](../entities/spt-sz.md) clusters calibrated with X-ray $Y_X$ measurements.
- [sehgal-2013](../sources/sehgal-2013.md) — stacks [ACT](../entities/act.md) SZ maps on [MCXC](../entities/mcxc.md) X-ray and [MaxBCG](../entities/maxbcg.md) optical clusters to test $Y_{500}$ scaling and miscentering.
- [bonamente-2006](../sources/bonamente-2006.md) — combines **OVRO** (`entities/ovro`, candidate)/**BIMA** (`entities/bima`, candidate) SZE visibilities with [Chandra X-ray Observatory](../entities/chandra.md) data to measure $D_A(z)$ and $H_0$.

[^benson-2013]: Cosmological Constraints from Sunyaev-Zel'dovich-selected Clusters with X-Ray Observations in the First 178 deg<SUP>2</SUP> of the South Pole Telescope Survey. human:benson-b-a. 2013.
[^bocquet-2015]: Mass Calibration and Cosmological Analysis of the SPT-SZ Galaxy Cluster Sample Using Velocity Dispersion σ<SUB> v </SUB> and X-Ray Y <SUB>X</SUB> Measurements. human:bocquet-s. 2015.
[^bonamente-2006]: Determination of the Cosmic Distance Scale from Sunyaev-Zel'dovich Effect and Chandra X-Ray Measurements of High-Redshift Galaxy Clusters. human:bonamente-massimiliano. 2006.
[^huang-2020]: Galaxy Clusters Selected via the Sunyaev-Zel'dovich Effect in the SPTpol 100-square-degree Survey. human:huang-n. 2020.
[^marinacci-2018]: First results from the IllustrisTNG simulations: radio haloes and magnetic fields. human:marinacci-federico. 2018.
[^rossetti-2017]: The cool-core state of Planck SZ-selected clusters versus X-ray-selected samples: evidence for cool-core bias. human:rossetti-m. 2017.
[^schaye-2023]: The FLAMINGO project: cosmological hydrodynamical simulations for large-scale structure and galaxy cluster surveys. human:schaye-joop. 2023.
[^sehgal-2013]: The Atacama Cosmology Telescope: Relation Between Galaxy Cluster Optical Richness and Sunyaev-Zel'dovich Effect. human:neelima-sehgal. 2013.
