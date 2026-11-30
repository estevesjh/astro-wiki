---
type: Source
title: "An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6"
description: "Presents an adaptive matched filter (AMF) optical catalog of 69,173 galaxy clusters (0.045 <= z < 0.78) and >205,000 BCG candidates over 8,420 sq. deg. of SDSS DR6, along with optical-X-ray scaling relations and comparisons to maxBCG, WHL, and GMBCG."
tags: ["cluster-cosmology", "optical-clusters", "sdss-dr6", "matched-filter"]
aliases: ["2011ApJ...736...21S", "1011.0249"]
bibcode: "2011ApJ...736...21S"
arxiv: "1011.0249"
doi: "10.1088/0004-637X/736/1/21"
year: 2011
first_author: "Szabo, T."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:54:21Z }
resource: "https://ui.adsabs.harvard.edu/abs/2011ApJ...736...21S"
sources:
  - id: "raw"
    resource: "../../raw/2011ApJ...736...21S"
    title: "An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6"
    author: "human:szabo"
    last_modified: "2011-01-01T00:00:00Z"
---

# Szabo (2011): An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6

## Summary
This paper presents a new optical galaxy cluster catalog extracted from the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 6 (DR6) using an adaptive matched filter (AMF) cluster finder.[^raw] Across $8,420\ \mathrm{deg}^2$ of sky, the algorithm identifies $69,173$ clusters with richness $\Lambda_{200} \ge 20$ in the redshift range $0.045 \le z < 0.78$, distributed over $66,231$ unique sites in angular and redshift space.[^raw] Unlike red-sequence finders, the AMF method relies on $r$-band galaxy positions, magnitudes, and photometric redshifts (using `cc2` photo-$z$ estimates) without *a priori* assumptions about galaxy color or the presence of a bright red galaxy, and it refines cluster centers on a $1\ h^{-1}\ \mathrm{kpc}$ grid within the core radius $r_c$.[^raw]

Alongside the cluster catalog—which provides angular positions, redshifts, richnesses, core and virial radii, and $68\%$/$95\%$ likelihood-based error ranges—the authors release a catalog of more than $205,000$ galaxies comprising the three brightest $r$-band member galaxies per cluster as brightest cluster galaxy (BCG) candidates, as well as likelihood-selected member galaxies ($\mathcal{L}_i \ge 1$).[^raw] They cross-match the AMF catalog against three other optical catalogs ([maxBCG](../entities/maxbcg.md), **WHL** (`entities/whl`, candidate), and **GMBCG** (`entities/gmbcg`, candidate)), recovering $30\%$–$50\%$ one-to-one matches overall with higher match fractions at higher richness.[^raw] Cross-matching against X-ray data from **BAX** (`entities/bax`, candidate) and [NORAS](../entities/noras.md) yields $539$ matches ($119$ with X-ray temperature measurements), showing strong correlations between $\Lambda_{200}$, $R_{200}$, X-ray luminosity $L_X$, and temperature $T_X$.[^raw]

## Key Claims & Measurements
- **Catalog size and footprint:** $69,173$ galaxy clusters with $\Lambda_{200} \ge 20$ over $8,420\ \mathrm{deg}^2$ (SDSS DR6 stripes 9–39, 42–44, 76, 82, and 86) in $0.045 \le z < 0.78$, spanning $66,231$ unique sites ($< 5\%$ of sites host blended clusters).[^raw]
- **Input galaxy sample:** Drawn from $67.6$ million galaxies in SDSS DR6 with $> 98\%$ redshift coverage (including $7.4 \times 10^5$ galaxies with spectroscopic redshifts), truncated at $r < 22$, with a median photometric redshift error of $0.12$ (reduced to $0.062$ for cluster members selected with $\mathcal{L}_i \ge 1$).[^raw]
- **Completeness and purity (from D08 mock tests):** For $\Lambda_{200} \ge 20$ at $0.10 < z < 0.45$, completeness exceeds $95\%$ for $M_{200} > 2.0 \times 10^{14}\ h^{-1} M_\odot$ and is $\sim 85\%$ for $M_{200} > 1.0 \times 10^{14}\ h^{-1} M_\odot$; purity exceeds $95\%$ for $\Lambda_{200} > 30$ and $90\%$ for $\Lambda_{200} > 20$ at $z < 0.45$.[^raw]
- **Mass threshold:** Using the simulation calibration, $\Lambda_{200} \ge 20$ corresponds to an approximate mass of $4 \times 10^{13}\ M_\odot$, with $\sim 5,000$ clusters detected above the higher-mass regime calibrated in the sample.[^raw]
- **Recentering:** About $37\%$ of clusters shift their center by at least $1\ h^{-1}\ \mathrm{kpc}$ during likelihood recentering, with a mean displacement of $65^{+32}_{-58}\ h^{-1}\ \mathrm{kpc}$ among measurably displaced clusters.[^raw]
- **BCG candidates and membership:** More than $205,000$ galaxies are cataloged as the three brightest $r$-band BCG candidates per cluster, and $> 99.4\%$ of clusters have assigned member galaxies passing $\mathcal{L}_i \ge 1$.[^raw]
- **Optical catalog cross-matches:** One-to-one matching against [maxBCG](../entities/maxbcg.md), **WHL** (`entities/whl`, candidate), and **GMBCG** (`entities/gmbcg`, candidate) yields $30\%$–$50\%$ matched clusters across overlapping redshift ranges, increasing with richness.[^raw]
- **X-ray cross-matches:** Cross-matching with **BAX** (`entities/bax`, candidate) and [NORAS](../entities/noras.md) yields $539$ X-ray matches, $119$ of which have $T_X$ measurements; both $\Lambda_{200}$ and $R_{200}$ correlate well with $L_X$ and $T_X$, with no significant trend difference when restricting to flux-limited X-ray samples.[^raw]

## Key Equations & Formalism
- **Simulation-calibrated richness–mass relation (from D08):**
  $$\Lambda_{200} = (47.2 \pm 4.1) \times \left(\frac{M_{200}}{10^{14}\ h^{-1} M_{\odot}}\right)^{1.03 \pm 0.04}$$
  where $\Lambda_{200}$ is the cluster richness (total $r$-band luminosity within $R_{200}$ in units of passively evolving $L^*$, brightening by $0.8\ \mathrm{mag}$ from $z = 0$ to $z = 0.5$) and $M_{200}$ is the halo mass within $R_{200}$.[^raw]

- **Initial galaxy–cluster association window:**
  $$\Delta\theta < \frac{R_{200,k}}{d_A(z_i, \Omega_m, \Omega_\Lambda)}, \qquad |z_k - z_i| < 3\sigma_z(i)$$
  where $\Delta\theta$ is the angular separation between galaxy $i$ and cluster $k$, $R_{200,k}$ is the cluster virial radius, $d_A$ is the angular diameter distance, $z_k$ is the cluster redshift, and $z_i, \sigma_z(i)$ are the galaxy redshift and its photometric error.[^raw]

- **Likelihood-difference membership criterion:**
  $$\mathcal{L}_i(k) \ge 1.0$$
  where $\mathcal{L}_i(k)$ is the difference in cluster log-likelihood when galaxy $i$ (within $R_{200}$) is omitted from cluster $k$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Lambda_{200}$ | Cluster richness (total luminosity within $R_{200}$) | $L^*$ |
| $R_{200}$ | Radius enclosing $200\times$ critical density | $h^{-1}\ \mathrm{Mpc}$ |
| $r_c$ | Cluster core radius | $h^{-1}\ \mathrm{Mpc}$ |
| $M_{200}$ | Cluster mass within $R_{200}$ | $h^{-1}\ M_\odot$ |
| $z_c$ | Best-fit cluster redshift | dimensionless |
| $L^*$ | Characteristic galaxy luminosity (brightening by $0.8\ \mathrm{mag}$ from $z=0$ to $0.5$) | $r$-band luminosity |
| $\mathcal{L}_i(k)$ | Log-likelihood difference when removing galaxy $i$ from cluster $k$ | dimensionless |
| $\Delta\ln\mathcal{L}$ | Log-likelihood increment of a detected cluster | dimensionless |
| $d_A$ | Angular diameter distance | $h^{-1}\ \mathrm{Mpc}$ |
| $z_{\rm photo}, \sigma_z$ | Galaxy photometric redshift and its error | dimensionless |
| $L_X$ | Cluster X-ray luminosity | X-ray band |
| $T_X$ | Cluster X-ray temperature | keV |

## Data, Mocks & Tools Used
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR6 five-band ($u, g, r, i, z$) imaging and CasJobs `Galaxy` catalog over $8,420\ \mathrm{deg}^2$, using $r$-band magnitudes ($r < 22$) and `cc2` photometric redshifts.[^raw]
- **AMF Cluster Finder** (`entities/amf`, candidate) — Adaptive matched filter likelihood algorithm applied to SDSS DR6 galaxies.[^raw]
- **BAX** (`entities/bax`, candidate) — X-ray galaxy cluster database used for optical–X-ray cross-matching ($539$ total matches, $119$ with $T_X$).[^raw]
- [NORAS](../entities/noras.md) — Flux-limited X-ray cluster sample used to test optical–X-ray scaling relations.[^raw]

## Entities Mentioned
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary optical imaging and spectroscopic survey (DR6).[^raw]
- [maxBCG](../entities/maxbcg.md) — SDSS DR5 red-sequence optical cluster catalog compared against AMF DR6.[^raw]
- **WHL** (`entities/whl`, candidate) — SDSS DR6 friends-of-friends optical cluster catalog (Wen, Han, & Liu 2009) compared against AMF DR6.[^raw]
- **GMBCG** (`entities/gmbcg`, candidate) — SDSS DR7 Gaussian Mixture BCG cluster catalog compared against AMF DR6.[^raw]
- **BAX** (`entities/bax`, candidate) — X-ray cluster database cross-matched with AMF DR6.[^raw]
- [NORAS](../entities/noras.md) — Flux-limited X-ray cluster survey cross-matched with AMF DR6.[^raw]
- [Planck](../entities/planck.md) — Mentioned for upcoming SZ cross-comparisons using the Planck Early Release Compact Source Catalog.[^raw]

## Concepts Covered
- [Cluster Richness](../concepts/cluster-richness.md) — Defines $\Lambda_{200}$ in units of passively evolving $L^*$ within $R_{200}$.[^raw]
- [Mass–Richness Relation](../concepts/mass-richness-relation.md) — Uses the simulation-calibrated $\Lambda_{200}$–$M_{200}$ power law and measures optical–X-ray ($L_X$, $T_X$) scaling relations.[^raw]
- [Cluster Miscentering](../concepts/miscentering.md) — Performs likelihood recentering on a $1\ h^{-1}\ \mathrm{kpc}$ grid within $r_c$, finding $37\%$ of clusters shift with mean displacement $65^{+32}_{-58}\ h^{-1}\ \mathrm{kpc}$.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Releases $>205,000$ candidates (top three $r$-band members per cluster) and studies luminosity scaling with redshift and richness.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Compares color-agnostic AMF selection against red-sequence finders ([maxBCG](../entities/maxbcg.md), **GMBCG**) and X-ray selection.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Uses `cc2` photo-$z$ errors to set the matched-filter redshift width and avoid double-counting the luminosity function.[^raw]
- [Multiwavelength Mass Calibration](../concepts/multiwavelength-calibration.md) — Cross-matches AMF clusters with X-ray ($L_X$, $T_X$) catalogs and discusses SZ follow-up.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Motivates cluster catalogs for constraining $\Omega_m$, $\sigma_8$, and dark energy.[^raw]

## Limitations & Caveats
- **Unvalidated completeness/purity above $z = 0.45$:** Mock simulations in D08 only tested completeness and purity up to $z = 0.45$, so no quantitative completeness or purity claims are made for $0.45 < z < 0.78$.[^raw]
- **Single-band ($r$-band) construction:** The catalog is built solely from $r$-band fluxes and `cc2` photo-$z$s, and assumes $L^*$ does not vary with cluster richness.[^raw]
- **Cosmology and error assumptions:** Assumes fixed flat $\Lambda$CDM ($\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $H_0 = 100\,h\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$) and approximates the likelihood surface as Gaussian when computing $68\%$ and $95\%$ confidence intervals for $\Lambda_{200}$, $r_c$, RA, and DEC.[^raw]
- **Blended sites:** Less than $5\%$ of unique sites contain multiple overlapping clusters; blended detections are retained in the catalog rather than merged.[^raw]

## Key Figures
- `f1.eps` — Angular positions of the $69,173$ AMF galaxy clusters found in SDSS DR6.[^raw]
- Additional figures present in raw directory (captions in truncated body sections): `aas11_fig2bw.eps`, `amf_gmbcg_rh_comp.eps`, `amf_gmbcg_rh_matches.eps`, `amf_v15nn_gmbcg_dz.eps`, `amf_v15nn_gmbcg_fr200.eps`, `cl_per_z_nn_gmbcg.eps`, `f10.eps`, `f12.eps`, `f13.eps`, `f14.eps`, `f15.eps`, `f16.eps`, `f18.eps`, `f19.eps`.[^raw]

[^raw]: Szabo, T. (2011). "An Optical Catalog of Galaxy Clusters Obtained from an Adaptive Matched Filter Finder Applied to Sloan Digital Sky Survey Data Release 6." 2011ApJ...736...21S.
