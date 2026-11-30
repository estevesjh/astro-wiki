---
type: Entity
title: "Kilo-Degree Survey Data Release 3 (KiDS-DR3)"
description: "The third data release of the Kilo-Degree Survey providing ugri optical imaging, BPZ photometric redshifts, and lensfit r-band weak-lensing shear measurements over ~440 deg^2 for cluster detection and cosmology."
tags: ["survey", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:02Z }
sources:
  - id: "bellagamba-2019"
    resource: "../sources/bellagamba-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration"
    author: "human:bellagamba-fabio"
    last_modified: 2019-01-01T00:00:00Z
  - id: "lesci-2022a"
    resource: "../sources/lesci-2022a.md"
    title: "AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing"
    author: "human:lesci-g-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "lesci-2022b"
    resource: "../sources/lesci-2022b.md"
    title: "AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering"
    author: "human:lesci-g-f"
    last_modified: 2022-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
---

# Kilo-Degree Survey Data Release 3 (KiDS-DR3)

## Overview
The third Data Release of the Kilo-Degree Survey (**KiDS-DR3**) is an optical imaging dataset covering a total area of $\sim 440\ \mathrm{deg}^2$ (also reported as $438\ \mathrm{deg}^2$), with an effective unmasked area of $377\ \mathrm{deg}^2$ for galaxy cluster detection and $360.3\ \mathrm{deg}^2$ for weak-lensing shear calibration.[^bellagamba-2019][^maturi-2019][^lesci-2022a] It provides four-band ($ugri$) photometry, `BPZ` photometric redshift probability distribution functions $p_i(z)$ for $\sim 32$ million galaxies down to $r < 24$, and `lensfit` $r$-band galaxy shape measurements for $\sim 15$ million source galaxies.[^bellagamba-2019][^maturi-2019][^lesci-2022a]

Within the wiki corpus, KiDS-DR3 serves as the observational dataset for the **AMICO** (`entities/amico`, candidate) galaxy cluster catalog, which identifies 7988 candidate detections at $S/N > 3.5$ over $0.1 < z < 0.8$ without relying on galaxy color selection.[^maturi-2019][^lesci-2022a] Its combination of deep $r$-band imaging for shape measurement and four-band photometric redshifts enables stacked weak-lensing mass calibration, cluster abundance counts, and cluster clustering analyses in **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate).[^bellagamba-2019][^lesci-2022a][^lesci-2022b]

## Key Facts
- **Subtype:** survey
- **Domain:** Observational cosmology, galaxy clusters, and weak gravitational lensing.[^bellagamba-2019][^lesci-2022a]
- **Key Specifications:**
  - **Footprint:** $\sim 440\ \mathrm{deg}^2$ ($438\ \mathrm{deg}^2$) total area; $377\ \mathrm{deg}^2$ effective unmasked area for cluster detection (after masking image artifacts and secondary/tertiary halos) and $360.3\ \mathrm{deg}^2$ effective area for weak-lensing shear analysis.[^bellagamba-2019][^maturi-2019][^lesci-2022a]
  - **Photometry & Detection Sample:** Four-band ($ugri$) imaging containing $\sim 32$ million galaxies with $r < 24$ and `BPZ` photometric redshift distributions $p_i(z)$ with individual galaxy scatter $\Delta_{\rm gal} z / (1+z) \sim 0.044$.[^bellagamba-2019][^maturi-2019]
  - **Weak-Lensing Shear Sample:** $\sim 15$ million galaxies with `lensfit` $r$-band shape measurements, yielding a total effective source density $n_{\mathrm{eff}} = 8.53\ \mathrm{arcmin}^{-2}$ and $\sim 3.15\ \mathrm{arcmin}^{-2}$ after background photo-$z$ quality and color cuts.[^bellagamba-2019]
  - **Photo-$z$ Calibration Feature:** Cluster redshifts exhibit $\Delta z / (1+z) \sim 0.02$ scatter and require a systematic bias correction $z_{\rm corr} = z - 0.02\,(1+z)$ calibrated against **GAMA-I** (`entities/gama-i`, candidate) ($G^3\mathrm{C}$); the $g$- and $r$-band filter transition degrades photo-$z$ accuracy around $z \sim 0.32$.[^maturi-2019][^lesci-2022b]

## Relevance
KiDS-DR3 underpins an end-to-end **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) program based on color-independent optical cluster selection with **AMICO** (`entities/amico`, candidate).[^maturi-2019][^lesci-2022a] Data-driven mocks built directly from KiDS-DR3 galaxies and AMICO membership probabilities $P_i(j)$ characterize catalog completeness, purity (approaching $95\%$ in the abstract and $90\%$ in the conclusions of [Maturi et al. (2019)](../sources/maturi-2019.md), and $> 97\%$ at $\lambda^* > 15$), and observable uncertainties without N-body or semi-analytic galaxy formation models.[^maturi-2019][^lesci-2022b]

Using KiDS-DR3 `lensfit` shapes, stacked **Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) profiles calibrate the **Mass-Richness Scaling Relation** (`concepts/mass-richness-relation`, candidate) down to group masses of $M_{200,\mathrm{c}} \sim 2 \times 10^{13}\,M_\odot/h$ at $z=0.2$ and $\sim 5 \times 10^{13}\,M_\odot/h$ at $z=0.5$.[^bellagamba-2019] Subsequent KiDS-DR3 analyses jointly fit cluster counts and weak-lensing masses over 3652 clusters ($\lambda^* \geq 20$, $z \in [0.1, 0.6]$) to obtain $\Omega_{\rm m} = 0.24^{+0.03}_{-0.04}$, $\sigma_8 = 0.86^{+0.07}_{-0.07}$, and $S_8 \equiv \sigma_8(\Omega_{\rm m}/0.3)^{0.5} = 0.78^{+0.04}_{-0.04}$, and measure the redshift-space two-point correlation function monopole over 4934 clusters ($\lambda^* > 15$) across $r \in [5, 80]\,h^{-1}\text{Mpc}$.[^lesci-2022a][^lesci-2022b] These $S_8$ constraints agree within $1\sigma$ with **Planck** (`entities/planck`, candidate), **WMAP** (`entities/wmap`, candidate), **SDSS** (`entities/sdss`, candidate)-DR8, **SPT-SZ** (`entities/spt-sz`, candidate), **DES-Y1** (`entities/des-y1`, candidate) cosmic shear, **HSC-Y1** (`entities/hsc-y1`, candidate), and **KiDS-DR4** (`entities/kids-dr4`, candidate), while standing in tension with the lower $S_8 = 0.65^{+0.04}_{-0.04}$ reported by the **DES** (`entities/des`, candidate) cluster counts and weak-lensing analysis of [Abbott et al. (2020)](../sources/abbott-2020.md).[^lesci-2022a][^lesci-2022b]

## Related
- **AMICO** (`entities/amico`, candidate) — matched-filter cluster finder run on KiDS-DR3 $r < 24$ galaxies and `BPZ` $p_i(z)$ to produce the 7988-cluster catalog[^maturi-2019]
- **CosmoBolognaLib** (`entities/cosmobolognalib`, candidate) — software framework (`CBL` V5.3 / V5.4) used for KiDS-DR3 cluster counts, weak-lensing, and clustering MCMC analyses[^lesci-2022a][^lesci-2022b]
- **GAMA-I** (`entities/gama-i`, candidate) — spectroscopic group catalog ($G^3\mathrm{C}$) cross-matched with KiDS-DR3 clusters and used to calibrate the $-0.02\,(1+z)$ photo-$z$ offset[^maturi-2019]
- **Planck** (`entities/planck`, candidate) — SZ cluster catalog cross-checked with KiDS-DR3 AMICO detections and CMB cosmology compared against KiDS-DR3 $S_8$ constraints[^maturi-2019][^lesci-2022a][^lesci-2022b]
- **redMaPPer** (`entities/redmapper`, candidate) — **SDSS** (`entities/sdss`, candidate)-DR8 optical cluster catalog cross-matched against KiDS-DR3 AMICO clusters[^maturi-2019]
- **MCXC** (`entities/mcxc`, candidate) — X-ray cluster catalog cross-matched against KiDS-DR3 AMICO clusters[^maturi-2019]
- **DES** (`entities/des`, candidate) — optical survey whose cluster abundance + weak-lensing $S_8 = 0.65^{+0.04}_{-0.04}$ ([Abbott et al. 2020](../sources/abbott-2020.md)) disagrees with the KiDS-DR3 counts + weak-lensing result, whereas **DES-Y1** (`entities/des-y1`, candidate) cosmic shear agrees within $1\sigma$[^lesci-2022a]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — primary cosmological application of KiDS-DR3 cluster counts, weak-lensing masses, and 2PCF clustering[^lesci-2022a][^lesci-2022b]
- **Mass-Richness Scaling Relation** (`concepts/mass-richness-relation`, candidate) — $A$–$M_{200,\mathrm{c}}$ and $\lambda^*$–$M_{200,\mathrm{c}}$ scaling relations calibrated in KiDS-DR3 via weak lensing and clustering[^bellagamba-2019][^lesci-2022b]
- [Weak Lensing Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — physical calibration methodology applied to KiDS-DR3 stacked $\Delta\Sigma(R)$ profiles[^bellagamba-2019][^lesci-2022a]
- **S_8 Tension** (`concepts/s8-tension`, candidate) — cosmological context for KiDS-DR3 $\Omega_{\rm m}$, $\sigma_8$, and $S_8$ constraints relative to CMB and lensing probes[^lesci-2022a][^lesci-2022b]

## Source History
- [maturi-2019](../sources/maturi-2019.md) — constructed the 7988-cluster AMICO catalog over $377\ \mathrm{deg}^2$ of KiDS-DR3 ($0.1 < z < 0.8$), built data-driven mocks for purity and completeness, calibrated photo-$z$ bias against GAMA-I, and cross-matched with external catalogs.[^maturi-2019]
- [bellagamba-2019](../sources/bellagamba-2019.md) — calibrated the $A$–$M_{200,\mathrm{c}}$ and $\lambda^*$–$M_{200,\mathrm{c}}$ scaling relations for 6962 AMICO clusters ($0.1 \le z < 0.6$) using `lensfit` stacked weak lensing over $360.3\ \mathrm{deg}^2$ of KiDS-DR3.[^bellagamba-2019]
- [lesci-2022a](../sources/lesci-2022a.md) — derived flat $\Lambda$CDM constraints ($\Omega_{\rm m} = 0.24^{+0.03}_{-0.04}$, $\sigma_8 = 0.86^{+0.07}_{-0.07}$, $S_8 = 0.78^{+0.04}_{-0.04}$) from 3652 KiDS-DR3 cluster counts ($\lambda^* \geq 20$, $z \in [0.1, 0.6]$) jointly with stacked weak-lensing masses.[^lesci-2022a]
- [lesci-2022b](../sources/lesci-2022b.md) — measured the redshift-space 2PCF monopole of 4934 KiDS-DR3 clusters ($\lambda^* > 15$) in $z \in [0.10, 0.30]$ and $[0.35, 0.60]$ to constrain $(\Omega_{\rm m}, \sigma_8, S_8)$ and the mass-richness normalization $\alpha$.[^lesci-2022b]

[^bellagamba-2019]: AMICO galaxy clusters in KiDS-DR3: weak lensing mass calibration. Fabio Bellagamba et al. 2019.
[^lesci-2022a]: AMICO galaxy clusters in KiDS-DR3: Cosmological constraints from counts and stacked weak lensing. G. F. Lesci et al. 2022.
[^lesci-2022b]: AMICO galaxy clusters in KiDS-DR3: Constraints on cosmological parameters and on the normalisation of the mass-richness relation from clustering. G. F. Lesci et al. 2022.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Matteo Maturi et al. 2019.
