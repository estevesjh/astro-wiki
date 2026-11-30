---
type: Entity
title: "PZWav"
description: "An adaptive, geometrical Difference-of-Gaussians wavelet galaxy cluster detection algorithm selected for the Euclid wide survey pipeline and applied to multi-band photometric surveys such as S-PLUS."
tags: ["code", "cluster-detection", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:33:50Z }
sources:
  - id: "euclid-2019"
    resource: "../sources/euclid-2019.md"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid-collaboration"
    last_modified: 2019-01-01T00:00:00Z
  - id: "euclid-2025a"
    resource: "../sources/euclid-2025a.md"
    title: "Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2025-01-01T00:00:00Z
  - id: "euclid-2026"
    resource: "../sources/euclid-2026.md"
    title: "Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "euclid-2026b"
    resource: "../sources/euclid-2026b.md"
    title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
---

# PZWav

## Overview

**PZWav** (also written **PzWav**) is an adaptive, geometrical peak-finding code for blind galaxy cluster and group detection in photometric surveys.[^euclid-2019][^werner-2023] It constructs galaxy density maps in redshift slices weighted by full photometric redshift probability distribution functions $P(z)$ and smooths them with a Difference-of-Gaussians (DoG) wavelet kernel at characteristic cluster scales ($0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$ in its **S-PLUS** (`entities/s-plus`, candidate) application), without assuming a cluster luminosity function or red sequence.[^werner-2023]

In the fourth **Euclid** (`entities/euclid`, candidate) Cluster Finder Challenge (2013–2017), PZWav and the matched-filter code **AMICO** (`entities/amico`, candidate) were selected out of six competing blind detection algorithms for implementation in the Euclid wide photometric survey cluster pipeline.[^euclid-2019] Beyond Euclid—where the two codes jointly produced the first real-data detections in Euclid Quick Data Release (Q1)[^euclid-2026b] and inform weak-lensing mass-accuracy error budgets[^euclid-2025a]—PZWav has been used on the 12-band optical **S-PLUS** (`entities/s-plus`, candidate) DR1 survey to construct a low-redshift galaxy group and cluster catalogue in Stripe 82.[^werner-2023]

## Key Facts

- **Subtype:** code
- **Domain:** Galaxy cluster detection and photometric **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate)[^euclid-2019][^werner-2023]
- **Algorithm:** Geometrical peak-finder that builds $P(z)$-weighted galaxy density maps in redshift slices and applies an adaptive Difference-of-Gaussians (DoG) wavelet filter (using $0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$ scales in S-PLUS DR1) without red-sequence or luminosity-function priors[^euclid-2019][^werner-2023]
- **Euclid Selection & Q1 Validation:** Co-selected with **AMICO** (`entities/amico`, candidate) from a 300 deg$^2$ Euclid-like mock benchmark where top algorithms achieved $>80\%$ completeness at $80\%$ mean purity down to $M \sim 10^{14}\,\mathrm{M}_\odot$ up to $z = 2$, supporting forecasts of $>10^5$ clusters down to $10^{13.5}\,\mathrm{M}_\odot$;[^euclid-2019] jointly yielded 426 high-$\mathrm{S/N}$ detections ($0.2 \leq z_p \leq 1.5$) and 58 candidates at $1.5 \leq z \leq 2$ (15 visually clear overdensities) in Euclid Q1 fields (EDFF, EDFS, EDFN)[^euclid-2026b]
- **S-PLUS DR1 Performance:** Detected 4499 galaxy groups and clusters over $273\ \mathrm{deg}^2$ ($r \le 21.0\ \mathrm{AB}$, $z \le 0.4$), reaching $80\%$ completeness and $80\%$ purity ($>80\%$ completeness and $>75\%$ purity in the conclusions summary; peaking at $\sim 90\%$ completeness and $\sim 80\%$ purity in $0.20 < z < 0.25$) at $S/N > 3.3$ for $M_{200} > 10^{14}\ M_\odot$ on a $324\ \mathrm{deg}^2$ `L-GALAXIES` Millennium mock lightcone, with $<1\%$ fragmentation/overmerging ($\ge 2$ counterparts) and $\sigma_R = 12\ \mathrm{kpc}$ positional scatter[^werner-2023]

## Relevance

PZWav serves as one of the two foundational cluster-detection engines of the **Euclid** (`entities/euclid`, candidate) mission, providing an adaptive-wavelet complement to the matched-filter **AMICO** (`entities/amico`, candidate) algorithm.[^euclid-2019][^euclid-2026b] Because it relies solely on geometric $P(z)$-weighted overdensities rather than red-sequence modelling, PZWav remains effective across wide redshift baselines up to $z = 2$ and down to the galaxy group regime ($z \le 0.4$ in **S-PLUS** (`entities/s-plus`, candidate)).[^euclid-2019][^werner-2023]

Its selection function, positional centering scatter, and redshift uncertainty directly enter downstream weak-lensing mass-calibration studies: in **COMB-CL** (`entities/comb-cl`, candidate) tests on 6155 simulated **DEMNUni-Cov** (`entities/demnuni-cov`, candidate) clusters, PZWav-like and AMICO-like completeness, **Miscentering** (`concepts/miscentering`, candidate), and redshift errors are explicitly propagated into the Euclid weak-lensing mass bias and scatter budget.[^euclid-2025a] On real Euclid Q1 imaging, combining PZWav with **AMICO** (`entities/amico`, candidate) yielded a purity-focused catalogue of 426 clusters at $0.2 \leq z_p \leq 1.5$—recovering 349 known multi-wavelength counterparts and identifying 77 new candidates (with 20 flagged as likely spurious)—demonstrating operational readiness ahead of Euclid Data Release 1 (DR1), where richness-selected samples also require simulation-calibrated weak-lensing **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) corrections.[^euclid-2026b][^euclid-2026]

## Related

- **AMICO** (`entities/amico`, candidate) — Matched-filter cluster finder co-selected with PZWav for the Euclid pipeline and paired with it to build the joint Euclid Q1 cluster catalogue[^euclid-2019][^euclid-2026b]
- **Euclid** (`entities/euclid`, candidate) — Space mission deploying PZWav across its wide photometric survey ($15{,}000\ \mathrm{deg}^2$) and Q1 deep fields[^euclid-2019][^euclid-2026b]
- **S-PLUS** (`entities/s-plus`, candidate) — 12-band optical survey whose DR1 Stripe 82 galaxy catalogue was processed with PZWav to detect 4499 groups and clusters[^werner-2023]
- **COMB-CL** (`entities/comb-cl`, candidate) — Official Euclid cluster weak-lensing mass-estimation pipeline incorporating PZWav-like completeness, miscentering, and redshift error models[^euclid-2025a]
- **CosmoPostProcess** (`entities/cosmopostprocess`, candidate) — Euclid simulation-calibrated forward-modelling framework quantifying weak-lensing selection, projection, miscentering, and baryonic biases for DR1 richness-selected clusters[^euclid-2026]
- **Cluster Cosmology** (`concepts/cluster-cosmology`, candidate) — Cosmological inference from galaxy cluster counts and mass calibration supported by Euclid cluster detection pipelines[^euclid-2019][^euclid-2025a]
- **Miscentering** (`concepts/miscentering`, candidate) — Positional offset between detected cluster centres and true halo centres quantified for PZWav in mocks ($\sigma_R = 12\ \mathrm{kpc}$) and modeled in Euclid weak-lensing systematics[^werner-2023][^euclid-2025a]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Weak-lensing bias in optically selected cluster samples calibrated in preparation for Euclid DR1 cluster cosmology[^euclid-2026]

## Source History

- [euclid-2019](../sources/euclid-2019.md) — Benchmarks six blind cluster finders on a 300 deg$^2$ Euclid-like mock and selects PZWav alongside **AMICO** (`entities/amico`, candidate) for the Euclid wide survey pipeline.[^euclid-2019]
- [werner-2023](../sources/werner-2023.md) — Applies PZWav (using DoG wavelet scales of $0.5$ and $1.4\ \mathrm{Mpc}$ over $P(z)$-weighted slices) to S-PLUS DR1 in Stripe 82, yielding 4499 groups and clusters validated on an `L-GALAXIES` Millennium mock lightcone.[^werner-2023]
- [euclid-2025a](../sources/euclid-2025a.md) — Models PZWav-like detection completeness, miscentering, and redshift uncertainties when quantifying weak-lensing cluster mass bias and scatter with **COMB-CL** (`entities/comb-cl`, candidate) on **DEMNUni-Cov** (`entities/demnuni-cov`, candidate).[^euclid-2025a]
- [euclid-2026](../sources/euclid-2026.md) — Develops `CosmoPostProcess` to calibrate weak-lensing selection, projection, miscentering, and baryonic biases for Euclid DR1 richness-selected galaxy clusters.[^euclid-2026]
- [euclid-2026b](../sources/euclid-2026b.md) — Validates the Euclid cluster workflow on real Q1 data across EDFF, EDFS, and EDFN, producing a joint PZWav + **AMICO** (`entities/amico`, candidate) catalogue of 426 detections at $0.2 \leq z_p \leq 1.5$ and 58 high-$z$ detections at $1.5 \leq z \leq 2$.[^euclid-2026b]

[^euclid-2019]: Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection. Euclid Collaboration. 2019.
[^euclid-2025a]: Euclid preparation: LXV. Determining the weak lensing mass accuracy and precision for galaxy clusters. Euclid Collaboration. 2025.
[^euclid-2026]: Euclid preparation: CV. CosmoPostProcess: A simulation calibrated framework for weak lensing selection bias in richness-selected galaxy clusters. Euclid Collaboration. 2026.
[^euclid-2026b]: Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow. Euclid Collaboration. 2026.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
