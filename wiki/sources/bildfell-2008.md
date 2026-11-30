---
type: Source
title: "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters"
description: "Optical surface brightness and colour profiles of 48 brightest cluster galaxies (BCGs) in X-ray luminous CCCP clusters show that 25% host extended blue cores indicative of central star formation, exclusively in relaxed cool-core clusters within ~10 kpc of the X-ray peak."
tags: ["galaxy-clusters", "brightest-cluster-galaxies", "cool-core-clusters"]
aliases: ["2008MNRAS.389.1637B", "0802.2712"]
bibcode: "2008MNRAS.389.1637B"
arxiv: "0802.2712"
doi: "10.48550/arXiv.0802.2712"
year: 2008
first_author: "Bildfell, Chris"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:53Z }
resource: "https://ui.adsabs.harvard.edu/abs/2008MNRAS.389.1637B"
sources:
  - id: "raw"
    resource: "../../raw/2008MNRAS.389.1637B"
    title: "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters"
    author: "human:bildfell"
    last_modified: "2008-01-01T00:00:00Z"
---

# Bildfell (2008): Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters

## Summary

Bildfell (2008) presents optical surface brightness and colour profiles for [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) in a sample of 48 X-ray luminous galaxy clusters ($0.15 \leq z \leq 0.55$, most with $T_x > 5\text{ keV}$) from the **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate), imaged with **MegaCam** (`entities/megacam`, candidate) and **CFH12K** (`entities/cfh12k`, candidate) at the [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md).[^raw] Because the CCCP sample spans the full observed scatter in cluster X-ray and [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) scaling relations rather than focusing solely on cool-core systems, the study directly tests how central star formation in BCGs relates to the balance between radiative cooling and non-gravitational heating in the intracluster medium (ICM).[^raw]

Fitting circularly symmetric, PSF-convolved $r^{1/4}$ (de Vaucouleurs) models to the $r'$ and $R$ surface brightness profiles yields a Kormendy Relation for CCCP BCGs that is steeper than that of local regular ellipticals ($a_{\mathrm{BCG}} = 3.44 \pm 0.13$ vs. $a_E = 3.02 \pm 0.14$), pointing to differences in assembly history or enhanced central dark matter fractions.[^raw] While most BCGs exhibit monotonic colour gradients consistent with radially decreasing metallicity, 25% display colour profiles that turn bluer toward the centre ("blue-cores") over extended radii ($R_* \sim 10$–$40\text{ kpc}$), producing offsets of $0.5$ to $1.0\text{ mag}$ in $(g'-r')$ from the red sequence.[^raw]

Comparing optical properties with [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) data reveals that every blue-core BCG lies within $\sim 10\text{ kpc}$ of the cluster X-ray emission peak and virtually all reside in clusters with an X-ray luminosity excess above the mean $L_x$–$T_x$ relation ($\Delta_{L_x} \gtrsim 0.25$).[^raw] The ubiquity of central star formation in relaxed cool-core clusters implies that while AGN and other [Baryonic Feedback](../concepts/baryonic-feedback.md) processes temper ICM cooling, they do not completely offset radiative energy losses.[^raw]

## Key Claims & Measurements

- **Sample and imaging:** 48 BCGs in X-ray luminous CCCP clusters ($0.15 \leq z \leq 0.55$, mostly $T_x > 5\text{ keV}$), drawn from a 50-cluster sample (30 clusters in $g', r'$ with MegaCam at $0.186''\text{ pix}^{-1}$; 20 clusters in $B, R$ with CFH12K at $0.206''\text{ pix}^{-1}$), observed under $0.5''$–$1.0''$ seeing (median $0.7''$).[^raw]
- **Kormendy Relation slope:** The CCCP BCG Kormendy Relation has a steeper slope ($a_{\mathrm{BCG}} = 3.44 \pm 0.13$) than regular elliptical galaxies ($a_E = 3.02 \pm 0.14$).[^raw]
- **Passive surface brightness evolution:** Assuming the redshift trend in the Kormendy Relation residual $\Delta\mu_{e,V}$ is due to passive evolution gives a slope of $-1.11 \pm 0.40\text{ mag}$ per unit redshift.[^raw]
- **Blue-core BCG fraction and colour offset:** 25% of the CCCP BCGs exhibit central blue-core colour profiles with radial extents $R_* \approx 10$–$40\text{ kpc}$ (Tables 1–2), causing offsets of $0.5$ to $1.0\text{ mag}$ in $(g'-r')$ blueward of the red sequence and potentially leading optical cluster finders to reject the BCG based on colour.[^raw]
- **Alignment with X-ray peak:** All blue-core BCGs are located at small projected [Miscentering](../concepts/miscentering.md) offsets ($R_{\mathrm{off}} \sim 10\text{ kpc}$, or $\lesssim 10$–$28\text{ kpc}$ across individual systems) from the host cluster X-ray peak.[^raw]
- **X-ray excess threshold:** All clusters with X-ray luminosity excess $\Delta_{L_x} \gtrsim 0.25$ above the mean $L_x$–$T_x$ relation host a centrally located BCG ($R_{\mathrm{off}} \lesssim 10\text{ kpc}$) with a blue core.[^raw]
- **BCG luminosity vs. X-ray excess:** Total $B$-band BCG absolute magnitude $M_B^{\mathrm{tot}}$ correlates weakly with $\Delta_{L_x}$ (Kendall's $\tau = -0.25$, 98% confidence, $\sim 2.5\sigma$), spanning roughly a full magnitude across the observed range of $\Delta_{L_x}$, with no significant correlation found between $M_B^{\mathrm{tot}}$ and $L_x$ or $T_x$ individually.[^raw]

## Key Equations & Formalism

- **Passive surface brightness evolution of the Kormendy Relation residual:**
  $$\Delta\mu_{e,V} = \big(-1.11 \pm 0.40\big) z + \big(0.28 \pm 0.20\big)$$
  where $\Delta\mu_{e,V}$ is the effective surface brightness residual in rest-frame Johnson $V$ magnitude relative to the mean $z=0$ Kormendy Relation, and $z$ is the cluster spectroscopic redshift.[^raw]
- **Kormendy Relation slope comparison:**
  $$a_{\mathrm{BCG}} = 3.44 \pm 0.13 \quad \text{vs.} \quad a_E = 3.02 \pm 0.14$$
  where $a_{\mathrm{BCG}}$ and $a_E$ are the Kormendy Relation slopes for CCCP BCGs and regular elliptical galaxies, respectively.[^raw]
- **Cool-core star-formation regime:**
  $$\Delta_{L_x} \gtrsim 0.25, \qquad R_{\mathrm{off}} \lesssim 10\text{ kpc}$$
  where $\Delta_{L_x}$ is the cluster X-ray luminosity excess above the mean $L_x$–$T_x$ relation and $R_{\mathrm{off}}$ is the projected offset between the BCG centre and the X-ray emission peak.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Host cluster spectroscopic redshift | dimensionless |
| $r_e^{r'}, r_e^R$ | Best-fit de Vaucouleurs ($r^{1/4}$) effective radius in $r'$ or $R$ band | $\mathrm{kpc}$ ($h_{70}^{-1}\text{ kpc}$) |
| $\mu_e^{r'}, \mu_e^R$ | Effective surface brightness at $r_e$, corrected for galactic extinction and cosmological dimming | $\mathrm{mag\,arcsec^{-2}}$ |
| $\Delta\mu_{e,V}$ | Effective surface brightness residual in rest-frame Johnson $V$ from the mean Kormendy Relation | $\mathrm{mag\,arcsec^{-2}}$ |
| $R_{\mathrm{off}}$ | Projected offset of the BCG centre from the host cluster X-ray emission peak | $\mathrm{kpc}$ ($h_{70}^{-1}\text{ kpc}$) |
| $R_*$ | Radial extent of the central blue-core region | $\mathrm{kpc}$ |
| $L_x$ | Host cluster global X-ray luminosity | $\mathrm{erg\,s^{-1}}$ |
| $T_x$ | Host cluster global X-ray temperature | $\mathrm{keV}$ |
| $\Delta_{L_x}$ | Host cluster X-ray luminosity excess relative to the mean $L_x$–$T_x$ relation | dimensionless |
| $M_B^{\mathrm{tot}}$ | Total absolute $B$-band magnitude of the BCG | $\mathrm{mag}$ |
| $a_{\mathrm{BCG}}, a_E$ | Kormendy Relation slope for CCCP BCGs and regular ellipticals | dimensionless |
| $f_{\mathrm{gas}}$ | Cluster gas mass fraction | dimensionless |
| $\dot{M}$ | Cooling-flow mass deposition / star formation rate | $M_\odot\,\mathrm{yr}^{-1}$ |
| $H_0, \Omega_m, \Omega_\Lambda$ | Flat $\Lambda$CDM cosmological parameters ($70\text{ km s}^{-1}\text{ Mpc}^{-1}$, $0.3$, $0.7$) | $\mathrm{km\,s^{-1}\,Mpc^{-1}}$, dimensionless |

## Data, Mocks & Tools Used

- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — X-ray-selected sample of 50 clusters from the [ASCA](../entities/asca.md) catalog of Horner (2001) spanning the full scatter in X-ray and SZ scaling relations.[^raw]
- [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md) with **MegaCam** (`entities/megacam`, candidate) ($g', r'$) and **CFH12K** (`entities/cfh12k`, candidate) ($B, R$) — deep multi-band optical imaging retrieved in part from the **Canadian Astronomical Data Centre (CADC)** (`entities/cadc`, candidate).[^raw]
- **Elixir** (`entities/elixir`, candidate) and [SWarp](../entities/swarp.md) — CFHT automated bias/flat-field/zero-point pipeline and image alignment/median-stacking software.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) — high-resolution X-ray imaging used to measure cluster X-ray peak positions and global $L_x, T_x$.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray peak positions for measuring $R_{\mathrm{off}}$
- [XMM-Newton](../entities/xmm-newton.md) — X-ray peak positions and prior cooling-flow iron-line constraints
- **Canadian Cluster Comparison Project (CCCP)** (`entities/cccp`, candidate) — parent cluster sample
- [Canada-France-Hawaii Telescope (CFHT)](../entities/cfht.md) — optical telescope
- **MegaCam** (`entities/megacam`, candidate) — $g', r'$ prime-focus imager
- **CFH12K** (`entities/cfh12k`, candidate) — $B, R$ archival imager
- [ASCA](../entities/asca.md) — parent X-ray cluster catalog
- **Canadian Astronomical Data Centre (CADC)** (`entities/cadc`, candidate) — archival CFH12K data source
- **Elixir** (`entities/elixir`, candidate) — CFHT data reduction pipeline
- [SWarp](../entities/swarp.md) — image coaddition and alignment tool

## Concepts Covered

- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — surface brightness profiles, Kormendy Relation, blue cores, and luminosity evolution
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — competition between ICM radiative cooling and AGN/stellar heating in cluster cores
- [Miscentering](../concepts/miscentering.md) — projected offset $R_{\mathrm{off}}$ between the BCG and the cluster X-ray peak
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — linking optical BCG colour/luminosity to global X-ray $L_x$–$T_x$ scatter
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — departures from the red sequence via central star formation in cool-core BCGs
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — cluster scaling-relation scatter targeted by CCCP sample selection
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — PSF-convolved surface brightness profile fitting under $0.5''$–$1.0''$ seeing
- **Kormendy Relation** (`concepts/kormendy-relation`, candidate) — $\mu_e$–$r_e$ scaling relation and passive evolution of BCGs
- **Cooling Flows** (`concepts/cooling-flows`, candidate) — ICM radiative cooling as the gas reservoir fuelling BCG central star formation

## Limitations & Caveats

- Circularly symmetric $r^{1/4}$ models are fitted to intrinsically elliptical BCGs; heavy masking along the major or minor axis in a radial bin can produce sharp variations in the measured surface brightness profile and may influence the fitted Kormendy Relation slope.[^raw]
- Because the analysis relies solely on broad-band optical photometry, an AGN contribution to the central blue excess cannot be ruled out without spatially resolved long-slit or IFU optical/near-IR spectroscopy.[^raw]
- A few archival clusters have $T_x < 5\text{ keV}$ or lack high-resolution Chandra/XMM-Newton X-ray imaging, and BCG identification is non-trivial or highly ambiguous (selection codes 2 and 3) in a subset of merging/multicomponent clusters.[^raw]

## Key Figures

- `fig1.eps` — Kormendy Relation ($\mu_e$ vs. $r_e$ converted to rest-frame $V$ band) for the CCCP BCGs (`fig:mue_vs_re`), with blue-core BCGs circled and an inset showing $\Delta\mu_{e,V}$ versus redshift.[^raw]
- `fig2.eps`, `fig3a.eps`, `fig3b.eps`, `fig4.eps`, `fig5.eps`, `fig6a.eps`, `fig6b.eps`, `fig7.eps`, `fig8.eps`, `fig9.eps`, `fig10.eps`, `fig11.eps` — Additional figures in the raw archive (including surface brightness and colour profiles, the $L_x$–$T_x$ relation coded by BCG core colour, and $M_B^{\mathrm{tot}}$ vs. $\Delta_{L_x}$).[^raw]

[^raw]: Bildfell, Chris (2008). "Resurrecting the red from the dead: optical properties of BCGs in X-ray luminous clusters." 2008MNRAS.389.1637B.
