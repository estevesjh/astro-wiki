---
type: Entity
title: "DES Year 6"
description: "The final six-year observational dataset and multi-probe cosmological analysis of the Dark Energy Survey spanning ~5,000 deg^2 across griz imaging."
tags: ["survey", "observational-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:30:59Z }
sources:
  - id: "anbajagane-2025d"
    resource: "../sources/anbajagane-2025d.md"
    title: "The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "benoist-2025"
    resource: "../sources/benoist-2025.md"
    title: "The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data"
    author: "human:benoist-c"
    last_modified: 2025-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "des-2026c"
    resource: "../sources/des-2026c.md"
    title: "Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "schutt-2025"
    resource: "../sources/schutt-2025.md"
    title: "Dark Energy Survey Year 6 Results: Point-Spread Function Modeling"
    author: "human:schutt-t"
    last_modified: 2025-01-01T00:00:00Z
  - id: "srinivasan-2026"
    resource: "../sources/srinivasan-2026.md"
    title: "Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters"
    author: "human:srinivasan-radhakrishnan"
    last_modified: 2026-01-01T00:00:00Z
---

# DES Year 6

## Overview
DES Year 6 (DES Y6) is the final, full six-year observational dataset of the **Dark Energy Survey (DES)** (`entities/des`, candidate), covering $\sim 5,000\,\mathrm{deg}^2$ from 63,888 DECam exposures in the $griz$ bands (DR2).[^des-2026a] Relative to **DES Year 3** (`entities/des-y3`, candidate), DES Y6 delivers deeper imaging with $\sim 3$ additional source galaxies per $\mathrm{arcmin}^2$, recovers $g$-band photometry for weak-lensing photometric redshift estimation through improved point-spread function (PSF) modeling, and doubles constraining power in the $\Omega_{\rm m}\text{--}\sigma_8$ plane for the flagship $3\times2\mathrm{pt}$ analysis.[^des-2026a][^schutt-2025]

Beyond $3\times2\mathrm{pt}$ weak lensing and galaxy clustering, DES Y6 provides the final survey-wide galaxy cluster catalog via **WaZP** (`entities/wazp`, candidate) and enables the first single-survey combination of growth ($3\times2\mathrm{pt}$) and geometric expansion probes (Type Ia supernovae, angular BAO, and galaxy clusters) fulfilling the **Dark Energy Task Force (DETF)** (`entities/detf`, candidate) multi-probe program.[^benoist-2025][^des-2026a][^des-2026c] Its image-processing pipeline has also been applied to external DECam observations outside the DES footprint in the **DECADE** (`entities/decade`, candidate) cosmic shear project.[^anbajagane-2025d]

## Key Facts
- **Subtype:** survey[^des-2026a]
- **Domain:** Observational cosmology, weak lensing, galaxy clustering, and galaxy clusters[^des-2026a][^benoist-2025]
- **Footprint & Imaging:** $\sim 5,000\,\mathrm{deg}^2$ total DR2 footprint from 63,888 DECam $griz$ exposures; $4,545\,\mathrm{deg}^2$ effective unmasked area ($\sim 90\%$ of the footprint) for the WaZP cluster catalog ($z < 23.4$, $15.84\,\mathrm{galaxies\,arcmin}^{-2}$) and $\sim 4,300\,\mathrm{deg}^2$ for the $3\times2\mathrm{pt}$ multi-probe analysis.[^des-2026a][^benoist-2025][^des-2026c]
- **Weak Lensing & Galaxy Samples:** $\sim 140$ million source galaxies in 4 tomographic bins up to $z \lesssim 2$ calibrated with `Metadetection` ($n_{\rm eff} \approx 6.55\,\mathrm{arcmin}^{-2}$), $\sim 9$ million `MagLim++` lens galaxies across 6 tomographic bins ($0.2 < z < 1.2$, bin 2 excluded), and nearly 16 million galaxies for the angular BAO measurement at $z_{\mathrm{eff}} = 0.85$.[^des-2026a][^des-2026c]
- **PSF & Photo-$z$ Upgrades:** `Piff` PSF modeling (v1.2.4/v1.3.3) incorporates Gaia EDR3 + VHS/VIKING $K$-band star-galaxy separation (`SizeMag`, `impurity=0.05`, `min_snr=20`), linear color-dependent `BasisPolynomial` interpolation, and fourth-order moment diagnostics ($\langle \bm{q}_4\bm{q}_4 \rangle$), reducing $g$-band chromatic size residuals by roughly an order of magnitude and correcting differential chromatic refraction (DCR) shape residuals by $\sim 80\%$ in $g$ and $>90\%$ in $riz$.[^schutt-2025] **DNF** (`entities/dnf`, candidate) galaxy photo-$z$ accuracy improves over **DES Year 1** (`entities/des-y1`, candidate) to $0.3\%$ bias, $3.2\%$ scatter, and $3.4\%$ catastrophic failure fraction using deeper Single-Object Fitting (SOF) photometry and 592,269 spectroscopic training galaxies.[^benoist-2025]
- **Cluster Catalog:** The DES Y6 WaZP catalog contains 417k clusters with **optical richness** (`concepts/cluster-richness`, candidate) $\lambda \ge 5$ up to $z = 1.32$, with a depth-homogenized cosmological subset of 33k rich ($\lambda > 25$) clusters and $>25\mathrm{k}$ clusters with spectroscopic redshifts ($0.2\%$ bias, $1.4\%$ scatter).[^benoist-2025]
- **Flagship Cosmological Constraints:**
  - $3\times2\mathrm{pt}$ flat $\Lambda\mathrm{CDM}$ (linear bias): $S_8 = 0.789 \pm 0.012$, $\Omega_{\rm m} = 0.333^{+0.023}_{-0.028}$, $\sigma_8 = 0.751^{+0.034}_{-0.036}$ (nonlinear bias: $S_8 = 0.789 \pm 0.011$, $\Omega_{\rm m} = 0.325^{+0.021}_{-0.025}$, $\sigma_8 = 0.759^{+0.032}_{-0.034}$).[^des-2026a]
  - $3\times2\mathrm{pt}$ flat $w\mathrm{CDM}$: $w = -1.12^{+0.26}_{-0.20}$, $S_8 = 0.782^{+0.021}_{-0.020}$, $\Omega_{\rm m} = 0.325^{+0.032}_{-0.035}$ ($0.9\sigma$ from $\Lambda\mathrm{CDM}$).[^des-2026a]
  - All-DES four-probe combination ($3\times2\mathrm{pt} + \mathrm{SN} + \mathrm{BAO} + \mathrm{Clusters}$) in $\Lambda\mathrm{CDM}$: $S_8 = 0.794^{+0.009}_{-0.012}$, $\Omega_{\rm m} = 0.322^{+0.012}_{-0.011}$, $\sigma_8 = 0.766^{+0.017}_{-0.022}$.[^des-2026a]
  - All-DES growth + geometry ($3\times2\mathrm{pt} + \mathrm{SN} + \mathrm{DES\ BAO}$) in $w_0w_a\mathrm{CDM}$: $w_0 = -0.84 \pm 0.10$, $w_a = -0.44^{+0.60}_{-0.55}$, $w_p = -0.91 \pm 0.04$ ($z_p = 0.19$), $\mathrm{FoM} = 48$ ($2.2\sigma$ from $\Lambda\mathrm{CDM}$), rising to $w_0 = -0.82 \pm 0.05$, $w_a = -0.63^{+0.21}_{-0.18}$, $\mathrm{FoM} = 222$ ($3.0\sigma$ from $\Lambda\mathrm{CDM}$) when combined with DESI DR2 BAO and primary CMB.[^des-2026c]

## Relevance
DES Y6 serves as the culminating benchmark for Stage-III optical imaging cosmology, testing the **$S_8$ tension** (`concepts/s8-tension`, candidate) at $\sim 1.5\%$ precision in $S_8$ and demonstrating that opening the $w_0\text{--}w_a$ dynamical dark energy parameter space leaves the $3\times2\mathrm{pt}$ vs. primary CMB $S_8$ offset at $1.7\sigma$ ($1.2\sigma$ in 2D $\Omega_{\rm m}\text{--}S_8$).[^des-2026a][^des-2026c] Its technical advances—chromatic and fourth-order PSF diagnostics in **Piff** (`entities/piff`, candidate), mode-compressed $n(z)$ uncertainty modeling, and robustness across heterogeneous DECam imaging demonstrated via **DECADE** (`entities/decade`, candidate)—directly inform Stage-IV surveys such as the **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate).[^des-2026a][^schutt-2025][^anbajagane-2025d]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — parent survey program of which DES Y6 is the final six-year release[^des-2026a]
- **DES Year 3** (`entities/des-y3`, candidate) — preceding DES cosmological release; DES Y6 doubles $\Omega_{\rm m}\text{--}\sigma_8$ constraining power and achieves a $26\%$ higher $3\times2\mathrm{pt}$ data-vector SNR[^des-2026a]
- **DES Year 1** (`entities/des-y1`, candidate) — earlier release against which DES Y6 WaZP improves photo-$z$ bias, scatter, and completeness redshift reach ($+0.14$ in $z_{\max}$ on average)[^benoist-2025]
- **DECADE** (`entities/decade`, candidate) — independent northern Galactic cap DECam cosmic shear survey processed with the DES Y6 image processing pipeline[^anbajagane-2025d]
- **WaZP** (`entities/wazp`, candidate) — non-red-sequence cluster finder producing the 417k-cluster DES Y6 catalog[^benoist-2025]
- **South Pole Telescope (SPT-SZ)** (`entities/spt-sz`, candidate) — SZE cluster survey used alongside **ACT** (`entities/act`, candidate) to validate DES Y6 WaZP completeness, purity, and centering, and to probe orientation and **halo assembly bias** (`concepts/assembly-bias`, candidate) in **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer cluster finder** (`entities/redmapper`, candidate) clusters[^benoist-2025][^srinivasan-2026]
- **Planck Collaboration / CMB** (`entities/planck`, candidate) — primary CMB baseline compared against DES Y6 $3\times2\mathrm{pt}$ for $S_8$ tension and combined with All DES + DESI DR2 BAO in $w_0w_a\mathrm{CDM}$ fits[^des-2026a][^des-2026c]
- **Vera C. Rubin Observatory / LSST** (`entities/rubin-lsst`, candidate) — Stage-IV optical survey motivating composite PSF model development in `Piff` following DES Y6[^schutt-2025]
- **PSF, brighter-fatter effect, and focal-plane sensor systematics** (`concepts/psf-and-sensor-effects`, candidate) — chromatic seeing, DCR, and fourth-order moment modeling mitigated in DES Y6 `Piff`[^schutt-2025]
- **S_8 / sigma_8 cosmological tension across probes** (`concepts/s8-tension`, candidate) — probed by DES Y6 $3\times2\mathrm{pt}$ and four-probe combinations in $\Lambda\mathrm{CDM}$ and $w_0w_a\mathrm{CDM}$[^des-2026a][^des-2026c]

## Source History
- [des-2026a](../sources/des-2026a.md) — Flagship DES Y6 $3\times2\mathrm{pt}$ cosmological constraints and first four-probe ($3\times2\mathrm{pt} + \mathrm{SN} + \mathrm{BAO} + \mathrm{Clusters}$) combination.[^des-2026a]
- [des-2026c](../sources/des-2026c.md) — First single-survey multi-probe ($3\times2\mathrm{pt} + \mathrm{SN} + \mathrm{BAO}$) dynamical dark energy constraints from the full six-year DES dataset and combinations with DESI DR2 and primary CMB.[^des-2026c]
- [schutt-2025](../sources/schutt-2025.md) — DES Y6 `Piff` PSF modeling upgrades, fourth-order moment diagnostics, and recovery of $g$-band photometry for weak-lensing photo-$z$s.[^schutt-2025]
- [benoist-2025](../sources/benoist-2025.md) — Final DES Y6 WaZP optical cluster catalog (>417k clusters up to $z = 1.32$), DNF photo-$z$ calibration, and SZE cross-matching with SPT and ACT.[^benoist-2025]
- [anbajagane-2025d](../sources/anbajagane-2025d.md) — Application of the DES Y6 image processing pipeline to $5,412\,\mathrm{deg}^2$ of non-DES DECam imaging in the DECADE cosmic shear analysis.[^anbajagane-2025d]
- [srinivasan-2026](../sources/srinivasan-2026.md) — Empirical detection of orientation-driven richness boost and 2-halo assembly bias in SPT/ACT SZ-matched DES Y3 redMaPPer clusters, providing systematic context for DES cluster samples.[^srinivasan-2026]

[^anbajagane-2025d]: The DECADE cosmic shear project IV: cosmological constraints from 107 million galaxies across 5,400 deg 2 of the sky. Anbajagane, D. 2025.
[^benoist-2025]: The final WaZP galaxy cluster catalog of the Dark Energy Survey and comparison with SZE data. Benoist, C. 2025.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^des-2026c]: Constraints on Dynamical Dark Energy from Multiple Probes in the Full Dark Energy Survey. DES Collaboration. 2026.
[^schutt-2025]: Dark Energy Survey Year 6 Results: Point-Spread Function Modeling. Schutt, T. 2025.
[^srinivasan-2026]: Brightest Cluster Galaxy ellipticity as proxy for halo shape: Orientation bias, assembly bias, and potential selection effects in SZ-selected clusters. Srinivasan, Radhakrishnan. 2026.
