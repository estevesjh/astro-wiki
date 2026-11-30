---
type: Source
title: "The environmental dependence of the relations between stellar mass, structure, star formation and nuclear activity in galaxies"
description: "Uses 46,892 SDSS DR1 galaxies to show that at fixed stellar mass, star formation, dust, and AGN activity depend strongly on local density on <1 Mpc scales while galaxy structure is nearly invariant."
tags: ["galaxy-evolution", "morphology-density-relation", "galaxy-quenching"]
aliases: ["2004MNRAS.353..713K", "astro-ph/0402030"]
bibcode: "2004MNRAS.353..713K"
arxiv: "astro-ph/0402030"
doi: "10.48550/arXiv.astro-ph/0402030"
year: 2004
first_author: "Kauffmann, Guinevere"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:57:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004MNRAS.353..713K"
sources:
  - id: "raw"
    resource: "../../raw/2004MNRAS.353..713K"
    title: "The environmental dependence of the relations between stellar mass, structure, star formation and nuclear activity in galaxies"
    author: "human:kauffmann"
    last_modified: "2004-01-01T00:00:00Z"
---

# Kauffmann (2004): The environmental dependence of the relations between stellar mass, structure, star formation and nuclear activity in galaxies

## Summary
This paper investigates how galaxy stellar mass, structural parameters, recent star formation history (SFH), dust attenuation, and active galactic nucleus (AGN) activity depend on local environment using a complete sample of 46,892 target galaxies ($14.5 < r < 17.77$, $0.03 < z < 0.1$) drawn from the ~122,000-galaxy Sloan Digital Sky Survey (SDSS) Data Release One (DR1) spectroscopic sample.[^raw] Local density is quantified by counting tracer galaxies brighter than the $z = 0.1$ completeness limit ($r = 17.77$) within cylinders of projected radius $R_{\rm proj} = 2\text{ Mpc}$ and velocity depth $\pm 500\text{ km s}^{-1}$, corrected for fibre collisions.[^raw]

The authors demonstrate a sharp decoupling between galaxy structure and star formation activity at fixed stellar mass: while the stellar mass distribution shifts upward by nearly a factor of two from low- to high-density regions, galaxy sizes and concentration indices ($C$) are almost independent of environment above $M_* > 3 \times 10^{10} M_\odot$.[^raw] In contrast, properties tied to recent star formation—especially specific star formation rate ($\mathrm{SFR}/M_*$), dust content, and strong $\mathrm{[OIII]}$ AGN incidence—depend strongly on local density, with the correlation driven by environment on scales $< 1\text{ Mpc}$.[^raw]

Because the joint relations among spectroscopic age indicators ($D_n(4000)$, $\mathrm{H}\delta_A$, and $\mathrm{SFR}/M_*$) do not vary with environment, the suppression of star formation in dense regions must proceed over long timescales ($> 1\text{ Gyr}$) rather than through rapid, structure-altering events such as mergers or harassment.[^raw] The authors conclude that both "nature" (early assembly of structural scaling relations) and "nurture" (gradual removal of cold gas supply in massive halos) shape the local galaxy population.[^raw]

## Key Claims & Measurements
- **Sample completeness:** Selecting $14.5 < r < 17.77$ and $0.03 < z < 0.1$ yields 46,892 target galaxies down to $M_r = -18.1$, complete to stellar masses $M_* \ge 2 \times 10^9 M_\odot$ (assuming maximum $r$-band $M/L \sim 1.5$ and cosmology $\Omega = 0.3$, $\Lambda = 0.7$, $H_0 = 70\text{ km s}^{-1}\text{ Mpc}^{-1}$).[^raw]
- **Neighbour count distribution:** Within $R_{\rm proj} < 2\text{ Mpc}$ and $\pm 500\text{ km s}^{-1}$, 20% of target galaxies have no neighbours (compared to 76% for random points), ~50% have $\ge 2$ neighbours, and 10% have $> 10$ neighbours.[^raw]
- **Stellar mass shift vs. halo mass:** The galaxy stellar mass distribution shifts by almost a factor of 2 towards higher masses between low- and high-density regions, even as the inferred characteristic dark matter halo mass varies by a factor of $\sim 100$.[^raw]
- **Structural invariance above $3 \times 10^{10} M_\odot$:** At fixed stellar mass, size and concentration $C$ are almost independent of local density; only low-mass galaxies ($M_* < 3 \times 10^{10} M_\odot$) show a weak shift towards higher concentration and compactness in the highest density regions.[^raw]
- **Suppression of $\mathrm{SFR}/M_*$:** Specific star formation rate is the property most sensitive to environment; for $10^{10} \le M_* \le 3 \times 10^{10} M_\odot$, median $\mathrm{SFR}/M_*$ drops by more than a factor of 10 from low- to high-density environments.[^raw]
- **AGN incidence and dust:** At fixed stellar mass, twice as many galaxies host AGN with strong $\mathrm{[OIII]}$ emission in low-density regions as in high-density regions, and massive galaxies in low-density environments contain more dust.[^raw]
- **Quenching timescale and spatial scale:** Environment-independent correlations among $D_n(4000)$, $\mathrm{H}\delta_A$, and $\mathrm{SFR}/M_*$ indicate quenching timescales $> 1\text{ Gyr}$, while scale-dependent tests show no evidence that SFH depends on environment beyond $1\text{ Mpc}$ from a galaxy.[^raw]

## Key Equations & Formalism
- **Effective stellar surface mass density:**
  $$\mu_* = \frac{M_*}{2\pi r_{50,z}^2}$$
  where $M_*$ is the stellar mass derived from the $z$-band absolute magnitude, estimated $M/L$, and dust attenuation $A_z$, and $r_{50,z}$ is the $z$-band half-light radius.[^raw]
- **Galaxy concentration index:**
  $$C = \frac{r_{90}}{r_{50}}$$
  defined as the ratio of the radii enclosing 90% and 50% of the galaxy light in the $r$ band, where $C > 2.6$ selects mostly early-type galaxies (E, S0, Sa) and $2.0 < C < 2.6$ selects spirals and irregulars.[^raw]
- **Fibre-collision completeness correction:**
  $$f_{\rm corr} = \frac{N_{\rm image}}{N_{\rm spectro}}$$
  where $N_{\rm image}$ is the number of imaging galaxies with $14.5 < r < 17.77$ and $R_{\rm proj} < 2\text{ Mpc}$, and $N_{\rm spectro}$ is the number targeted spectroscopically (yielding typical corrections of $\sim 10\text{--}20\%$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_*$ | Galaxy stellar mass | $M_\odot$; derived from $z$-band magnitude, $M/L$, and $A_z$ |
| $\mathrm{SFR}/M_*$ | Specific star formation rate | $\mathrm{yr}^{-1}$ |
| $\mu_*$ | Effective stellar surface mass density | $M_\odot\text{ kpc}^{-2}$; $M_*/(2\pi r_{50,z}^2)$ |
| $r_{50,z}$ | $z$-band half-light radius | $\text{kpc}$ (or arcsec) |
| $C$ | Concentration parameter | dimensionless; $r_{90}/r_{50}$ in $r$ band |
| $D_n(4000)$ | $4000\text{ \AA}$ spectral break strength | dimensionless |
| $\mathrm{H}\delta_A$ | Balmer absorption-line index | $\text{\AA}$ |
| $A_z$ | $z$-band dust attenuation | $\text{mag}$ |
| $R_{\rm proj}$ | Projected cylindrical aperture radius | $\text{Mpc}$; fiducial $2\text{ Mpc}$ |
| $f_{\rm corr}$ | Fibre-collision correction factor | dimensionless; $N_{\rm image}/N_{\rm spectro}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR1 imaging ($u, g, r, i, z$) and 3-arcsec fibre spectroscopy ($3500\text{--}8500\text{ \AA}$, $R \sim 2000$) for ~122,000 galaxies, yielding 46,892 target galaxies at $0.03 < z < 0.1$.[^raw]
- Mock catalogues derived from $N$-body simulations — used to interpret the parallel evolution of galaxy populations with density and redshift.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — primary spectroscopic and photometric dataset (DR1).[^raw]

## Concepts Covered
- [Galaxy Morphology-Density Relation](../concepts/morphology-density-relation.md) — separated into structural parameters ($C$, size) vs. star formation indicators ($\mathrm{SFR}/M_*$, $D_n(4000)$, $\mathrm{H}\delta_A$).[^raw]
- [Environmental and Satellite Galaxy Quenching](../concepts/galaxy-quenching.md) — $> 1\text{ Gyr}$ suppression of $\mathrm{SFR}/M_*$ via external cold-gas removal in dense halos on $< 1\text{ Mpc}$ scales.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — environmental shift of the stellar mass distribution by nearly a factor of 2.[^raw]
- [Halo Assembly Bias](../concepts/assembly-bias.md) — discussion of Lemson & Kauffmann (1999) showing halo formation time, concentration, and spin depend on halo virial mass rather than larger-scale environment.[^raw]
- [Halo Model](../concepts/halo-model.md) — linking local density on $\sim 1\,h^{-1}\text{ Mpc}$ scales to present-day dark matter halo virial radii and masses.[^raw]

## Limitations & Caveats
- SDSS spectroscopy uses 3-arcsec diameter fibres, probing only the central regions of nearby galaxies rather than integrated global spectra.[^raw]
- The fiducial $2\text{ Mpc}$ projected cylinder and $\pm 500\text{ km s}^{-1}$ velocity window is a compromise among sample size, signal-to-noise, and smoothing scale, and includes a low level of chance projections (characterized via random pointings).[^raw]
- The volume-limited subsample down to the lowest stellar masses in the $D_n(4000)$–$M_*$ structural comparison (Fig. 18) is restricted to $z < 0.055$.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Kauffmann, Guinevere (2004). "The environmental dependence of the relations between stellar mass, structure, star formation and nuclear activity in galaxies." 2004MNRAS.353..713K.
