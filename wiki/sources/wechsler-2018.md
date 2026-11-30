---
type: Source
title: "The Connection Between Galaxies and Their Dark Matter Halos"
description: "Annual Review of Astronomy and Astrophysics synthesis of empirical and physical models connecting galaxies to their host dark matter halos, summarizing constraints on the stellar-to-halo mass relation, scatter, assembly bias, and cosmological applications."
tags: ["galaxy-halo-connection", "galaxy-formation", "cosmology"]
aliases: ["2018ARA&A..56..435W", "1804.03097"]
bibcode: "2018ARA&A..56..435W"
arxiv: "1804.03097"
doi: "10.1146/annurev-astro-081817-051756"
year: 2018
first_author: "Wechsler, Risa H."
journal: "ARA&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:13Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ARA&A..56..435W"
sources:
  - id: "raw"
    resource: "../../raw/2018ARA&A..56..435W"
    title: "The Connection Between Galaxies and Their Dark Matter Halos"
    author: "human:wechsler"
    last_modified: "2018-01-01T00:00:00Z"
---

# Wechsler (2018): The Connection Between Galaxies and Their Dark Matter Halos

## Summary
Wechsler & Tinker (2018) review the statistical and physical connection between galaxies and the dark matter halos in which they form and evolve within the $\Lambda$CDM cosmological framework.[^raw] Driven by two parallel advances—cosmological N-body simulations capable of resolving dark matter subhalos and wide-field galaxy surveys measuring clustering across redshift and galaxy properties—the galaxy--halo connection is framed as the full multivariate distribution linking galaxy observables to halo properties.[^raw] The authors organize modeling approaches along a continuum from physical models (hydrodynamical simulations and semi-analytic models that explicitly parameterize cooling, star formation, and feedback) to empirical models (such as subhalo abundance matching, the halo occupation distribution, and conditional luminosity functions that constrain flexible parameterizations directly from survey data).[^raw]

Across these methods, the review synthesizes key empirical conclusions: galaxy formation is globally inefficient, peaking at a pivot halo mass around $10^{12}\,M_\odot$ where less than $20$--$30\%$ of available baryons are converted into stars by $z = 0$, while the bulk of cosmic star formation from $z \sim 8$ to $0$ occurs in a narrow halo-mass range near this pivot.[^raw] Beyond galaxy formation physics, the review highlights how accurate models of the galaxy--halo connection—including secondary dependencies such as assembly bias—are essential for marginalizing over astrophysical uncertainties in cosmological parameter inference and for probing the nature of dark matter on small scales.[^raw]

## Key Claims & Measurements
- In the standard $\Lambda$CDM model, the Universe consists of approximately $5\%$ baryonic matter, $25\%$ dark matter, and $70\%$ dark energy, with dark matter comprising $\sim 5/6$ ($\sim 83\%$) of the total matter mass and a universal baryon fraction $\Omega_b / \Omega_m \approx 17\%$.[^raw]
- Galaxy formation efficiency peaks in halos around a pivot mass of $M_h \sim 10^{12}\,M_\odot$ (hosting typical $L_*$ galaxies like the Milky Way), where only $\sim 20$--$30\%$ of available baryons have turned into stars by the present day, yielding a stellar-to-halo mass ratio of just a few percent.[^raw]
- Central galaxy stellar mass scales steeply with halo mass below the pivot mass ($M_* \propto M_h^{2-3}$ for $M_h < 10^{12}\,M_\odot$) and much more shallowly above it ($M_* \propto M_h^{1/3}$ for $M_h > 10^{12}\,M_\odot$).[^raw]
- When halo properties are evaluated prior to substantive tidal stripping, the intrinsic scatter in galaxy stellar mass or luminosity at fixed halo mass is $< 0.2\,\mathrm{dex}$ above $10^{12}\,M_\odot$ and increases by at most a factor of two at lower masses.[^raw]
- From $z \sim 8$ to $0$, most star formation occurs in galaxies residing in a narrow halo-mass range around $10^{12}\,M_\odot$.[^raw]
- Most galaxies at any stellar mass are central galaxies in their own dark matter halos; the satellite fraction declines from $\sim 30\%$ at low stellar mass to $\sim 5\%$ at high stellar mass.[^raw]
- Most environmental trends in galaxy properties can be accounted for by variations in the halo mass function and average halo properties with environment combined with an environment-independent galaxy--halo connection, though statistically significant evidence exists for secondary correlations manifesting in galaxy clustering (assembly bias).[^raw]
- Modeling the mass distribution of foreground halos via the galaxy--halo connection can improve external shear knowledge in strong-lensing time-delay measurements by $30\%$.[^raw]

## Key Equations & Formalism
- Halo virial mass--radius overdensity definition (using the spherical-collapse overdensity $\Delta$ of Bryan & Norman 1998, with literature values typically around $200$):
  $$M_{\rm vir} = \frac{4\pi}{3} R_{\rm vir}^3 \Delta \rho_m$$
  where $M_{\rm vir}$ is the halo virial mass, $R_{\rm vir}$ is the virial radius, $\Delta$ is the overdensity threshold, and $\rho_m$ is the mean matter density of the Universe.[^raw]
- Asymptotic power-law scaling of central galaxy stellar mass $M_*$ with dark matter halo mass $M_h$ below and above the $\sim 10^{12}\,M_\odot$ pivot mass:
  $$M_* \propto M_h^{2-3} \quad (M_h < 10^{12}\,M_\odot), \qquad M_* \propto M_h^{1/3} \quad (M_h > 10^{12}\,M_\odot)$$
  reflecting the mismatch between the halo mass function and the galaxy stellar mass function.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{\rm vir}$ | Virial mass of a dark matter halo | $M_\odot$ |
| $R_{\rm vir}$ | Virial radius of a dark matter halo | $\mathrm{Mpc}\,h^{-1}$ |
| $\Delta$ | Spherical overdensity threshold (Bryan & Norman 1998; $\sim 200$) | dimensionless |
| $\rho_m$ | Mean cosmological matter density | $M_\odot\,\mathrm{Mpc}^{-3}$ |
| $M_*$ | Galaxy stellar mass | $M_\odot$ |
| $M_h$ | Dark matter halo mass | $M_\odot$ |
| $\Omega_b / \Omega_m$ | Universal baryon-to-total-matter density fraction ($\approx 17\%$) | dimensionless |
| $L_*$ | Characteristic galaxy luminosity | $L_\odot$ |
| $z$ | Cosmological redshift | dimensionless |

## Data, Mocks & Tools Used
- [2dF](../entities/2df.md) — Early wide-field spectroscopic galaxy redshift survey enabling clustering measurements split by galaxy properties.[^raw]
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey providing large-scale galaxy samples for clustering as a function of luminosity, color, stellar mass, and star formation rate.[^raw]
- [DES](../entities/des.md) — Dark Energy Survey providing modern cosmological constraints within $\Lambda$CDM.[^raw]
- [Planck](../entities/planck.md) — CMB observations establishing the precision $\Lambda$CDM cosmological parameters underlying N-body predictions.[^raw]
- [Bolshoi](../entities/bolshoi.md) — High-resolution cosmological N-body simulation used for figures and halo/subhalo predictions.[^raw]
- **Chinchilla** (`entities/chinchilla`, candidate) — Cosmological simulation run at NERSC used to illustrate the dark matter and abundance-matching galaxy distributions in Figure 1 and Figure 6.[^raw]

## Entities Mentioned
- [2dF](../entities/2df.md) — Two-degree Field Galaxy Redshift Survey (2dFGRS).
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey.
- [DES](../entities/des.md) — Dark Energy Survey.
- [Planck](../entities/planck.md) — Planck Collaboration / CMB.
- [Bolshoi](../entities/bolshoi.md) — Bolshoi N-body simulation.
- [APM Galaxy Survey](../entities/apm.md) — Early wide-field survey measuring the galaxy two-point correlation function.
- **Chinchilla** (`entities/chinchilla`, candidate) — Cosmological N-body simulation run at NERSC.
- **Fermi Gamma-ray Space Telescope** (`entities/fermi`, candidate) — Gamma-ray observatory used for indirect dark matter searches around dwarf galaxies and stacked galaxy groups.

## Concepts Covered
- [Halo Model](../concepts/halo-model.md) — Analytical framework combining halo abundance and spatial clustering to predict non-linear matter and galaxy clustering.
- [Halo Mass Function](../concepts/halo-mass-function.md) — Abundance of dark matter halos $dn/dM$ used in abundance matching and clustering predictions.
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Empirical framework specifying how central and satellite galaxies populate dark matter halos.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Observed galaxy abundance matched to the halo/subhalo mass function to infer the stellar-to-halo mass relation.
- [Splashback Radius](../concepts/splashback-radius.md) — Physical halo boundary defined by the apocenter of newly accreted matter, avoiding pseudoevolution from fixed overdensity definitions.
- [Assembly Bias](../concepts/assembly-bias.md) — Dependence of galaxy clustering or properties on halo properties beyond halo mass alone.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Cessation of star formation in central and satellite galaxies across halo mass and environment.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Energetic feedback regulating gas cooling, star formation efficiency, and potential modifications to halo abundance and clustering.
- [Dark Energy](../concepts/dark-energy.md) — Cosmological acceleration probed by galaxy surveys requiring marginalization over galaxy--halo connection uncertainties.
- **Subhalo Abundance Matching (SHAM)** (`concepts/subhalo-abundance-matching`, candidate) — Empirical technique assigning galaxies to halos and subhalos (typically at accretion) by rank-ordering abundance with optional scatter.
- **Stellar-to-Halo Mass Relation (SHMR)** (`concepts/stellar-to-halo-mass-relation`, candidate) — Mean and scatter of galaxy stellar mass as a function of host halo mass.
- **Halo Bias** (`concepts/halo-bias`, candidate) — Mass-, redshift-, and scale-dependent clustering amplitude of dark matter halos.

## Limitations & Caveats
- Fixed-overdensity halo definitions ($M_{\rm vir}$, $R_{\rm vir}$) induce unphysical "pseudoevolution" in halo mass accretion histories as the background density evolves, whereas physical boundaries such as the splashback radius are not yet uniformly adopted in the reviewed studies.[^raw]
- Below $M_h \sim 10^{12}\,M_\odot$, both the normalization and scatter of the galaxy--halo connection remain poorly constrained, creating degeneracies when using dwarf galaxies to test dark matter models.[^raw]
- Secondary dependencies such as assembly bias, and the connection of galaxy color, size, and morphology to halo properties at fixed stellar mass, remain uncertain and can introduce systematic uncertainties in cosmological inference.[^raw]
- Most empirical models rely on gravity-only N-body simulations, whereas baryonic feedback processes may alter the abundance and clustering of dark matter halos.[^raw]
- Parameterizing the galaxy--halo connection for next-generation surveys requires balancing flexibility against retaining maximal cosmological constraining power, particularly for samples with complex color, SFR, size, or emission-line selection criteria.[^raw]

## Key Figures
- `Figure1.pdf` — Dark matter distribution in a $90 \times 90 \times 30\,\mathrm{Mpc}\,h^{-1}$ cosmological simulation slice (Chinchilla) compared with an abundance-matching galaxy catalog, alongside a continuum diagram of physical versus empirical modeling approaches.[^raw]
- `ARAA_Figure2.pdf` — Review figure extracted in raw directory.[^raw]
- `ARAA_Fig6.pdf` — Review figure extracted in raw directory (using the Chinchilla simulation).[^raw]
- `smhm.pdf` — Review figure extracted in raw directory.[^raw]
- `pedagogical_shmr_hod.pdf` — Review figure extracted in raw directory.[^raw]
- `redblue_shmr_z0_1panel.pdf` — Review figure extracted in raw directory.[^raw]
- `scatter_3win.pdf` — Review figure extracted in raw directory.[^raw]
- `scatter_pedagogical.pdf` — Review figure extracted in raw directory.[^raw]
- `scatter_theoretical.pdf` — Review figure extracted in raw directory.[^raw]
- `sfr_ma.pdf` — Review figure extracted in raw directory.[^raw]
- `galaxy_conformity.pdf` — Review figure extracted in raw directory.[^raw]
- `new_reddick.pdf` — Review figure extracted in raw directory.[^raw]
- `elucid.pdf` — Review figure extracted in raw directory.[^raw]
- `araa_cosmo.pdf` — Review figure extracted in raw directory.[^raw]

[^raw]: Wechsler, Risa H. (2018). "The Connection Between Galaxies and Their Dark Matter Halos." 2018ARA&A..56..435W.
