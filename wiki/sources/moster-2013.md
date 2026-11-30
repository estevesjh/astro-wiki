---
type: Source
title: "Galactic star formation and accretion histories from matching galaxies to dark matter haloes"
description: "Introduces multi-epoch abundance matching (MEAM) on the Millennium simulations to self-consistently constrain the stellar-to-halo mass relation, star formation rates, and in-situ versus ex-situ stellar assembly from z = 4 to 0."
tags: ["galaxy-evolution", "abundance-matching", "stellar-to-halo-mass-relation"]
aliases: ["2013MNRAS.428.3121M", "1205.5807"]
bibcode: "2013MNRAS.428.3121M"
arxiv: "1205.5807"
doi: "10.48550/arXiv.1205.5807"
year: 2013
first_author: "Moster, Benjamin P."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:01:12Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013MNRAS.428.3121M"
sources:
  - id: "raw"
    resource: "../../raw/2013MNRAS.428.3121M"
    title: "Galactic star formation and accretion histories from matching galaxies to dark matter haloes"
    author: "human:moster"
    last_modified: "2013-01-01T00:00:00Z"
---

# Moster (2013): Galactic star formation and accretion histories from matching galaxies to dark matter haloes

## Summary

This paper introduces **multi-epoch abundance matching (MEAM)**, a statistical method that links galaxy stellar masses to dark matter halo masses self-consistently across cosmic history from $z \sim 4$ to $z = 0$[^raw]. Unlike classical single-epoch abundance matching—which assigns satellite stellar masses using an unevolving relation at infall—MEAM parameterizes a redshift-dependent stellar-to-halo mass (SHM) relation $m_*(M_{\rm h}, z)$ and populates haloes and subhaloes in the Millennium and Millennium-II $N$-body simulations simultaneously to match 19 observed stellar mass functions (SMFs) spanning $0 < z < 4.5$[^raw].

Combining the calibrated SHM relation with dark matter halo merger trees and a stellar mass-loss prescription, the model separates the stellar mass growth of central galaxies into *in-situ* star formation and *ex-situ* accretion of satellite galaxies[^raw]. The authors demonstrate that physically consistent stellar mass growth in massive haloes requires accounting for observational stellar mass errors, and that the resulting star formation histories reproduce direct observations of the cosmic star formation rate (SFR) density and specific SFR evolution[^raw].

## Key Claims & Measurements

- **Cosmology & Conventions:** Assumes a WMAP7 $\Lambda$CDM cosmology with $(\Omega_{\rm m}, \Omega_{\Lambda}, \Omega_{\rm b}, h, n, \sigma_8) = (0.272, 0.728, 0.046, 0.704, 0.967, 0.810)$ (with $\Omega_{\rm b} = 0.0455$ and $H_0 = 70.4\ {\rm km\ s^{-1}\ Mpc^{-1}}$ in the simulation rescaling), a Chabrier (2003) initial mass function (IMF), and virial masses defined at $200$ times the critical density[^raw].
- **Peak Star Formation Efficiency:** The peak baryon-to-star conversion efficiency decreases with redshift from $23$ per cent at $z = 0$ to $9$ per cent ($< 10$ per cent) at $z = 4$[^raw].
- **Peak Halo Mass Evolution:** The halo mass at which star formation efficiency peaks increases with redshift from $\log(M_{\rm vir}/M_\odot) \sim 11.8$ ($10^{11.8}\ M_\odot$) at $z = 0$ to $\log(M_{\rm vir}/M_\odot) \sim 12.5$ ($10^{12.5}\ M_\odot$) at $z = 4$[^raw].
- **Necessity of Observational Mass Errors:** Without accounting for observational stellar mass errors, the central galaxy of a $M_{\rm vir} = 10^{14}\ M_\odot$ halo would unphysically lose $\sim 25$ per cent of its stellar mass between $z = 1$ and $z = 0$; including mass errors resolves this tension[^raw].
- **Intrinsic Scatter:** Individual galaxy stellar masses are drawn from a lognormal distribution around the mean SHM relation with an intrinsic scatter of $\sigma_m(\log m) = 0.15$[^raw].
- **Milky Way-Mass Assembly ($M_{\rm vir} = 10^{12}\ M_\odot$):** Half of the central galaxy's stellar mass is assembled after $z = 0.7$, whereas half of the dark matter halo virial mass was already assembled by $z = 1.3$[^raw].
- **In-Situ vs. Ex-Situ Growth:** In low-mass haloes, satellite accretion contributes little to central galaxy growth at all times; in massive haloes, more than half of the central stellar mass is formed *ex-situ* with significant satellite accretion at $z < 2$, and central star formation is quenched at $z \sim 2$[^raw].
- **SFR–Accretion Equality:** At $z = 0$, the *in-situ* SFR and *ex-situ* stellar accretion rate of central galaxies are equal at a halo mass of $\log(M_{\rm vir}/M_\odot) \sim 12.7$[^raw].
- **Simulation Comparison:** Newer hydrodynamical zoom-in simulations and semi-analytic models match the $z = 0$ conversion efficiency, but nearly all overpredict star formation efficiency at high redshift ($z \sim 3$) and quench too strongly at late times ($z \lesssim 2$); semi-analytic models also predict the peak efficiency mass $M_1$ shifting to lower rather than higher masses with increasing redshift[^raw].

## Key Equations & Formalism

- **Stellar-to-Halo Mass (SHM) Ratio:** Double power-law parameterization of the mean stellar-to-halo mass ratio:
  $$\frac{m}{M} = 2 \; N \; \left[ \left( \frac{M}{M_1} \right)^{-\beta} + \left( \frac{M}{M_1} \right)^{\gamma} \right]^{-1}$$
  where $m$ is galaxy stellar mass, $M$ is dark matter halo mass, $N$ is the normalization, $M_1$ is the characteristic halo mass, and $\beta$ and $\gamma$ are the low-mass and high-mass slopes, respectively[^raw].
- **Peak Efficiency Halo Mass:** Halo mass $M_{\rm max}$ at which the SHM ratio reaches its maximum:
  $$M_{\rm max} = M_1 \left(\frac{\beta}{\gamma}\right)^{1/(\beta+\gamma)}$$
  relating $M_{\rm max}$ to the characteristic mass $M_1$ and slopes $\beta, \gamma$[^raw].
- **Orphan Subhalo Dynamical Friction Timescale:** Merger clock assigned to tidally disrupted subhaloes below the simulation resolution limit:
  $$t_{\rm df} = \alpha_{\rm df} \frac{V_{\rm vir} r_{\rm sat}^2}{G M_{\rm sat} \ln \Lambda}$$
  where $V_{\rm vir}$ is the host virial velocity, $r_{\rm sat}$ and $M_{\rm sat}$ are the subhalo orbital radius and mass when last identified, $\ln \Lambda = \ln(1 + M_{\rm vir}/M_{\rm sat})$ is the Coulomb logarithm, and $\alpha_{\rm df} = 2.34$[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$, $M_{\rm vir}$, $M_{\rm h}$ | Dark matter halo virial mass | $M_\odot$ ($200 \rho_{\rm crit}$) |
| $m$, $m_*$ | Galaxy stellar mass | $M_\odot$ (Chabrier IMF) |
| $N$ | Normalization of the SHM ratio | dimensionless |
| $M_1$ | Characteristic halo mass of the SHM ratio | $M_\odot$ |
| $M_{\rm max}$ | Halo mass where the SHM ratio peaks | $M_\odot$ |
| $\beta$ | Low-mass slope of the SHM ratio | dimensionless |
| $\gamma$ | High-mass slope of the SHM ratio | dimensionless |
| $\sigma_m(\log m)$ | Intrinsic lognormal scatter in stellar mass at fixed halo mass | dex ($0.15$) |
| $t_{\rm df}$ | Dynamical friction merger timescale for orphan subhaloes | time |
| $\alpha_{\rm df}$ | Dynamical friction prefactor ($2.34$) | dimensionless |
| $M_{\rm sat}$, $r_{\rm sat}$ | Subhalo mass and distance from host centre at disruption | $M_\odot$, distance |
| $\ln \Lambda$ | Coulomb logarithm, $\ln(1 + M_{\rm vir}/M_{\rm sat})$ | dimensionless |

## Data, Mocks & Tools Used

- [Millennium / Millennium-II Simulations](../entities/millennium.md) — $2160^3$-particle $N$-body simulations (MS: $761\ {\rm Mpc}$ box, $1.58 \times 10^9\ M_\odot$ particle mass; MS-II: $152\ {\rm Mpc}$ box, $1.27 \times 10^7\ M_\odot$ particle mass) rescaled from WMAP1 to WMAP7 cosmology using Angulo & White (2010)[^raw].
- [SUBFIND](../entities/subfind.md) — Used to identify self-bound main haloes and subhaloes within Friends-of-Friends groups and construct merger trees[^raw].
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — SDSS DR7 spectroscopic stellar mass function at $z = 0.1$ ($10^{8.3}$–$10^{11.7}\ M_\odot$, extended down to $10^{7.4}\ M_\odot$ with Baldry et al. 2008)[^raw].
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC $3.6$–$4.5\ \mu{\rm m}$ wide-field survey ($664\ {\rm arcmin}^2$) providing 12 high-redshift SMFs at $0 < z < 4$ (Pérez-González et al. 2008)[^raw].
- [Hubble Space Telescope (HST)](../entities/hst.md) — WFC3 $YJH$ Early Release Science observations combined with VLT Hawk-I $K$-band ($33\ {\rm arcmin}^2$, $K = 25.5$) providing 6 deep SMFs up to $z = 4.5$ (Santini et al. 2012)[^raw].
- [WMAP](../entities/wmap.md) — WMAP7 cosmological parameters adopted for the rescaled simulations and analysis[^raw].

## Entities Mentioned

- [Millennium / Millennium-II Simulations](../entities/millennium.md) — Primary dark matter $N$-body simulations and merger trees[^raw].
- [SUBFIND](../entities/subfind.md) — Subhalo finder applied to FoF groups[^raw].
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Low-redshift ($z = 0.1$) SMF dataset[^raw].
- [Spitzer Space Telescope](../entities/spitzer.md) — Source of wide-field high-redshift IRAC SMFs[^raw].
- [Hubble Space Telescope (HST)](../entities/hst.md) — Source of deep high-redshift WFC3 SMFs[^raw].
- [WMAP](../entities/wmap.md) — Source of the adopted WMAP7 $\Lambda$CDM parameters[^raw].

## Concepts Covered

- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Primary observational constraint across 19 redshift bins from $z = 0.1$ to $z = 4.5$[^raw].
- [Halo Mass Function](../concepts/halo-mass-function.md) — Underlying dark matter halo and subhalo abundances matched to galaxies[^raw].
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Contrasted with abundance matching as an empirical galaxy-halo connection formalism[^raw].
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova-driven winds, UV/X-ray background, cosmic rays, AGN feedback, and gravitational heating shaping the low-mass and high-mass slopes of the SHM relation[^raw].
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Rapid drop in SFR after peak epoch, quenching massive central galaxies by $z \sim 2$[^raw].

## Limitations & Caveats

- **Satellite Mass Freeze Assumption:** Assumes that a satellite galaxy's stellar mass does not change after its host subhalo is accreted onto a larger main halo[^raw].
- **Observational Stellar Mass Uncertainties:** High-redshift stellar masses rely on spectral energy distribution (SED) fitting assumptions (e.g., dust modeling, stellar population synthesis) rather than forward-modeled mock photometry[^raw].
- **Slope Transition Degeneracy:** Current SMF error bars are larger than possible variations in the low-mass SHM slope, preventing detection of a transition mass between supernova feedback and photoionizing background suppression[^raw].
- **Orphan Subhalo Modeling:** Disrupted subhaloes below the simulation mass resolution require an analytic dynamical friction merger clock ($\alpha_{\rm df} = 2.34$) rather than direct particle tracking[^raw].

## Key Figures

- `sketch.eps` — Schematic illustration of the stellar-to-halo mass ratio (upper panel) and stellar-to-halo mass relation (lower panel), marking the four parameters $M_1$, $N$, $\beta$, and $\gamma$[^raw].
- `smfS.eps` — Overview of the 19 observed stellar mass functions (SDSS, PG08, and S12) and their redshift ranges[^raw].
- `parameters.eps` — Redshift evolution of the SHM parameters ($M_1$, $N$, $\beta$, $\gamma$) in a model without observational mass errors, comparing classical single-epoch abundance matching to the multi-epoch model[^raw].
- `efficiencyS.eps` — Comparison of the MEAM baryon conversion efficiency against hydrodynamical zoom-in simulations and semi-analytic models across six redshifts[^raw].

[^raw]: Moster, Benjamin P. (2013). "Galactic star formation and accretion histories from matching galaxies to dark matter haloes." 2013MNRAS.428.3121M.
