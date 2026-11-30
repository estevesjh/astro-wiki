---
type: Relationship
title: "Cluster Miscentering Biases Optical Richness"
description: "Misidentifying the galaxy cluster center shifts the optical richness aperture off the halo peak, systematically biasing richness estimates, scaling-relation scatter, and cluster abundance cosmology."
tags: ["cluster-cosmology", "miscentering", "cluster-richness"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
relation: "biases"
between: ["concepts/miscentering", "concepts/cluster-richness"]
sources:
  - id: "kelly-2024"
    resource: "../sources/kelly-2024.md"
    title: "Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters"
    author: "human:kelly-p-m"
    last_modified: 2024-01-01T00:00:00Z
  - id: "zhang-2019"
    resource: "../sources/zhang-2019.md"
    title: "Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues"
    author: "human:zhang-y"
    last_modified: 2019-01-01T00:00:00Z
---

# Cluster Miscentering Biases Optical Richness

## Summary
Optical cluster finders such as [redMaPPer](../entities/redmapper.md) assign cluster centers by selecting the most probable central galaxy from luminosity, color, and local galaxy over-density, and then evaluate [Cluster Richness](../concepts/cluster-richness.md) ($\lambda$) within an aperture centered on that chosen galaxy.[^zhang-2019] When astrophysical processes or survey artifacts cause [Miscentering](../concepts/miscentering.md)—selecting a satellite or foreground galaxy instead of the true halo center—the richness aperture is displaced from the halo peak, systematically underestimating $\lambda$ and biasing both richness-based abundance functions and [Mass-Richness Relation](../concepts/mass-richness-relation.md) calibrations.[^zhang-2019]

Archival X-ray calibrations using [Chandra](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) establish that roughly $75$–$81\%$ of [redMaPPer](../entities/redmapper.md) clusters are well centered while $10$–$25\%$ exhibit an extended miscentering offset tail relative to the X-ray emission peak.[^zhang-2019][^kelly-2024] In [DES Y1](../entities/des-y1.md), calibrating this offset distribution and the associated off-center richness underestimation provided required priors and richness corrections for [Cluster Cosmology](../concepts/cluster-cosmology.md), whereas in [DES Y3](../entities/des-y3.md), evaluating richness at the X-ray peak versus the optical center shifts the intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter only slightly (from $0.21 \pm 0.01$ to $0.22 \pm 0.01$) and shows no significant richness dependence in the miscentered fraction, indicating that miscentering alone is unlikely to explain the low-richness cosmological tension seen in DES Y1.[^zhang-2019][^kelly-2024]

## Key Differences
Rather than comparing two competing estimators, this relationship captures how [Miscentering](../concepts/miscentering.md) acts as an observational systematic that perturbs [Cluster Richness](../concepts/cluster-richness.md) and downstream cosmological inference:[^zhang-2019][^kelly-2024]

- **Aperture displacement and richness underestimation:** Placing the [redMaPPer](../entities/redmapper.md) richness aperture on an off-center galaxy systematically lowers the measured $\lambda$ relative to a properly centered aperture, biasing richness-selected cluster counts and mass calibration.[^zhang-2019]
- **Impact on scaling-relation scatter:** In [DES Y3](../entities/des-y3.md), re-evaluating richness at the X-ray peak yields an intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter of $0.22 \pm 0.01$ compared to $0.21 \pm 0.01$ for standard optical centers, implying a mass-given-richness scatter of $\sigma_{\ln M|\lambda} = 0.19 \pm 0.02_{\mathrm{stat}} \pm 0.09_{\mathrm{sys}}$.[^kelly-2024]
- **Stability across richness and redshift:** Because the [DES Y3](../entities/des-y3.md) miscentered fraction ($f_{\mathrm{mis}} = 0.19 \pm 0.05$) does not vary significantly between $20 < \lambda < 40$ and $\lambda > 40$ or between $0.2 < z < 0.4$ and $0.4 < z < 0.65$, miscentering-induced richness bias does not preferentially distort low-richness clusters enough to account for the [DES Y1](../entities/des-y1.md) low-richness tension on its own.[^kelly-2024]

## Evidence
- **DES Y1 and SDSS Chandra/XMM-Newton calibration:** Using 211 high signal-to-noise ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) archival [Chandra](../entities/chandra.md) detections (144 in [SDSS](../entities/sdss.md) DR8 at $0.1 < z < 0.35$ and 67 in [DES Y1](../entities/des-y1.md) at $0.2 < z < 0.7$) plus [XMM-Newton](../entities/xmm-newton.md) validation, the normalized offset $x = R_{\rm offset} / R_\lambda$ relative to X-ray peaks shows $\sim 75 \pm 8\%$ of [redMaPPer](../entities/redmapper.md) clusters are well centered ($\rho \sim 0.70$) and miscentered offsets follow a shape-2 Gamma distribution with characteristic scale $\tau \approx 0.18\,R_\lambda$.[^zhang-2019]
- **DES Y1 vs. SDSS overlap consistency:** Across 145 matched clusters ($0.2 < z < 0.35$, $|\Delta z| < 0.05$, separation $< 1\,R_\lambda$) overlapping between [DES Y1](../entities/des-y1.md) ($\lambda > 20$) and [SDSS](../entities/sdss.md) ($\lambda > 5$), $77\%$ have centers agreeing within $0.05\,R_\lambda$ ($\sim 50\,\mathrm{kpc}$ at $\lambda = 20$), while $23\%$ form an extended tail out to $1\,R_\lambda$, implying a miscentered fraction $\ge 0.115$ in at least one catalog.[^zhang-2019]
- **DES Y1 richness correction:** Off-center aperture placement causes a systematic underestimation of [redMaPPer](../entities/redmapper.md) richness $\lambda$, which is explicitly quantified in [DES Y1](../entities/des-y1.md) to supply miscentering priors and richness corrections for [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) mass calibration and [Cluster Cosmology](../concepts/cluster-cosmology.md).[^zhang-2019]
- **DES Y3 Chandra/XMM-Newton calibration:** Among 676 unique [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($\lambda > 20$, $0.2 < z < 0.65$) with archival [Chandra](../entities/chandra.md) or [XMM-Newton](../entities/xmm-newton.md) coverage, 243 have high signal-to-noise detections (239 with $\mathrm{SNR} > 9$ after flag cuts, including 82 with $\lambda < 40$), yielding $f_{\mathrm{cen}} = 0.81 \pm 0.05$ and $f_{\mathrm{mis}} = 0.19 \pm 0.05$ under a Rayleigh core plus Gamma tail model for $P(R_{\mathrm{mis}})$.[^kelly-2024]
- **Richness stability and X-ray scatter in DES Y3:** The [DES Y3](../entities/des-y3.md) miscentering fraction shows no statistically significant dependence on richness ($20 < \lambda < 40$ vs. $\lambda > 40$) or redshift ($0.2 < z < 0.4$ vs. $0.4 < z < 0.65$), and intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter remains low at $0.21 \pm 0.01$ ($0.22 \pm 0.01$ when richness is evaluated at the X-ray peak).[^kelly-2024]

## Tradeoffs / Physical Mechanism
- **Astrophysical and algorithmic drivers:** Optical miscentering arises when cluster mergers, recent star formation in the true central galaxy, or [Projection Effects](../concepts/projection-effects.md) from foreground interlopers cause [redMaPPer](../entities/redmapper.md) to rank a satellite or interloper as the most probable central galaxy.[^zhang-2019]
- **Catalog masking and central candidates:** Visual inspection of miscentered [DES Y3](../entities/des-y3.md) clusters reveals that $\sim 40\%$ lack the true central galaxy in the [redMaPPer](../entities/redmapper.md) member catalog—primarily due to survey masking or nearby bright objects—whereas in half of miscentered cases the true central appears among the other four central candidates identified by the algorithm.[^kelly-2024]
- **Coupled lensing and abundance bias:** Because shifting the center both underestimates $\lambda$ within the richness aperture $R_\lambda$ and smooths the inner dark matter profile to suppress stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(R)$ on small scales, joint cosmological analyses must incorporate calibrated miscentering priors alongside richness corrections to avoid biased cluster mass-richness inferences.[^zhang-2019]

## Related
- [Miscentering](../concepts/miscentering.md) — source systematic describing off-center optical galaxy selection and $P(R_{\mathrm{mis}})$
- [Cluster Richness](../concepts/cluster-richness.md) — affected optical richness observable $\lambda$ evaluated within $R_\lambda$
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — scaling relation $P(\lambda|M,z)$ and X-ray-richness scatter affected by centering offsets
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — stacked lensing observable simultaneously suppressed on small scales by miscentering
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — abundance and mass-calibration inference requiring miscentering priors and richness corrections
- [redMaPPer](../entities/redmapper.md) — optical cluster finder whose centering algorithm and richness aperture exhibit this bias

## Source History
- [kelly-2024](../sources/kelly-2024.md) — calibrated DES Y3 redMaPPer miscentering ($f_{\mathrm{mis}} = 0.19 \pm 0.05$), diagnosed masking/bright-object causes, measured $T_{\mathrm{X}}$–$\lambda$ scatter at optical vs. X-ray centers, and tested richness dependence
- [zhang-2019](../sources/zhang-2019.md) — calibrated DES Y1 and SDSS redMaPPer miscentering against Chandra/XMM-Newton X-ray peaks and quantified off-center richness $\lambda$ underestimation for cosmology priors

[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M. 2024.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. Zhang, Y. 2019.
