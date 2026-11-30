---
type: Entity
title: "Subaru Telescope"
description: "Optical-infrared telescope supporting the Hyper Suprime-Cam (HSC) Subaru Strategic Program weak-lensing survey used for galaxy cluster mass calibration."
tags: ["telescope", "weak-lensing", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:35:28Z }
sources:
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "chiu-2022"
    resource: "../sources/chiu-2022.md"
    title: "The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey"
    author: "human:chiu-i-non"
    last_modified: 2022-01-01T00:00:00Z
  - id: "hoekstra-2015"
    resource: "../sources/hoekstra-2015.md"
    title: "The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses"
    author: "human:hoekstra-henk"
    last_modified: 2015-01-01T00:00:00Z
  - id: "von-der-linden-2014b"
    resource: "../sources/von-der-linden-2014b.md"
    title: "Robust weak-lensing mass calibration of Planck galaxy clusters"
    author: "human:von-der-linden-anja"
    last_modified: 2014-01-01T00:00:00Z
---

# Subaru Telescope

## Overview

The **Subaru Telescope** hosts the Hyper Suprime-Cam (HSC) Subaru Strategic Program survey, whose three-year (S19A) weak-lensing shape catalog provides high-precision galaxy shear measurements for gravitational lensing mass calibration of galaxy clusters and groups.[^chiu-2022] In the eROSITA Final Equatorial-Depth Survey (eFEDS), HSC Subaru Strategic Program S19A shear data uniformly cover 313 of 434 secure, optically confirmed X-ray clusters and groups ($\approx 72\%$ of the sample) across $\approx 140~\mathrm{deg}^2$ over $0.01 \lesssim z \lesssim 1.3$.[^chiu-2022]

Within the broader cluster-cosmology and cosmic-shear literature represented in this wiki, weak-lensing shape catalogs and deep multi-band photometric redshift calibrations underpin absolute mass scaling and systematic error budgets alongside complementary wide-field and cluster-targeted programs such as **DES Year 3** (`entities/des-y3`, candidate), **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate), and the Canadian Cluster Comparison Project (CCCP).[^anbajagane-2025b][^hoekstra-2015][^von-der-linden-2014b]

## Key Facts
- **Subtype:** telescope
- **Domain:** Weak gravitational lensing and galaxy cluster cosmology[^chiu-2022]
- **Key Specifications:** The Hyper Suprime-Cam (HSC) Subaru Strategic Program three-year (S19A) weak-lensing shape catalog covers 313 eFEDS clusters and groups ($\approx 72\%$ of the 434-cluster secure sample) across $\approx 140~\mathrm{deg}^2$ out to $z \approx 1.3$, enabling individual cluster shear profile ($g_+$) modeling down to group-scale masses ($10^{13}\,M_\odot/h \lesssim M_{500} \lesssim 10^{15}\,M_\odot/h$, median $\approx 10^{14}\,M_\odot/h$).[^chiu-2022]

## Relevance

Subaru's HSC S19A weak-lensing catalog provides the mass calibration anchor for eFEDS X-ray-selected clusters and groups detected by **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate), bridging galaxy groups and low-mass clusters that fall below the mass reach of existing Sunyaev-Zel'dovich surveys.[^chiu-2022] Through joint Bayesian population modeling of X-ray count rates $\eta$ and HSC shear profiles $g_+$, these observations constrain five X-ray observable-to-mass-and-redshift scaling relations ($L_{\mathrm{X}}$, $L_{\mathrm{b}}$, $T_{\mathrm{X}}$, $M_{\mathrm{g}}$, and $Y_{\mathrm{X}}$), finding a $\approx 3\sigma$ steeper-than-self-similar mass slope for soft-band luminosity $L_{\mathrm{X}}$ while $L_{\mathrm{b}}$, $T_{\mathrm{X}}$, $M_{\mathrm{g}}$, and $Y_{\mathrm{X}}$ remain consistent with self-similar expectations within $\lesssim 1.7\sigma$.[^chiu-2022]

More broadly, weak-lensing mass calibration and photometric redshift characterization remain central to resolving hydrostatic mass-bias uncertainties in **Planck Collaboration / CMB** (`entities/planck`, candidate) cluster counts—where CCCP finds $1 - b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ and WtG finds $\langle M_{\rm Planck}/M_{\rm WtG} \rangle = 0.688 \pm 0.072$ on 22 cosmology clusters—and to controlling tomographic $n(z)$ uncertainties at the $\sigma_{\langle z \rangle} \approx 0.01$ level in wide-field shear surveys.[^anbajagane-2025b][^hoekstra-2015][^von-der-linden-2014b]

## Related
- **SRG/eROSITA (eRASS1)** (`entities/erosita`, candidate) — X-ray survey whose eFEDS cluster and group sample is mass-calibrated using HSC Subaru Strategic Program S19A weak lensing[^chiu-2022]
- **DES Year 3** (`entities/des-y3`, candidate) — wide-field optical weak-lensing survey used as a methodological benchmark for cosmic shear and SOMPZ photometric redshift calibration[^anbajagane-2025b]
- **Planck Collaboration / CMB** (`entities/planck`, candidate) — SZ cluster catalog whose hydrostatic mass bias $(1-b)$ is tested by weak-lensing mass calibration programs[^hoekstra-2015][^von-der-linden-2014b]
- **Weighing the Giants (WtG)** (`entities/weighing-the-giants`, candidate) — weak-lensing cluster mass calibration project targeting 51 X-ray-selected clusters from **ROSAT All-Sky Survey (RASS)** (`entities/rass`, candidate)[^von-der-linden-2014b]
- **Cosmology from galaxy cluster counts and mass calibration** (`concepts/cluster-cosmology`, candidate) — cosmological inference reliant on accurate weak-lensing mass calibration[^chiu-2022][^hoekstra-2015][^von-der-linden-2014b]
- **Joint optical + SZ / X-ray mass calibration** (`concepts/multiwavelength-calibration`, candidate) — joint modeling of weak-lensing shear profiles and X-ray/SZ observables[^chiu-2022]
- [DES Y3 vs HSC Y3](../relationships/des-y3-vs-hsc-y3.md) — cross-survey comparison between DES Y3 and HSC Y3 weak-lensing analyses
- [Multiwavelength Calibration Calibrates eROSITA](../relationships/multiwavelength-calibration-calibrates-erosita.md) — weak-lensing and multiwavelength calibration of eROSITA cluster masses

## Source History
- [anbajagane-2025b](../sources/anbajagane-2025b.md) — calibrates four tomographic source redshift distributions for 107 million galaxies in the DECADE weak-lensing catalog using SOMPZ, Balrog synthetic source injection, and clustering redshifts to $\sigma_{\langle z \rangle} \approx 0.01$.[^anbajagane-2025b]
- [chiu-2022](../sources/chiu-2022.md) — uses the Hyper Suprime-Cam (HSC) Subaru Strategic Program three-year (S19A) weak-lensing shape catalog to calibrate masses and X-ray scaling relations for 313 HSC-covered eFEDS clusters and groups out to $z \approx 1.3$.[^chiu-2022]
- [hoekstra-2015](../sources/hoekstra-2015.md) — updates CCCP weak-lensing masses for 50 massive clusters ($0.15 < z < 0.55$) with image-simulation KSB calibration and 29-band COSMOS/UltraVISTA source redshifts, finding $1 - b = 0.76 \pm 0.05\,\mathrm{(stat)} \pm 0.06\,\mathrm{(syst)}$ against Planck.[^hoekstra-2015]
- [von-der-linden-2014b](../sources/von-der-linden-2014b.md) — compares Planck SZ masses against Weighing the Giants weak-lensing masses for up to 38 clusters, measuring $\langle M_{\rm Planck}/M_{\rm WtG} \rangle = 0.688 \pm 0.072$ (22 cosmology clusters) and $0.698 \pm 0.062$ (38 clusters).[^von-der-linden-2014b]

[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. Anbajagane, D. 2025.
[^chiu-2022]: The eROSITA Final Equatorial-Depth Survey (eFEDS). X-ray observable-to-mass-and-redshift relations of galaxy clusters and groups with weak-lensing mass calibration from the Hyper Suprime-Cam Subaru Strategic Program survey. Chiu, I.-Non. 2022.
[^hoekstra-2015]: The Canadian Cluster Comparison Project: detailed study of systematics and updated weak lensing masses. Hoekstra, Henk. 2015.
[^von-der-linden-2014b]: Robust weak-lensing mass calibration of Planck galaxy clusters. von der Linden, Anja. 2014.
