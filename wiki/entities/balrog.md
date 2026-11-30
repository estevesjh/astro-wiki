---
type: Entity
title: "Balrog"
description: "Synthetic source injection pipeline used to measure photometric transfer functions between deep-field and wide-field imaging for weak lensing redshift calibration."
tags: ["code", "weak-lensing"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:29:14Z }
sources:
  - id: "aguena-2021"
    resource: "../sources/aguena-2021.md"
    title: "The WaZP galaxy cluster sample of the dark energy survey year 1"
    author: "human:aguena-m"
    last_modified: 2021-01-01T00:00:00Z
  - id: "anbajagane-2025b"
    resource: "../sources/anbajagane-2025b.md"
    title: "The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample"
    author: "human:anbajagane-d"
    last_modified: 2025-01-01T00:00:00Z
  - id: "des-2026a"
    resource: "../sources/des-2026a.md"
    title: "Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing"
    author: "human:des-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "yin-2025"
    resource: "../sources/yin-2025.md"
    title: "Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies"
    author: "human:yin-b"
    last_modified: 2025-01-01T00:00:00Z
---

# Balrog

## Overview
Balrog is a synthetic source injection pipeline used in weak lensing photometric redshift calibration to measure probabilistic transfer functions between deep-field and wide-field photometry.[^anbajagane-2025b][^yin-2025] In the Dark Energy Camera All Data Everywhere (**DECADE**, `entities/decade`, candidate) cosmic shear project, a dedicated Balrog pipeline supplies the photometric transfer function connecting deep-field photometry with high-precision redshift estimates to wide-field photometry inside the Bayesian self-organizing map photo-$z$ (**SOMPZ**, `concepts/sompz`, candidate) framework, following **DES Year 3** (`entities/des-y3`, candidate).[^anbajagane-2025b]

In the **Dark Energy Survey (DES)** (`entities/des`, candidate) Year 6 weak lensing redshift calibration, a synthetic Balrog injection sample links wide-field **Metadetection** (`entities/metadetection`, candidate) source galaxies, four optical+NIR deep fields ($ugriz + JHK_s$), and a spectroscopic plus narrow-band (`PAUS` and `COSMOS2020`) redshift calibration sample to break color-redshift degeneracies and quantify calibration uncertainties.[^yin-2025]

## Key Facts
- **Subtype:** code[^anbajagane-2025b]
- **Domain:** weak-lensing, photometric-redshifts[^anbajagane-2025b][^yin-2025]
- **Key Specifications:** Synthetic source injection pipeline providing injection samples and probabilistic transfer functions linking deep-field photometry ($ugriz + JHK_s$ in DES Y6) to wide-field imaging for SOMPZ ensemble redshift distribution $n(z)$ calibration.[^anbajagane-2025b][^yin-2025]

## Relevance
Balrog is a core component of modern SOMPZ photometric redshift calibration, allowing wide-field weak lensing analyses to map deep-field galaxies with accurate redshifts onto wide-field observational selection and photometric noise.[^anbajagane-2025b][^yin-2025] In DECADE, this transfer-function calibration enables $n(z)$ estimation across four tomographic bins for 107 million galaxies over $5,412\ \mathrm{deg}^2$ of spatially inhomogeneous DECam imaging, reaching mean-redshift uncertainties of $\sigma_{\langle z \rangle} \approx 0.01$.[^anbajagane-2025b]

In DES Year 6, the Balrog injection sample contributes to generating $10^8$ initial $n(z)$ realizations across four tomographic bins ($\langle z \rangle = [0.414, 0.538, 0.846, 1.157]$ with $\sigma_{\langle z \rangle} = [0.012, 0.008, 0.009, 0.024]$) for $139,662,173$ source galaxies over $4,031\ \mathrm{deg}^2$.[^yin-2025] Compressed into $M = 7$ mode-projection components, these calibrated $n(z)$ distributions underpin the mode-compressed $n(z)$ uncertainty modeling used in the flagship DES Y6 $3\times2\mathrm{pt}$ cosmological analysis over $\sim 5,000\ \mathrm{deg}^2$.[^yin-2025][^des-2026a]

## Related
- **Dark Energy Survey (DES)** (`entities/des`, candidate) — primary survey using Balrog injection samples in Year 6 weak lensing redshift calibration[^yin-2025]
- **DES Year 3** (`entities/des-y3`, candidate) — predecessor survey whose SOMPZ and Balrog methodology informed DECADE and DES Y6[^anbajagane-2025b][^yin-2025]
- **DES Year 1** (`entities/des-y1`, candidate) — earlier DES dataset analyzed in supporting cluster-catalog work[^aguena-2021]
- **DECADE** (`entities/decade`, candidate) — DECam cosmic shear survey applying a dedicated Balrog pipeline for SOMPZ redshift calibration[^anbajagane-2025b]
- **SOMPZ** (`concepts/sompz`, candidate) — photometric redshift calibration framework consuming Balrog transfer functions[^anbajagane-2025b][^yin-2025]

## Source History
- [aguena-2021](../sources/aguena-2021.md) — presents the **WaZP** (`entities/wazp`, candidate) galaxy cluster catalog on DES Y1A1 coadd data (the provided summary excerpt does not explicitly mention Balrog).[^aguena-2021]
- [anbajagane-2025b](../sources/anbajagane-2025b.md) — uses a dedicated Balrog synthetic source injection pipeline to measure the probabilistic photometric transfer function for DECADE SOMPZ redshift calibration.[^anbajagane-2025b]
- [yin-2025](../sources/yin-2025.md) — uses a synthetic Balrog injection sample alongside four optical+NIR deep fields and spectroscopic/narrow-band calibration data to calibrate the DES Y6 weak lensing source redshift distributions.[^yin-2025]
- [des-2026a](../sources/des-2026a.md) — presents the DES Y6 $3\times2\mathrm{pt}$ cosmological analysis incorporating mode-compressed $n(z)$ uncertainty modeling for the Y6 source sample (the provided summary excerpt does not explicitly mention Balrog).[^des-2026a]

[^aguena-2021]: The WaZP galaxy cluster sample of the dark energy survey year 1. Aguena, M. 2021.
[^anbajagane-2025b]: The DECADE cosmic shear project II: photometric redshift calibration of the source galaxy sample. Anbajagane, D. 2025.
[^des-2026a]: Dark Energy Survey Year 6 Results: Cosmological Constraints from Galaxy Clustering and Weak Lensing. DES Collaboration. 2026.
[^yin-2025]: Dark Energy Survey Year 6 Results: Redshift Calibration of the Weak Lensing Source Galaxies. Yin, B. 2025.
