---
type: Source
title: "Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei"
description: "An analysis of 451 optical AGN across 695 GAMA galaxy groups (11.53 <= log10(M_200/M_sun) <= 14.56, z < 0.15) demonstrating that AGN are suppressed in the cores of massive groups (log10(M_200/M_sun) > 13.5) at 3.6 sigma confidence, whereas lower-mass groups show no core-versus-infall AGN deficit."
tags: ["galaxy-evolution", "active-galactic-nuclei", "galaxy-groups"]
aliases: ["2018MNRAS.475.4223G", "1801.03725"]
bibcode: "2018MNRAS.475.4223G"
arxiv: "1801.03725"
doi: "10.48550/arXiv.1801.03725"
year: 2018
first_author: "Gordon, Yjan A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:02Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.475.4223G"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.475.4223G"
    title: "Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei"
    author: "human:gordon"
    last_modified: "2018-01-01T00:00:00Z"
---

# Gordon (2018): Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei

## Summary
This paper investigates how the galaxy group environment affects the prevalence of efficiently accreting optical active galactic nuclei (AGN) as a function of halo mass and position in projected phase-space.[^raw] While massive galaxy clusters are known to host optical AGN preferentially in their infalling regions and rarely in their virialised cores, it had been unclear whether this environmental suppression extends down to lower-mass galaxy groups.[^raw] Exploiting the high spectroscopic completeness of the Galaxy And Mass Assembly (GAMA) survey ($98\,$per cent at $r < 19.8\,$mag), the authors construct a stellar-mass-complete ($\log_{10}(M_*/\text{M}_\odot) > 9.9$) sample of 7498 galaxies at $z < 0.15$ across 695 groups spanning $11.53 \leq \log_{10}(M_{200}/\text{M}_\odot) \leq 14.56$.[^raw]

Starting from friends-of-friends (FoF) groups with $N_{\text{FoF}} \ge 5$ in the G$^3$Cv09 catalogue, the authors redefine group membership within $3.5\sigma_{\text{group}}$ and $3.5R_{200}$ subject to a spherical Navarro-Frenk-White (NFW) infall velocity cut, and remove 18 high-multiplicity groups showing significant central substructure ($p < 0.01$ in the Dressler-Shectman test).[^raw] Optical narrow-line AGN are selected using the two-line WHAN diagnostic diagram ($\text{H}\alpha$ and $[\text{N}\,\textsc{ii}]~\lambda 6583$ at $\text{S/N} > 3$, excluding broad-line AGN), yielding 451 AGN among 2864 emission-line galaxies.[^raw]

By splitting galaxies both radially and into physically motivated virialised core and infalling populations in projected phase-space, the authors find a halo-mass-dependent transition in AGN spatial distribution.[^raw] In massive groups with $\log_{10}(M_{200}/\text{M}_\odot) > 13.5$, AGN are preferentially located in the infalling population at $3.6\sigma$ confidence and are depleted in the core, whereas lower-mass groups show no difference in AGN fraction between core and infalling galaxies.[^raw] Across all group masses, the infalling AGN fraction remains comparable to the field AGN fraction, indicating that group infall does not trigger excess AGN activity and that core suppression mechanisms—reduced low-speed interactions, stronger ram-pressure stripping, and hotter intra-group/cluster media—only become effective above $\log_{10}(M_{200}/\text{M}_\odot) \approx 13.5$.[^raw]

## Key Claims & Measurements
- **Sample size and completeness:** The final sample comprises 451 optical narrow-line AGN selected from 2864 emission-line galaxies out of 7498 galaxies with $\log_{10}(M_*/\text{M}_\odot) > 9.9$ (90 per cent stellar-mass complete at $z < 0.15$) in 695 groups with $N \ge 5$ members.[^raw]
- **Group properties:** Across the 695 groups, multiplicity spans $N = 5$ to $418$ (median $Q_2 = 15.00$, mean $\mu = 21.49$), velocity dispersion spans $\sigma_{\text{group}} = 69$ to $718\,\text{km}\,\text{s}^{-1}$ ($Q_2 = 228\,\text{km}\,\text{s}^{-1}$), $R_{200}$ spans $159$ to $1567\,\text{kpc}/h$ ($Q_2 = 504\,\text{kpc}/h$), and halo mass spans $\log_{10}(M_{200}/\text{M}_\odot) = 11.53$ to $14.56$ ($Q_2 = 13.07$, $\mu = 13.06$).[^raw]
- **Global group AGN fraction:** The overall AGN fraction in the group sample is $6.01_{-0.26}^{+0.29}\,$per cent, rising to $6.68_{-0.53}^{+0.62}\,$per cent for the lowest-mass groups ($M_{200} < 10^{13.06}\,\text{M}_\odot$).[^raw]
- **Halo-mass-dependent core AGN deficit:** In groups with $\log_{10}(M_{200}/\text{M}_\odot) > 13.5$, AGN are preferentially found in the infalling population rather than the virialised core at $3.6\sigma$ confidence, with a noticeably reduced AGN fraction at $R < R_{200}$.[^raw] At lower halo masses ($\log_{10}(M_{200}/\text{M}_\odot) \le 13.5$), the AGN fraction is flat with projected radius and shows no difference between core and infalling populations.[^raw]
- **Consistency with alternative cuts and group centres:** Applying the cluster core definition of Haines et al. (2012) ($R < 0.26R_{200}$, $|\Delta v| < 0.8\sigma_{\text{group}}$) yields a central AGN deficit at $2.5\sigma$ for $M_{200} > 10^{13.5}\,\text{M}_\odot$.[^raw] Removing the NFW infall cut yields a $\sim 4\sigma$ central AGN deficit in high-mass groups, and centring groups on the brightest group galaxy (BGG, identical to the FoF central in 95 per cent of $N_{\text{FoF}} \ge 5$ groups) yields 7482 galaxies and 452 AGN with unchanged conclusions.[^raw]
- **No excess infall triggering:** Across the full halo mass range of the sample, the infalling AGN fraction is comparable to the field AGN fraction, indicating no significant enhancement of optical AGN triggering during infall into groups.[^raw]

## Key Equations & Formalism
- **Group virial radius and dynamical halo mass** (following Carlberg et al. 1997 and Munari et al. 2013):
  $$R_{200} = \frac{\sqrt{3}\sigma_{\text{group}}}{10H(z)}, \qquad M_{200} = \frac{\sigma_{\text{group}}^{3}}{1090^{3}h(z)}10^{15}\,\text{M}_\odot$$
  where $\sigma_{\text{group}}$ is the observed group velocity dispersion and $H(z) = 100h(z)\,\text{km}\,\text{s}^{-1}\,\text{Mpc}^{-1}$ is the Hubble parameter at the group redshift.[^raw]
- **Spherical NFW infall velocity criterion** (used to reject field interlopers):
  $$V_{\text{infall}}(R/R_{200}) < V_{200}\sqrt{\frac{2}{R/R_{200}}\frac{\ln(1+\kappa R/R_{200})-(\kappa R/R_{200})/(1+\kappa R/R_{200})}{\ln(1+\kappa)-\kappa/(1+\kappa)}}$$
  with $V_{200} = \sqrt{\text{G}M_{200}/R_{200}}$ and concentration $\kappa(M_{200}, z) = \frac{9.59}{1+z_{\text{group}}}\left(\frac{M_{200}}{10^{14}\,\text{M}_\odot\,h^{-1}}\right)^{-0.102}$.[^raw]
- **Multi-group membership assignment parameter** (Smith et al. 2004):
  $$C = \frac{(cz_{\text{gal}} - cz_{\text{group}})^{2}}{\sigma_{\text{group}}^{2}} - 4\log_{10}\left(1-\frac{R}{R_{\text{group}}}\right)$$
  where galaxies satisfying multiple group membership criteria are assigned to the group minimizing $C$, with $R_{\text{group}} = 3.5R_{200}$.[^raw]
- **Dressler-Shectman (DS) substructure statistic** (Dressler & Shectman 1988):
  $$\delta_{i}^{2} = \frac{n+1}{\sigma_{\text{global}}} \left[(v_{\text{local}} - v_{\text{global}})^{2} + (\sigma_{\text{local}} - \sigma_{\text{global}})^{2}\right]$$
  summed over group members ($\Delta = \sum \delta_i$) using $n = \sqrt{N_{R<R_{200}}}$ nearest neighbours to test for central substructure via 1000 Monte Carlo velocity shuffles.[^raw]
- **Balmer absorption correction for $\text{H}\alpha$ flux** (Hopkins et al. 2013):
  $$S_{\text{H}\alpha\text{, intrinsic}} = S_{\text{H}\alpha\text{, observed}} \left(\frac{\text{EW}_{\text{H}\alpha} + 2.5\,\text{\AA}}{\text{EW}_{\text{H}\alpha}}\right)$$
  applied to correct $\text{H}\alpha$ emission-line fluxes and equivalent widths prior to WHAN classification.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Group halo mass within $R_{200}$ | $\text{M}_\odot$, from $\sigma_{\text{group}}^3$ scaling |
| $R_{200}$ | Group virial radius | $\text{kpc}/h$ |
| $\sigma_{\text{group}}$ | Group line-of-sight velocity dispersion | $\text{km}\,\text{s}^{-1}$ |
| $M_*$ | Galaxy stellar mass | $\text{M}_\odot$, cut at $\log_{10}(M_*/\text{M}_\odot) > 9.9$ |
| $N_{\text{FoF}}$ | Friends-of-friends group multiplicity in G$^3$Cv09 | dimensionless ($\ge 5$ for seed groups) |
| $R$ | Projected separation from group centre | $\text{kpc}/h$ or $R/R_{200}$ |
| $\kappa$ | NFW halo concentration index | dimensionless |
| $C$ | Multi-group assignment parameter | dimensionless |
| $\delta_i, \Delta$ | Local and cumulative Dressler-Shectman statistics | dimensionless |
| $\text{EW}_{\text{H}\alpha}$ | $\text{H}\alpha$ emission-line equivalent width | $\text{\AA}$ |
| $S_{\text{H}\alpha}$ | $\text{H}\alpha$ emission-line flux | flux units, corrected for Balmer absorption |
| $nQ$ | GAMA redshift quality flag | dimensionless ($nQ \ge 3$ required) |

## Data, Mocks & Tools Used
- [GAMA](../entities/gama.md) — Primary spectroscopic galaxy survey ($98\,$per cent complete at $r < 19.8\,$mag in G09, G12, G15) and G$^3$Cv09 group catalogue, {\sc SpecLineSFRv05}, and {\sc AATSpecAllv27} data products.[^raw]
- [SDSS](../entities/sdss.md) — Imaging and photometric input catalogue for GAMA target selection.[^raw]
- **Anglo-Australian Telescope (AAT) / 2dF / AAOmega** (`entities/aat`, candidate) — Telescope and spectrograph used to obtain GAMA optical spectra ($3750-8850\,\text{\AA}$, $R \approx 1300$).[^raw]
- [Astropy](../entities/astropy.md) — Core Python astronomy package used in the analysis.[^raw]

## Entities Mentioned
- [GAMA](../entities/gama.md) — Source of galaxy spectra, emission-line measurements, and G$^3$Cv09 group catalogue.[^raw]
- [SDSS](../entities/sdss.md) — Input imaging survey for GAMA.[^raw]
- [KiDS](../entities/kids.md) — Complementary imaging survey of the GAMA regions (acknowledged).[^raw]
- [WISE](../entities/wise.md) — Complementary mid-infrared survey of the GAMA regions (acknowledged).[^raw]

## Concepts Covered
- [NFW Profile](../concepts/nfw-profile.md) — Spherical NFW escape-velocity profile used to exclude field interlopers from group membership.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Environmental gas-stripping mechanism invoked to explain AGN suppression in massive group and cluster cores.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Strangulation of cold gas supply in dense, hot group/cluster cores affecting both star formation and radiatively efficient AGN.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar-mass completeness limit ($\log_{10}(M_*/\text{M}_\odot) > 9.9$ at $z < 0.15$) and control for stellar mass bias across halo mass bins.[^raw]

## Limitations & Caveats
- **Optical AGN selection and contamination:** Using the two-line WHAN diagram prioritises completeness over purity compared to four-line BPT selection, introducing higher potential contamination from non-AGN ionisation sources (such as LIERs).[^raw] Broad-line AGN are excluded because reliable host stellar masses are difficult to obtain.[^raw]
- **Accretion mode restriction:** The analysis only probes radiatively efficient, cold-gas-fuelled optical AGN and does not constrain radiatively inefficient, low-excitation radio AGN, which are often found in central galaxies of groups and clusters.[^raw]
- **Dynamical mass scaling:** Halo masses are derived via $M_{200} \propto \sigma_{\text{group}}^3$ (Munari et al. 2013) rather than shallower weak-lensing $M_{200} \propto \sigma^{\sim 2}$ relations, which may overestimate low-mass group masses due to selection effects.[^raw]
- **Completeness vs. purity in group membership:** Selecting members within $3.5\sigma_{\text{group}}$ and $3.5R_{200}$ increases completeness at large radii relative to FoF alone, but remains subject to field interlopers and potential exclusion of genuine high-velocity infalling galaxies by the NFW infall cut.[^raw]

## Key Figures
- `group_m200_dist-eps-converted-to.pdf` — Distribution of halo masses ($M_{200}$) for the 695 GAMA galaxy groups in the sample.[^raw]
- `group_z_dist-eps-converted-to.pdf` — Distribution of median redshifts for the 695 GAMA galaxy groups ($z < 0.15$).[^raw]
- `GAMA_WHAN_v3_groups.pdf` — WHAN diagnostic diagram of the 2864 emission-line galaxies in the group sample showing the AGN selection boundaries.[^raw]
- `M200_v_stelmass-eps-converted-to.pdf` — Median galaxy stellar mass ($\log_{10}(M_*/\text{M}_\odot) > 9.9$) versus group halo mass $M_{200}$, showing no variation across halo mass bins.[^raw]
- `BPT_v2.pdf` — BPT diagnostic diagram for the group emission-line galaxy sample.[^raw]
- `AGN_frac_by_mass_v5-eps-converted-to.pdf` — AGN fraction binned by group halo mass.[^raw]
- `Cen_v_out_Oman_v5-eps-converted-to.pdf` — Comparison of AGN fractions between core/central and outer/infalling populations using the Oman et al. (2013) phase-space division.[^raw]
- `phase_space_gals_v5.pdf` — Projected phase-space distribution of all galaxies in the group sample.[^raw]
- `phase_space_AGN_v5.pdf` — Projected phase-space distribution of selected optical AGN in the group sample.[^raw]
- `phase_space_AGNfrac_v5.pdf` — AGN fraction across the group projected phase-space plane.[^raw]

[^raw]: Gordon, Yjan A. (2018). "Galaxy And Mass Assembly (GAMA): the effect of galaxy group environment on active galactic nuclei." 2018MNRAS.475.4223G.
