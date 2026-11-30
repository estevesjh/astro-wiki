---
type: Source
title: "BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies"
description: "Phase-space analysis of Abell 963 at z = 0.2 from BUDHIES combining HI observations, optical/NUV photometry, and a Gunn-Gott ram-pressure stripping model embedded in cosmological simulations."
tags: ["galaxy-clusters", "ram-pressure-stripping", "galaxy-quenching"]
aliases: ["2015MNRAS.448.1715J", "1501.03819"]
bibcode: "2015MNRAS.448.1715J"
arxiv: "1501.03819"
doi: "10.48550/arXiv.1501.03819"
year: 2015
first_author: "Jaffé, Yara L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:42Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.448.1715J"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.448.1715J"
    title: "BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies"
    author: "human:jaffe"
    last_modified: "2015-01-01T00:00:00Z"
---

# Jaffé (2015): BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies

## Summary

This paper investigates the effect of intracluster medium (ICM) ram-pressure stripping on neutral hydrogen (HI) gas removal and subsequent star-formation quenching in Abell 963 (A963\_1), a massive, relaxed, X-ray bright galaxy cluster at $z = 0.2039$ observed by the Blind Ultra Deep HI Environmental Survey (BUDHIES).[^raw] Using Westerbork Synthesis Radio Telescope (WSRT) HI observations combined with optical ($B$, $R$, SDSS), NUV/FUV (GALEX), near-infrared (UKIRT), Spitzer imaging, and WIYN/WHT spectroscopy, the authors construct projected phase-space (PPS) diagrams ($|\Delta v|/\sigma$ versus $r/R_{200}$) out to $\sim 3 \times R_{200}$ to statistically infer galaxy orbital histories.[^raw]

To interpret the observed segregation of HI-detected and non-detected galaxies, the authors embed an analytical Gunn-Gott ram-pressure stripping model—parameterized using A963\_1's ICM density profile, observed galaxy stellar masses, and the BUDHIES HI detection limit ($\gtrsim 2 \times 10^9 M_\odot$)—into cosmological simulations.[^raw] The predicted phase-space stripping map agrees closely with the observed distribution of HI-detected and non-detected blue (late-type) galaxies, demonstrating that ram-pressure stripping can remove HI gas down to the survey detection limit during a galaxy's first infall through the ICM.[^raw]

Combining HI detections with optical ($B-R$) and ultraviolet ($NUV-r$) colours reveals a post-stripping evolutionary sequence: infalling gas-rich, star-forming galaxies lose their HI reservoir via ram-pressure stripping on first passage, after which their star formation decays over several hundred Myr as they oscillate and settle into the virialized core ($\gtrsim 4\ \mathrm{Gyr}$).[^raw] However, a significant fraction of gas-poor, red early-type galaxies already reside in the cluster outskirts/infall region and cannot be explained by ram-pressure stripping or backsplashing alone, pointing to pre-processing in lower-mass groups or the field prior to cluster infall.[^raw]

## Key Claims & Measurements

- **BUDHIES survey & HI detection limit:** BUDHIES covers two clusters at $0.16 \le z \le 0.22$ with an effective volume depth of $328\ \mathrm{Mpc}$ and $\sim 12 \times 12\ \mathrm{Mpc}$ sky coverage per cluster, detecting 127 HI galaxies in A963\_1 and 36 in A2192\_1 down to $M_{\rm HI} \gtrsim 2 \times 10^9 M_\odot$.[^raw]
- **A963\_1 global properties:** A963\_1 at $z = 0.2039$ has a dynamical mass of $1.1 \times 10^{15} h^{-1} M_\odot$, velocity dispersion $\sigma_{\rm cl} = 993\ \mathrm{km\ s^{-1}}$, virial radius $R_{200} = 1.55\ h^{-1}\mathrm{Mpc}$, and X-ray luminosity $L_X \simeq 3.4 \pm 1 \times 10^{44}\ \mathrm{erg\ s^{-1}}\ h^{-2}$ centered on the cD/BCG.[^raw]
- **Mass-limited & colour-split galaxy samples:** For a stellar-mass-limited sample ($M_\star > 10^{10} M_\odot$), the red sequence contains 128 total galaxies (109 massive, 1 HI-detected) and the blue cloud contains 118 total galaxies (49 massive, 65 HI-detected).[^raw]
- **Phase-space HI segregation (completeness-corrected, mass-limited):** In the combined "HI-poor" zone (ram-pressure stripping cone plus virialized region), the blue-galaxy HI detection fraction is $f_{b,{\rm HI}} = 9\%$ ($0\%$ in the stripping cone alone; $14\%$ in the virialized region), compared to $f_{b,{\rm HI}} = 67\%$ in the "HI-rich" recent-infall zone.[^raw]
- **Optical & NUV colour segregation:** In the "HI-poor" zone, red-sequence galaxies make up $f_r = 80\%$ and blue-cloud galaxies $f_b = 20\%$, whereas in the "HI-rich" infall zone $f_r = 59\%$ and $f_b = 41\%$.[^raw] Across $NUV-r$ stellar-population age bins, the youngest galaxies ($<300\ \mathrm{Myr}$, $f_{UV_{\rm blue}}$) drop from $15\%$ in the "HI-rich" zone to $5\%$ in the "HI-poor" zone ($4\%$ in the stripping cone), while intermediate-age galaxies ($300\text{--}600\ \mathrm{Myr}$, $f_{UV_{\rm green}}$) account for $25\%$ in the "HI-rich" zone and $14\%$ inside the stripping cone.[^raw]
- **Settling and quenching timescale:** Galaxies stripped on first infall oscillate in phase-space and settle into the virialized core via dynamical friction over $\gtrsim 4\ \mathrm{Gyr}$, during which star formation is completely quenched.[^raw]

## Key Equations & Formalism

- **Normalized line-of-sight velocity in projected phase-space:**
  $$\frac{|\Delta v|}{\sigma} = \frac{|c(z-z_{cl})|}{(1+z_{cl})\sigma}$$
  where $z$ is the galaxy redshift, $z_{cl}$ is the cluster redshift, $c$ is the speed of light, and $\sigma$ is the cluster velocity dispersion.[^raw]
- **Optical red-sequence colour-magnitude relation:**
  $$B - R = -0.042 \times R + 2.98$$
  fitted to the reddest ($B - R > 1.9$) early-type galaxies in A963\_1; blue-cloud galaxies are defined as lying $>0.25\ \mathrm{mag}$ bluer than this relation.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z_{\rm cl}$ | Cluster redshift ($0.2039$ for A963\_1) | dimensionless |
| $R_{200}$ | Cluster virial radius ($1.55\ h^{-1}\mathrm{Mpc}$ for A963\_1) | $h^{-1}\mathrm{Mpc}$ |
| $\sigma_{\rm cl}$, $\sigma$ | Cluster line-of-sight velocity dispersion ($993\ \mathrm{km\ s^{-1}}$) | $\mathrm{km\ s^{-1}}$ |
| $L_X$ | Cluster X-ray luminosity | $\mathrm{erg\ s^{-1}}\ h^{-2}$ |
| $M_\star$ | Galaxy stellar mass (Kroupa IMF) | $M_\odot$ |
| $r$ | Projected clustercentric radial distance | $h^{-1}\mathrm{Mpc}$ (normalized by $R_{200}$) |
| $|\Delta v|/\sigma$ | Normalized absolute line-of-sight peculiar velocity | dimensionless |
| $f_r$, $f_b$ | Completeness-corrected red-sequence and blue-cloud galaxy fractions | percent ($\%$) |
| $f_{b,{\rm HI}}$ | HI-detected fraction among blue-cloud galaxies | percent ($\%$) |
| $f_{UV_{\rm blue}}$, $f_{UV_{\rm green}}$, $f_{UV_{\rm red}}$ | Galaxy fractions in $NUV-r$ age bins ($<300$, $300\text{--}600$, $>600\ \mathrm{Myr}$) | percent ($\%$) |

## Data, Mocks & Tools Used

- **BUDHIES** (`entities/budhies`, candidate) — Blind Ultra Deep HI Environmental Survey providing the WSRT HI dataset and multiwavelength cluster coverage.[^raw]
- **WSRT** (`entities/wsrt`, candidate) — Westerbork Synthesis Radio Telescope used for ultra-deep HI observations of A963\_1 and A2192\_1.[^raw]
- **INT** (`entities/int`, candidate) — Isaac Newton Telescope used for $B$- and $R$-band optical imaging.[^raw]
- [GALEX](../entities/galex.md) — Provided NUV and FUV imaging for stellar-population age diagnostics.[^raw]
- [Spitzer](../entities/spitzer.md) — Provided infrared imaging for BUDHIES clusters.[^raw]
- **UKIRT** (`entities/ukirt`, candidate) — Provided near-infrared imaging.[^raw]
- [SDSS](../entities/sdss.md) — Provided 5-band optical photometry (and limited spectra) used to derive absolute magnitudes and stellar masses.[^raw]
- **WIYN & WHT** (`entities/wiyn`, candidate; `entities/wht`, candidate) — Spectroscopic follow-up (including AF2 on WHT) to establish cluster membership.[^raw]
- **InterRest** (`entities/interrest`, candidate) — Interpolation utility used to convert 5-band SDSS photometry to rest-frame absolute magnitudes.[^raw]

## Entities Mentioned

- **BUDHIES** (`entities/budhies`, candidate) — Primary survey of A963\_1 and A2192\_1 at $0.16 \le z \le 0.22$.
- **WSRT** (`entities/wsrt`, candidate) — Radio telescope for HI detections ($M_{\rm HI} \gtrsim 2 \times 10^9 M_\odot$).
- [SDSS](../entities/sdss.md) — Source of 5-band photometry and supplemental spectra.
- [Spitzer](../entities/spitzer.md) — Ancillary infrared imaging.
- [GALEX](../entities/galex.md) — NUV and FUV photometry for $NUV-r$ colour-age binning.
- **INT** (`entities/int`, candidate) — $B$- and $R$-band imaging for colour-magnitude diagrams and morphological classification.
- **UKIRT** (`entities/ukirt`, candidate) — Near-infrared imaging.
- **WIYN** (`entities/wiyn`, candidate) — Spectroscopic membership campaign.
- **WHT** (`entities/wht`, candidate) — AF2 spectroscopic membership campaign.

## Concepts Covered

- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Modeled via Gunn-Gott (1972) formalism embedded in cosmological simulations to predict HI stripping in phase-space.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Traced through optical ($B-R$) and ultraviolet ($NUV-r$) colours following HI removal, plus pre-processing of passive infall galaxies.
- [Navarro-Frenk-White (NFW) Density Profile](../concepts/nfw-profile.md) — Used to compute the cluster escape velocity curve in projected phase-space.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Central cD galaxy marking the X-ray center of A963\_1.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Context for spiral-to-S0 transformation and early- vs. late-type cluster segregation.
- [Projection Effects](../concepts/projection-effects.md) — Projected phase-space ($r$, $v_{\rm los}$) provides lower limits on 3D radius and velocity, mitigated via mass-limited samples in regular clusters.

## Limitations & Caveats

- **Single-cluster focus & regular-cluster assumption:** The phase-space stripping analysis focuses on A963\_1 (ignoring minor X-ray substructures at $r > R_{200}$) and cannot be robustly applied to highly irregular or merging clusters.[^raw]
- **Projection uncertainties:** Observed PPS quantities ($r$, $|\Delta v|$) are lower limits to true 3D clustercentric radii and velocities due to projection along the line of sight.[^raw]
- **Unaccounted passive infallers:** A substantial population of gas-poor, red early-type galaxies in the infall region cannot be explained by the ram-pressure stripping model or backsplashing alone, indicating pre-processing in groups or the field.[^raw]
- **Image quality & extinction:** Poor INT image quality prevented robust morphological classification for the full sample (forcing reliance on colours), and internal dust extinction was not included in the $NUV-r$ SSP age thresholds (which serve as lower limits).[^raw]

## Key Figures

- `bright_vs_massive_A963.eps` — $R$-band magnitude versus $\log(M_\star)$ for A963\_1 members, highlighting HI detections, the $M_\star = 10^{10} M_\odot$ mass cut, and the spectroscopic magnitude limit.[^raw]
- `CMD_A963.eps` — Optical $B-R$ vs. $R$ colour-magnitude diagram showing the red-sequence fit, blue-cloud boundary, and HI detections.[^raw]
- `UV_CMD_A963.eps` — $NUV-r$ vs. $R$ colour-magnitude diagram with dotted lines separating $<300\ \mathrm{Myr}$, $300\text{--}600\ \mathrm{Myr}$, and $>600\ \mathrm{Myr}$ SSP age bins.[^raw]
- `PPS_A963_1.eps` — Observed projected phase-space diagram for all A963\_1 members with NFW escape-velocity curve and HI-rich region boundary.[^raw]
- `PPS_color_A963_1.eps` — Projected phase-space distribution split by optical red-sequence and blue-cloud colours.[^raw]
- `PPS_UVcolor_A963_1.eps` — Projected phase-space distribution split by $NUV-r$ stellar-population age bins.[^raw]
- `Fractions_A963_1.eps` — Galaxy population fractions across projected phase-space regions.[^raw]
- `Example_orbits.eps` — Example simulated galaxy orbital histories in phase-space.[^raw]
- `hexplot_mario.eps` — Simulated phase-space distribution plot.[^raw]
- `mainplot.eps` — Main combined observed and simulated phase-space ram-pressure stripping comparison.[^raw]
- `rps_parameter_variation.eps` — Ram-pressure stripping model parameter variation plot.[^raw]
- `rps_parameter_variation3.eps` — Additional ram-pressure stripping model parameter variation plot.[^raw]

[^raw]: Jaffé, Yara L. (2015). "BUDHIES II: a phase-space view of H I gas stripping and star formation quenching in cluster galaxies." 2015MNRAS.448.1715J.
