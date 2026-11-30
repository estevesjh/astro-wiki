---
type: Source
title: "Galaxy evolution in groups and clusters: star formation rates, red sequence fractions and the persistent bimodality"
description: "Uses SDSS DR7 galaxy group catalogs and spectroscopic specific star formation rates to show that satellite galaxies preserve a universal SSFR bimodality across all stellar masses, host halo masses, and halo-centric radii, implying a delayed-then-rapid quenching process."
tags: ["galaxy-evolution", "galaxy-quenching", "galaxy-groups"]
aliases: ["2012MNRAS.424..232W", "1107.5311"]
bibcode: "2012MNRAS.424..232W"
arxiv: "1107.5311"
doi: "10.48550/arXiv.1107.5311"
year: 2012
first_author: "Wetzel, Andrew R."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:43Z }
resource: "https://ui.adsabs.harvard.edu/abs/2012MNRAS.424..232W"
sources:
  - id: "raw"
    resource: "../../raw/2012MNRAS.424..232W"
    title: "Galaxy evolution in groups and clusters: star formation rates, red sequence fractions and the persistent bimodality"
    author: "human:wetzel"
    last_modified: "2012-01-01T00:00:00Z"
---

# Wetzel (2012): Galaxy evolution in groups and clusters: star formation rates, red sequence fractions and the persistent bimodality

## Summary

Using galaxy group and cluster catalogs constructed from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 7 (DR7) New York University Value-Added Galaxy Catalog, this paper investigates the specific star formation rate ($\mathrm{SSFR} = \mathrm{SFR} / M_{\mathrm{star}}$) distribution of satellite galaxies across wide ranges of stellar mass ($M_{\mathrm{star}} = 5 \times 10^{9} - 2 \times 10^{11}\,M_{\odot}$), host halo mass ($M_{200\mathrm{m}} = 3 \times 10^{11} - 10^{15}\,M_{\odot}$), and halo-centric radius.[^raw] By relying on spectroscopically derived, aperture-corrected SSFRs rather than simple optical color cuts, the analysis avoids dust-reddening biases that otherwise inflate quenched fractions in low-mass galaxies.[^raw]

A central finding is that all galaxies—central and satellite alike—exhibit a persistent, bimodal SSFR distribution with a fixed break at $\mathrm{SSFR} \approx 10^{-11}\,\mathrm{yr}^{-1}$, the same active-galaxy SSFR peak, and no excess population in the intermediate "green valley" in any regime.[^raw] Satellite galaxies are simply more likely to reside on the quenched ("red sequence") side of the distribution, with an enhanced quenched fraction persisting down to group halo masses of $3 \times 10^{11}\,M_{\odot}$ and increasing monotonically with host halo mass and toward the halo center.[^raw]

Meanwhile, central galaxies show no detectable quenching enhancement beyond $\sim 2\,R_{\mathrm{vir}}$ around massive clusters once galaxies are decomposed into centrals and satellites, and the satellite quenched fraction excess above the central/field value is nearly independent of galaxy stellar mass.[^raw] Taken together, these observations imply a "delayed-then-rapid" satellite quenching scenario: galaxies experience no significant environmental quenching until crossing within $\sim R_{\mathrm{vir}}$ of a more massive host halo, active satellites continue to evolve like active centrals for several Gyrs after infall, and once quenching begins, star formation fades rapidly (shorter than the $\sim 2.4\,\mathrm{Gyr}$ cold gas consumption timescale).[^raw]

## Key Claims & Measurements

- **Persistent SSFR bimodality:** Across all galaxy stellar masses, host halo masses, and halo-centric radii, galaxies exhibit a bimodal SSFR distribution with a fixed break at $\mathrm{SSFR} \approx 10^{-11}\,\mathrm{yr}^{-1}$, a consistent active-galaxy peak, and no excess in the green valley.[^raw]
- **Dust-reddening bias in color cuts:** For low-mass galaxies ($M_{\mathrm{star}} < 10^{10}\,M_{\odot}$), $37\%$ of red ($g - r > 0.76$) galaxies are actively star-forming ($\mathrm{SSFR} > 10^{-11}\,\mathrm{yr}^{-1}$), and $21\%$ of active galaxies appear red; Galaxy Zoo classifications show $\sim 70\%$ of this active-red population are spirals and $\sim 50\%$ are edge-on spirals.[^raw]
- **Minimum halo mass and radial/mass trends:** An enhanced satellite quenched fraction persists down to host halo masses of $3 \times 10^{11}\,M_{\odot}$ and increases monotonically with host halo mass (even at fixed $R / R_{\mathrm{vir}}$) and toward smaller halo-centric radii.[^raw]
- **No pre-infall environmental quenching:** Once decomposed into centrals and satellites, central galaxies show no detectable quenching enhancement beyond $\sim 2\,R_{\mathrm{vir}}$ around massive clusters.[^raw]
- **Stellar mass independence of excess quenching:** While the absolute change in satellite quenched fraction is weaker for more massive satellites due to higher central quenched fractions prior to infall, the satellite quenched fraction excess above the field/central value is nearly independent of stellar mass.[^raw]
- **Quenching timescale constraint:** The persistent bimodality indicates that satellites evolve like centrals for several Gyrs post-infall before undergoing rapid SFR fading shorter than the $\sim 2.4\,\mathrm{Gyr}$ cold gas consumption timescale.[^raw]
- **Group catalog statistics:** The volume-limited samples ($M_r < -18$ to $z = 0.04$ with $M_{\mathrm{star}} > 5 \times 10^{9}\,M_{\odot}$, and $M_r < -19$ to $z = 0.06$ with $M_{\mathrm{star}} > 1.3 \times 10^{10}\,M_{\odot}$; overall median $z = 0.045$) yield $\sim 19000$, $2200$, and $160$ groups with $M_{200\mathrm{m}} > 10^{12}$, $10^{13}$, and $10^{14}\,M_{\odot}$, respectively, up to $10^{15}\,M_{\odot}$ (hosting $269$ satellites).[^raw]
- **Group membership systematics:** Fiber collisions affect $5\%$ of galaxies (pairs closer than $55\,\mathrm{arcsec}$, or $30\,h^{-1}\mathrm{kpc}$ at the median redshift), and [Projection Effects](../concepts/projection-effects.md) and [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) misassign an average of $\sim 10\%$ of galaxies between central and satellite status.[^raw]

## Key Equations & Formalism

- **Specific star formation rate:**
  $$\mathrm{SSFR} = \frac{\mathrm{SFR}}{M_{\mathrm{star}}}$$
  where $\mathrm{SFR}$ is the aperture-corrected spectroscopic star formation rate and $M_{\mathrm{star}}$ is the galaxy stellar mass.[^raw]
- **Dark matter halo mass definition:**
  $$M_{200\mathrm{m}} = 200\,\bar{\rho}_{\mathrm{m}}\,\frac{4}{3}\pi R_{200\mathrm{m}}^3$$
  defining halos such that the mean interior density is $200$ times the mean background matter density $\bar{\rho}_{\mathrm{m}}$ within radius $R_{200\mathrm{m}}$.[^raw]
- **Initial subhalo abundance matching:**
  $$n(>M_{\mathrm{subhalo}}) = n(>M_{\mathrm{star}})$$
  used to assign tentative (sub)halo masses to individual galaxies by matching cumulative number densities above stellar mass $M_{\mathrm{star}}$.[^raw]
- **Iterative host halo abundance matching:**
  $$n(>M_{\mathrm{halo}}) = n(>M_{\mathrm{star,group}})$$
  used to update group host halo masses from total group stellar mass $M_{\mathrm{star,group}}$ via the host halo mass function during iterative membership assignment.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\mathrm{SSFR}$ | Specific star formation rate ($\mathrm{SFR} / M_{\mathrm{star}}$) | $\mathrm{yr}^{-1}$ |
| $M_{\mathrm{star}}$ | Galaxy stellar mass (Chabrier IMF) | $M_{\odot}$ |
| $M_{200\mathrm{m}}$ | Halo mass enclosing $200\bar{\rho}_{\mathrm{m}}$ | $M_{\odot}$ |
| $R_{200\mathrm{m}}$ | Halo radius enclosing $200\bar{\rho}_{\mathrm{m}}$ | $h^{-1}\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $R_{\mathrm{vir}}$ | Halo virial radius | $\mathrm{Mpc}$ |
| $M_{\mathrm{subhalo}}$ | Subhalo mass assigned via abundance matching | $M_{\odot}$ |
| $M_{\mathrm{star,group}}$ | Total stellar mass of a galaxy group | $M_{\odot}$ |
| $D_n4000$ | $4000\,\text{\AA}$ spectral break strength | dimensionless |
| $M_r$ | $r$-band absolute magnitude | mag |
| $g - r$ | Optical color index | mag |
| $z$ | Galaxy spectroscopic redshift | dimensionless |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Data Release 7 (DR7) spectroscopic galaxy sample via the New York University Value-Added Galaxy Catalog (NYU VAGC), MPA-JHU spectral reductions for SSFRs, and Galaxy Zoo morphological classifications.[^raw]
- `kcorrect` — SED-fitting code used to derive galaxy stellar masses assuming a Chabrier initial mass function.[^raw]
- Modified Yang et al. (2005, 2007) group-finding algorithm — Iterative matched-filter group finder in radius and line-of-sight velocity difference, calibrated with host and subhalo mass functions.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary source of spectroscopic redshifts, stellar masses, and SSFRs (DR7).[^raw]
- [MaxBCG](../entities/maxbcg.md) — Referenced for comparison of cluster richness-color trends and BCG-to-X-ray center offsets ($58\,h^{-1}\mathrm{kpc}$ median offset).[^raw]

## Concepts Covered

- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Central focus of the paper, characterizing satellite SSFR bimodality, quenched fraction excess, and delayed-then-rapid quenching timescales.[^raw]
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — Evaluated as a rapid ($\lesssim 500\,\mathrm{Myr}$) cold-gas stripping mechanism in clusters versus lower-mass groups.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Discussed in relation to stronger environmental dependence of SFR/color than morphology and dusty spiral contamination of red sequence cuts.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Used in abundance matching to assign tentative subhalo masses and iterative group host halo masses.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Causes $\sim 10\%$ central-satellite misassignment in the group catalog, biasing satellite quenched fractions low.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Contributes alongside projection effects to central-satellite misassignment in group membership.[^raw]
- [Miscentering](../concepts/miscentering.md) — Tested by comparing radial profiles centered on the most massive galaxy versus the luminosity-weighted group center.[^raw]

## Limitations & Caveats

- **Central-satellite misassignment:** Projection effects and redshift-space distortions misassign $\sim 10\%$ of galaxies on average (more strongly for massive satellites in low-mass halos), underestimating satellite quenched fractions and slightly overestimating central quenched fractions; no statistical correction is applied.[^raw]
- **Central galaxy offset from potential minimum:** The most massive galaxy is not always at the halo potential minimum (up to $40\%$ of $>10^{14}\,M_{\odot}$ halos) or may be dynamically offset, though centering on the luminosity-weighted center yields consistent radial trends.[^raw]
- **Fiber collisions:** $5\%$ of galaxies lack spectra due to the $55\,\mathrm{arcsec}$ SDSS fiber collision limit; radial trends are restricted to bins with $<10\%$ fiber-collided galaxies.[^raw]
- **Low-SSFR upper limits:** Values at $\mathrm{SSFR} \lesssim 10^{-12}\,\mathrm{yr}^{-1}$ are inferred almost entirely from $D_n4000$ and represent upper limits to the true SSFR.[^raw]
- **Infall history degeneracy:** Determining whether satellite quenching efficiency is strictly independent of stellar mass or whether halo-mass trends reflect longer satellite residence times requires tracking satellite infall times in cosmological simulations (deferred to companion papers).[^raw]

## Key Figures

- `fig1a.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig1b.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig1c.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig2.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig3a.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig3b.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig3c.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig4a.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig4b.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig4c.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig5.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig6a.pdf` — Extracted figure from the raw paper directory.[^raw]
- `fig6b.pdf` — Extracted figure from the raw paper directory.[^raw]

[^raw]: Wetzel, Andrew R. (2012). "Galaxy evolution in groups and clusters: star formation rates, red sequence fractions and the persistent bimodality." 2012MNRAS.424..232W.
