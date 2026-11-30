---
type: Source
title: "Breaking the hierarchy of galaxy formation"
description: "Implements self-regulating AGN feedback in the GALFORM semi-analytic model within the Millennium Simulation to reproduce the bright-end break of the local galaxy luminosity function and explain cosmic downsizing in a hierarchical ΛCDM universe."
tags: ["galaxy-formation", "agn-feedback", "semi-analytic-modeling"]
aliases: ["2006MNRAS.370..645B", "astro-ph/0511338"]
bibcode: "2006MNRAS.370..645B"
arxiv: "astro-ph/0511338"
doi: "10.1111/j.1365-2966.2006.10519.x"
year: 2006
first_author: "Bower, R. G."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.370..645B"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.370..645B"
    title: "Breaking the hierarchy of galaxy formation"
    author: "human:bower"
    last_modified: "2006-01-01T00:00:00Z"
---

# Bower (2006): Breaking the hierarchy of galaxy formation

## Summary

This paper presents a major revision of the Durham semi-analytic galaxy formation model (`GALFORM`), implemented on dark matter halo merger trees from the [Millennium Simulation](../entities/millennium.md), to resolve the tension between hierarchical $\Lambda$CDM structure formation and observations of massive galaxies at high redshift.[^raw] Earlier models with modern baryon densities ($\Omega_{\rm b} = 0.045$) overpredicted the abundance of bright, blue local galaxies because gas reheated by supernovae in low-mass halos eventually cooled in massive halos.[^raw] By introducing self-regulating feedback from active galactic nuclei (AGN) that quenches quasi-hydrostatic cooling flows in massive halos, the model naturally reproduces the sharp bright-end break in the local B- and K-band galaxy luminosity functions and the bimodal local colour distribution without invoking a top-heavy stellar initial mass function.[^raw]

In this implementation, AGN energy injection is limited by the Eddington luminosity of the central supermassive black hole and operates only when the host halo is in the quasi-hydrostatic cooling regime (rather than rapid free-fall cooling).[^raw] At high redshift, halos of a given mass have shorter cooling-to-free-fall time ratios and host smaller black holes, making AGN feedback less effective than at low redshift.[^raw] Consequently, star formation in massive halos peaks at $z \sim 2\text{--}3$ and declines rapidly toward $z = 0$, producing a substantial population of massive galaxies out to $z \sim 5$ and reproducing observed "downsizing" and "anti-hierarchical" trends within a fundamentally hierarchical $\Lambda$CDM cosmology.[^raw]

## Key Claims & Measurements

- **Cosmological & IMF setup:** Adopts the Millennium Simulation $\Lambda$CDM cosmology ($\Omega_{\rm b} = 0.045$, $\Omega_{\rm m} = 0.25$, $\Omega_\Lambda = 0.75$, $H_0 = 73\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, $\sigma_8 = 0.9$, $n = 1$) and a standard Kennicutt (1983) IMF with no brown-dwarf correction ($\Upsilon = 1$).[^raw]
- **Model parameter updates:** Relative to Benson et al. (2003), the model increases supernova feedback strength, adopts a disk star formation timescale parameter $\epsilon_* = 0.0029$, sets the dynamical friction timescale factor $f_{\rm df} = 1.5$, suppresses cooling in halos with virial velocity $< 50\,\mathrm{km\,s^{-1}}$ at $z < 6$ to model reionization, and sets the black hole accretion efficiency during merger- or disk-instability-triggered starbursts to $0.5\%$ to match the black hole–bulge mass relation.[^raw]
- **Hydrostatic transition scale:** At $z = 0$, quasi-hydrostatic cooling (where AGN feedback is effective) occurs in halos with mass $M \gtrsim 3 \times 10^{11}\,h^{-1}\,M_\odot$ (with the rapid-cooling to hydrostatic transition near $\sim 2 \times 10^{11}\,h^{-1}\,M_\odot$).[^raw]
- **Local colour bimodality:** The predicted $z = 0$ galaxy colour distribution is clearly bimodal, with the transition in typical galaxy colours occurring around a stellar mass of $\sim 2 \times 10^{10}\,h^{-1}\,M_\odot$.[^raw]
- **High-redshift massive galaxies & downsizing:** The model predicts a substantial population of massive galaxies out to $z \sim 5$ and agrees reasonably well with stellar mass function measurements out to $z = 4.5$.[^raw] Using the ratio $R = \rho_* / (\dot{\rho}_* t_H(z))$, galaxies with stellar mass $> 10^{10.8}\,h^{-1}\,M_\odot$ cross $R = 1$ at $z \sim 2$, whereas galaxies in the $10^9\text{--}10^{10.2}\,h^{-1}\,M_\odot$ bin only cross $R = 1$ at $z \sim 0$.[^raw]
- **Cosmic star formation rate density:** The global star formation rate density peaks broadly at $z \sim 2\text{--}3$ across all stellar mass bins ($10^9\text{--}10^{10.2}$, $10^{10.2}\text{--}10^{10.8}$, and $> 10^{10.8}\,h^{-1}\,M_\odot$) and declines toward $z = 0$, with $20\%$ of the present-day stellar mass formed by $z = 3$ and $50\%$ by $z_{\rm med} = 1.6$.[^raw] At $z \lesssim 0.3$ the model overpredicts the observed star formation rate density by $\sim 20\%$, and at $z \sim 1$ it lies below the median observational data by a similar factor.[^raw]

## Key Equations & Formalism

- **Disk instability criterion:** A galactic disk is treated as unstable to bar/bulge formation if $\epsilon$ falls below a threshold ($\sim 1$):
  $$\epsilon = \frac{V_{\rm max}}{(G M_{\rm disk} / r_{\rm disk})^{1/2}}$$
  where $V_{\rm max}$ is the circular velocity at the disk half-mass radius $r_{\rm disk}$ and $M_{\rm disk}$ is the disk mass.[^raw]
- **Reheated gas return rate:** Gas reheated by stellar feedback is returned to the hot halo reservoir available for cooling over a timestep $\Delta t$ as:
  $$\Delta m = \frac{m_{\rm reheat} \Delta t}{\tau_{\rm reheat}}$$
  where $m_{\rm reheat}$ is the reheated gas mass and $\tau_{\rm reheat}$ is the reheating return timescale, proportional to the halo dynamical time $\tau_{\rm dyn}$.[^raw]
- **Downsizing diagnostic ratio:** To compare current star formation to past-averaged star formation as a function of galaxy stellar mass:
  $$R = \frac{\rho_*}{\dot{\rho}_* t_H(z)}$$
  where $\rho_*$ is the stellar mass density in a given mass bin, $\dot{\rho}_*$ is the instantaneous star formation rate density in that bin, and $t_H(z)$ is the Hubble time at redshift $z$ ($R > 1$ indicates galaxies whose current star formation adds little to their existing stellar mass).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm b}$ | Cosmic baryon density parameter | dimensionless ($\Omega_{\rm b} = 0.045$) |
| $\Omega_{\rm m}$ | Total matter density parameter ($\Omega_{\rm CDM} + \Omega_{\rm b}$) | dimensionless ($\Omega_{\rm m} = 0.25$) |
| $\Omega_\Lambda$ | Dark energy density parameter | dimensionless ($\Omega_\Lambda = 0.75$) |
| $H_0$ | Present-day Hubble parameter | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($73$) |
| $h$ | Dimensionless Hubble parameter ($H_0 / 100\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$) | dimensionless ($0.73$) |
| $\sigma_8$ | Linear matter power spectrum normalization | dimensionless ($0.9$) |
| $\epsilon$ | Disk gravitational stability parameter | dimensionless |
| $V_{\rm max}$ | Circular velocity at disk half-mass radius | $\mathrm{km\,s^{-1}}$ |
| $M_{\rm disk}$ | Galactic disk mass | $M_\odot$ |
| $r_{\rm disk}$ | Disk half-mass radius | physical length |
| $\rho_*$ | Volume density of stars in a stellar mass bin | mass per unit comoving volume |
| $\dot{\rho}_*$ | Volume-averaged star formation rate density | mass per unit time per unit volume |
| $t_H(z)$ | Hubble time at redshift $z$ | time |
| $R$ | Downsizing ratio $\rho_* / (\dot{\rho}_* t_H(z))$ | dimensionless |

## Data, Mocks & Tools Used

- [Millennium Simulation](../entities/millennium.md) — Virgo Consortium $\Lambda$CDM $N$-body simulation providing the dark matter halo merger trees on which the semi-analytic model is run.[^raw]
- **GALFORM** (`entities/galform`, candidate) — Durham semi-analytic galaxy formation code extended in this work with self-regulating AGN feedback, improved hot-gas reheating/cooling, and updated disk-instability bulge sizing.[^raw]
- **GDDS** (`entities/gdds`, candidate) — Gemini Deep Deep Survey (Juneau et al. 2005) K-band selected galaxy data at $z < 2$, used alongside local determinations (Brinchmann et al. 2004) and the Hopkins (2004) compilation to test the predicted star formation rate density split by stellar mass.[^raw]

## Entities Mentioned

- [Millennium Simulation](../entities/millennium.md) — Dark matter $N$-body simulation providing merger trees for the galaxy catalog.[^raw]
- **GALFORM** (`entities/galform`, candidate) — Semi-analytic galaxy formation model.[^raw]
- **GDDS** (`entities/gdds`, candidate) — High-redshift galaxy survey used for observational comparison of mass-binned star formation rate densities.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Models both supernova/stellar feedback (reheating gas back into the hot halo) and self-regulating Eddington-limited AGN feedback that quenches cooling flows in hydrostatic halos.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Serves as the underlying dark matter halo distribution transformed into the galaxy luminosity and stellar mass functions via cooling, star formation, and feedback.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Explained in massive galaxies via AGN heating of quasi-hydrostatic hot gas atmospheres, causing massive galaxies to cease star formation early and become old and red.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Predicted and compared against observations from $z = 0$ out to $z = 4.5$.[^raw]

## Limitations & Caveats

- **Low-mass star formation and feedback:** At $1 < z < 2$, the model underpredicts the star formation rate density contribution from the lowest stellar mass bin ($10^9\text{--}10^{10.2}\,h^{-1}\,M_\odot$) relative to GDDS data, and overpredicts the total star formation rate density at $z \lesssim 0.3$ by $\sim 20\%$ (while lying $\sim 20\%$ below the median at $z \sim 1$).[^raw]
- **Disk instability and resolution:** Because low-mass satellite companions are not resolved in the Millennium Simulation, disk instabilities play a significant role in triggering black hole growth and bulge formation.[^raw]
- **Parameterization & model uncertainty:** Parameters were tuned to match $z = 0$ galaxy properties (luminosity functions and colours), and differences in AGN physics, cooling prescriptions, and merger-tree construction relative to Croton et al. (2006) represent ongoing theoretical uncertainties.[^raw]
- **Text truncation note:** Middle sections of the source LaTeX (covering detailed local calibration in §3 and high-redshift mass/luminosity function figures in §4) were truncated in the provided excerpt, so exact figure-level parameters from those sections are not cited here.

## Key Figures

- None extracted in raw directory.

[^raw]: Bower, R. G. (2006). "Breaking the hierarchy of galaxy formation." 2006MNRAS.370..645B.
