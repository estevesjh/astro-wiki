---
type: Source
title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
description: "Presents a catalogue of 4499 galaxy groups and clusters over 273 deg^2 in Stripe 82 from S-PLUS DR1 using the PzWav geometrical peak-finding algorithm, validated against a Millennium-based mock lightcone and X-ray/SZ/optical catalogues."
tags: ["cluster-catalogues", "galaxy-clusters", "photometric-redshifts", "s-plus", "pzwav", "author-selection"]
author_selection: true
aliases: ["2023MNRAS.519.2630W", "2211.04243"]
bibcode: "2023MNRAS.519.2630W"
arxiv: "2211.04243"
doi: "10.1093/mnras/stac3273"
year: 2023
first_author: "Werner, S. V."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:20:41Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.519.2630W"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.519.2630W"
    title: "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav"
    author: "human:werner"
    last_modified: "2023-01-01T00:00:00Z"
---

# Werner (2023): S-PLUS DR1 galaxy clusters and groups catalogue using PzWav

## Summary
This paper presents a catalogue of 4499 galaxy groups and clusters detected over $273\ \mathrm{deg}^2$ in the Stripe 82 region using the first data release (DR1) of the Southern Photometric Local Universe Survey (S-PLUS), which observes in 12 optical bands (5 broad, 7 narrow).[^raw] Cluster detection is performed with the geometrical peak-finding code PzWav, which constructs galaxy density maps in redshift slices weighted by full photometric redshift probability distribution functions $P(z)$ and smooths them with a Difference-of-Gaussians (DoG) wavelet kernel at cluster scales ($0.5\ \mathrm{Mpc}$ and $1.4\ \mathrm{Mpc}$) without assuming a cluster luminosity function or red sequence.[^raw]

To optimize PzWav parameters and quantify selection performance, the authors construct a $324\ \mathrm{deg}^2$ mock lightcone from the `L-GALAXIES` semi-analytical model run on the *Planck 1*-scaled Millennium Run simulation, empirically downsampled to match S-PLUS DR1 $r$-band galaxy number counts and smeared with magnitude-dependent photometric redshift uncertainties.[^raw] At a signal-to-noise threshold of $S/N > 3.3$ over $0.1 < z < 0.4$ and $M_{200} > 10^{14}\ M_\odot$, the catalogue achieves $>80\%$ completeness and $>75\%$ purity (reaching $80\%$ pure and complete in the abstract benchmark, and $\sim 90\%$ completeness / $\sim 80\%$ purity in $0.20 < z < 0.25$), while recovering $\sim 80\%$ of known X-ray and Sunyaev–Zel'dovich (SZ) clusters in the same footprint.[^raw]

## Key Claims & Measurements
- **Catalogue size and footprint:** 4499 galaxy groups and clusters are detected over $273\ \mathrm{deg}^2$ of Stripe 82 in S-PLUS DR1 (after excluding $\alpha \le -45^\circ$ near the Galactic plane from the $336\ \mathrm{deg}^2$ DR1 footprint), using galaxies with $r \le 21.0\ \mathrm{AB}$ and $z \le 0.4$ (corresponding to $M = -20.5$ at $z = 0.4$).[^raw]
- **S-PLUS DR1 photometric redshift quality:** For $z < 0.4$, BPZ photometric redshifts achieve a bias of $0.003$, precision $\delta_z/(1+z) = 0.026$, and an outlier fraction of $2.9\%$; for red galaxies (roughly one-third of the sample), these improve to bias $= -0.001$, $\delta_z/(1+z) = 0.018$, and $0.5\%$ outliers.[^raw]
- **Completeness and purity:** At $S/N > 3.3$ for $M_{200} > 10^{14}\ M_\odot$, the mock analysis yields $80\%$ purity and completeness over $0.1 < z < 0.4$ ($>75\%$ purity and $>80\%$ completeness in the conclusions summary), peaking at $\sim 90\%$ completeness and $\sim 80\%$ purity in $0.20 < z < 0.25$.[^raw]
- **Fragmentation and overmerging:** Less than $1\%$ of clusters and groups suffer from fragmentation or overmerging when requiring at least 2 counterparts, dropping to $\sim 0.01\%$ for 4 counterparts.[^raw]
- **Positional and redshift accuracy:** Against true halo centres in the mock ($M_{200} > 10^{14}\ M_\odot$), PzWav achieves a positional scatter of $\sigma_R = 12\ \mathrm{kpc}$ and redshift scatter $\sigma_z = 8.8 \times 10^{-3}$; against X-ray/SZ centres in observations, the positional scatter is $240 \pm 170\ \mathrm{kpc}$, and spectroscopic redshift comparisons yield $(z_{\rm PZWAV} - z_{\rm true})/(1+z_{\rm true}) < 0.012$.[^raw]
- **Multiwavelength and optical recovery:** PzWav recovers $86\text{--}97\%$ of massive ACTPol SZ clusters, $74\%$ ($85\%$ broad match) of `3MM/SDSS` X-ray clusters, $56\%$ ($76\%$ broad match) of `XCS` X-ray clusters, and $\sim 30\text{--}98\%$ of literature optical catalogues depending on matching criteria.[^raw]
- **New detections:** Among 1185 systems detected at $S/N > 5.0$, 134 have no counterparts in the compared literature catalogues, SIMBAD, or NED; $1.4\%$ of systems with $\ge 10$ galaxies ($2.4\%$ with $\ge 5$ galaxies) are newly identified groups/clusters, while $9.5\%$ of the unassociated objects are estimated to be small groups or spurious detections.[^raw]

## Key Equations & Formalism
- **Mock galaxy excess selection function:**
  $$s(m) = \frac{n_{\rm mock}(m) - n_{\rm S-PLUS}(m)}{n_{\rm mock}(m)}$$
  where $n_{\rm mock}(m)$ and $n_{\rm S-PLUS}(m)$ are the $r$-band galaxy number counts per square degree in $0.25\ \mathrm{mag}$ bins ($14 \le r \le 21\ \mathrm{AB}$); simulated galaxies with a uniform random draw $p_i \le s(m_i)$ are removed to eliminate the $\sim 40\%$ mock excess.[^raw]
- **Lightcone redshift-slice comoving assignment:**
  $$d_C(z_i) < d_{C,{\rm gal}} < d_C(z_i) + 30\ \mathrm{kpc}$$
  where $d_C(z)$ is the comoving distance used to assign mock galaxies to redshift $z_i$ before adding line-of-sight peculiar velocities.[^raw]
- **Cluster redshift accuracy metric:**
  $$\frac{z_{\rm PZWAV} - z_{\rm true}}{1 + z_{\rm true}}$$
  used to evaluate PzWav redshift residuals against spectroscopic redshifts ($< 0.012$) and mock halo redshifts ($\sigma_z = 8.8 \times 10^{-3}$ for $M_{200} > 10^{14}\ M_\odot$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Halo mass within radius of 200 times critical density | $M_\odot$ |
| $S/N$ | Detection signal-to-noise ratio of a PzWav peak | dimensionless |
| $z$ | Redshift | dimensionless |
| $P(z)$ | Galaxy photometric redshift probability distribution function | dimensionless |
| $r$ | S-PLUS / SDSS $r$-band apparent magnitude | AB mag |
| $s(m)$ | Mock-to-data galaxy count downsampling selection function | dimensionless |
| $n_{\rm mock}(m)$ | Mock galaxy number counts at magnitude $m$ | $\mathrm{deg}^{-2}$ |
| $n_{\rm S-PLUS}(m)$ | S-PLUS DR1 galaxy number counts at magnitude $m$ | $\mathrm{deg}^{-2}$ |
| $\sigma_R$ | Standard deviation of cluster central position offsets | kpc |
| $\sigma_z$ | Scatter in PzWav cluster redshift estimates | dimensionless |
| $\delta_z/(1+z)$ | Photometric redshift precision | dimensionless |
| $d_C(z)$ | Comoving distance at redshift $z$ | kpc / Mpc |
| $\Omega_M, \Omega_\Lambda, H_0$ | Flat $\Lambda$CDM cosmological parameters | $0.3$, $0.70$, $70\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- **S-PLUS DR1** (`entities/s-plus`, candidate) — 12-band optical imaging over Stripe 82 ($273\ \mathrm{deg}^2$ analysed) providing galaxy photometry and photo-$z$'s[^raw]
- [PzWav](../entities/pzwav.md) — geometrical Difference-of-Gaussians cluster finder applied to S-PLUS DR1 and mock lightcones[^raw]
- [BPZ](../entities/bpz.md) — Bayesian photometric redshift code producing S-PLUS DR1 photo-$z$ $P(z)$'s[^raw]
- **L-GALAXIES** (`entities/l-galaxies`, candidate) — semi-analytical galaxy formation model used to populate the mock lightcone[^raw]
- **Millennium Run** (`entities/millennium-run`, candidate) — dark matter $N$-body simulation scaled to *Planck 1* cosmology[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — *Planck 1* cosmological parameters used for the scaled Millennium Run lightcone[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — spectroscopic sample used to train random-forest star-galaxy separation and `3MM/SDSS` X-ray comparison[^raw]

## Entities Mentioned
- **S-PLUS** (`entities/s-plus`, candidate) — Southern Photometric Local Universe Survey (DR1 data; planned $9300\ \mathrm{deg}^2$ footprint)[^raw]
- **T80-South** (`entities/t80-south`, candidate) — $0.82\ \mathrm{m}$ robotic telescope at CTIO conducting S-PLUS[^raw]
- [PzWav](../entities/pzwav.md) — Difference-of-Gaussians optical/NIR cluster detection algorithm[^raw]
- [BPZ](../entities/bpz.md) — photometric redshift estimation code[^raw]
- **L-GALAXIES** (`entities/l-galaxies`, candidate) — semi-analytical model used for mock galaxies[^raw]
- **Millennium Run** (`entities/millennium-run`, candidate) — base dark matter simulation for the lightcone[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — cosmology framework for the rescaled mock simulation[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — spectroscopic training set and `3MM/SDSS` X-ray/optical cross-match[^raw]
- [redMaPPer cluster finder](../entities/redmapper.md) — cited in the introduction as a representative red-sequence cluster finder[^raw]
- **ACTPol** (`entities/actpol`, candidate) — SZ-selected massive cluster catalogue used for completeness validation[^raw]
- [XCS](../entities/xcs.md) — XMM Cluster Survey catalogue used for X-ray recovery comparison[^raw]
- **3MM/SDSS** (`entities/3mm-sdss`, candidate) — X-ray/SDSS cluster catalogue used for recovery comparison[^raw]
- **Legacy Surveys** (`entities/legacy-surveys`, candidate) — optical imaging used to inspect newly discovered clusters[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — acknowledged via DECam/DES Legacy Survey data products[^raw]

## Concepts Covered
- [Cosmology from galaxy cluster counts and mass calibration](../concepts/cluster-cosmology.md) — motivates unbiased cluster catalogues across wide mass and redshift ranges[^raw]
- [Line-of-sight projection effects (uncorrelated + correlated LSS)](../concepts/projection-effects.md) — highlighted as a primary noise source in optical cluster finding, mitigated using S-PLUS $P(z)$'s[^raw]
- [Cluster miscentering offset P(R_mis) and f_cen](../concepts/miscentering.md) — quantified via positional scatter $\sigma_R = 12\ \mathrm{kpc}$ in mocks and $240 \pm 170\ \mathrm{kpc}$ against X-ray/SZ centres[^raw]
- [Cluster finder percolation / masking and blending](../concepts/percolation.md) — percolation noted among geometrical methods; fragmentation/overmerging $< 1\%$ and bright-star masking planned for future releases[^raw]
- [Joint optical + SZ / X-ray mass calibration](../concepts/multiwavelength-calibration.md) — cross-matching and recovery checks against ACTPol SZ and X-ray (`3MM/SDSS`, `XCS`) catalogues[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — 12-band S-PLUS $P(z)$ precision and mock $NMAD(r)$ smearing[^raw]
- **Catalogue Completeness and Purity** (`concepts/catalogue-completeness-and-purity`, candidate) — mock-calibrated $S/N > 3.3$ selection trade-off[^raw]

## Limitations & Caveats
- **No narrow-band mock emulation:** Emission-line luminosities were omitted from the post-processed mock SEDs, so only the 5 broad-band ($u, g, r, i, z$) magnitudes were computed and photo-$z$ $P(z)$'s had to be modelled as Gaussians with standard deviation $NMAD(r)$ and zero outliers.[^raw]
- **Mock galaxy count excess:** The raw lightcone overpredicted galaxy counts by $\sim 40\%$ relative to S-PLUS DR1, requiring magnitude-dependent random downsampling via $s(m)$ across ten mock realizations.[^raw]
- **Footprint and redshift cuts:** Regions west of $\alpha = -45^\circ$ were excluded due to Galactic plane proximity, and the sample is restricted to $r \le 21.0\ \mathrm{AB}$ and $z \le 0.4$ to preserve selection homogeneity.[^raw]
- **Unmasked bright objects:** Bright-star/object masking was not yet applied in DR1 and is deferred to future data releases to improve sample purity.[^raw]
- **Spurious fraction among new $S/N > 5$ detections:** Approximately $9.5\%$ of newly detected $S/N > 5.0$ candidates without literature counterparts are estimated to be small groups or non-physical detections.[^raw]

## Key Figures
- `galaxy_count_splus2.pdf` — $r$-band galaxy number counts at $z < 0.44$ comparing the original mock, S-PLUS DR1 data, and the downsampled mock.[^raw]
- `densitymap_final.png` — PzWav galaxy density maps across three contiguous redshift slices over $1.4\ \mathrm{deg}^2$ of S-PLUS DR1.[^raw]
- `new_clusters.pdf` — Signal-to-noise ($S/N$) and redshift distribution of newly detected clusters absent from literature catalogues, SIMBAD, and NED.[^raw]
- `newclusters.pdf` — Legacy Survey images of two newly detected clusters (`SPLUS015840-011627` at $z \sim 0.18$ and `SPLUS003715+002246` at $z \sim 0.22$).[^raw]
- Additional figures present in the raw archive (from truncated sections): `clusters_centres.pdf`, `completeness_purity1.pdf`, `completeness_purity2.pdf`, `completeness_purity3.pdf`, `completeness_z.pdf`, `fb_sigm5bins_idr3bn.pdf`, `redmapper1.pdf`, `redmapper2.pdf`, `richness_catalogues2.pdf`, `sn_mass.pdf`, `splus_dr1_catalogue.pdf`.[^raw]

[^raw]: Werner, S. V. (2023). "S-PLUS DR1 galaxy clusters and groups catalogue using PzWav." 2023MNRAS.519.2630W.
