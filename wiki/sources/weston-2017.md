---
type: Source
title: "Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS"
description: "Uses WISE mid-infrared colors and a volume-limited SDSS catalog of visually classified major mergers and interactions to show that dust-obscured AGNs are 3--17 times more frequent in merging and interacting galaxies than in non-merging controls."
tags: ["galaxy-evolution", "active-galactic-nuclei", "galaxy-mergers"]
aliases: ["2017MNRAS.464.3882W", "1609.04832"]
bibcode: "2017MNRAS.464.3882W"
arxiv: "1609.04832"
doi: "10.1093/mnras/stw2620"
year: 2017
first_author: "Weston, Madalyn E."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:57:47Z }
resource: "https://ui.adsabs.harvard.edu/abs/2017MNRAS.464.3882W"
sources:
  - id: "raw"
    resource: "../../raw/2017MNRAS.464.3882W"
    title: "Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS"
    author: "human:weston"
    last_modified: "2017-01-01T00:00:00Z"
---

# Weston (2017): Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS

## Summary
Weston et al. (2017) investigate the long-standing debate over whether major galaxy mergers trigger active galactic nuclei (AGNs) by combining mid-infrared photometry from the [Wide-field Infrared Survey Explorer (WISE)](../entities/wise.md) with a volume- and stellar-mass-limited ($0.01 < z \leq 0.08$, $\mathrm{M}_{\mathrm{star}} > 2 \times 10^{10}~\mathrm{M}_{\odot}$) sample of 63,454 galaxies from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR4.[^raw] Because merger-induced star formation produces large central columns of dust that can hide AGNs at optical and soft X-ray wavelengths, the authors visually classify ongoing major mergers and tidally disturbed galaxy-galaxy interactions and use *WISE* $[3.4]-[4.6]$ versus $[4.6]-[12]$ colors to isolate dust-obscured ("dusty") AGNs.[^raw]

Using MPA-JHU optical fiber emission-line diagnostics for over 40,000 normal control galaxies in the *WISE* color-color plane, they define an "Extended" *WISE* AGN criterion where one-quarter of Seyferts have redder $[3.4]-[4.6]$ colors than $\sim 99\%$ of non-Seyferts.[^raw] Comparing the incidence of dusty AGNs in visually selected mergers and interactions against mass- and redshift-matched non-merging controls, they find a strong excess of obscured AGNs in merging systems, while finding no corresponding enhancement in optically (BPT) selected AGNs.[^raw] These results support the gas-rich major-merger model in which gravitational torques drive central star formation and black hole accretion, shrouding the AGN in dust during coalescence.[^raw]

## Key Claims & Measurements
- **Sample size and visual classification:** Out of 63,454 SDSS DR4 galaxies ($0.01 < z \leq 0.08$, $\mathrm{M}_{\mathrm{star}} > 2 \times 10^{10}~\mathrm{M}_{\odot}$, $r \leq 17.77$~mag), initial visual inspection identified 3,533 galaxies (5.6\%) with merger (468) or interaction (3,065) signatures; after blind re-examination and companion matching, the pair sample comprises 1,908 unique pairs (400 clear interactions, 1,075 possible interactions, and 433 null pairs).[^raw]
- **Dusty AGN excess in mergers and interactions:** Major mergers (interactions) are 5--17 (3--5) times more likely to exhibit red $[3.4]-[4.6]$ colors associated with dust-obscured AGNs than non-merging control galaxies of similar stellar mass.[^raw]
- **Seyferts in *WISE* color space:** One-quarter of optically classified Seyfert galaxies have $[3.4]-[4.6]$ colors redder than $\sim 99\%$ of non-Seyferts, motivating the Extended *WISE* dusty AGN selection.[^raw]
- **Obscuration fraction in merging AGNs:** AGNs hosted by ongoing merging galaxies are 5 times more likely to be obscured than AGNs in non-merging, non-interacting galaxies, and half of all AGNs hosted by a merger are dusty.[^raw]
- **Absence of optical AGN excess:** No enhanced frequency of optical BPT-selected AGNs is found in merging galaxies compared to non-merging galaxies at $z \leq 0.08$, indicating that obscuration at shorter wavelengths drives the apparent lack of an AGN-merger connection in optical studies.[^raw]
- **Host star formation and halo environment:** Between 72\% and 97\% of merging/interacting galaxies hosting a *WISE* AGN have star-forming SDSS $urz$ colors, and the vast majority of mergers hosting dusty AGNs reside at the centers of $\mathrm{M}_{\mathrm{halo}} < 10^{13}~\mathrm{M}_{\odot}$ groups, favoring smaller pair separations and smaller dark matter halo masses than other mergers and interactions (with a $\sim 3\sigma$ difference in pair separation between Extended *WISE* and Region C star-forming systems).[^raw]

## Key Equations & Formalism
- **Volume- and stellar-mass-limited parent sample selection** (NYU-VAGC SDSS DR4 Main galaxy sample):
  $$\mathrm{M}_{\mathrm{star}} > 2 \times 10^{10}~\mathrm{M}_{\odot}, \quad 0.01 < z \leq 0.08, \quad r \leq 17.77~\mathrm{mag}$$
  where $\mathrm{M}_{\mathrm{star}}$ is derived from SDSS Petrosian magnitudes and $(g-r)$ colors, $z$ is the spectroscopic redshift, and $r$ is the $r$-band apparent magnitude.[^raw]
- **Major-interaction stellar mass ratio proxy** ($\leq 4:1$):
  $$|\Delta r| \leq 1.5~\mathrm{mag}$$
  where $\Delta r$ is the $r$-band magnitude difference between the primary and companion galaxies within a $143~\mathrm{kpc} \times 143~\mathrm{kpc}$ cutout, assuming a constant stellar mass-to-light ratio.[^raw]
- **Fiducial cosmology:**
  $$\Omega_{m} = 0.3, \quad \Omega_{\Lambda} = 0.7, \quad H_{0} = 70~\mathrm{km~s^{-1}~Mpc^{-1}}$$
  used for all physical scales and luminosities (the $143~\mathrm{kpc}$ search box corresponds to $100~\mathrm{kpc}$ for $H_0 = 100~\mathrm{km~s^{-1}~Mpc^{-1}}$).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless |
| $\mathrm{M}_{\mathrm{star}}$ | Galaxy stellar mass from $(g-r)$ mass-to-light ratio | $\mathrm{M}_{\odot}$ |
| $\mathrm{M}_{\mathrm{halo}}$ | Host dark matter halo mass | $\mathrm{M}_{\odot}$ |
| $r$ | SDSS $r$-band Petrosian apparent magnitude | AB mag |
| $|\Delta r|$ | $r$-band magnitude difference between pair galaxies | AB mag |
| $[3.4]-[4.6]$ | *WISE* $W1 - W2$ mid-infrared color | Vega mag |
| $[4.6]-[12]$ | *WISE* $W2 - W3$ mid-infrared color | Vega mag |
| $urz$ | SDSS optical-near-IR star-forming/passive color classification | AB mag |
| $d_{\rm sep}$ | Projected physical pair separation | $\mathrm{kpc}$ |
| $L_{\rm bol}$ | AGN bolometric luminosity | $\mathrm{erg~s^{-1}}$ |
| $\Omega_{m}, \Omega_{\Lambda}$ | Matter and dark energy density parameters | dimensionless |
| $H_{0}$ | Hubble constant ($70~\mathrm{km~s^{-1}~Mpc^{-1}}$) | $\mathrm{km~s^{-1}~Mpc^{-1}}$ |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR4 Main galaxy sample (NYU-VAGC reprocessing) providing $gri$ imaging for visual merger/interaction classification, $(g-r)$ stellar masses, $urz$ colors, and MPA-JHU fiber emission-line diagnostics.[^raw]
- [Wide-field Infrared Survey Explorer (WISE)](../entities/wise.md) — All-Sky mid-infrared photometry at 3.4, 4.6, 12, and 22 $\mu\mathrm{m}$ (Vega magnitudes) used to identify dust-obscured AGNs via $[3.4]-[4.6]$ and $[4.6]-[12]$ colors.[^raw]
- [TOPCAT](../entities/topcat.md) — Catalog cross-matching and table manipulation tool acknowledged in the analysis.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Source of optical imaging, spectroscopy, and parent volume-limited catalog.[^raw]
- [Wide-field Infrared Survey Explorer (WISE)](../entities/wise.md) — Source of mid-infrared photometry for dusty AGN selection.[^raw]
- **Galaxy Zoo** (`entities/galaxy-zoo`, candidate) — Referenced for complementary post-merger and merging galaxy catalogs.[^raw]
- **Swift BAT** (`entities/swift-bat`, candidate) — Hard X-ray (14--195 keV) AGN survey cited as supporting the AGN-merger connection.[^raw]
- **IRAS** (`entities/iras`, candidate) and **DIRBE** (`entities/dirbe`, candidate) — Earlier infrared missions compared to *WISE* sensitivity.[^raw]

## Concepts Covered
- **Active Galactic Nuclei (AGN)** (`concepts/active-galactic-nuclei`, candidate) — Dust-obscured and optically selected (BPT/Seyfert) AGN populations in merging vs. non-merging hosts.[^raw]
- **Galaxy Mergers** (`concepts/galaxy-mergers`, candidate) — Visually classified ongoing major mergers ("train wrecks") and tidally disturbed major interactions ($\leq 4:1$ mass ratio).[^raw]
- **Star Formation** (`concepts/star-formation`, candidate) — Merger-triggered central star formation producing obscuring dust columns; $urz$ star-forming host colors.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN feedback via gas outflows or ISM heating discussed in the context of major merger evolution.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Shutting down star formation in massive bulge-dominated galaxies via merger-driven AGN feedback.[^raw]

## Limitations & Caveats
- **Mid-infrared star-formation contamination:** Mid-IR bands can be contaminated by dust heated by star formation in the host galaxy rather than an AGN.[^raw]
- **Incompleteness to low-luminosity and heavily obscured AGNs:** Mid-IR color cuts preferentially select luminous AGNs and miss low-luminosity sources; extreme dust columns during coalescence can even obscure near-IR emission, making the measured merger-AGN rate a lower limit.[^raw]
- **Spectroscopic fiber-collision incompleteness:** Close SDSS galaxy pairs ($< 3~\mathrm{arcsec}$) suffer from spectroscopic incompleteness and pipeline magnitude errors, requiring visual inspection and careful separation of close pairs from coalescing mergers.[^raw]
- **Timescale degeneracy and unification viewing angle:** Merger observability timescales ($\sim 0.2$--$0.5~\mathrm{Gyr}$) may exceed AGN lifetimes ($0.01$--$1~\mathrm{Gyr}$ or $\sim 10^5~\mathrm{yr}$ flickers), and torus viewing-angle effects in the AGN Unification Model can also contribute to obscuration, though recent X-ray studies indicate viewing angle alone does not explain merger-linked obscuration.[^raw]

## Key Figures
- `Fig1_inter_H070_compressed.pdf` — Examples of visual classifications of major galaxy-galaxy pairs (clear interactions, possible interactions, and null/non-interacting pairs) across six $\Delta z = 0.01$ bins from $0.02 < z \leq 0.08$ in $85~\mathrm{kpc} \times 85~\mathrm{kpc}$ SDSS $gri$ cutouts.[^raw]
- `Fig2_z_vs_AngSep_HistoTop.pdf` — Redshift versus angular separation distribution for the pair sample.[^raw]
- `Fig3_Mratio_Mstar.pdf` — Mass ratio versus stellar mass distribution of the sample.[^raw]
- `Fig4_merg_H070_compressed.pdf` — Visual examples of ongoing major mergers from the SDSS sample.[^raw]
- `Fig5_BPT_diagram.pdf` — Optical emission-line (BPT) diagnostic diagram for the sample.[^raw]
- `Fig6_separation_WISEcoords.pdf` — Angular separation of *WISE* coordinate matches.[^raw]
- `Fig10_control_WISE_colors.pdf` — *WISE* $[3.4]-[4.6]$ versus $[4.6]-[12]$ color distribution for the normal control galaxy sample.[^raw]
- `Fig11_sample_WISE_1x2.pdf` — *WISE* color-color distributions for the merging and interacting galaxy samples.[^raw]
- `Fig12_Props_Mstar_Mratio_PairSep.pdf` — Stellar mass, mass ratio, and pair separation properties of *WISE*-selected AGNs.[^raw]
- `Fig13_Props_Mhalo_CEN.pdf` — Halo mass and central/satellite properties of *WISE*-selected AGN hosts.[^raw]
- `Fig14_Props_urzSF.pdf` — SDSS $urz$ star-forming color properties of *WISE* AGN hosts.[^raw]
- `Fig15_sample_WISE_AGN_SDSSimages.png` — SDSS optical cutouts of merging/interacting galaxies hosting *WISE* AGNs.[^raw]
- `Fig16_Props_OIII_luminosity_1x2.pdf` — `[O III]` luminosity properties of the AGN samples.[^raw]
- `Fig17_control_WISE_AGN_SDSSimages.png` — SDSS optical cutouts of control galaxies hosting *WISE* AGNs.[^raw]
- `Fig18_control_Unobs_Seyfert_SDSSimages.png` — SDSS optical cutouts of control unobscured Seyfert galaxies.[^raw]

[^raw]: Weston, Madalyn E. (2017). "Incidence of WISE -selected obscured AGNs in major mergers and interactions from the SDSS." 2017MNRAS.464.3882W.
