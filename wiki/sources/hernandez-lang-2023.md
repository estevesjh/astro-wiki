---
type: Source
title: "The PSZ-MCMF catalogue of Planck clusters over the DES region"
description: "Constructs and characterizes the PSZ-MCMF cluster catalogue by applying a two-pass MCMF optical confirmation algorithm to Planck SZE candidates down to S/N = 3 over the 5000 deg^2 DES footprint."
tags: ["cluster-cosmology", "sz-clusters", "optical-confirmation"]
aliases: ["2023MNRAS.525...24H", "2210.04666"]
bibcode: "2023MNRAS.525...24H"
arxiv: "2210.04666"
doi: "10.48550/arXiv.2210.04666"
year: 2023
first_author: "Hernández-Lang, D."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:13:36Z }
resource: "https://ui.adsabs.harvard.edu/abs/2023MNRAS.525...24H"
sources:
  - id: "raw"
    resource: "../../raw/2023MNRAS.525...24H"
    title: "The PSZ-MCMF catalogue of Planck clusters over the DES region"
    author: "human:hernandez-lang"
    last_modified: "2023-01-01T00:00:00Z"
---

# Hernández-Lang (2023): The PSZ-MCMF catalogue of Planck clusters over the DES region

## Summary
This paper presents the PSZ-MCMF galaxy cluster catalogue, the first systematic optical follow-up of [Planck](../entities/planck.md) Sunyaev-Zeldovich effect (SZE) cluster candidates down to a signal-to-noise ratio ($\mathrm{S/N}$) of 3 across the $5000\,\mathrm{deg}^2$ [Dark Energy Survey (DES)](../entities/des.md) footprint.[^raw] Using the [DES Year 3](../entities/des-y3.md) (Y3A2 GOLD) multi-band photometric catalogue in $g, r, i, z$ and the Multi-Component Matched Filter ([MCMF](../entities/mcmf.md)) confirmation algorithm, the authors identify optical counterparts, measure photometric redshifts and optical richnesses, and assign each candidate a contamination parameter $f_{\rm cont}$ representing the probability of a random superposition rather than a physically associated cluster.[^raw]

Because [Planck](../entities/planck.md) SZE candidates down to $\mathrm{S/N} > 3$ have large positional uncertainties (mean $5.26\,\mathrm{arcmin}$, median $5.36\,\mathrm{arcmin}$ for $\mathrm{S/N} < 4.5$) and a high initial noise-contamination fraction, the authors run [MCMF](../entities/mcmf.md) in two passes: first searching within $3$ times the [Planck](../entities/planck.md) positional uncertainty (mean aperture $\sim 15.9\,\mathrm{arcmin}$) to locate candidate optical counterparts, and second centering on the optical counterpart within $R_{500}(z)$.[^raw] Adopting $f_{\rm cont} < 0.3$ for $\mathrm{S/N} > 4.5$ and $f_{\rm cont} < 0.2$ for $\mathrm{S/N} > 3$ yields the full PSZ-MCMF catalogue at $90\%$ purity and $54\%$ completeness, pushing [Planck](../entities/planck.md) cluster detection to lower masses at all redshifts and out to $z \sim 1.3$.[^raw]

## Key Claims & Measurements
- **Initial Planck S/N > 3 candidate list:** Extracted $3{,}130$ SZE candidates at $\mathrm{S/N} > 3$ over the [DES](../entities/des.md) footprint using MMF3 on the six highest-frequency [Planck](../entities/planck.md) maps ($100$–$857\,\mathrm{GHz}$), of which $460$ are cross-matched to known clusters ($414$ in MCSZ, $46$ in [MCXC](../entities/mcxc.md) only) and $2{,}670$ are previously unvalidated.[^raw]
- **Initial SZE contamination:** Simulations with the Planck Sky Model v1.6.3 predict $f_{\rm SZE-cont} \approx 0.75$ ($\sim 25\%$ purity) at $\mathrm{S/N} > 3$, whereas the empirical [MCMF](../entities/mcmf.md) analysis infers $f_{\rm SZE-cont} \sim 50\%$ ($N_{\rm real,max} = 1{,}427$) at $\mathrm{S/N} > 3$ and $f_{\rm SZE-cont} \sim 9\%$ at $\mathrm{S/N} > 4.5$.[^raw]
- **PSZ-MCMF catalogue purity and completeness:** The full PSZ-MCMF catalogue ($f_{\rm cont} < 0.3$ for $\mathrm{S/N} > 4.5$ and $f_{\rm cont} < 0.2$ for $\mathrm{S/N} > 3$) achieves $90\%$ purity and $\sim 54\%$ completeness; the $f_{\rm cont} < 0.2$ ($< 0.1$) subsample contains $842$ ($604$) clusters with $90\%$ ($95\%$) purity and $53\%$ ($40\%$) completeness.[^raw]
- **New discoveries and redshifts:** The catalogue adds $589$ (abstract; $828$ at $\mathrm{S/N} > 3$ in summary) previously unknown [Planck](../entities/planck.md)-identified clusters over the [DES](../entities/des.md) footprint and provides redshifts for $50$ previously published $\mathrm{S/N} > 4.5$ [Planck](../entities/planck.md) clusters, extending detections up to $z \sim 1.3$.[^raw]
- **Photometric redshift accuracy:** Comparison with literature spectroscopic redshifts demonstrates a mean redshift offset $< 10^{-4}$ and an RMS scatter in $\Delta z / (1+z)$ of $0.47\%$.[^raw]
- **Multiple counterparts and mass rescaling:** About $10\%$ of [Planck](../entities/planck.md) candidates have multiple optical counterpart candidates, from which the lowest-$f_{\rm cont}$ counterpart is selected; [Planck](../entities/planck.md) $M_{500}$ estimates are rescaled by $1/0.8 = 1.25$ to account for hydrostatic mass bias and match weak-lensing-calibrated [SPT-SZ](../entities/spt-sz.md) masses.[^raw]
- **All-sky extrapolation:** Scaling the [DES](../entities/des.md) confirmation yield to the $\sim 30{,}000\,\mathrm{deg}^2$ extragalactic sky implies $\sim 6{,}000$ [Planck](../entities/planck.md) clusters could be confirmed with DES-like optical data, roughly $6$ times the number of clusters with redshifts in PSZ2.[^raw]

## Key Equations & Formalism
- **MMF3 multi-frequency SZE signal model:**
  $$\mathbf{M}_\nu(\mathbf{x}) = y_0\, \mathbf{j}_\nu\, T_{\theta_c}(\mathbf{x} - \mathbf{x}_0) + \mathbf{n}_\nu(\mathbf{x})$$
  where $\mathbf{M}_\nu(\mathbf{x})$ is the vector of frequency maps ($100$–$857\,\mathrm{GHz}$), $y_0$ is the central Comptonization amplitude at $\mathbf{x}_0$, $\mathbf{j}_\nu$ is the SZE frequency spectrum, $T_{\theta_c}$ is the universal pressure profile spatial template with core radius $\theta_c$, and $\mathbf{n}_\nu(\mathbf{x})$ is the noise vector from primary CMB and Galactic emission; the detection $\mathrm{S/N}$ is $\hat{y}_0 / \sigma_{\theta_C}$.[^raw]
- **SZE flux–mass scaling relation:**
  $$E^{-2/3}(z)\, D_A^2(z)\, Y_{5R500} = A \left[ \frac{M_{500}}{3 \times 10^{14}\, h_{70}^{-1}\, M_\odot} \right]^{5/3}$$
  where $A = 2.59 \times 10^{-5}\, h_{70}^{-1}\, \mathrm{Mpc}^2$, $E(z) = H(z)/H_0$, $D_A(z)$ is the angular diameter distance, and $Y_{5R500}$ is the Compton parameter integrated within $5 R_{500}$ in steradians.[^raw]
- **Incompleteness estimator:**
  $$N_{\rm missed}(f_{\rm cont} < f_{\rm cont}^{\rm max}) = N_{\rm real,max} - N_{\rm real}(f_{\rm cont}^{\rm max})$$
  where $N_{\rm real,max} = N_{\rm cand}(1 - f_{\rm SZE-cont}) = 1{,}427$ for the $\mathrm{S/N} > 3$ candidate list and $N_{\rm real}(f_{\rm cont}^{\rm max})$ is the estimated number of real clusters passing the threshold $f_{\rm cont}^{\rm max}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{S/N}$ | Signal-to-noise ratio of *Planck* SZE candidate ($\hat{y}_0 / \sigma_{\theta_C}$) | dimensionless |
| $y_0$ | Central Comptonization parameter amplitude fitted by MMF3 | dimensionless |
| $Y_{5R500}$ | Integrated Compton parameter within $5 R_{500}$ | $\mathrm{arcmin}^2$ or $\mathrm{sr}$ |
| $M_{500}$ | Halo mass within $R_{500}$ (rescaled by $1/0.8 = 1.25$) | $h_{70}^{-1}\, M_\odot$ |
| $R_{500}$ | Radius within which mean density is $500\,\rho_{\rm crit}(z)$ | $\mathrm{Mpc}$ |
| $\lambda$ | MCMF optical richness (radial- and color-weighted galaxy excess) | dimensionless |
| $f_{\rm cont}$ | Probability that an SZE-optical pairing is a random superposition | dimensionless |
| $f_{\rm cont}^{\rm max}$ | Maximum allowed $f_{\rm cont}$ threshold for a subsample | dimensionless |
| $f_{\rm SZE-cont}$ | Initial contamination fraction of the *Planck* SZE candidate list | dimensionless |
| $z_{\rm MCMF}$ | Cluster photometric redshift estimated by MCMF | dimensionless |
| $N_{\rm missed}$ | Number of real clusters missed below $f_{\rm cont}^{\rm max}$ | count |
| $D_A(z)$ | Angular diameter distance at redshift $z$ | $\mathrm{Mpc}$ |

## Data, Mocks & Tools Used
- [Planck](../entities/planck.md) — Full-mission $100$–$857\,\mathrm{GHz}$ frequency maps filtered with MMF3 to build the $\mathrm{S/N} > 3$ SZE candidate list, plus Planck Sky Model v1.6.3 simulations for initial purity estimation.[^raw]
- [DES Year 3](../entities/des-y3.md) — Y3A2 GOLD $g, r, i, z$ single-object fitting (SOF) photometry ($95\%$ completeness limits $23.72, 23.34, 22.78, 22.25\,\mathrm{mag}$), star-galaxy separation, and bright-star masking over $5000\,\mathrm{deg}^2$.[^raw]
- [MCMF](../entities/mcmf.md) — Multi-Component Matched Filter algorithm run in two passes ($3\times$ positional uncertainty, then $R_{500}$) with $\Delta z = 0.005$ redshift bins to measure $\lambda$, $z_{\rm MCMF}$, and $f_{\rm cont}$.[^raw]
- [MCXC](../entities/mcxc.md) — Meta-Catalog of X-Ray Detected Clusters of Galaxies used both to validate $46$ initial [Planck](../entities/planck.md) candidates and (with 2RXS) to calibrate red-sequence models.[^raw]
- [SPT-SZ](../entities/spt-sz.md) — Cluster catalogue used to calibrate [MCMF](../entities/mcmf.md) red-sequence models and provide the weak-lensing mass scale for the $1/0.8$ hydrostatic bias rescaling.[^raw]
- [redMaPPer](../entities/redmapper.md) — [DES Year 1](../entities/des-y1.md) spectroscopic cluster subset used in calibrating the [MCMF](../entities/mcmf.md) red-sequence models.[^raw]

## Entities Mentioned
- [Planck](../entities/planck.md) — Primary mm-wave survey and PSZ2/PSZ-SN3 SZE cluster candidate source.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 3](../entities/des-y3.md) / [DECam](../entities/decam.md) — Optical imaging survey and Y3A2 GOLD photometric dataset covering $\sim 5000\,\mathrm{deg}^2$.[^raw]
- [MCMF](../entities/mcmf.md) — Optical cluster confirmation and contamination-estimation tool.[^raw]
- [SPT-SZ](../entities/spt-sz.md) / [SPTpol](../entities/sptpol.md) / [ACT](../entities/act.md) — Ground-based SZE cluster surveys used for comparison and mass/red-sequence calibration.[^raw]
- [ROSAT](../entities/rosat.md) / [XMM-Newton](../entities/xmm-newton.md) / [eROSITA](../entities/erosita.md) / [MCXC](../entities/mcxc.md) — X-ray surveys and catalogues referenced for red-sequence calibration, validation, and comparison (including MARD-Y3).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder whose [DES Year 1](../entities/des-y1.md) spectroscopic sample aids red-sequence calibration.[^raw]

## Concepts Covered
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Joint SZE selection and optical [MCMF](../entities/mcmf.md) follow-up to confirm low-S/N [Planck](../entities/planck.md) candidates and quantify purity and completeness.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Radial- and color-weighted red-sequence excess $\lambda$ within $R_{500}$ used to identify counterparts and compute $f_{\rm cont}$.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Red-sequence $z_{\rm MCMF}$ estimation in $\Delta z = 0.005$ bins achieving $0.47\%$ RMS scatter in $\Delta z / (1+z)$.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Rescaling of [Planck](../entities/planck.md) $M_{500}$ estimates by $1/0.8 = 1.25$ to match weak-lensing-calibrated [SPT-SZ](../entities/spt-sz.md) masses.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Projected NFW radial profile used in the [MCMF](../entities/mcmf.md) galaxy weighting filter.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Random superpositions of unassociated optical systems along the line of sight within the large [Planck](../entities/planck.md) positional error circle, quantified by $f_{\rm cont}$.[^raw]

## Limitations & Caveats
- **High incompleteness at low S/N:** Pushing to $\mathrm{S/N} > 3$ probes lower masses and richnesses where real clusters are harder to separate from background richness fluctuations, resulting in $\sim 47\%$ incompleteness at $f_{\rm cont} < 0.2$ and $\sim 70\%$ at $f_{\rm cont} < 0.05$ (compared to $\sim 3\%$–$4\%$ at $\mathrm{S/N} > 4.5$ for $f_{\rm cont} < 0.2$).[^raw]
- **Large SZE positional uncertainties:** [Planck](../entities/planck.md) candidates at $\mathrm{S/N} < 4.5$ have a mean positional uncertainty of $5.26\,\mathrm{arcmin}$ (median $5.36\,\mathrm{arcmin}$), requiring a wide initial search ($3\times$ uncertainty) that increases the chance of random optical superpositions.[^raw]
- **Low-redshift, low-mass drop-off relative to X-ray:** Compared to the X-ray-selected MARD-Y3 catalogue over the same footprint, PSZ-MCMF lacks the lowest-mass systems at $z < 0.5$.[^raw]
- **Hydrostatic bias assumption:** Raw [Planck](../entities/planck.md) $M_{500}$ masses do not include hydrostatic mass bias and rely on a constant $1/0.8 = 1.25$ rescaling for consistency with weak-lensing-calibrated [SPT-SZ](../entities/spt-sz.md) masses.[^raw]

## Key Figures
- `Fig_SNR_new.png` — Cumulative number of [Planck](../entities/planck.md) cluster candidates down to $\mathrm{S/N} = 3$ ($3{,}130$ total, $2{,}670$ unvalidated), with the $\mathrm{S/N} = 4.5$ PSZ2 limit marked.[^raw]
- `MADPSZJ2135+0124.pdf` & `planck_14435.png` — Richness-versus-redshift profile and DES pseudo-color image for PSZ-SN3 J2135+0124 ($z_{\rm MCMF} = 0.24$).[^raw]
- `MADPSZJ0102-4915.pdf` & `planck_22222.png` — Richness-versus-redshift profile and DES pseudo-color image for PSZ-SN3 J0102-4915 ($z_{\rm MCMF} = 0.87$).[^raw]
- `fcont_examples_5.pdf` — Normalized richness distributions for random lines of sight versus [Planck](../entities/planck.md) candidates at $z = 0.05, 0.41, 0.75$ illustrating the $f_{\rm cont}$ calculation.[^raw]
- Additional figures in raw directory: `MADPSZJ0240-5948.pdf`, `MADPSZJ0605-3518.pdf`, `MADPSZJ2145-0144.pdf`, `MADPSZJ2347-0007.pdf`, `example_PSZ2_multi_rgb_v2_smaller.pdf`, `example_multisystem_rgb_smaller.pdf`, `example_z03_multicounter_vXI_rgb_smaller.pdf`, `planck_mass_vs_redshift_madpsz_v19_v8_fixed.pdf`, `planck_nfcont_final_best_v6_fcont03.pdf`.[^raw]

[^raw]: Hernández-Lang, D. (2023). "The PSZ-MCMF catalogue of Planck clusters over the DES region." 2023MNRAS.525...24H.
