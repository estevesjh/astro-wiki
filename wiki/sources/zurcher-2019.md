---
type: Source
title: "The Splashback Radius of Planck SZ Clusters"
description: "First detection of the splashback radius in Sunyaev-Zeldovich selected Planck PSZ2 galaxy clusters cross-correlated with Pan-STARRS DR1 photometric galaxies, yielding r_sp = 1.85_{-0.30}^{+0.26} h^{-1} Mpc."
tags: ["cluster-cosmology", "splashback-radius", "sz-clusters"]
aliases: ["2019ApJ...874..184Z", "1811.06511"]
bibcode: "2019ApJ...874..184Z"
arxiv: "1811.06511"
doi: "10.3847/1538-4357/ab08e8"
year: 2019
first_author: "Zürcher, Dominik"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...874..184Z"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...874..184Z"
    title: "The Splashback Radius of Planck SZ Clusters"
    author: "human:zurcher"
    last_modified: "2019-01-01T00:00:00Z"
---

# Zürcher (2019): The Splashback Radius of Planck SZ Clusters

## Summary

Zürcher & More (2019) investigate the existence and location of the [Splashback Radius](../concepts/splashback-radius.md) in galaxy clusters selected via the thermal Sunyaev-Zeldovich (SZ) effect rather than optical richness.[^raw] Earlier measurements using optically selected [redMaPPer](../entities/redmapper.md) clusters in [SDSS](../entities/sdss.md) and [Dark Energy Survey (DES)](../entities/des.md) found splashback radii roughly $20\pm5\%$ smaller than cold dark matter simulation predictions, raising concerns about [Optical Selection Bias](../concepts/optical-selection-bias.md), [Projection Effects](../concepts/projection-effects.md), and the circularity of using photometric galaxies both to identify clusters and to measure their outer density profiles.[^raw] By selecting clusters from the second [Planck](../entities/planck.md) Catalogue of Sunyaev-Zeldovich Sources (PSZ2)—where selection operates on scales around $R_{\rm 500c}$, well inside the expected splashback radius—and cross-correlating them with photometric galaxies from [Pan-STARRS](../entities/pan-starrs.md) DR1, the authors avoid optical cluster-finding circularity.[^raw]

Using 596 PSZ2 clusters in the redshift range $0.03 \leq z \leq 0.33$ (average $z = 0.177$, average mass $M_{\rm 500c} = 3.0 \times 10^{14}\,h^{-1}\,\mathrm{M}_\odot$) visually centered on their [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md), they measure the two-dimensional cluster-galaxy cross-correlation function via the Davis-Peebles estimator across three magnitude-limited Pan-STARRS sub-catalogs (PS 21, PS 21.5, and PS 22).[^raw] Deprojection to three dimensions reveals a sharp steepening feature with a logarithmic slope steeper than $-3$, which cannot be reproduced by a standard [Navarro-Frenk-White (NFW) density profile](../concepts/nfw-profile.md) plus a 2-halo term, confirming the presence of the splashback feature in SZ-selected clusters at $r_{\rm sp} = 1.85_{-0.30}^{+0.26}\,h^{-1}\,\mathrm{Mpc}$, consistent with collisionless dark matter expectations ($1.89\,h^{-1}\,\mathrm{Mpc}$).[^raw]

The authors also split the Pan-STARRS galaxy sample ($M_i - 5\log h < -18.94$) into red and blue populations by color to probe [environmental and satellite galaxy quenching](../concepts/galaxy-quenching.md).[^raw] Both red and blue galaxy populations exhibit logarithmic slopes steeper than $-2.5$ at the splashback radius, tentatively suggesting that a fraction of star-forming galaxies survive infall past their first orbital apocenter without quenching, though photometric errors at faint magnitudes limit a clean separation.[^raw]

## Key Claims & Measurements

- **PSZ2 cluster sample:** 596 confirmed SZ clusters in $0.03 \leq z \leq 0.33$, with mean redshift $z = 0.177$, mean $M_{\rm 500c} = 3.0 \times 10^{14}\,h^{-1}\,\mathrm{M}_\odot$, and converted mean $M_{\rm 200m} = 6.2 \times 10^{14}\,h^{-1}\,\mathrm{M}_\odot$ (compared to 8,643 redMaPPer clusters at $z=0.24$, $M_{\rm 500c}=0.9\times10^{14}\,h^{-1}\,\mathrm{M}_\odot$, $M_{\rm 200m}=1.8\times10^{14}\,h^{-1}\,\mathrm{M}_\odot$ in More et al. 2016).[^raw]
- **Pan-STARRS galaxy sub-catalogs:** Three extinction-corrected $i_{\mathrm{P1}}$-band depth-limited samples excluding $|b|<20\degr$: PS 21 ($21.00\,\mathrm{mag}$, $21{,}148\,\mathrm{deg}^2$, $93{,}772{,}329$ objects, $4{,}434\,\mathrm{deg}^{-2}$), PS 21.5 ($21.50\,\mathrm{mag}$, $20{,}586\,\mathrm{deg}^2$, $123{,}188{,}529$ objects, $5{,}984\,\mathrm{deg}^{-2}$), and PS 22 ($22.00\,\mathrm{mag}$, $15{,}689\,\mathrm{deg}^2$, $105{,}809{,}113$ objects, $6{,}744\,\mathrm{deg}^{-2}$).[^raw]
- **Inferred 3D splashback radius:** $r_{\rm sp} = 1.85_{-0.30}^{+0.26}\,h^{-1}\,\mathrm{Mpc}$ ($\sim 15\%$ precision) at average mass $M_{\rm 500c} = 3.0 \times 10^{14}\,h^{-1}\,\mathrm{M}_\odot$ and average $z = 0.18$, consistent with the theoretical $\Lambda$CDM expectation $r^{\mathrm{3D,theo}}_{\mathrm{sp}} = 1.89\,h^{-1}\,\mathrm{Mpc}$ computed with [COLOSSUS](../entities/colossus.md) (though $\sim 15\%$ deviations in either direction cannot be ruled out).[^raw]
- **Steepening slope:** The 3D cross-correlation logarithmic slope reaches values steeper than $-3$ at $r_{\rm sp}$, with the drop occurring sharply within a factor of $2$ in radius.[^raw]
- **Magnitude independence:** The location of the splashback radius does not depend on galaxy magnitude for galaxies fainter than $M_i - 5\log h = -19.44$.[^raw]
- **Color-split splashback feature:** Both red and blue galaxy samples ($M_i - 5\log h < -18.94$) show 3D logarithmic slopes steeper than $-2.5$ at the splashback radius; red galaxies show a steeper profile and a slight tendency toward smaller $r_{\rm sp}$ than blue galaxies, though the difference is not statistically significant within current errors.[^raw]
- **Cosmology assumed:** Flat $\Lambda$CDM with $\Omega_{\rm m} = 0.27$ and $h = 0.7$.[^raw]

## Key Equations & Formalism

- **Davis-Peebles cross-correlation estimator:**
  $$\xi_{\rm 2D}(R) = \frac{{\rm D}_1{\rm D}_2 - {\rm R}_1{\rm D}_2}{{\rm R}_1{\rm D}_2}$$
  where ${\rm D}_1{\rm D}_2$ and ${\rm R}_1{\rm D}_2$ are the normalized numbers of cluster-galaxy pairs and random-cluster-galaxy pairs at comoving projected separation $R$. Used instead of the Landy-Szalay estimator due to uncertainties in the Pan-STARRS galaxy masks.[^raw]
- **Star-galaxy separation and bright-star cut:**
  $$i_{\mathrm{P1,PSF}} - i_{\mathrm{P1,Kron}} < 0.05, \qquad i_{\mathrm{P1,PSF}} < 15.0$$
  where objects satisfying the first condition are flagged as stars and objects brighter than $i_{\mathrm{P1,PSF}} = 15.0$ are removed to prevent bright nearby stars from contaminating the extended galaxy catalog.[^raw]
- **MCMC priors on the 3D halo profile model:**
  Normal priors are placed on $\log_{10}(\alpha) \sim \mathcal{N}(\log_{10}(0.2), 1.2)$, $\log_{10}(\beta) \sim \mathcal{N}(\log_{10}(6.0), 0.4)$, and $\log_{10}(\gamma) \sim \mathcal{N}(\log_{10}(4.0), 0.4)$, with flat priors $[0.1, 5.0]$ on $\log_{10}(r_{\mathrm{s}})$ and $\log_{10}(r_{\mathrm{t}})$, and uninformative priors on $\log_{10}(\rho_{\mathrm{s}})$, $\rho_0$, and $s_{\mathrm{e}}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\rm sp}$ | Three-dimensional splashback radius | $h^{-1}\,\mathrm{Mpc}$ (comoving) |
| $r^{\mathrm{3D,theo}}_{\mathrm{sp}}$ | Theoretical 3D splashback radius prediction | $h^{-1}\,\mathrm{Mpc}$ (comoving) |
| $r$ | Three-dimensional radial distance from cluster center | $h^{-1}\,\mathrm{Mpc}$ (comoving) |
| $R$ | Projected radial distance from cluster center | $h^{-1}\,\mathrm{Mpc}$ (comoving) |
| $\xi_{\rm 2D}(R)$ | Two-dimensional cluster-galaxy cross-correlation | dimensionless |
| $M_{\mathrm{500c}}$ | Halo mass within $500\times$ critical density | $h^{-1}\,10^{14}\,\mathrm{M}_\odot$ |
| $M_{\mathrm{200m}}$ | Halo mass within $200\times$ mean matter density | $h^{-1}\,10^{14}\,\mathrm{M}_\odot$ |
| $Y_{500c}$ | Integrated Compton Y-parameter within $R_{\rm 500c}$ | $\mathrm{arcmin}^2$ / survey units |
| $z$ | Cluster redshift | dimensionless |
| $M_i - 5\log h$ | Absolute $i_{\mathrm{P1}}$-band magnitude | AB mag |
| $i_{\mathrm{P1,Kron}}, i_{\mathrm{P1,PSF}}$ | Pan-STARRS $i_{\mathrm{P1}}$-band Kron and PSF magnitudes | mag |
| $\rho_{\mathrm{s}}, r_{\mathrm{s}}, \alpha$ | Inner halo density normalization, scale radius, and Einasto slope | profile parameters |
| $r_{\mathrm{t}}, \beta, \gamma$ | Truncation radius and steepening transition parameters | profile parameters |
| $\rho_0, s_{\mathrm{e}}$ | Outer 2-halo density normalization and power-law slope | profile parameters |

## Data, Mocks & Tools Used

- [Planck Collaboration / CMB](../entities/planck.md) — Second Planck Catalogue of Sunyaev-Zeldovich Sources (PSZ2) union catalog ($1{,}653$ total, $1{,}203$ confirmed; $596$ selected in $0.03 \leq z \leq 0.33$ with $>83\%$ purity and $\sim 1.6\arcmin$ positional uncertainty) plus PSZ2 selection mask for randoms.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — 3$\pi$ Steradian Survey DR1 (`StackObjectThin` table from MAST and $gri$ stack images for BCG visual centering) across PS 21, PS 21.5, and PS 22 sub-catalogs.[^raw]
- [COLOSSUS](../entities/colossus.md) — Python package used to convert $M_{\rm 500c}$ to $M_{\rm 200m}$ and compute theoretical splashback radii $r^{\mathrm{3D,theo}}_{\mathrm{sp}}$.[^raw]
- [SDSS](../entities/sdss.md) and [redMaPPer](../entities/redmapper.md) — Literature benchmark from More et al. (2016) compared against PSZ2 and Pan-STARRS catalogs.[^raw]

## Entities Mentioned

- [Planck Collaboration / CMB](../entities/planck.md) — Primary SZ cluster catalog (PSZ2).
- [Pan-STARRS](../entities/pan-starrs.md) — Primary photometric galaxy catalog and $gri$ imaging for BCG centering.
- [SDSS](../entities/sdss.md) — Photometric galaxy survey used in prior splashback studies.
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder whose splashback results showed a $\sim 20\%$ tension with simulations.
- [Dark Energy Survey (DES)](../entities/des.md) — Survey referenced for prior optical/weak-lensing splashback detections and future deeper color-split tests.
- [Hyper Suprime-Cam (HSC)](../entities/hsc.md) — Ongoing deep survey noted for future high-precision color-separated splashback studies.
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future wide and deep survey expected to establish splashback radii at high significance.
- [COLOSSUS](../entities/colossus.md) — Cosmology/halo toolkit used for mass conversions and theoretical splashback predictions.
- [Millennium simulations](../entities/millennium.md) — Simulation used by Busch & White (2017) to demonstrate optical projection effects.

## Concepts Covered

- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary identified via the steepest logarithmic slope ($<-3$) in the 3D cluster-galaxy cross-correlation.
- [Navarro-Frenk-White (NFW) density profile](../concepts/nfw-profile.md) — Baseline halo profile whose asymptotic $-3$ outer slope cannot reproduce the observed sharp steepening.
- [Miscentering](../concepts/miscentering.md) — Addressed by visually re-centering PSZ2 clusters on BCGs in Pan-STARRS $gri$ images and modeling residual miscentering in 2D correlation fits.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md) — Systematic biases in optical cluster catalogs avoided here via SZ selection.
- [Halo Assembly Bias](../concepts/assembly-bias.md) — Context in which optical projection effects were previously studied.
- [Halo Model](../concepts/halo-model.md) — Decomposition into an inner halo term and outer 2-halo term when evaluating logarithmic derivatives.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Alternative probe of the splashback radius noted as having low signal-to-noise in X-ray/SZ samples.
- [Environmental and satellite galaxy quenching](../concepts/galaxy-quenching.md) — Probed by testing whether blue star-forming galaxies exhibit a splashback feature.
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Used as the assumed gravitational centers of PSZ2 clusters.
- [Bayesian Inference (MCMC)](../concepts/bayesian-inference.md) — Used to infer posterior distributions of the 3D density profile and splashback radius.

## Limitations & Caveats

- **Limited sample size and precision:** With 596 PSZ2 clusters, the inferred $r_{\rm sp}$ has $\sim 15\%$ uncertainties, so $\sim 15\%$ deviations from $\Lambda$CDM expectations (or smaller splashback radii reported for optical clusters) cannot be conclusively ruled out.[^raw]
- **Unmodeled SZ selection systematics:** Potential selection biases intrinsic to Planck SZ cluster detection are not investigated and require hydrodynamical simulations.[^raw]
- **Pan-STARRS mask and depth limitations:** Inaccessible masking information prevents using the Landy-Szalay estimator (forcing reliance on the Davis-Peebles estimator), and sky coverage shrinks at deeper magnitude cuts ($15{,}689\,\mathrm{deg}^2$ at PS 22 vs. $21{,}148\,\mathrm{deg}^2$ at PS 21) alongside rising background contamination.[^raw]
- **Photometric errors in color separation:** The red/blue cut was calibrated on brighter spectroscopic galaxies; at fainter magnitudes, larger photometric errors scatter red galaxies into the blue sample, allowing only marginal exclusion of red-galaxy contamination in the blue splashback signal.[^raw]

## Key Figures

- `Planck_summary.pdf` — Mass ($M_{\rm 500c}$) and redshift ($z$) distribution of the 596 PSZ2 galaxy clusters used in the analysis.[^raw]
- `Planck_pres.png` — Sky distribution / presentation figure of the PSZ2 cluster sample.[^raw]
- `heal_maps.png` — HEALPix maps showing the excluded sky areas (including $|b| < 20\degr$ and shallow skycells).[^raw]
- `2D_graphs_with_spline_no_mc.pdf` — Projected 2D cluster-galaxy cross-correlation measurements and fits.[^raw]
- `3D_graphs_with_spline_no_mc.pdf` — Inferred 3D cross-correlation profiles and 68% confidence intervals showing the splashback steepening.[^raw]
- `derivatives_with_spline_no_mc.pdf` — First- and second-order logarithmic derivatives of the 3D cross-correlation profiles.[^raw]
- `color_separated_2D_with_spline_no_mc.pdf` — Projected 2D cross-correlations for red and blue galaxy subsamples ($M_i - 5\log h < -18.94$).[^raw]
- `color_separated_3D_with_spline_no_mc.pdf` — Inferred 3D cross-correlations for red and blue galaxy subsamples.[^raw]
- `color_vs_z.pdf` — Galaxy color distribution as a function of redshift.[^raw]
- `mag_errors.png` — Photometric magnitude error behavior affecting faint color separation.[^raw]
- `corner21.pdf`, `corner215.pdf`, `corner22.pdf`, `cornerblue.pdf`, `cornerred.pdf` — MCMC posterior corner plots for the PS 21, PS 21.5, PS 22, blue, and red samples.[^raw]

[^raw]: Zürcher, Dominik (2019). "The Splashback Radius of Planck SZ Clusters." 2019ApJ...874..184Z.
