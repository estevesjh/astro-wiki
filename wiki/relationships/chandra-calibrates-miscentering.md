---
type: Relationship
title: "Chandra X-ray Centers Calibrate Cluster Miscentering"
description: "Archival Chandra X-ray emission peaks serve as fiducial halo centers to empirically calibrate the well-centered fraction and radial offset distribution of optical redMaPPer clusters."
tags: ["cluster-cosmology", "miscentering", "xray-calibration"]
relation: "calibrates"
between: ["entities/chandra", "concepts/miscentering"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:50:11Z }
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

# Chandra X-ray Centers Calibrate Cluster Miscentering

## Summary

Archival observations from the [Chandra X-ray Observatory](../entities/chandra.md), supplemented by [XMM-Newton](../entities/xmm-newton.md) data for validation and expanded sample coverage, provide empirical fiducial halo centers for calibrating [Cluster Miscentering](../concepts/miscentering.md) in optical [redMaPPer](../entities/redmapper.md) cluster catalogs.[^zhang-2019][^kelly-2024] By comparing the positions of optically selected central galaxies against X-ray emission peaks, analyses in [SDSS](../entities/sdss.md), [DES Y1](../entities/des-y1.md), and [DES Y3](../entities/des-y3.md) constrain both the well-centered cluster fraction and the radial offset distribution $P(R_{\mathrm{mis}})$ required for weak-lensing mass calibration and [Cluster Cosmology](../concepts/cluster-cosmology.md).[^zhang-2019][^kelly-2024]

Across these calibrations, [Chandra X-ray Observatory](../entities/chandra.md) measurements establish that roughly $75$–$81\%$ of [redMaPPer](../entities/redmapper.md) clusters are well centered on their X-ray peaks, while $19$–$25\%$ exhibit an extended Gamma-distributed tail of miscentered offsets.[^kelly-2024][^zhang-2019] In [DES Y3](../entities/des-y3.md), combining [Chandra X-ray Observatory](../entities/chandra.md) (via the MATCha pipeline) and [XMM-Newton](../entities/xmm-newton.md) (via the XMM Cluster Survey) extends the calibration down to low richness ($20 < \lambda < 40$) and demonstrates that the miscentered fraction does not vary significantly with richness or redshift.[^kelly-2024]

## Key Differences

Because `relation: calibrates` links an observational facility to a physical/systematic effect rather than comparing two competing methods, this section summarizes how the [Chandra X-ray Observatory](../entities/chandra.md) calibration setup evolved from [DES Y1](../entities/des-y1.md) and [SDSS](../entities/sdss.md) to [DES Y3](../entities/des-y3.md):[^zhang-2019][^kelly-2024]

- **DES Y3 (`kelly-2024`, newest):** Models the projected offset distribution $P(R_{\mathrm{mis}})$ as a two-component mixture of a well-centered Rayleigh core and a miscentered Gamma tail across 243 high-SNR X-ray detections (239 with $\mathrm{SNR} > 9$ after flag cuts, including 113 Chandra detections for luminosity measurements and 82 clusters at $\lambda < 40$), yielding $f_{\mathrm{cen}} = 0.81 \pm 0.05$ and $f_{\mathrm{mis}} = 0.19 \pm 0.05$.[^kelly-2024]
- **DES Y1 & SDSS (`zhang-2019`, earlier):** Models the normalized offset $x = R_{\mathrm{offset}} / R_\lambda$ as a two-component mixture of a peaked exponential core and a shape-2 Gamma miscentered tail using 211 high-SNR ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$) archival [Chandra X-ray Observatory](../entities/chandra.md) detections (144 in [SDSS](../entities/sdss.md) DR8 and 67 in [DES Y1](../entities/des-y1.md)), yielding a well-centered fraction of $\sim 75 \pm 8\%$ ($\rho \sim 0.70$) and characteristic miscentering scale $\tau \approx 0.18\,R_\lambda$ *(DES Y1 calibration updated by [kelly-2024](../sources/kelly-2024.md) for DES Y3)*.[^zhang-2019][^kelly-2024]

## Evidence

- **DES Y3 archival Chandra and XMM-Newton sample:** Out of 21,092 volume-limited [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.4.22+2 clusters ($\lambda > 20$, $0.2 < z < 0.65$), 676 unique clusters fall within archival [Chandra X-ray Observatory](../entities/chandra.md) or [XMM-Newton](../entities/xmm-newton.md) footprints, and 415 lie in archival [Chandra X-ray Observatory](../entities/chandra.md) data (186 detected; 113 remaining after $\mathrm{SNR} > 9$ and flag cuts for luminosity measurements).[^kelly-2024]
- **DES Y3 centered fraction and stability:** The combined [DES Y3](../entities/des-y3.md) X-ray sample yields $f_{\mathrm{cen}} = 0.81 \pm 0.05$ ($f_{\mathrm{mis}} = 0.19 \pm 0.05$) with no statistically significant trend between $20 < \lambda < 40$ and $\lambda > 40$ or between $0.2 < z < 0.4$ and $0.4 < z < 0.65$.[^kelly-2024]
- **DES Y3 richness scatter at the X-ray peak:** Measuring [Cluster Richness](../concepts/cluster-richness.md) at the X-ray emission peak instead of the [redMaPPer](../entities/redmapper.md) center gives an intrinsic $T_{\mathrm{X}}$–$\lambda$ scatter of $0.22 \pm 0.01$, nearly identical to the $0.21 \pm 0.01$ scatter obtained at the optical center.[^kelly-2024]
- **DES Y1 and SDSS archival Chandra sample:** Using 144 [SDSS](../entities/sdss.md) DR8 ($0.1 < z < 0.35$) and 67 [DES Y1](../entities/des-y1.md) ($0.2 < z < 0.7$) [Chandra X-ray Observatory](../entities/chandra.md) detections ($\mathrm{S/N} > 6.5$ within $500\,\mathrm{kpc}$), [zhang-2019](../sources/zhang-2019.md) find $\sim 75 \pm 8\%$ of clusters are well centered ($\rho \sim 0.70$) and miscentered offsets follow a shape-2 Gamma distribution with $\tau \approx 0.18\,R_\lambda$.[^zhang-2019]
- **Cross-survey optical consistency check:** Comparing 145 matched clusters ($0.2 < z < 0.35$, $|\Delta z| < 0.05$, separation $< 1\,R_\lambda$) between [DES Y1](../entities/des-y1.md) ($\lambda > 20$) and [SDSS](../entities/sdss.md) ($\lambda > 5$) shows $77\%$ agree within $0.05\,R_\lambda$ ($\sim 50\,\mathrm{kpc}$ at $\lambda = 20$) while $23\%$ form an extended tail up to $1\,R_\lambda$, independently implying a miscentered fraction $\ge 0.115$ in at least one catalog.[^zhang-2019]

## Tradeoffs / Physical Mechanism

- **Optical failure modes revealed by X-ray peaks:** Optical cluster finders select central galaxies using luminosity, color, and local galaxy over-density, which can fail during astrophysical mergers, recent central-galaxy star formation, or foreground interloper projections.[^zhang-2019] Visual inspection of [DES Y3](../entities/des-y3.md) miscentered clusters against X-ray peaks shows that $\sim 40\%$ lack the true central galaxy in the [redMaPPer](../entities/redmapper.md) member catalog—primarily due to survey masking or nearby bright objects—while in half of miscentered cases the true central appears among the other four [redMaPPer](../entities/redmapper.md) central candidates.[^kelly-2024]
- **Impact on weak lensing and richness estimation:** Off-center selection smooths the inner dark matter density profile, suppressing the stacked [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) $\Delta\Sigma(R)$ on small scales, and shifts the richness aperture off-center, systematically underestimating [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ and biasing both the [Mass-Richness Relation](../concepts/mass-richness-relation.md) and richness-based cluster counts.[^zhang-2019]
- **Cosmological implication of low, stable miscentering:** Because the [DES Y3](../entities/des-y3.md) miscentering fraction remains small ($10$–$20\%$) and stable across richness down to $20 < \lambda < 40$, miscentering alone is unlikely to explain the low-richness cosmological tension observed in [DES Y1](../entities/des-y1.md) cluster cosmology.[^kelly-2024]

## Related

- [Chandra X-ray Observatory](../entities/chandra.md) — supplies high-resolution archival X-ray emission peaks used as fiducial cluster halo centers.[^zhang-2019][^kelly-2024]
- [Cluster Miscentering](../concepts/miscentering.md) — systematic offset distribution $P(R_{\mathrm{mis}})$ and centered fraction calibrated by X-ray centers.[^zhang-2019][^kelly-2024]
- [XMM-Newton](../entities/xmm-newton.md) — provides archival X-ray validation in [DES Y1](../entities/des-y1.md) and expanded XCS sample coverage in [DES Y3](../entities/des-y3.md).[^zhang-2019][^kelly-2024]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder whose central galaxy assignments and richness apertures are calibrated.[^zhang-2019][^kelly-2024]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — observable suppressed on small scales by miscentering, requiring X-ray priors for mass calibration.[^zhang-2019]

## Source History

- [kelly-2024](../sources/kelly-2024.md) — calibrated [DES Y3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) miscentering ($f_{\mathrm{cen}} = 0.81 \pm 0.05$) down to $20 < \lambda < 40$ using archival [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) data, establishing richness and redshift independence and identifying masking/bright-star member losses in $\sim 40\%$ of miscentered systems.[^kelly-2024]
- [zhang-2019](../sources/zhang-2019.md) — established the official [DES Y1](../entities/des-y1.md) and [SDSS](../entities/sdss.md) miscentering priors ($\sim 75 \pm 8\%$ well centered, shape-2 Gamma tail with $\tau \approx 0.18\,R_\lambda$) and off-center richness correction using 211 high-SNR archival [Chandra X-ray Observatory](../entities/chandra.md) detections.[^zhang-2019]

[^kelly-2024]: Dark energy survey year 3 results: miscentring calibration and X-ray-richness scaling relations in redMaPPer clusters. Kelly, P. M. 2024.
[^zhang-2019]: Dark Energy Surveyed Year 1 results: calibration of cluster mis-centring in the redMaPPer catalogues. Zhang, Y. 2019.
