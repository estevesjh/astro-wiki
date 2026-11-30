---
type: Overview
title: "Optical Selection Bias & Projection Effects"
description: "Synthesis of line-of-sight projection effects, anisotropic lensing and clustering boosts, percolation, halo triaxiality, cluster miscentering, and analytical or simulation-based forward modeling across optical cluster finders."
tags: ["overview", "optical-selection-bias"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:51:16Z }
sources:
  - id: "wu-2022"
    resource: "../sources/wu-2022.md"
    title: "Optical selection bias and projection effects in stacked galaxy cluster weak lensing"
    author: "human:wu-hao-yi"
    last_modified: 2022-01-01T00:00:00Z
  - id: "giles-2022"
    resource: "../sources/giles-2022.md"
    title: "The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations"
    author: "human:giles-p-a"
    last_modified: 2022-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
  - id: "sunayama-2023"
    resource: "../sources/sunayama-2023.md"
    title: "Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters"
    author: "human:sunayama-tomomi"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zhang-2023"
    resource: "../sources/zhang-2023.md"
    title: "Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses"
    author: "human:zhang-zhuowen"
    last_modified: 2023-01-01T00:00:00Z
  - id: "zeng-2023"
    resource: "../sources/zeng-2023.md"
    title: "Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations"
    author: "human:zeng-chenxiao"
    last_modified: 2023-01-01T00:00:00Z
  - id: "fu-2024"
    resource: "../sources/fu-2024.md"
    title: "Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions"
    author: "human:fu-shenming"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "sunayama-2024"
    resource: "../sources/sunayama-2024.md"
    title: "Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements"
    author: "human:sunayama-tomomi"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zhou-2024"
    resource: "../sources/zhou-2024.md"
    title: "Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data"
    author: "human:zhou-conghao"
    last_modified: 2024-01-01T00:00:00Z
  - id: "esteves-2025"
    resource: "../sources/esteves-2025.md"
    title: "Copacabana: a probabilistic membership assignment method for galaxy clusters"
    author: "human:esteves-j-h"
    last_modified: 2025-01-01T00:00:00Z
  - id: "myles-2025"
    resource: "../sources/myles-2025.md"
    title: "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI"
    author: "human:myles-j"
    last_modified: 2025-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "benoist-2025"
    resource: "../sources/benoist-2025.md"
    title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
    author: "human:benoist-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "hopp-2026"
    resource: "../sources/hopp-2026.md"
    title: "X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates"
    author: "human:hopp-christopher"
    last_modified: 2026-01-01T00:00:00Z
  - id: "costanzi-2026"
    resource: "../sources/costanzi-2026.md"
    title: "Forward analytical model for the optical selection bias on galaxy cluster lensing profiles"
    author: "human:costanzi-m"
    last_modified: 2026-01-01T00:00:00Z
---

# Optical Selection Bias & Projection Effects

## Big Picture

Optical [Cluster Cosmology](../concepts/cluster-cosmology.md) relies on wide-field imaging surveys to measure cluster abundances and calibrate the [Mass-Richness Relation](../concepts/mass-richness-relation.md) via stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md), yet selecting clusters in projected photometric space introduces systematic biases that correlate observed [Cluster Richness](../concepts/cluster-richness.md) ($\lambda$) with the line-of-sight (LOS) mass distribution.[^wu-2022][^zhou-2024][^costanzi-2026] Because photometric redshift uncertainties ($\sigma_z \sim 0.01$ or larger) admit foreground and background galaxies into the cluster aperture, [Projection Effects](../concepts/projection-effects.md) preferentially select dark matter halos aligned with filaments and correlated large-scale structure (LSS) along the LOS, inducing an [Optical Selection Bias](../concepts/optical-selection-bias.md) that boosts stacked surface mass density $\Sigma(R)$ and excess surface density $\Delta\Sigma(R)$ by $\sim 10\text{--}20\%$ (and up to $20\text{--}40\%$ in [Euclid](../entities/euclid.md) `RICH-CL` forward-modeling tests) near the one-halo to two-halo transition at $R \sim 1\,h^{-1}\mathrm{Mpc}$, as well as boosting large-scale clustering amplitudes by $\sim 20\text{--}30\%$.[^wu-2022][^sunayama-2023][^euclid-2026][^costanzi-2026]

Recent work across simulations, spectroscopy, and multiwavelength cross-calibration has shifted the field from treating selection bias as an empirical nuisance to decomposing its physical drivers and building predictive forward models.[^wu-2022][^sunayama-2024][^euclid-2026][^costanzi-2026] Mock studies on [Buzzard](../entities/buzzard.md) demonstrate that correlated LSS and spurious interlopers within $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ along the LOS—rather than halo concentration or **Halo Triaxiality** (`concepts/halo-triaxiality`, candidate) orientation—are the dominant source of lensing selection bias, while triaxial orientation produces a smaller, independent $1\text{--}5\%$ positive mass bias peaking at mid-to-high richness.[^wu-2022][^zhang-2023] Spectroscopic follow-up with [DESI](../entities/desi.md) and [BOSS](../entities/boss.md), halo-matching in [Cardinal](../entities/cardinal.md), and archival X-ray calibration with [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) further quantify how projection contamination rises sharply at low richness and higher redshift while [Miscentering](../concepts/miscentering.md) remains a modest, richness-independent $10\text{--}20\%$ effect.[^sunayama-2023][^kelly-2024][^myles-2025][^cao-2025] Together with non-red-sequence finders ([WaZP](../entities/wazp.md), [PzWav](../entities/pzwav.md)), probabilistic all-galaxy membership estimators (**Copacabana** (`entities/copacabana`, candidate)), analytical projection-lensing models, and joint optical–SZE/clustering self-calibration, incorporating these systematics recovers unbiased cosmological constraints consistent with *Planck* 2018 ($S_8 = 0.816^{+0.041}_{-0.039}$ in [SDSS](../entities/sdss.md) $\times$ [HSC-Y3](../entities/hsc-y3.md)).[^werner-2023][^zeng-2023][^sunayama-2024][^zhou-2024][^benoist-2025][^esteves-2025][^costanzi-2026]

## Key Concepts

- [Projection Effects](../concepts/projection-effects.md) — Unassociated foreground and background galaxies along the LOS contaminate photometric richness estimates within depths up to $\pm 20\text{--}60\,h^{-1}\mathrm{Mpc}$ (modeled best in [SDSS](../entities/sdss.md) by a quadratic projection kernel of width $q_{\rm proj} \approx 180\,h^{-1}\mathrm{Mpc}$ rather than a top-hat), causing the main dark matter halo's median richness share in [Cardinal](../entities/cardinal.md) to fall from $92\%$ ($\lambda > 60$) to $67\%$ ($\lambda \in [20, 30)$) at $z \approx 0.3$ and down to $26\%$ ($\approx 20\%$ clean clusters) for $\lambda \in [20, 30)$ at $z \in [0.5, 0.65)$.[^wu-2022][^cao-2025][^lee-2025] Spectroscopic matching in [DESI](../entities/desi.md) DR2 + [SDSS](../entities/sdss.md) DR17 confirms that the projected interloper fraction $f_{\mathrm{proj}}$ is more than twice as large at low richness as at high richness and increases by up to $25\%$ from $z \sim 0.1$ to $z \sim 0.2$, with fainter galaxies more frequently residing far behind clusters.[^myles-2025]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — At fixed halo mass, residuals of $\ln\lambda$ and $\ln\Sigma(r_p)$ are positively correlated ($r(r_p) > 0$), inflating stacked weak-lensing profiles of richness-selected samples by $10\text{--}20\%$ near $r_p \approx 1\,\mathrm{pMpc}$ in [Buzzard](../entities/buzzard.md) and $20\text{--}40\%$ near $R \simeq 1\,h^{-1}\mathrm{Mpc}$ in **CosmoPostProcess** (`entities/cosmopostprocess`, candidate).[^wu-2022][^euclid-2026][^costanzi-2026] Contrary to early expectations, counts-in-cylinders mocks in **Abacus Cosmos** (`entities/abacus-cosmos`, candidate) show that selection bias persists even in 3D cluster–matter correlations $\xi_{\mathrm{cm}}(r)$ out to $\sim 100\,h^{-1}\mathrm{Mpc}$.[^zeng-2023]
- **Anisotropic Boost** (`concepts/anisotropic-boost`, candidate) — Preferential selection of LOS-aligned filaments boosts projected cluster clustering and lensing amplitudes relative to isotropic halos; cross-correlating 8,648 [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) clusters with [BOSS](../entities/boss.md) DR12 LOWZ galaxies via the $\pi_{\max}$-dependent ratio $w_{p,\mathrm{cg}}/w_{p,\mathrm{gg}}$ yields a cosmology-independent boost $\alpha \approx 20\%$ across most richness bins, rising to $\alpha = 55 \pm 15\%$ at $30 \le \lambda \le 40$.[^sunayama-2023]
- **Halo Triaxiality** (`concepts/halo-triaxiality`, candidate) — [redMaPPer](../entities/redmapper.md) preferentially selects halos whose major axes align along the LOS without biasing intrinsic halo ellipticity or prolateness, inducing a Cauchy-shaped "bottleneck" distortion across the 1h–2h $\Delta\Sigma(R)$ transition and a $1\text{--}5\%$ positive mass bias that weakens at low richness and shows null correlation with miscentering or LOS projection.[^zhang-2023] In observations, stacking [DES-Y3](../entities/des-y3.md) weak lensing and [DECaLS](../entities/decals.md) galaxy density along Central Galaxy major and minor axes reveals $\gtrsim 2\text{--}3\sigma$ splits ($\sim \pm 10\text{--}20\%$ from $0.4$ to $10\text{--}20\,\mathrm{Mpc}$) with a "necking" feature near the [Splashback Radius](../concepts/splashback-radius.md) ($\sim 2\text{--}4\,\mathrm{Mpc}$).[^fu-2024]
- [Miscentering](../concepts/miscentering.md) — Offsets between the optically chosen central galaxy and the gravitational potential minimum suppress the inner weak-lensing profile ($r \lesssim 0.1\text{--}0.5\,h^{-1}\mathrm{Mpc}$) and couple non-trivially with [Baryonic Feedback](../concepts/baryonic-feedback.md).[^euclid-2026] Archival [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) calibration of [DES-Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters finds $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$) with no significant richness or redshift trend, attributing $\sim 40\%$ of miscentered cases to survey masking or bright stars that remove the true central galaxy.[^kelly-2024] In massive systems ($\lambda \ge 120$), split central probabilities ($P0 < 0.98$, top-two BCG separation $\ge 0.95'$) also cleanly select active post-pericenter binary mergers, while in [DES-Y6](../entities/des-y6.md) [WaZP](../entities/wazp.md) optical–SZE offsets follow a two-component Rayleigh distribution consistent with instrument beams once multi-counterpart blends are removed.[^benoist-2025][^hopp-2026]
- [Percolation](../concepts/percolation.md) — Cluster-finder masking and halo-mass-ranked percolation along the LOS govern how richness is partitioned among nearby halos (typically one main halo and two projected halos account for $>80\%$ of a cluster's richness in [Cardinal](../entities/cardinal.md)) and enter directly into counts-in-cylinders forward models alongside [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) prescriptions.[^zeng-2023][^cao-2025][^lee-2025]
- [Cluster Richness](../concepts/cluster-richness.md) and **Stellar Mass Proxy** (`concepts/stellar-mass-proxy`, candidate) — Standard red-sequence richness ($\lambda$) contrasts with red-sequence-independent density peaks ([WaZP](../entities/wazp.md), [PzWav](../entities/pzwav.md)) and Bayesian all-galaxy membership weights (**Copacabana** (`entities/copacabana`, candidate)), where a probability-weighted total stellar mass proxy $\mu_\star$ evaluated within a photometrically inferred $R_{200c}^{\rm HOD}$ ($30\%$ precision) achieves $0.06\,\mathrm{dex}$ accuracy in the $\mu_\star$–$M_{200c}$ relation at [Rubin/LSST](../entities/rubin-lsst.md)-like [Photometric Redshifts](../concepts/photometric-redshifts.md).[^werner-2023][^benoist-2025][^esteves-2025]
- Forward Analytical & Simulation Modeling — Analytical forward models now compute $\Delta^{\rm prj} = \lambda^{\rm ob} - \lambda^{\rm tr}$ and the resulting LOS-integrated two-halo profile $\langle \Sigma^{\rm prj}(R) \rangle$ without free parameters via a closed-form scale-dependent optical cluster bias $b_{\lambda^{\rm ob}}(\theta)$ (whose $R=0$ amplitude at $\lambda^{\rm ob}=20, z^{\rm ob}=0.5$ is $2.1\times$ the effective mass-averaged bias) and a double power-law approximation for likelihoods, complementing particle-level simulation emulators like **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) and [Dark Emulator](../entities/dark-emulator.md).[^sunayama-2024][^euclid-2026][^costanzi-2026]

## Key Entities

- [redMaPPer](../entities/redmapper.md) — The primary red-sequence optical cluster finder benchmarked across [SDSS](../entities/sdss.md), [DES-Y1](../entities/des-y1.md), [DES-Y3](../entities/des-y3.md), [Buzzard](../entities/buzzard.md), and [Cardinal](../entities/cardinal.md) for projection bias, anisotropic boosts, triaxiality, X-ray [Miscentering](../concepts/miscentering.md), merger selection, and [DESI](../entities/desi.md) spectroscopy.[^wu-2022][^giles-2022][^sunayama-2023][^zhang-2023][^fu-2024][^kelly-2024][^sunayama-2024][^myles-2025][^cao-2025][^hopp-2026]
- [WaZP](../entities/wazp.md) — Wavelet Z Photometric cluster finder applied to $z$-band [DES-Y6](../entities/des-y6.md) photometry with [DNF](../entities/dnf.md) photo-$z$'s without assuming a red sequence, yielding 417k clusters ($\lambda \ge 5$, $z \le 1.32$; 33k $\lambda > 25$ cosmological subset) with high SZE completeness and two-component Rayleigh centering relative to [SPT-SZ](../entities/spt-sz.md) and [ACT](../entities/act.md).[^benoist-2025]
- [PzWav](../entities/pzwav.md) — Geometrical Difference-of-Gaussians ($0.5$ and $1.4\,\mathrm{Mpc}$) peak finder weighted by full [BPZ](../entities/bpz.md) $P(z)$ distributions without red-sequence or luminosity-function priors, detecting 4,499 groups and clusters over $273\,\mathrm{deg}^2$ of **S-PLUS** (`entities/s-plus`, candidate) DR1 at $>80\%$ completeness and $>75\%$ purity ($S/N > 3.3$).[^werner-2023]
- **Copacabana** (`entities/copacabana`, candidate) — Cluster-finder-independent Bayesian membership assignment framework using photo-$z$, colors (with local $4\text{--}6\,\mathrm{Mpc}$ KDE background subtraction), and NFW radial PDFs inside $R_{200c}^{\rm HOD}$ for both red and blue galaxies, achieving $81\text{--}89\%$ membership accuracy on [Buzzard](../entities/buzzard.md) and defining the stellar mass proxy $\mu_\star$.[^esteves-2025]
- **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) & **RICH-CL** (`entities/rich-cl`, candidate) — [Euclid](../entities/euclid.md) DR1 simulation-calibrated forward-modeling pipeline combining **Flagship2** (`entities/flagship2`, candidate)-calibrated HODs, neural-network emulation of `RICH-CL`, projected-density centering, and [Magneticum](../entities/magneticum.md)-calibrated baryonic corrections on **PICCOLO** (`entities/piccolo`, candidate) $N$-body suites (matching hydrodynamical $\Delta\Sigma$ within $2\%$ over $0.1\text{--}5\,h^{-1}\mathrm{Mpc}$).[^euclid-2026]
- Synthetic & Calibration Infrastructure — [Buzzard](../entities/buzzard.md), [Cardinal](../entities/cardinal.md) (matched to [Rockstar](../entities/rockstar.md) halos), **Uchuu** (`entities/uchuu`, candidate), **Abacus Cosmos** (`entities/abacus-cosmos`, candidate), and [Dark Emulator](../entities/dark-emulator.md) provide mock truth for projection, percolation, and triaxiality models, while [XCS](../entities/xcs.md) ([XMM-Newton](../entities/xmm-newton.md)), [Chandra](../entities/chandra.md), [SPT-SZ](../entities/spt-sz.md), [ACT](../entities/act.md), [DESI](../entities/desi.md), [BOSS](../entities/boss.md), and [HSC-Y3](../entities/hsc-y3.md) supply empirical X-ray, SZE, spectroscopic, and deep weak-lensing anchors.[^wu-2022][^giles-2022][^zeng-2023][^kelly-2024][^sunayama-2024][^zhou-2024][^myles-2025][^lee-2025][^cao-2025]

## Relationships

- [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) & [Projection Effects Biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md) — Correlated LSS and LOS interlopers inflate $\lambda$ at fixed mass, creating the positive $\ln\lambda$–$\ln\Sigma$ residual correlation that drives optical lensing selection bias.[^wu-2022][^cao-2025][^costanzi-2026]
- [Projection Effects Biases Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) & [Optical Selection Bias Biases Weak Lensing DeltaSigma](../relationships/optical-selection-bias-biases-weak-lensing-deltasigma.md) — Selection bias creates a bell-shaped boost in $\Sigma(R)$ and $\Delta\Sigma(R)$ peaking at $10\text{--}40\%$ near $R \sim 1\,h^{-1}\mathrm{Mpc}$ and extends into 3D clustering out to $\sim 100\,h^{-1}\mathrm{Mpc}$.[^wu-2022][^zeng-2023][^euclid-2026][^costanzi-2026]
- [Projection Effects Biases Mass-Richness Relation](../relationships/projection-effects-biases-mass-richness-relation.md), [Optical Selection Bias Biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md), & [Weak Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — Unmodeled projection boosts and selection bias skew weak-lensing mass calibration, whereas joint modeling with anisotropic boosts $\Pi(R)$ or $3\times 2\text{pt}$ cluster-galaxy-shear cross-correlations restores unbiased cosmological recovery.[^zeng-2023][^sunayama-2024][^costanzi-2026]
- [Optical Selection Bias Validates on Buzzard](../relationships/optical-selection-bias-validates-on-buzzard.md) & [Cardinal Supersedes Buzzard](../relationships/cardinal-supersedes-buzzard.md) — [Buzzard](../entities/buzzard.md) established the bivariate log-normal, triaxiality, and analytical selection-bias validations, while [Cardinal](../entities/cardinal.md) provides DES-Y6-like noise and masks to quantify multi-halo membership splitting ($P(\lambda \mid \lambda_{\mathrm{top}}; z)$).[^wu-2022][^zhang-2023][^cao-2025][^costanzi-2026]
- [Miscentering Biases Weak Lensing DeltaSigma](../relationships/miscentering-biases-weak-lensing-deltasigma.md), [Miscentering Biases Cluster Richness](../relationships/miscentering-biases-cluster-richness.md), & [Chandra Calibrates Miscentering](../relationships/chandra-calibrates-miscentering.md) — Miscentering suppresses inner lensing profiles ($r \lesssim 0.1\text{--}0.5\,h^{-1}\mathrm{Mpc}$) and slightly perturbs richness/X-ray scatter ($\sigma_{\ln T_X|\lambda} = 0.21 \pm 0.01$ vs. $0.22 \pm 0.01$ at the X-ray peak), calibrated in [DES-Y3](../entities/des-y3.md) via [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) ($f_{\mathrm{cen}} = 0.81 \pm 0.05$).[^kelly-2024][^euclid-2026]
- [Multiwavelength Calibration Calibrates redMaPPer](../relationships/multiwavelength-calibration-calibrates-redmapper.md) & [SPT-SZ Calibrates redMaPPer](../relationships/spt-sz-calibrates-redmapper.md) — Because SZE significance $\xi$ is largely insensitive to LOS optical projection, binning stacked lensing simultaneously in $(\lambda, \xi)$ across a $1300\,\mathrm{deg}^2$ [DES](../entities/des.md)–[SPT-SZ](../entities/spt-sz.md) overlap constrains optical selection bias to $5\%$ accuracy (even revealing $b_{\rm sel} < 1$ for high-$\xi$, low-$\lambda$ clusters), while archival X-ray comparisons expose targeted-vs-serendipitous selection differences in $L_X$–$T_X$ and $L_X$–$\lambda_{\rm RM}$.[^giles-2022][^zhou-2024]

## Open Questions and Contradictions

- **Residual low-richness discrepancy and the $30 \le \lambda \le 40$ anomaly:** Neither [Miscentering](../concepts/miscentering.md) ($f_{\mathrm{mis}} = 0.19 \pm 0.05$, flat with richness) nor **Halo Triaxiality** (`concepts/halo-triaxiality`, candidate) ($1\text{--}5\%$ mass bias, weakest at low richness) accounts for the [DES-Y1](../entities/des-y1.md) low-richness ($\lambda = 20\text{--}30$) tension.[^zhang-2023][^kelly-2024] Meanwhile, [SDSS](../entities/sdss.md) $\times$ [BOSS](../entities/boss.md) cross-correlations detect an anomalously high anisotropic boost $\alpha = 55 \pm 15\%$ at $30 \le \lambda \le 40$ (versus $\approx 20\%$ elsewhere), and although incorporating an empirical $\Pi(R)$ in [SDSS](../entities/sdss.md) $\times$ [HSC-Y3](../entities/hsc-y3.md) restores $S_8 = 0.816^{+0.041}_{-0.039}$ consistent with [Planck](../entities/planck.md) 2018 (addressing the [S_8 Tension](../concepts/s8-tension.md) seen in earlier optical cluster analyses), the physical origin of sharp richness-bin spikes remains under investigation.[^sunayama-2023][^sunayama-2024]
- **Severe high-redshift projection degradation:** [Cardinal](../entities/cardinal.md) mocks show that at $z \in [0.5, 0.65)$ and $\lambda \in [20, 30)$, only $\approx 20\%$ of [redMaPPer](../entities/redmapper.md) clusters have a main halo contributing $\ge 50\%$ of richness (median $26\%$), consistent with [DESI](../entities/desi.md) spectroscopic evidence that $f_{\mathrm{proj}}$ grows by up to $25\%$ already from $z \sim 0.1$ to $z \sim 0.2$ and rises for fainter galaxies; how this behavior propagates to [Rubin/LSST](../entities/rubin-lsst.md) and [Euclid](../entities/euclid.md) depths and across non-red-sequence finders ([WaZP](../entities/wazp.md), [PzWav](../entities/pzwav.md), **Copacabana** (`entities/copacabana`, candidate)) requires direct mock and spectroscopic validation.[^werner-2023][^benoist-2025][^cao-2025][^esteves-2025][^myles-2025]
- **Inconsistency across projection-depth parameterizations:** While [SDSS](../entities/sdss.md) member $\mathcal{P}(z)$ and $\lambda(z)$ measurements favor a quadratic projection kernel of width $q_{\rm proj} \approx 180\,h^{-1}\mathrm{Mpc}$ ($\Delta z \approx 0.06$) over a uniform top-hat kernel, simplified counts-in-cylinders mocks (e.g., $\pm 30\,h^{-1}\mathrm{Mpc}$ in **Abacus Cosmos** (`entities/abacus-cosmos`, candidate)) and analytical models use differing effective projection windows, and cumulative counts and abundance-matched lensing alone cannot break degeneracies between projection depth and kernel shape.[^zeng-2023][^lee-2025][^costanzi-2026]
- **Coupling of miscentering, baryons, and mergers:** Particle-level forward models show non-trivial coupling between [Miscentering](../concepts/miscentering.md) and [Baryonic Feedback](../concepts/baryonic-feedback.md) on small scales ($r \lesssim 0.5\,h^{-1}\mathrm{Mpc}$), while X-ray follow-up of $P0 < 0.98$ clusters shows that optical miscentering indicators mix genuine post-pericenter mergers with masking-induced central omissions.[^kelly-2024][^euclid-2026][^hopp-2026]

[^wu-2022]: Optical selection bias and projection effects in stacked galaxy cluster weak lensing. Hao-Yi Wu et al. 2022.
[^giles-2022]: The XMM Cluster Survey analysis of the SDSS DR8 redMaPPer catalogue: implications for scatter, selection bias, and isotropy in cluster scaling relations. P. A. Giles et al. 2022.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. S. V. Werner et al. 2023.
[^sunayama-2023]: Observational constraints of an anisotropic boost due to the projection effects using redMaPPer clusters. Tomomi Sunayama et al. 2023.
[^zhang-2023]: Modelling galaxy cluster triaxiality in stacked cluster weak lensing analyses. Zhuowen Zhang. 2023.
[^zeng-2023]: Self-calibrating optical galaxy cluster selection bias using cluster, galaxy, and shear cross-correlations. Chenxiao Zeng et al. 2023.
[^fu-2024]: Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions. Shenming Fu et al. 2024.
[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. P. M. Kelly et al. 2024.
[^sunayama-2024]: Optical cluster cosmology with SDSS redMaPPer clusters and HSC-Y3 lensing measurements. Tomomi Sunayama et al. 2024.
[^zhou-2024]: Forecasting the constraints on optical selection bias and projection effects of galaxy cluster lensing with multiwavelength data. Conghao Zhou et al. 2024.
[^esteves-2025]: Copacabana: a probabilistic membership assignment method for galaxy clusters. J. H. Esteves. 2025.
[^myles-2025]: Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI. J. Myles et al. 2025.
[^lee-2025]: Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters. Andy Lee et al. 2025.
[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Shulei Cao et al. 2025.
[^benoist-2025]: The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data. C. Benoist et al. 2025.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^hopp-2026]: X-SORTER (X-ray Survey Of meRging clusTErs in Redmapper): X-ray and Spectroscopic Characterization of 12 Optically Selected Galaxy Cluster Merger Candidates. Christopher Hopp et al. 2026.
[^costanzi-2026]: Forward analytical model for the optical selection bias on galaxy cluster lensing profiles. M. Costanzi et al. 2026.
