---
type: Source
title: "The physical properties of star-forming galaxies in the low-redshift Universe"
description: "Comprehensive SDSS study of ~10^5 star-forming galaxies at z < 0.22, measuring the local SFR density, the volume-averaged Scalo b-parameter, and the mass dependence of specific star formation."
tags: ["galaxy-evolution", "star-formation", "sdss"]
aliases: ["2004MNRAS.351.1151B", "astro-ph/0311060"]
bibcode: "2004MNRAS.351.1151B"
arxiv: "astro-ph/0311060"
doi: "10.1111/j.1365-2966.2004.07881.x"
year: 2004
first_author: "Brinchmann, J."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:49Z }
resource: "https://ui.adsabs.harvard.edu/abs/2004MNRAS.351.1151B"
sources:
  - id: "raw"
    resource: "../../raw/2004MNRAS.351.1151B"
    title: "The physical properties of star-forming galaxies in the low-redshift Universe"
    author: "human:brinchmann"
    last_modified: "2004-01-01T00:00:00Z"
---

# Brinchmann (2004): The physical properties of star-forming galaxies in the low-redshift Universe

## Summary

Brinchmann et al. (2004) present a comprehensive study of the physical properties of $\sim 10^5$ galaxies with measurable star formation at $0.005 < z < 0.22$ in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md). Using an optimized continuum-subtraction pipeline built on Bruzual & Charlot (2003) population synthesis models and simultaneous fitting of strong optical emission lines, the authors separate star-forming galaxies, composite systems, and active galactic nuclei (AGN) on the BPT diagram and develop a resolved-imaging aperture correction to recover total galaxy star formation rates (SFRs) from $3''$ fiber spectra.[^raw]

By constructing volume-limited distribution functions down to $M_\star > 10^8\,M_\odot$, the paper demonstrates that the majority of star formation in the low-redshift Universe occurs in moderately massive ($10^{10}$--$10^{11}\,M_\odot$), high surface brightness disk-dominated galaxies with half-light radii around $3\,\mathrm{kpc}$ and solar to slightly super-solar gas metallicities. Specific star formation rates and the Scalo $b$-parameter remain nearly constant over nearly three orders of magnitude in stellar mass before declining smoothly above $M_\star \sim 10^{10}\,M_\odot$, consistent with galaxy "downsizing" and constraining the cosmic star formation history back to $z=5$.[^raw]

## Key Claims & Measurements

- **Sample size and BPT classification:** Out of 149,660 galaxies in the parent SDSS Sample 10 ($14.5 < r < 17.77$, $0.005 < z < 0.22$), 146,994 galaxies are classified into star-forming (`SF`: 39,141; 26.6% by number, 20.6% of stellar mass density), composite (`C`: 14,372; 9.8%, 11.3% mass density), `AGN` (8,836; 6.0%, 7.1% mass density), `Low S/N LINER` (11,752; 8.0%, 9.5% mass density), `Low S/N SF` (29,115; 19.8%, 20.0% mass density), and `UnClass` (43,778; 29.8%, 31.6% mass density).[^raw]
- **Local SFR density:** At $z = 0.1$ (for a Kroupa 2001 IMF, $H_0 = 70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_M = 0.3$, $\Omega_\Lambda = 0.7$), the total star formation rate density is $\rho_{\mathrm{SFR}} = 1.915^{+0.02}_{-0.01}\,\mathrm{(rand.)}^{+0.14}_{-0.42}\,\mathrm{(sys.)}\,h_{70}\,10^{-2}\,M_\odot\,\mathrm{yr}^{-1}\,\mathrm{Mpc}^{-3}$.[^raw]
- **AGN and starburst contributions:** Roughly 15% of all local star formation occurs in galaxies showing some sign of an active nucleus, while $\sim 20\%$ occurs in starburst galaxies ($b \ge 2$--$3$); 28% of $\rho_{\mathrm{SFR}}$ comes from galaxies with $\mathrm{SFR}/\langle\mathrm{SFR}\rangle > 1$, 50% from $\mathrm{SFR}/\langle\mathrm{SFR}\rangle > 0.54$, and only 3% from $\mathrm{SFR}/\langle\mathrm{SFR}\rangle > 10$.[^raw]
- **Dust attenuation:** The SFR-weighted optical dust attenuation at $\mathrm{H}\alpha$ is $A_{\mathrm{H}\alpha} \sim 1.0 \pm 0.5\,\mathrm{mag}$, correlating strongly with both SFR and stellar mass.[^raw]
- **Volume-averaged Scalo $b$-parameter:** The volume-averaged present-to-past-average SFR is $b^V = 0.408^{+0.005}_{-0.002}\,\mathrm{(rand.)}^{+0.029}_{-0.090}\,\mathrm{(sys.)}\,h_{70}^{-1}$, indicating that the present-day Universe is forming stars at least at $1/3$ of its past-average rate.[^raw]
- **Cosmic star formation history constraints:** For an exponentially declining cosmic SFH, $b^V$ corresponds to an effective decay timescale $\tau = 7^{+0.7}_{-1.5}\,\mathrm{Gyr}$; for a broken power-law SFH with $z_d = 1$ and $z_c = 5$, strong low-redshift evolution ($\beta > 4$ at $z < 1$) is excluded.[^raw]

## Key Equations & Formalism

- **Broken power-law parameterization of the cosmic star formation history** (following Baldry et al. 2002):
  $$\mathrm{SFR} \propto \begin{cases} (1+z)^\alpha & \text{for } z \in [z_d, z_c] \\ (1+z)^\beta & \text{for } z < z_d \\ 0 & \text{for } z > z_c \end{cases}$$
  where $z_d = 1$ and $z_c = 5$ are adopted as transition and cutoff redshifts, and $\alpha, \beta$ are the high- and low-redshift power-law slopes.[^raw]
- **Past-average cosmic star formation rate** at epoch $t_0$ (the age of the Universe at $z = 0.1$):
  $$\langle \mathrm{SFR} \rangle = \frac{1}{t_0} \int_{0}^{t_0} \mathrm{SFR}(t)\,dt$$
  which integrates the cosmic SFH up to $t_0$.[^raw]
- **Model volume-averaged Scalo $b$-parameter:**
  $$b^V_{\mathrm{model}} = t_0 \frac{\mathrm{SFR}(t_0)}{\int_{0}^{t_0} \mathrm{SFR}(t)\,dt}$$
  used to constrain $(\alpha, \beta)$ for a fixed $h = 0.7$ prior.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\rho_{\mathrm{SFR}}$ | Cosmic star formation rate density | $M_\odot\,\mathrm{yr}^{-1}\,\mathrm{Mpc}^{-3}$ ($h_{70}$) |
| $M_\star$ | Galaxy stellar mass | $M_\odot$ (Kroupa 2001 IMF) |
| $b$ | Scalo parameter ($\mathrm{SFR} / \langle \mathrm{SFR} \rangle$) | dimensionless |
| $b^V$ | Volume-averaged Scalo $b$-parameter | dimensionless ($h_{70}^{-1}$) |
| $\mathrm{D4000}$ | Narrow $4000\,\text{\AA}$ spectral break index (Balogh et al. 1998) | dimensionless |
| $A_{\mathrm{H}\alpha}$ | Dust attenuation at $\mathrm{H}\alpha$ | $\mathrm{mag}$ |
| $\alpha, \beta$ | High-$z$ ($z \in [1, 5]$) and low-$z$ ($z < 1$) cosmic SFH slopes | dimensionless |
| $z_d, z_c$ | Transition ($z_d = 1$) and cutoff ($z_c = 5$) redshifts of cosmic SFH | dimensionless |
| $t_0$ | Age of the Universe at $z = 0.1$ | $\mathrm{Gyr}$ |
| $\tau$ | Effective exponential decay timescale of the cosmic SFH | $\mathrm{Gyr}$ |
| $H_0, h, h_{70}$ | Hubble constant ($70\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$), $H_0/100$, $H_0/70$ | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ / dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Main galaxy sample (`Sample 10`, $14.5 < r < 17.77$, $0.005 < z < 0.22$) with `photo v5.4` `cmodel` photometry, `specBS` spectroscopic redshifts, and custom continuum-subtracted 1D emission-line measurements.[^raw]
- **Bruzual & Charlot (2003) population synthesis models** (`entities/bruzual-charlot-2003`, candidate) — High-resolution stellar population templates used with non-negative linear least squares to subtract the stellar continuum and Balmer/metal absorption.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric and spectroscopic dataset analyzed in this work.
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Referenced as a contemporaneous large fiber-fed galaxy redshift survey enabling statistical local Universe studies.

## Concepts Covered

- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Stellar mass completeness limit ($M_\star > 10^8\,M_\odot$) and comparison between stellar mass density and SFR density distributions.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Decline of specific star formation rate ($\mathrm{SFR}/M_\star$) and Scalo $b$-parameter above $M_\star \sim 10^{10}\,M_\odot$ ("downsizing") and emergence of a low-$\mathrm{sSFR}$ tail at high masses.
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Correlations of the Scalo $b$-parameter with morphological type, concentration, and local galaxy density.

## Limitations & Caveats

- **Fiber aperture effects:** SDSS spectra sample only the central $3''$ fiber, which can miss outer disk star formation in bulge-dominated or `UnClass` galaxies; although resolved imaging removes most aperture bias, residual systematic uncertainties dominate the error budget on $\rho_{\mathrm{SFR}}$ and $b^V$ and require resolved spectroscopy for a definitive test.[^raw]
- **Dust-obscured FIR starbursts:** Optical emission-line SFRs are likely to miss part of the star formation occurring in extremely dusty far-infrared-dominated galaxies, though such systems are rare at low redshift.[^raw]
- **IMF conversion factor:** Results assume a Kroupa (2001) universal IMF; converting both SFRs and stellar masses to a Salpeter (1955) IMF ($0.1$--$100\,M_\odot$) requires multiplying by $1.5$.[^raw]
- **SFH parameter degeneracy:** Because $b^V$ constrains only the $z = 0.1$ SFR and its time integral, $(\alpha, \beta)$ remain strongly degenerate without independent high-redshift constraints.[^raw]

## Key Figures

- None extracted in raw directory.

[^raw]: Brinchmann, J. (2004). "The physical properties of star-forming galaxies in the low-redshift Universe." 2004MNRAS.351.1151B.
