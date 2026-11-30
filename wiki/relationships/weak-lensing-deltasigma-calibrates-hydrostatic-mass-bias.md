---
type: Relationship
title: "Weak Lensing Calibration of Hydrostatic Mass Bias"
description: "Weak gravitational lensing shear and excess surface mass density measurements provide an empirical absolute mass scale to calibrate the hydrostatic mass bias (1 - b) of X-ray and Sunyaev-Zel'dovich galaxy cluster mass estimates."
tags: ["cluster-cosmology", "weak-lensing", "mass-calibration"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
relation: "calibrates"
between: ["concepts/weak-lensing-deltasigma", "concepts/hydrostatic-mass-bias"]
sources:
  - id: "aymerich-2026"
    resource: "../sources/aymerich-2026.md"
    title: "Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations"
    author: "human:aymerich-g"
    last_modified: 2026-01-01T00:00:00Z
  - id: "gruen-2014"
    resource: "../sources/gruen-2014.md"
    title: "Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys"
    author: "human:gruen-d"
    last_modified: 2014-01-01T00:00:00Z
  - id: "hoekstra-2015"
    resource: "../sources/hoekstra-2015.md"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra-henk"
    last_modified: 2015-01-01T00:00:00Z
  - id: "miyatake-2019"
    resource: "../sources/miyatake-2019.md"
    title: "Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey"
    author: "human:miyatake-hironao"
    last_modified: 2019-01-01T00:00:00Z
  - id: "planck-2014b"
    resource: "../sources/planck-2014b.md"
    title: "Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2014-01-01T00:00:00Z
  - id: "planck-2016b"
    resource: "../sources/planck-2016b.md"
    title: "Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts"
    author: "human:planck-collaboration"
    last_modified: 2016-01-01T00:00:00Z
  - id: "shin-2026"
    resource: "../sources/shin-2026.md"
    title: "Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data"
    author: "human:shin-t"
    last_modified: 2026-01-01T00:00:00Z
  - id: "von-der-linden-2014b"
    resource: "../sources/von-der-linden-2014b.md"
    title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
    author: "human:von-der-linden-anja"
    last_modified: 2014-01-01T00:00:00Z
---

# Weak Lensing Calibration of Hydrostatic Mass Bias

## Summary
[Weak-lensing tangential shear and excess surface mass density ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) measurements probe the total projected gravitational potential of galaxy clusters without relying on assumptions of intracluster gas hydrostatic equilibrium, making them the primary empirical anchor for calibrating the [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) parameter $(1-b) \equiv M_{\rm HSE}/M_{\rm true}$ (or $M_{\rm SZ}/M_{\rm WL}$) in X-ray and Sunyaev-Zel'dovich (SZ) cluster surveys.[^von-der-linden-2014b][^miyatake-2019][^shin-2026] Because X-ray-calibrated SZ scaling relations exhibit a strong degeneracy between $(1-b)$ and cosmological parameters ($\Omega_{\rm m}$, $\sigma_8$, and $S_8$) in [Cluster Cosmology](../concepts/cluster-cosmology.md), weak-lensing mass calibration breaks this degeneracy and directly regulates the level of [S8 Tension](../concepts/s8-tension.md) between SZ cluster number counts and primary cosmic microwave background (CMB) anisotropies.[^planck-2014b][^planck-2016b][^aymerich-2026]

Across a decade of observations—from early targeted follow-up of [Planck](../entities/planck.md) and [SPT-SZ](../entities/spt-sz.md) clusters to wide-field stacked shear analyses combining [DES Y3](../entities/des-y3.md) and [HSC](../entities/hsc.md) with [ACT](../entities/act.md) and [Planck](../entities/planck.md) samples—weak-lensing calibrations have progressively moved from single constant-ratio estimates toward forward-modeled profile fits that test mass and redshift evolution in $(1-b)$.[^gruen-2014][^hoekstra-2015][^miyatake-2019][^aymerich-2026][^shin-2026] While earlier calibrations found $(1-b) \approx 0.69\text{--}0.76$, recent joint [DES Y3](../entities/des-y3.md) shear calibrations report $(1-b) = 0.844^{+0.055}_{-0.062}$ for [Planck](../entities/planck.md) PSZ2 (with evidence for mass evolution) and $1-b = 0.74^{+0.06}_{-0.05}$ for [ACT](../entities/act.md) DR5 (with significant redshift evolution).[^von-der-linden-2014b][^hoekstra-2015][^aymerich-2026][^shin-2026]

## Key Differences
*(Mechanism and Cosmological Impact)*

- **Breaking the mass-cosmology degeneracy:** In [Planck](../entities/planck.md) SZ cluster counts, systematic uncertainty in the $Y\text{--}M$ scaling relation and [Halo Mass Function](../concepts/halo-mass-function.md) exceeds statistical errors, and assuming $(1-b) = 0.8$ yields roughly twice as few clusters as predicted by primary CMB cosmology.[^planck-2014b] Weak-lensing priors on $(1-b)$ anchor the absolute mass scale directly, shifting cluster-inferred $(\Omega_{\rm m}, \sigma_8)$ along the degeneracy direction without invoking non-minimal neutrino masses ($\sum m_\nu$) or missing clusters.[^von-der-linden-2014b][^planck-2016b]
- **Impact on CMB vs. cluster tension:** Adopting a lower $(1-b)$ (larger hydrostatic bias) from **Weighing the Giants (WtG)** (`entities/wtg`, candidate) reduces the [Planck](../entities/planck.md) SZ–primary CMB tension to just over $1\sigma$, whereas higher $(1-b)$ estimates leave tension up to $3.7\sigma$ in 2015 analyses.[^planck-2016b] More recently, simultaneous calibration of [Planck](../entities/planck.md) PSZ2 counts with [DES Y3](../entities/des-y3.md) shear profiles and [Chandra](../entities/chandra.md) hydrostatic masses finds $(1-b) = 0.844^{+0.055}_{-0.062}$ and only a mild $1.6\sigma$ tension with [Planck](../entities/planck.md) 2020 primary CMB ($S_8 = 0.791^{+0.023}_{-0.021}$ vs. $0.832 \pm 0.013$), while revealing a $2.9\sigma$ tension with [SRG/eROSITA](../entities/erosita.md) eRASS1 despite consistent mass calibration.[^aymerich-2026]
- **Evolution from ratio averages to forward-modeled stacked profiles:** Early studies compared individual weak-lensing $M_{500}$ masses against SZ mass proxies via ensemble ratios $\langle M_{\rm SZ}/M_{\rm WL} \rangle$, whereas modern wide-field analyses forward-model individual cluster shear profiles—incorporating the selection function, mass-observable scaling, [Miscentering](../concepts/miscentering.md), [Photometric Redshifts](../concepts/photometric-redshifts.md), and [Baryonic Feedback](../concepts/baryonic-feedback.md)—before stacking so the observed shear data vector remains independent of model parameters.[^von-der-linden-2014b][^miyatake-2019][^shin-2026]

## Evidence
- **Planck baseline vs. joint CMB fit (2013):** Using an X-ray-calibrated $Y\text{--}M$ relation with simulation-motivated $(1-b) = 0.8^{+0.2}_{-0.1}$ over 189 [Planck](../entities/planck.md) clusters ($\mathrm{S/N} > 7$) gives $\sigma_8(\Omega_{\rm m}/0.27)^{0.3} = 0.78 \pm 0.01$, whereas jointly fitting primary CMB and SZ counts requires $(1-b) = 0.59 \pm 0.05$.[^planck-2014b]
- **Weighing the Giants (WtG) calibration of Planck:** Comparing WtG weak-lensing $M_{500}$ masses (7% systematic precision across 51 [RASS](../entities/rass.md)-selected clusters) to [Planck](../entities/planck.md) masses yields $\langle M_{\rm Planck}/M_{\rm WtG} \rangle = 0.688^{+0.056}_{-0.050}\,\mathrm{(stat)} \pm 0.049\,\mathrm{(syst)}$ ($\pm 0.072$ combined) across 22 cosmology clusters and $0.698^{+0.039}_{-0.037}\,\mathrm{(stat)} \pm 0.049\,\mathrm{(syst)}$ ($\pm 0.062$ combined) across 38 overlapping clusters, $\sim 1.6\sigma$ below $(1-b) = 0.8$, alongside 95% confidence evidence for a mass-dependent bias with power-law slope $0.76^{+0.39}_{-0.20}$.[^von-der-linden-2014b]
- **CCCP recalibration of Planck:** Revisiting 50 massive clusters ($0.15 < z < 0.55$) in the **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) with GEMS-based KSB shape calibration ($\le 2\%$ residual bias) and 29-band [COSMOS](../entities/cosmos.md) + UltraVISTA source [Photometric Redshifts](../concepts/photometric-redshifts.md) lowers CCCP masses by $\sim 4\%$, yielding $1-b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ across 37 overlapping [Planck](../entities/planck.md) clusters and masses $8 \pm 4\%$ lower than WtG ($6\%$ when matched to WtG $n(z)$) across 18 shared clusters.[^hoekstra-2015]
- **WISCy (WFI + CFHTLS) SZ sample:** Weak-lensing masses for 12 SZ clusters ($0.10 < z < 0.69$) from [SPT-SZ](../entities/spt-sz.md) and [Planck](../entities/planck.md) (including four analyzed with [CFHTLS](../entities/cfhtls.md) imaging) agree with hydrostatic X-ray masses with zero mean bias and $< 20\%$ intrinsic scatter, but 5 [Planck](../entities/planck.md) clusters disagree at $2.5\sigma$ with the [Planck](../entities/planck.md) 2013 mass-observable slope ($B = 0.76^{+0.20}_{-0.20}$ vs. $1.79$).[^gruen-2014]
- **Planck 2015 multi-probe priors:** Across 439 PSZ2 clusters ($\mathrm{S/N} \ge 6$) modeled with a 2D $(z, \mathrm{S/N})$ likelihood in **CosmoMC** (`entities/cosmomc`, candidate), WtG and CCCP weak-lensing priors differ by $\sim 1\sigma$ and bracket CMB–cluster tensions from slightly above $1\sigma$ (WtG) to $3.7\sigma$ for the highest $(1-b)$ estimate.[^planck-2016b]
- **ACTPol $\times$ HSC S16A:** Stacked weak-lensing calibration of 8 [ACT](../entities/act.md) ACTPol clusters ($\mathrm{SNR}_{2.4} > 5$, $0.186 \le z \le 1.004$, $\langle z_l \rangle = 0.43$) in 29.5 deg$^2$ of [HSC](../entities/hsc.md) S16A imaging (stacked $S/N = 11.1$) yields $1-b = M_{\rm SZ}/M_{\rm WL} = 0.74^{+0.13}_{-0.12}$ after converting $M_{\rm 200m}$ to $M_{\rm 500c}$.[^miyatake-2019]
- **Planck PSZ2 $\times$ DES Y3 + Chandra:** Jointly fitting 439 [Planck](../entities/planck.md) PSZ2 counts with [Chandra](../entities/chandra.md) hydrostatic masses and [DES Y3](../entities/des-y3.md) shear profiles (with `BPZ` [Photometric Redshifts](../concepts/photometric-redshifts.md) and visual BCG centres) plus BAO gives $(1-b) = 0.844^{+0.055}_{-0.062}$ and $S_8 = 0.791^{+0.023}_{-0.021}$; freeing a mass-evolving bias is favoured by the data and yields $(1-b) = 0.850^{+0.055}_{-0.062}$, slope $\alpha = 0.272 \pm 0.094$, and $S_8 = 0.814^{+0.019}_{-0.020}$.[^aymerich-2026]
- **ACT DR5 $\times$ DES Y3:** Forward-modeling 443 [ACT](../entities/act.md) DR5 clusters ($\mathrm{SNR}_{2.4} > 5.5$, $0.15 \le z \le 0.70$) across $\sim 4100\ \mathrm{deg}^2$ of [DES Y3](../entities/des-y3.md) shear gives a constant $1-b = 0.74^{+0.06}_{-0.05}$, but separate redshift fits find $1-b = 0.81^{+0.08}_{-0.06}$ at $z \in [0.15, 0.43]$ and $1-b = 0.58^{+0.06}_{-0.05}$ at $z \in [0.43, 0.70]$—revealing increasing bias with redshift at $99.95\%$ significance (power-law slope $1.8^{+0.6}_{-0.5}$) and no significant mass trend.[^shin-2026]

## Tradeoffs / Physical Mechanism
- **Shape and photometric-redshift systematics:** Source redshift distribution ($n(z)$) uncertainty dominates the systematic budget in weak-lensing mass calibration—producing a $4.2\%$ total systematic error on CCCP projected masses at $z=0.2$ that rises to $8.5\%$ at $z=0.55$, alongside a $2\%$ density-profile deprojection error on $M_{500}$—while image simulations for shear calibration must include faint unresolved galaxies at least $1.5\text{ mag}$ below the source magnitude limit ($22 < m_r < 25$) to keep residual multiplicative shear bias $\le 2\%$.[^hoekstra-2015] Modern [DES Y3](../entities/des-y3.md) calibrations explicitly marginalize over multiplicative shear bias, [Photometric Redshifts](../concepts/photometric-redshifts.md) uncertainties, and cluster-member boost factors.[^aymerich-2026][^shin-2026]
- **Density profile, baryonic feedback, and fitting methodology:** Comparing analytic NFW, [Dark Emulator](../entities/dark-emulator.md), and hydrodynamic [Baryonic Feedback](../concepts/baryonic-feedback.md) profiles on ACTPol $\times$ [HSC](../entities/hsc.md) clusters yields $\langle M_{\rm WL} \rangle = 4.02^{+0.65}_{-0.61}$, $3.89^{+0.61}_{-0.57}$, and $3.55^{+0.63}_{-0.48} \times 10^{14}\,\mathrm{M}_\odot$ respectively—a 10% modeling difference between [Dark Emulator](../entities/dark-emulator.md) and baryonic simulations—while fitting a single mass bin rather than the full stacked model introduces a 3–7% bias.[^miyatake-2019] To absorb baryonic uncertainties, [ACT](../entities/act.md) DR5 $\times$ [DES Y3](../entities/des-y3.md) incorporates a generalized NFW (gNFW) baryonic feedback prescription at the model level.[^shin-2026]
- **Cluster centering, projection, and X-ray calibration offsets:** Unmodeled [Miscentering](../concepts/miscentering.md) and [Projection Effects](../concepts/projection-effects.md) (including projected halo elongation, where excess SZ mass relative to weak-lensing mass correlates with BCG ellipticity) bias individual and stacked weak-lensing mass inferences if not modeled against X-ray centres and neighbouring structures.[^gruen-2014][^aymerich-2026][^shin-2026] Furthermore, because X-ray-anchored SZ mass proxies inherit telescope-specific calibrations, apparent mass-dependent trends in $(1-b)$ can reflect temperature-dependent X-ray calibration offsets between [XMM-Newton](../entities/xmm-newton.md) and [Chandra](../entities/chandra.md) at high cluster temperatures.[^von-der-linden-2014b]

## Related
- [Weak-Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Calibrating observable measuring total projected cluster mass profiles.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Target parameter $(1-b) = M_{\rm HSE}/M_{\rm true}$ calibrated by weak lensing.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Broader framework combining weak lensing, X-ray, and SZ observables ([Multiwavelength Calibration Calibrates Cluster Cosmology](../relationships/multiwavelength-calibration-calibrates-cluster-cosmology.md)).
- [Cluster Cosmology](../concepts/cluster-cosmology.md) and [S8 Tension](../concepts/s8-tension.md) — Cosmological inference stabilized by $(1-b)$ calibration.
- [Miscentering](../concepts/miscentering.md), [Photometric Redshifts](../concepts/photometric-redshifts.md), [Baryonic Feedback](../concepts/baryonic-feedback.md), and [Projection Effects](../concepts/projection-effects.md) — Primary astrophysical and observational systematics in weak-lensing mass calibration ([Projection Effects Biases Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md)).
- [Planck](../entities/planck.md), [ACT](../entities/act.md), [SPT-SZ](../entities/spt-sz.md), [DES Y3](../entities/des-y3.md), [HSC](../entities/hsc.md), [Chandra](../entities/chandra.md), and [XMM-Newton](../entities/xmm-newton.md) — Core surveys and observatories in the calibration chain.

## Source History
- [aymerich-2026](../sources/aymerich-2026.md) — Joint [Planck](../entities/planck.md) PSZ2 + [Chandra](../entities/chandra.md) + [DES Y3](../entities/des-y3.md) shear calibration finding $(1-b) = 0.844^{+0.055}_{-0.062}$ and evidence for mass evolution ($\alpha = 0.272 \pm 0.094$).
- [shin-2026](../sources/shin-2026.md) — Forward-modeled [ACT](../entities/act.md) DR5 $\times$ [DES Y3](../entities/des-y3.md) calibration finding constant $1-b = 0.74^{+0.06}_{-0.05}$ and significant redshift evolution (slope $1.8^{+0.6}_{-0.5}$).
- [miyatake-2019](../sources/miyatake-2019.md) — Stacked [HSC](../entities/hsc.md) S16A calibration of 8 ACTPol clusters yielding $1-b = 0.74^{+0.13}_{-0.12}$ and quantifying NFW, [Dark Emulator](../entities/dark-emulator.md), and baryonic profile differences.
- [planck-2016b](../sources/planck-2016b.md) — [Planck](../entities/planck.md) 2015 SZ cluster cosmology incorporating WtG and CCCP weak-lensing $(1-b)$ priors into a 2D $(z, \mathrm{S/N})$ likelihood.
- [hoekstra-2015](../sources/hoekstra-2015.md) — Recalibrated CCCP weak-lensing masses yielding $1-b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ for 37 [Planck](../entities/planck.md) clusters and quantifying shape and photo-$z$ systematic budgets.
- [gruen-2014](../sources/gruen-2014.md) — WFI and [CFHTLS](../entities/cfhtls.md) weak-lensing calibration of 12 [SPT-SZ](../entities/spt-sz.md) and [Planck](../entities/planck.md) clusters finding hydrostatic X-ray consistency and tension with the [Planck](../entities/planck.md) 2013 mass slope.
- [von-der-linden-2014b](../sources/von-der-linden-2014b.md) — WtG weak-lensing calibration of [Planck](../entities/planck.md) clusters finding $\langle M_{\rm Planck}/M_{\rm WtG} \rangle = 0.688 \pm 0.072$ (22 cosmology clusters) and $0.698 \pm 0.062$ (38 clusters).
- [planck-2014b](../sources/planck-2014b.md) — [Planck](../entities/planck.md) 2013 SZ cluster count baseline establishing the $(1-b) = 0.8$ vs. $0.59 \pm 0.05$ CMB–cluster discrepancy.

[^aymerich-2026]: Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations. Aymerich, G. 2026.
[^gruen-2014]: Weak lensing analysis of SZ-selected clusters of galaxies from the SPT and Planck surveys. Gruen, D. 2014.
[^hoekstra-2015]: The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses. Hoekstra, Henk. 2015.
[^miyatake-2019]: Weak-lensing Mass Calibration of ACTPol Sunyaev-Zel’dovich Clusters with the Hyper Suprime-Cam Survey. Miyatake, Hironao. 2019.
[^planck-2014b]: Planck 2013 results. XX. Cosmology from Sunyaev-Zeldovich cluster counts. Planck Collaboration. 2014.
[^planck-2016b]: Planck 2015 results. XXIV. Cosmology from Sunyaev-Zeldovich cluster counts. Planck Collaboration. 2016.
[^shin-2026]: Weak Lensing Mass Calibration of the ACT DR5 Galaxy Clusters with the DES Year 3 Weak Lensing Data. Shin, T. 2026.
[^von-der-linden-2014b]: Robust weak-lensing mass calibration of Planck galaxy clusters. von der Linden, Anja. 2014.
