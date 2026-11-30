---
type: Source
title: "The SRG/eROSITA All-Sky Survey: Detection of shock-heated gas beyond the halo boundary into the accretion region"
description: "Stacking analysis of 680 low-redshift eRASS1 galaxy clusters in eRASS:4 data revealing a 12-sigma X-ray excess out to 2 r_200m (~4.5 Mpc) and comparing observed gas density and baryon fraction profiles against IllustrisTNG."
tags: ["cluster-astrophysics", "x-ray", "icm-outskirts"]
aliases: ["2026A&A...709A..72Z", "2509.25317"]
bibcode: "2026A&A...709A..72Z"
arxiv: "2509.25317"
doi: "10.1051/0004-6361/202557423"
year: 2026
first_author: "Zhang, X."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:17:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...709A..72Z"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...709A..72Z"
    title: "The SRG/eROSITA All-Sky Survey: Detection of shock-heated gas beyond the halo boundary into the accretion region"
    author: "human:zhang"
    last_modified: "2026-01-01T00:00:00Z"
---

# Zhang (2026): The SRG/eROSITA All-Sky Survey: Detection of shock-heated gas beyond the halo boundary into the accretion region

## Summary

Zhang et al. (2026) investigate the distribution of shock-heated baryonic gas in the far outskirts and circumcluster accretion regions of galaxy clusters using the first two years of the *Spectrum-Roentgen-Gamma*/eROSITA All-Sky Survey (eRASS:4) in the western Galactic hemisphere.[^raw] Selecting a luminosity-limited sample of 680 low-redshift ($0.034 \le z \le 0.2$) galaxy clusters from the eRASS1 primary catalog with $M_\mathrm{500c} \in [1.3, 11.6] \times 10^{14}~M_\odot$, the authors stack 0.2--2.3 keV X-ray surface brightness profiles out to $4\,r_\mathrm{200m}$ after masking point sources, neighboring X-ray/optical clusters, and subtracting eROSITA's $3.5^\circ$ stray-light halo.[^raw]

The stacked profile reveals a $12\sigma$ X-ray emission excess in the $1$--$2\,r_\mathrm{200m}$ ($\sim 2.3$--$4.5~\mathrm{Mpc}$) annulus relative to $2$--$4\,r_\mathrm{200m}$, providing the first X-ray detection of cluster-associated gas extending beyond the halo boundary into the accretion region.[^raw] Modeling the profile as a superposition of a one-halo (orbiting/virialized) component, a two-halo (infalling/filamentary) component, and a constant background places the transition between the one-halo and two-halo regimes at $\sim r_\mathrm{200m}$.[^raw]

Comparing the observations with 159 massive halos ($M_\mathrm{500c} > 10^{14}~M_\odot$) in the TNG300-1 run of the IllustrisTNG simulations shows that thermodynamic profiles differ strongly between cosmic filament and off-filament (void) directions beyond $r_\mathrm{200m}$, supporting $r_\mathrm{200m}$ as the characteristic halo--filament intersection radius.[^raw] Moreover, the observed gas density and clumpiness-corrected gas fraction profiles are less concentrated than in TNG300-1, indicating stronger feedback redistribution of baryons in real clusters than modeled in IllustrisTNG.[^raw]

## Key Claims & Measurements

- **Sample properties:** 680 clusters selected from 694 candidates (after removing 2 affected by Virgo emission and 12 lower-mass members of cluster pairs) with $L_\mathrm{0.5-2keV} > 2\times 10^{43}~\mathrm{erg~s^{-1}}$, $0.034 \le z \le 0.2$ (median $z = 0.15$), $\lambda > 20$, $|b| > 20^\circ$, and $M_\mathrm{500c} \in [1.3, 11.6] \times 10^{14}~M_\odot$ (median $M_\mathrm{500c} = 2.6 \times 10^{14}~M_\odot$).[^raw]
- **Detection in the accretion region:** Stacked 0.2--2.3 keV surface brightness in $1$--$2\,r_\mathrm{200m}$ ($\sim 2.3$--$4.5~\mathrm{Mpc}$) exceeds the $2$--$4\,r_\mathrm{200m}$ baseline at $12\sigma$ significance, with uncorrelated random-sky stacking residuals below $0.3\%$ of the $\sim 15~\mathrm{cts~s^{-1}~deg^{-2}}$ background level.[^raw]
- **Gas density at $r_\mathrm{200m}$:** Best-fit gas number density at $r_\mathrm{200m}$ is $\sim 2.5 \times 10^{-5}~\mathrm{cm^{-3}}$, corresponding to a baryon overdensity of $\sim 30$.[^raw]
- **Gas mass fraction and clumping:** Uncorrected integration out to $r_\mathrm{200m}$ yields $f_\mathrm{gas}$ above the cosmic baryon fraction ($\Omega_\mathrm{b}/\Omega_\mathrm{m} = 0.158$); applying a TNG300-1-derived residual clumpiness correction reduces $f_\mathrm{gas}$ by more than $20\%$, yielding $f_\mathrm{gas}(<r_\mathrm{200m}) \sim 80\%$ and $f_\mathrm{gas}(<r_\mathrm{500c}) \sim 65\%$ of the cosmic mean baryon fraction.[^raw]
- **Comparison to IllustrisTNG:** TNG300-1 clusters reach an asymptotic $f_\mathrm{gas}$ of $90\%$ within $r_\mathrm{200m}$ and exhibit steeper, more concentrated density and $f_\mathrm{gas}$ profiles beyond $0.1\,r_\mathrm{200m}$ than the clumpiness-corrected eROSITA observations.[^raw]
- **Characteristic boundary radii:** The one-halo to two-halo transition occurs at $\sim r_\mathrm{200m}$ (the halo--filament intersection radius), while extrapolating the one-halo gas density to the cosmic mean baryon density places the accretion shock radius at $\sim 3\times r_\mathrm{200m}$, consistent with TNG300-1 predictions.[^raw]

## Key Equations & Formalism

- **Inverse-solid-angle stacking weight:**
  $$w_i = D_\mathrm{A}^2\,r_\mathrm{500c}^{-2}$$
  where $D_\mathrm{A}$ is the angular diameter distance and $r_\mathrm{500c}$ is the cluster overdensity radius, correcting for potential bias from nearby or massive clusters subtending large angular sizes.[^raw]
- **Weighted stacked X-ray surface brightness profile:**
  $$S_\mathrm{X}(r) = \frac{\sum_i w_i N_i(r)}{\sum_i w_i t_i(r)\Omega_i(r)}$$
  where $N_i(r)$ is the $i$-th cluster count profile and $t_i(r)\Omega_i(r)$ is the $i$-th vignetting-corrected exposure profile in units of $\mathrm{s^{-1}~deg^{-2}}$, evaluated on $N_\mathrm{side}=4096$ HEALPix pixels with uncertainties estimated via 500 bootstrap resamplings.[^raw]

*(Note: The detailed one-halo plus two-halo density and deprojection equations appear in the truncated middle portion of the provided source text and are summarized qualitatively in the paper's abstract and conclusions.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $S_\mathrm{X}(r)$ | Stacked X-ray surface brightness profile | $\mathrm{cts~s^{-1}~deg^{-2}}$ |
| $r_\mathrm{500c}$ | Radius enclosing $500\,\rho_\mathrm{c}$ | $\mathrm{Mpc}$ |
| $r_\mathrm{200m}$ | Radius enclosing $200\,\rho_\mathrm{m}$ | $\mathrm{Mpc}$ |
| $M_\mathrm{500c}$ | Total mass enclosed within $r_\mathrm{500c}$ | $M_\odot$ |
| $c_\mathrm{200c}$ | NFW halo concentration parameter | dimensionless (fiducial $4$) |
| $\lambda$ | Optical cluster richness | dimensionless ($\lambda > 20$ cut) |
| $L_\mathrm{0.5-2keV}$ | Soft-band X-ray luminosity ($0.5$--$2~\mathrm{keV}$) | $\mathrm{erg~s^{-1}}$ |
| $w_i$ | Stacking weight ($D_\mathrm{A}^2 r_\mathrm{500c}^{-2}$) | $\mathrm{sr}^{-1}$ / dimensionless |
| $D_\mathrm{A}$ | Angular diameter distance | $\mathrm{Mpc}$ |
| $f_\mathrm{gas}$ | Enclosed gas mass fraction | dimensionless (or fraction of $\Omega_\mathrm{b}/\Omega_\mathrm{m}$) |
| $\Omega_\mathrm{b}/\Omega_\mathrm{m}$ | Cosmic mean baryon fraction | dimensionless ($0.158$ from Planck 2020) |

## Data, Mocks & Tools Used

- [SRG/eROSITA](../entities/erosita.md) — eRASS:4 (0.2--2.3 keV, TM8) X-ray imaging data for stacking and eRASS1 primary cluster catalog.[^raw]
- [eSASS](../entities/esass.md) — Data reduction pipeline (`v020`, `eSASSusers_211214_0_4`, `evtool`, `expmap`) for count and exposure maps.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — `TNG300-1` hydrodynamical simulation (159 halos with $M_\mathrm{500c} > 10^{14}~M_\odot$) used for directional filament/void analysis, clumping correction, and model validation.[^raw]
- [redMaPPer](../entities/redmapper.md) — Proprietary $\lambda > 20$ optical cluster catalog on [DESI](../entities/desi.md) Legacy Imaging Surveys DR10 used for cluster masking.[^raw]
- [SExtractor](../entities/sextractor.md) — Combined with **wvdecomp** (`entities/wvdecomp`, candidate) to clean spurious central point-source detections.[^raw]
- [HEALPix](../entities/healpix.md) — $N_\mathrm{side}=4096$ pixelization for stacking and 500-sample bootstrap covariance estimation.[^raw]

## Entities Mentioned

- [SRG/eROSITA](../entities/erosita.md) — Primary X-ray survey instrument providing eRASS1 and eRASS:4 data.[^raw]
- [eSASS](../entities/esass.md) — eROSITA Science Analysis Software System.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Reference cosmological magnetohydrodynamical simulation (`TNG300-1`).[^raw]
- [Magneticum](../entities/magneticum.md) — Simulation suite cited for stronger-feedback $f_\mathrm{gas}$ agreement beyond $r_\mathrm{200c}$.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted cosmic baryon fraction ($\Omega_\mathrm{b}/\Omega_\mathrm{m} = 0.158$) and SZ-selected cluster comparisons.[^raw]
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Cited for stacked SZ pressure-deficit and kSZ group-regime feedback measurements.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Cited alongside ACT for stacked SZ outskirts studies.[^raw]
- [DESI](../entities/desi.md) — Legacy Imaging Surveys DR10 data underlying the optical cluster mask.[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder used for $\lambda > 20$ masking and sample contamination cuts.[^raw]
- [SExtractor](../entities/sextractor.md) — Source extraction tool used for point-source mask cleaning.[^raw]
- **NewAthena** (`entities/newathena`, candidate) — Future X-ray mission highlighted for targeted studies of individual cluster accretion regions.[^raw]

## Concepts Covered

- [Halo Model](../concepts/halo-model.md) — Decomposition of stacked surface brightness into one-halo (virialized/orbiting) and two-halo (infalling/filamentary) terms.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Redistribution of cluster gas to large radii compared against IllustrisTNG and Magneticum models.[^raw]
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary of collisionless dark matter contrasted with the collisional gas accretion shock.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Optical richness $\lambda > 20$ threshold used to eliminate catalog contamination and mask neighboring systems.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — eRASS1 weak-lensing-calibrated mass-luminosity scaling relations used for $M_\mathrm{500c}$ estimates.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Context of X-ray and SZ outskirts studies for probing hot gas beyond $r_\mathrm{200c}$.[^raw]
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Assumed with $c_\mathrm{200c} = 4$ (varied over $[3, 5]$) to convert $r_\mathrm{500c}$ to $r_\mathrm{200m}$.[^raw]

## Limitations & Caveats

- **Clumpiness correction model dependence:** The residual gas clumping correction applied to $f_\mathrm{gas}$ is calibrated solely on `TNG300-1` halo variance and large-scale gas inhomogeneity, which may differ in other feedback/simulation suites.[^raw]
- **Concentration parameter assumption:** Converting $r_\mathrm{500c}$ to $r_\mathrm{200m}$ and deriving total mass profiles assumes an NFW profile with $c_\mathrm{200c} = 4$, introducing systematic uncertainty across $c_\mathrm{200c} \in [3, 5]$.[^raw]
- **Constant cooling function assumption:** Converting X-ray emissivity to gas density assumes a constant cooling function; if true outskirts metallicity is $0.2\,Z_\odot$, gas mass and $f_\mathrm{gas}$ could be underestimated by $\sim 10\%$.[^raw]
- **Survey depth beyond $r_\mathrm{200m}$:** Current eRASS:4 depth and background levels prevent direct detection of accretion-shock features in individual clusters beyond $r_\mathrm{200m}$.[^raw]
- **Anisotropy and fluctuations:** Azimuthal sector stacking indicates that a plausible bump near $\sim 2\,r_\mathrm{200m}$ originates from fluctuations in a single $90^\circ$ sector rather than a universal azimuthally symmetric feature.[^raw]

## Key Figures

- `map_illustration.png` — X-ray emission map of shock-heated gas in a $20\times 20\times 20~\mathrm{Mpc}^3$ box around halo `id=32` ($M_\mathrm{500c} = 2.8\times 10^{14}~M_\odot$, $r_\mathrm{200m} = 2.5~\mathrm{Mpc}$) at $z=0$ in `TNG300-1`, illustrating $r_\mathrm{200m}$, infalling halos, cosmic filaments, and the accretion shock.[^raw]
- `m_z_distribution.png` — Mass-redshift distribution of the 680 selected clusters compared to the full eRASS1 cluster and group catalog.[^raw]
- `cluster_position.png` — Sky distribution of the 680 selected clusters across the western Galactic hemisphere eRASS1 X-ray sky.[^raw]
- `prof_680obj_0p2_2p3.pdf` — Stacked 0.2--2.3 keV eROSITA surface brightness profile of the 680 clusters from $0.01$ to $4\,r_\mathrm{200m}$ after stray-light removal, with an inset highlighting the $12\sigma$ excess out to $\sim 2\,r_\mathrm{200m}$.[^raw]
- `gas_fraction.pdf` — Observed eROSITA gas fraction profile relative to the cosmic baryon fraction up to $r_\mathrm{200m}$ (with and without clumpiness correction, for $c_\mathrm{200c} \in [3, 5]$) compared to `TNG300-1` halos.[^raw]
- `prof_bkg_removed.pdf`, `four_sector.pdf`, `null_sample.png`, `gnfw_fit.pdf`, `gnfw_fit_no2h.pdf`, `best_fit_ntot.pdf`, `best_fit_ntot_slope.pdf`, `ntot_vs_tng.pdf`, `los_profile_tkpn.pdf`, `outer_profile_comparison.pdf` — Additional analysis, sector-stacking, null-test, model-fit, and simulation-comparison figures included in the raw paper bundle.[^raw]

[^raw]: Zhang, X. (2026). "The SRG/eROSITA All-Sky Survey: Detection of shock-heated gas beyond the halo boundary into the accretion region." 2026A&A...709A..72Z.
