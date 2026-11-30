---
type: Source
title: "Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation"
description: "Uses an SDSS DR2 galaxy group catalogue of 53,229 systems to measure the blue galaxy fraction $f_{\\rm blue}(L, M)$ for centrals and satellites, exposing discrepancies in strangulation, tidal stripping, dust extinction, and AGN feedback in the Croton et al. (2006) semi-analytical model."
tags: ["galaxy-evolution", "galaxy-groups", "agn-feedback"]
aliases: ["2006MNRAS.372.1161W", "astro-ph/0606458"]
bibcode: "2006MNRAS.372.1161W"
arxiv: "astro-ph/0606458"
doi: "10.48550/arXiv.astro-ph/0606458"
year: 2006
first_author: "Weinmann, Simone M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:58:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006MNRAS.372.1161W"
sources:
  - id: "raw"
    resource: "../../raw/2006MNRAS.372.1161W"
    title: "Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation"
    author: "human:weinmann"
    last_modified: "2006-01-01T00:00:00Z"
---

# Weinmann (2006): Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation

## Summary

Reproducing both the exponential bright-end cut-off of the galaxy luminosity function and the observed colour bimodality requires physical mechanisms that truncate star formation in massive haloes ($M \gtrsim 10^{12}\,h^{-1}\,M_\odot$).[^raw] Current galaxy formation models rely primarily on two mechanisms: strangulation (stripping the hot gas reservoir of satellite galaxies upon infall) and active galactic nucleus (AGN) feedback (predominantly suppressing cooling and star formation in central galaxies).[^raw] Because global statistics such as the overall luminosity function and total red/blue fractions can be matched by very different parameterizations, this paper measures the blue galaxy fraction $f_{\rm blue}(L, M)$ as a function of both galaxy luminosity $L$ and group halo mass $M$, separated into central and satellite galaxies, using a halo-based galaxy group catalogue extracted from the Sloan Digital Sky Survey (SDSS) Data Release 2.[^raw]

To test current theory without bias from group-finder systematics (interlopers, incompleteness, and halo mass scatter), the authors apply the same halo-based group finder of Yang et al. (2005a) to a mock galaxy redshift survey (SAM-RS) built from the Croton et al. (2006) semi-analytical model (SAM) on the Millennium Run $N$-body simulation.[^raw] Although the SAM reproduces global SDSS statistics—including the $^{0.1}r$-band luminosity distribution, $^{0.1}(g-r)$ colour bimodality, and conditional luminosity function shape—it exhibits four major discrepancies in $f_{\rm blue}(L, M)$: an excess of faint satellites in massive haloes, a satellite blue fraction that is far too low, a central blue fraction that is too high at both bright and faint ends, and an inverted luminosity trend for central galaxies.[^raw] The authors attribute these failures to the neglect of tidal stripping of satellite stellar mass, an instantaneous and halo-mass-independent treatment of strangulation, and shortcomings in dust extinction and/or radio-mode AGN feedback modeling.[^raw]

## Key Claims & Measurements

- **SDSS DR2 parent sample:** Selected from the NYU-VAGC with extinction-corrected $r < 17.77$, redshift $0.01 \le z \le 0.20$, and redshift completeness $\mathcal{C} > 0.7$, yielding $184,425$ galaxies.[^raw]
- **SDSS group catalogue:** Applying the Yang et al. (2005a) halo-based group finder yields $53,229$ groups with estimated halo masses containing $92,315$ galaxies total: $37,216$ single-member systems, $9,220$ binaries, $3,073$ triplets, and $3,720$ systems with four or more members.[^raw]
- **Group-finder fidelity:** Mock tests in Yang et al. (2005a) demonstrate an average individual group completeness of $\sim 90$ percent with $\sim 20$ percent contamination by interlopers, and the SAM-RS comparison confirms that relative scalings $f_{\rm blue}(L \mid M)$ and $f_{\rm blue}(M \mid L)$ are well recovered.[^raw]
- **Excess faint satellites in massive haloes:** The Croton et al. (2006) SAM overpredicts the abundance of faint satellite galaxies in massive haloes by up to a factor of $\sim 2$, attributed to neglecting tidal stripping of satellite stellar mass.[^raw]
- **Underpredicted blue satellite fraction:** The SAM predicts a satellite blue fraction that is much too low, especially for faint galaxies and in low-mass haloes, pointing to the need for a halo-mass-dependent strangulation efficiency (more effective in massive haloes with denser hot gas coronae) rather than instantaneous, mass-independent strangulation.[^raw]
- **Overpredicted blue central fraction and inverted luminosity trend:** The SAM overpredicts the blue fraction of central galaxies at both the bright end ($^{0.1}M_r - 5\log h \simeq -23$, even after removing $(g-r) < 0$ model galaxies) and the faint end (by $\sim 15$ percent), and predicts that $f_{\rm blue}$ for centrals increases with luminosity at fixed halo mass, opposite to the decreasing trend observed in SDSS.[^raw]

## Key Equations & Formalism

- **Colour-magnitude bimodality cut** separating `red' and `blue' galaxy subsamples in SDSS:
  $$^{0.1}(g-r)_{\rm cut} = 0.7 - 0.032 \left[ ^{0.1}M_r + 16.5 \right]$$
  where $^{0.1}M_r$ is the $r$-band absolute magnitude $k$-corrected to $z = 0.1$, and galaxies redder (bluer) than $^{0.1}(g-r)_{\rm cut}$ are classified as red (blue).[^raw]

- **Sample selection and common group luminosity threshold** used to calibrate $L_{\rm group}$ to $L_{19.5}$:
  $$r < 17.77, \quad 0.01 \le z \le 0.20, \quad \mathcal{C} > 0.7, \quad ^{0.1}M_r = -19.5 + 5\log h$$
  where $L_{19.5}$ is the summed luminosity of group members brighter than $^{0.1}M_r = -19.5 + 5\log h$ (complete to $z \le 0.09$), which is mapped one-to-one onto halo mass $M$ via abundance matching against the $\Lambda$CDM halo mass function ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$, $\sigma_8 = 0.9$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M$ | Group dark matter halo mass | $h^{-1}\,M_\odot$ |
| $L$ | Galaxy luminosity | $r$-band |
| $L_{\rm group}$ | Summed luminosity of all identified group members | $r$-band |
| $L_{19.5}$ | Summed luminosity of group members brighter than $^{0.1}M_r = -19.5 + 5\log h$ | $r$-band |
| $M_r$, $^{0.1}M_r$ | $r$-band absolute magnitude $k$-corrected to $z=0$ and $z=0.1$ | mag |
| $^{0.1}(g-r)_{\rm cut}$ | Magnitude-dependent colour cut separating red and blue galaxies | mag |
| $f_{\rm blue}(L, M)$ | Fraction of blue galaxies as a function of luminosity and halo mass | dimensionless |
| $\mathcal{C}$ | Spectroscopic redshift completeness | dimensionless |
| $c$ | SDSS galaxy concentration parameter ($R_{90}/R_{50}$ of Petrosian flux) | dimensionless |
| $B/T$ | Model galaxy bulge-to-total mass ratio | dimensionless |
| $h$ | Dimensionless Hubble parameter $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | $0.7$ (fiducial) |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR2 spectroscopic and five-band ($u,g,r,i,z$) imaging data via the NYU-VAGC (Blanton et al. 2005).[^raw]
- [Millennium Run](../entities/millennium.md) — Dark matter $N$-body simulation (Springel et al. 2005b) underlying the Croton et al. (2006) semi-analytical model and mock redshift survey (SAM-RS).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary observational dataset (DR2 / NYU-VAGC) used to construct the 53,229-group catalogue.[^raw]
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Cited alongside SDSS as a large galaxy redshift survey enabling environmental studies.[^raw]
- [Millennium Run](../entities/millennium.md) — $N$-body simulation hosting the Croton et al. (2006) semi-analytical galaxy formation model.[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus: truncation of star formation via strangulation in satellites and AGN feedback in centrals, traced by $f_{\rm blue}(L, M)$.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Supernova feedback in low-mass haloes and radio-mode vs. quasar-mode AGN feedback in massive haloes.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Discussed as a mechanism that can strip cold gas and drive halo-mass-dependent strangulation of hot gas coronae in satellites.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used to assign group halo masses from $L_{19.5}$ via abundance matching in a $\Lambda$CDM cosmology.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Referenced via the preferential residence of red, passive galaxies in groups and clusters.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Discussed via the galaxy luminosity function and conditional luminosity function shape in massive haloes.[^raw]

## Limitations & Caveats

- Groups whose members are all fainter than $^{0.1}M_r = -19.5 + 5\log h$, or whose $L_{19.5}$ and redshift place them beyond the halo completeness limit, cannot be assigned a halo mass.[^raw]
- Halo mass assignment relies on a one-to-one abundance-matching relation between $L_{19.5}$ and halo mass $M$ in a fixed $\Lambda$CDM cosmology ($\Omega_m=0.3$, $\Omega_\Lambda=0.7$, $h=0.7$, $\sigma_8=0.9$), ignoring scatter in mass-to-light ratio.[^raw]
- Group-finder interlopers ($\sim 20$ percent) and mass-assignment errors can shift the absolute values of $f_{\rm blue}(L, M)$, though relative scalings $f_{\rm blue}(L \mid M)$ and $f_{\rm blue}(M \mid L)$ are reliably recovered.[^raw]
- In the SAM comparison, model galaxies with $(g-r) < 0$ (unphysical starbursting ULIRG-like objects) had to be removed, yet central blue fractions at $^{0.1}M_r - 5\log h \simeq -23$ remain overpredicted.[^raw]
- Note on available text: the middle sections of the paper (`\ref{sec:sam}` through part of `\ref{sec:disc}`) were truncated in the provided source excerpt, so intermediate quantitative values from those sections are not included here.[^raw]

## Key Figures

- `wbym_fig1.eps` — Comparison of global statistics between SDSS (left-hand panels) and SAM-RS (right-hand panels): histograms of $^{0.1}r$-band absolute magnitude, $^{0.1}(g-r)$ colour, morphological parameters ($c$ for SDSS, $B/T$ for SAM-RS), and colour-magnitude relations with the bimodality cut of equation (1).[^raw]
- `wbym_fig2.eps` — Present in the raw directory (figure caption not included in the provided text excerpt).[^raw]
- `wbym_fig3.eps` — Present in the raw directory (figure caption not included in the provided text excerpt).[^raw]
- `wbym_fig4.eps` — Present in the raw directory (figure caption not included in the provided text excerpt).[^raw]
- `wbym_fig5.eps` — Present in the raw directory (figure caption not included in the provided text excerpt).[^raw]

[^raw]: Weinmann, Simone M. (2006). "Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation." 2006MNRAS.372.1161W.
