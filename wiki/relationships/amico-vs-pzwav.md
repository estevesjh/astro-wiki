---
type: Relationship
title: "AMICO vs. PZWav Cluster Detection Algorithms"
description: "Comparison of the AMICO optimal matched-filter and PZWav adaptive wavelet galaxy cluster detection algorithms, both selected for the Euclid cluster workflow."
tags: ["cluster-cosmology", "cluster-detection"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
relation: "compares"
between: ["entities/amico", "entities/pzwav"]
sources:
  - id: "bellagamba-2018"
    resource: "../sources/bellagamba-2018.md"
    title: "AMICO: optimized detection of galaxy clusters in photometric surveys"
    author: "human:bellagamba-fabio"
    last_modified: 2018-01-01T00:00:00Z
  - id: "euclid-2019"
    resource: "../sources/euclid-2019.md"
    title: "Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection"
    author: "human:euclid-collaboration"
    last_modified: 2019-01-01T00:00:00Z
  - id: "euclid-2026b"
    resource: "../sources/euclid-2026b.md"
    title: "Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow"
    author: "human:euclid-collaboration"
    last_modified: 2026-01-01T00:00:00Z
  - id: "maturi-2019"
    resource: "../sources/maturi-2019.md"
    title: "AMICO galaxy clusters in KiDS-DR3: sample properties and selection function"
    author: "human:maturi-matteo"
    last_modified: 2019-01-01T00:00:00Z
  - id: "werner-2023"
    resource: "../sources/werner-2023.md"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner-s-v"
    last_modified: 2023-01-01T00:00:00Z
---

# AMICO vs. PZWav Cluster Detection Algorithms

## Summary

[AMICO](../entities/amico.md) (Adaptive Matched Identifier of Clustered Objects) and [PZWav](../entities/pzwav.md) are blind photometric galaxy cluster detection codes that rely on full [Photometric Redshifts](../concepts/photometric-redshifts.md) probability distribution functions $p_i(z)$ (or $P(z)$) rather than color or red-sequence selection, avoiding selection biases tied to the presence or absence of a red sequence.[^bellagamba-2018][^maturi-2019][^werner-2023] Following the fourth [Euclid](../entities/euclid.md) Cluster Finder Challenge (CFC), both algorithms were selected for the [Euclid](../entities/euclid.md) cluster pipeline to detect $>10^5$ clusters down to $10^{13.5}\,\mathrm{M}_\odot$ and $z = 2$.[^euclid-2019]

Despite this shared reliance on $P(z)$-weighted 3D galaxy distributions and their joint deployment in the [Euclid](../entities/euclid.md) Quick Data Release (Q1) workflow, the two codes differ fundamentally in how they extract overdensities.[^euclid-2026b] [AMICO](../entities/amico.md) applies a linear, unbiased, minimum-variance Optimal Filter $\Psi_c = M_c / N$ built from an explicit cluster template $M_c$ and background $N$, paired with iterative probabilistic membership cleaning.[^bellagamba-2018] [PZWav](../entities/pzwav.md) is a geometrical peak-finding algorithm that smooths $P(z)$-weighted redshift-slice density maps using a Difference-of-Gaussians (DoG) adaptive wavelet kernel without assuming a cluster luminosity function or parametric radial/magnitude template.[^euclid-2019][^werner-2023]

## Key Differences

| Feature | [AMICO](../entities/amico.md) | [PZWav](../entities/pzwav.md) |
|---|---|---|
| **Detection paradigm** | Linear, unbiased, minimum-variance Optimal Filtering on a 3D sky-redshift grid[^bellagamba-2018] | Geometrical peak finding via adaptive wavelet smoothing on $P(z)$-weighted redshift slices[^euclid-2019][^werner-2023] |
| **Cluster model assumptions** | Assumes an explicit cluster spatial and luminosity template $M_c$ relative to field background $N$ ($\Psi_c = M_c / N$)[^bellagamba-2018] | Model-independent of cluster luminosity function and red sequence; smooths density maps with a DoG wavelet kernel at cluster scales ($0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$)[^werner-2023] |
| **Color dependence** | Deliberately omits galaxy colors (uses positions, single-band magnitudes such as $r < 24$, and $p_i(z)$)[^maturi-2019] | Does not assume a red sequence; operates on galaxy positions and full $P(z)$ distributions[^werner-2023] |
| **Deblending / overlapping systems** | Iterative candidate extraction assigns probabilistic memberships $P(i \in j)$ and updates field probabilities $P_{f,i}$ to subtract each detected cluster's imprint[^bellagamba-2018] | Geometrical DoG kernel filters structures at $0.5$–$1.4\ \mathrm{Mpc}$ cluster scales; mock tests show $<1\%$ fragmentation or overmerging for $\ge 2$ counterparts[^werner-2023] |
| **Primary observables & outputs** | Likelihood amplitude $A$, probabilistic galaxy memberships $P_i(j)$, apparent richness $\lambda$, and intrinsic richness $\lambda_*$[^bellagamba-2018][^maturi-2019] | Signal-to-noise ($\mathrm{S/N}$) density peaks, cluster centres, and redshifts[^werner-2023] |
| **Survey deployments** | [KiDS-DR3](../entities/kids-dr3.md) ($7988$ candidates at $0.1 < z < 0.8$, $S/N > 3.5$) and joint [Euclid](../entities/euclid.md) Q1 workflow[^maturi-2019][^euclid-2026b] | **S-PLUS** (`entities/s-plus`, candidate) DR1 ($4499$ groups/clusters at $z \le 0.4$, $S/N > 3.3$) and joint [Euclid](../entities/euclid.md) Q1 workflow[^werner-2023][^euclid-2026b] |

## Evidence

- **Euclid Cluster Finder Challenge selection:** In the fourth [Euclid](../entities/euclid.md) CFC benchmarking six blind optical/NIR algorithms on a $300\ \mathrm{deg}^2$ *Euclid*-like mock catalog to $z > 2.5$ (`PhotReal` $YJH+grizY$ photo-$z$), three algorithms reached $>80\%$ completeness at $80\%$ mean purity down to $M \sim 10^{14}\,\mathrm{M}_\odot$ up to $z = 2$, leading to the joint selection of [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) for the [Euclid](../entities/euclid.md) pipeline.[^euclid-2019]
- **AMICO mock and KiDS-DR3 benchmarks:** On N-body + semi-analytic mocks, [AMICO](../entities/amico.md) achieves near-unity completeness for $M \sim 10^{14}\,M_\odot/h$ across $0.3 < z < 1.0$, negligible false detections at $\mathrm{S/N} > 5$, redshift scatter $\sim 0.5\,\sigma_z$, and $>50\%$ deblending success down to $0.5 \times R_{200}$ projected separation or $2 \times \sigma_z$ line-of-sight separation.[^bellagamba-2018] On [KiDS-DR3](../entities/kids-dr3.md) ($377\ \mathrm{deg}^2$ unmasked), [AMICO](../entities/amico.md) detects $7988$ candidates ($0.1 < z < 0.8$, $S/N > 3.5$) with purity approaching $90\%$–$95\%$ and cluster redshift scatter $\Delta z / (1+z) \sim 0.02$.[^maturi-2019]
- **PZWav mock and S-PLUS DR1 benchmarks:** On **S-PLUS** (`entities/s-plus`, candidate) DR1 ($273\ \mathrm{deg}^2$ in Stripe 82, 12 optical bands, $r \le 21.0\ \mathrm{AB}$), [PZWav](../entities/pzwav.md) detects $4499$ groups and clusters at $S/N > 3.3$ ($z \le 0.4$), achieving $>80\%$ completeness and $>75\%$ purity (peaking at $\sim 90\%$ completeness and $\sim 80\%$ purity in $0.20 < z < 0.25$) for $M_{200} > 10^{14}\ M_\odot$ on a Millennium/`L-GALAXIES` mock lightcone while recovering $\sim 80\%$ of known X-ray and SZ clusters in the footprint.[^werner-2023]
- **PZWav centering and fragmentation:** Against true mock halo centres ($M_{200} > 10^{14}\ M_\odot$), [PZWav](../entities/pzwav.md) achieves a positional scatter of $\sigma_R = 12\ \mathrm{kpc}$ and $<1\%$ fragmentation or overmerging when requiring at least 2 counterparts ($\sim 0.01\%$ for 4 counterparts).[^werner-2023]
- **Joint Euclid Q1 validation:** Running [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) together on [Euclid](../entities/euclid.md) Q1 (EDFF, EDFS, EDFN) yields a purity-focused joint catalogue of $426$ high-$\mathrm{S/N}$ clusters at $0.2 \leq z_p \leq 1.5$ ($349$ with external multi-wavelength counterparts, $77$ new candidates including $8$ spectroscopically confirmed via $>5$ members within $2\,\mathrm{Mpc}$, and $20$ flagged as likely spurious) plus $58$ joint detections at $1.5 \leq z \leq 2$ ($15$ with clear visual overdensities).[^euclid-2026b]

## Tradeoffs / Physical Mechanism

- **Template optimization vs. model independence:** [AMICO](../entities/amico.md) maximizes $\mathrm{S/N}$ for systems matching its cluster template $M_c$ and explicitly accounts for survey masks and local large-scale structure background fluctuations, yielding a calibrated [Mass-Richness Relation](../concepts/mass-richness-relation.md) ($\log A - \log M$ slope $\sim 0.50$–$0.60$, amplitude scatter $\sim 0.13$–$0.15$) and probabilistic memberships $P_i(j)$ that enable data-driven selection-function mocks.[^bellagamba-2018][^maturi-2019] By contrast, [PZWav](../entities/pzwav.md) avoids assuming any cluster luminosity function, reducing sensitivity to evolutionary mismatch in galaxy luminosity models across redshift at the cost of not natively producing template-weighted membership probabilities.[^werner-2023]
- **Mass-proxy and Malmquist systematics:** In [KiDS-DR3](../entities/kids-dr3.md), [AMICO](../entities/amico.md)'s amplitude $A$ suffers from Malmquist bias near the completeness limit at $z > 0.3$ and high bias in the lowest redshift bin, making apparent and intrinsic [Cluster Richness](../concepts/cluster-richness.md) ($\lambda$, $\lambda_*$) derived from $P_i(j)$ more reliable unbiased mass proxies.[^maturi-2019]
- **Deblending vs. scale filtering:** [AMICO](../entities/amico.md)'s iterative membership subtraction directly addresses [Projection Effects](../concepts/projection-effects.md) and [Percolation](../concepts/percolation.md) blending along the line of sight without hard spatial exclusion radii, whereas [PZWav](../entities/pzwav.md) suppresses background gradients and isolates cluster cores geometrically through the $0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$ DoG wavelet scales.[^bellagamba-2018][^werner-2023]
- **Complementarity in joint surveys:** Combining [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) in the [Euclid](../entities/euclid.md) Q1 pipeline mitigates algorithm-specific systematics and prioritizes high purity over completeness across $0.2 \leq z_p \leq 1.5$, noting that raising purity requirements from $80\%$ to $90\%$ in mocks lowers completeness by $\sim 1.4\times$ at $M > 10^{14}\,\mathrm{M}_\odot$.[^euclid-2019][^euclid-2026b]

## Related

- [AMICO](../entities/amico.md) — Optimal matched-filter cluster finder with iterative probabilistic membership cleaning.[^bellagamba-2018]
- [PZWav](../entities/pzwav.md) — Geometrical $P(z)$-weighted Difference-of-Gaussians adaptive wavelet cluster finder.[^werner-2023]
- [Euclid](../entities/euclid.md) — Wide and deep optical/NIR survey that selected and deployed both [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) in its cluster pipeline.[^euclid-2019][^euclid-2026b]
- [KiDS-DR3](../entities/kids-dr3.md) — Wide optical survey used for [AMICO](../entities/amico.md) cluster catalog construction and data-driven selection-function characterization.[^maturi-2019]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Full $p_i(z)$ / $P(z)$ distributions (e.g., from [BPZ](../entities/bpz.md)) used by both codes in place of red-sequence color cuts.[^maturi-2019][^werner-2023]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Purity/completeness trade-offs and color-selection biases addressed by non-color $P(z)$ cluster finders.[^euclid-2019][^maturi-2019]

## Source History

- [bellagamba-2018](../sources/bellagamba-2018.md) — Introduced [AMICO](../entities/amico.md), its optimal filter $\Psi_c = M_c/N$, iterative probabilistic deblending, and mock mass–amplitude calibration.[^bellagamba-2018]
- [euclid-2019](../sources/euclid-2019.md) — Benchmarked six blind cluster finders in the [Euclid](../entities/euclid.md) CFC and selected [AMICO](../entities/amico.md) and [PZWav](../entities/pzwav.md) for the mission pipeline.[^euclid-2019]
- [maturi-2019](../sources/maturi-2019.md) — Applied [AMICO](../entities/amico.md) to [KiDS-DR3](../entities/kids-dr3.md), deriving data-driven selection functions and contrasting $A$ against unbiased $\lambda$ and $\lambda_*$ mass proxies.[^maturi-2019]
- [werner-2023](../sources/werner-2023.md) — Applied [PZWav](../entities/pzwav.md) to **S-PLUS** (`entities/s-plus`, candidate) DR1, quantifying its DoG wavelet completeness, purity, centering scatter, and fragmentation rate.[^werner-2023]
- [euclid-2026b](../sources/euclid-2026b.md) — Validated the joint [AMICO](../entities/amico.md) + [PZWav](../entities/pzwav.md) [Euclid](../entities/euclid.md) workflow on real Q1 observations up to $z = 2$.[^euclid-2026b]

[^bellagamba-2018]: AMICO: optimized detection of galaxy clusters in photometric surveys. Bellagamba, Fabio. 2018.
[^euclid-2019]: Euclid preparation. III. Galaxy cluster detection in the wide photometric survey, performance and algorithm selection. Euclid Collaboration. 2019.
[^euclid-2026b]: Euclid Quick Data Release (Q1): XXXIV. First detections from the Euclid galaxy cluster workflow. Euclid Collaboration. 2026.
[^maturi-2019]: AMICO galaxy clusters in KiDS-DR3: sample properties and selection function. Maturi, Matteo. 2019.
[^werner-2023]: S-PLUS DR1 galaxy clusters and groups catalogue using PzWav. Werner, S. V. 2023.
