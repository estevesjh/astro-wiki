---
type: Source
title: "Colour-magnitude relations and spectral line strengths in the Coma cluster"
description: "Uses optical photometry and Lick/IDS spectral line indices of 101 Coma cluster galaxies to show that the colour-magnitude relation is primarily driven by metallicity, while blueward deviations are caused by young stellar populations."
tags: ["galaxy-evolution", "galaxy-clusters", "stellar-populations"]
aliases: ["1999MNRAS.310..445T", "astro-ph/9907072"]
bibcode: "1999MNRAS.310..445T"
arxiv: "astro-ph/9907072"
doi: "10.48550/arXiv.astro-ph/9907072"
year: 1999
first_author: "Terlevich, A. I."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:49:16Z }
resource: "https://ui.adsabs.harvard.edu/abs/1999MNRAS.310..445T"
sources:
  - id: "raw"
    resource: "../../raw/1999MNRAS.310..445T"
    title: "Colour-magnitude relations and spectral line strengths in the Coma cluster"
    author: "human:terlevich"
    last_modified: "1999-01-01T00:00:00Z"
---

# Terlevich (1999): Colour-magnitude relations and spectral line strengths in the Coma cluster

## Summary
Terlevich (1999) investigates the physical origin of the colour--magnitude relation (CMR) and the cause of individual galaxy deviations from it in the Coma cluster by combining high-precision Johnson $U$- and $V$-band aperture photometry (Terlevich et al. 1999) with KPNO 4m HYDRA optical spectroscopy (Caldwell et al. 1993) for 101 galaxies within $50'$ of the cluster centre.[^raw] Using the $\mathrm{C}_24668$, $\mathrm{Fe}4383$, $\mathrm{H}\gamma_A$, and $\mathrm{H}\delta_A$ spectral absorption line indices calibrated to the Lick/IDS system and compared against Worthey (1994) and Worthey & Ottaviani (1997) single stellar population (SSP) models, the study breaks the classical age--metallicity degeneracy in broad-band colours.[^raw]

The red galaxies defining the Coma $(V, U-V)$ CMR span a range of metallicities and exhibit uniformly old luminosity-weighted ages, confirming that the CMR is primarily a luminosity--metallicity sequence rather than an age sequence.[^raw] While the $\mathrm{C}_24668$ models suggest a possible trend of younger ages in more luminous galaxies—qualitatively consistent with semi-analytic hierarchical clustering predictions—this signal is absent in $\mathrm{Fe}4383$ and occurs where $\mathrm{C}_24668 > 6\,\text{\AA}$ suffers from non-solar abundance-ratio overabundance relative to the Worthey models.[^raw]

By correlating colour residuals $\Delta(U-V)$ from the CMR with index residuals from analogous index--magnitude relations (IMRs), the paper demonstrates that galaxies deviating blueward of the CMR show strongly enhanced Balmer absorption ($\mathrm{H}\gamma_A$ and $\mathrm{H}\delta_A$) without matching metallicity offsets in $\mathrm{C}_24668$.[^raw] These blue galaxies are predominantly lower-luminosity S0 and late-type systems whose colours and line strengths reflect recent star formation or post-starburst episodes rather than reduced metallicity, whereas all elliptical galaxies in the sample remain uniformly old.[^raw]

## Key Claims & Measurements
- **Sample and morphologies:** After removing low-S/N and emission-line objects from the 137-galaxy Caldwell et al. (1993) sample, the final dataset comprises 101 Coma galaxies within $50'$ of the cluster centre: 47 S0, 11 E, 12 Spiral/Late-type, and 31 without morphological classification.[^raw]
- **$(V, U-V)$ CMR scatter:** Within $8.8\text{ arcsec}$ diameter apertures, the Coma CMR has a biweight scatter of $\sigma = 0.07 \pm 0.01\text{ mag}$ (Table 2 reports $0.08\text{ mag}$), with an intercept of $3.5 \pm 0.7\text{ mag}$ and slope of $-0.14 \pm 0.01$.[^raw]
- **Index--magnitude relations (IMRs):** Biweight linear fits against $m_V$ yield:
  - $\mathrm{C}_24668$: intercept $28.9 \pm 3.7\,\text{\AA}$, slope $-1.45 \pm 0.06\,\text{\AA}\,\text{mag}^{-1}$, scatter $1.05\,\text{\AA}$.[^raw]
  - $\mathrm{Fe}4383$: intercept $7.4 \pm 8.6\,\text{\AA}$, slope $-0.14 \pm 0.07\,\text{\AA}\,\text{mag}^{-1}$ (only a $2\sigma$ non-zero slope), scatter $0.70\,\text{\AA}$.[^raw]
  - Combined Balmer index ($\mathrm{H}\gamma_A + \mathrm{H}\delta_A$): intercept $-18.4 \pm 9.3\,\text{\AA}$, slope $0.75 \pm 0.12\,\text{\AA}\,\text{mag}^{-1}$, scatter $1.44\,\text{\AA}$.[^raw]
- **$\mathrm{C}_24668$ overabundance:** Above $\mathrm{C}_24668 \sim 6\,\text{\AA}$, measured Coma galaxies deviate from Worthey (1994) solar-abundance-ratio tracks in the $(\mathrm{C}_24668, \mathrm{Fe}4383)$ plane, indicating non-solar metal overabundance in massive galaxies.[^raw]
- **Origin of blue CMR outliers:** All 7 galaxies lying more than $2\sigma$ blueward of the $(U-V)$ CMR deviate by more than $3\sigma$ from the mean Balmer-line IMR and align with the SSP age vector (e.g., adding a $15\%$ by mass $1\text{ Gyr}$ solar-metallicity burst to an $8\text{ Gyr}$ population) rather than the metallicity vector ($\mathrm{[Fe/H]} = 0 \to -0.5$).[^raw]
- **Post-starburst selection efficiency:** A colour selection cut $1\sigma$ blueward of the $(U-V)$ CMR recovers all $3\sigma$ Balmer-line-deviant galaxies with $50\%$ contamination from the normal red population.[^raw]

## Key Equations & Formalism
- **Worthey's $3/2$ age--metallicity degeneracy law:**
  $$\Delta \log(t) \sim \frac{3}{2} \Delta{\rm [Fe/H]}$$
  where $t$ is stellar population age and ${\rm [Fe/H]}$ is metallicity, quantifying the degeneracy in broad-band galaxy colours.[^raw]
- **Faber--Jackson velocity dispersion calibration:**
  $$\log_{10}(\sigma) = (5.6 \pm 0.6) - (0.22 \pm 0.01) \times m_V$$
  where $\sigma$ is the central velocity dispersion (calibrated against Lucey et al. 1997) and $m_V$ is the $8.8\text{ arcsec}$ aperture $V$-band magnitude, used to apply velocity-dispersion corrections to Lick/IDS indices when direct $\sigma$ measurements are unavailable.[^raw]
- **CMR and IMR residuals:**
  $$\Delta({\rm X}) = X - (b_{\rm X} \times m_V + c_{\rm X})$$
  where $X$ is a spectral line index ($\mathrm{C}_24668$, $\mathrm{Fe}4383$, or combined $\mathrm{H}\gamma_A$ and $\mathrm{H}\delta_A$) or $(U-V)$ colour, and $b_{\rm X}$, $c_{\rm X}$ are the biweight best-fit slope and intercept against $m_V$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $U-V$ | Johnson $U-V$ colour within $8.8\text{ arcsec}$ aperture | mag |
| $m_V$ | Johnson $V$-band magnitude within $8.8\text{ arcsec}$ aperture | mag |
| $V_{13}, U_{13}$ | $V$- and $U$-band magnitudes within $13\text{ arcsec}$ aperture | mag |
| $\mathrm{C}_24668$ | Lick/IDS metal-sensitive molecular carbon index | $\text{\AA}$ |
| $\mathrm{Fe}4383$ | Lick/IDS iron absorption line index | $\text{\AA}$ |
| $\mathrm{H}\gamma_A, \mathrm{H}\delta_A$ | Higher-order Balmer age-sensitive absorption indices | $\text{\AA}$ |
| $\sigma$ | Central velocity dispersion (or CMR/IMR biweight scatter) | $\text{km s}^{-1}$ (or mag / $\text{\AA}$) |
| $\mathrm{[Fe/H]}$ | Iron-to-hydrogen abundance ratio relative to solar | dex |
| $t$ | Luminosity-weighted stellar population age | Gyr |
| $\Delta({\rm X})$ | Residual of colour or line index from mean CMR/IMR | mag or $\text{\AA}$ |
| $b_{\rm X}, c_{\rm X}$ | Biweight linear fit slope and intercept vs. $m_V$ | mag or $\text{\AA}\,\text{mag}^{-1}$ |

## Data, Mocks & Tools Used
- **Coma Cluster Photometry (T99)** (`entities/coma-cluster-t99`, candidate) — $8.8\text{ arcsec}$ aperture Johnson $U$- and $V$-band photometry covering $3360\text{ arcmin}^2$ to $V_{13}=20\text{ mag}$ with $0.014\text{ mag}$ ($V_{13}$) and $0.026\text{ mag}$ ($U_{13}$) RMS internal scatter.[^raw]
- **KPNO 4m / HYDRA Spectroscopy (C93)** (`entities/kpno-hydra`, candidate) — $3.8\,\text{\AA}$ FWHM spectra through $2\text{ arcsec}$ fibres for 101 Coma galaxies, resampled to the Lick/IDS system.[^raw]
- **GMP Coma Galaxy Catalogue** (`entities/gmp-catalogue`, candidate) — $2.6\text{ deg}^2$ parent photometric catalogue complete to $B=20$ ($M_B < -14.2$).[^raw]
- **Worthey Stellar Population Models** (`entities/worthey-ssp-models`, candidate) — Single stellar population (SSP) spectral synthesis grids from Worthey (1994) and Worthey & Ottaviani (1997) used to interpret age and metallicity tracks.[^raw]
- **Lick/IDS Spectral System** (`entities/lick-ids`, candidate) — Standard absorption-line index system to which the Coma spectra are convolved and velocity-dispersion corrected.[^raw]

## Entities Mentioned
- **Coma Cluster** (`entities/coma-cluster`, candidate) — Rich local galaxy cluster ($v \sim 6800\text{ km s}^{-1}$, $(m-M)=34.2$) hosting the 101-galaxy sample.[^raw]
- **Fornax Cluster** (`entities/fornax-cluster`, candidate) — Comparison local cluster from Kuntschner & Davies (1998) showing similar old ellipticals, young low-luminosity S0s, and $\mathrm{C}_24668$ overabundance.[^raw]
- **KPNO 4m Telescope** (`entities/kpno-4m`, candidate) — Telescope used with HYDRA for the C93 spectroscopy and morphological classification.[^raw]
- **Palomar Sky Survey** (`entities/palomar-sky-survey`, candidate) — Photographic plates used alongside KPNO 4m imaging for morphological selection in C93.[^raw]

## Concepts Covered
- **Colour-Magnitude Relation** (`concepts/colour-magnitude-relation`, candidate) — Tight $(V, U-V)$ sequence in Coma ($\sigma = 0.07\text{ mag}$), shown to be driven primarily by a luminosity--metallicity correlation.[^raw]
- **Age-Metallicity Degeneracy** (`concepts/age-metallicity-degeneracy`, candidate) — Broad-band colour degeneracy ($\Delta\log t \sim \frac{3}{2}\Delta\mathrm{[Fe/H]}$) broken using Balmer ($\mathrm{H}\gamma_A$, $\mathrm{H}\delta_A$) and metal ($\mathrm{C}_24668$, $\mathrm{Fe}4383$) line indices.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Truncation of star formation, post-starburst signatures, and downsizing of star-formation activity toward lower-luminosity S0 and late-type galaxies.[^raw]
- [Morphology-Density Relation](../concepts/morphology-density-relation.md) — Contrasting age distributions across morphological types (uniformly old ellipticals vs. age-spreading S0 and late-type systems) and cluster vs. field environments.[^raw]
- **Post-Starburst Galaxies** (`concepts/post-starburst-galaxies`, candidate) — Blue CMR outliers with $>3\sigma$ enhanced Balmer absorption indicative of recent ($\sim 1\text{ Gyr}$) star-formation bursts.[^raw]

## Limitations & Caveats
- **Aperture mismatch:** Spectroscopy used $2\text{ arcsec}$ HYDRA fibres whereas photometry used $8.8\text{ arcsec}$ apertures (smaller apertures were precluded by seeing variations), which could sample slightly different stellar population mixes if star formation is centrally concentrated.[^raw]
- **Lick/IDS calibration & Poisson errors:** C93 lacked Lick/IDS standard stars, requiring an indirect resolution transformation from Kuntschner (1998), and quoted index errors reflect photon noise only without fibre-to-fibre response scatter or systematic transformation uncertainties.[^raw]
- **Velocity-dispersion proxy & bright-end cut:** Galaxies brighter than $B=14.3$ were excluded due to high velocity dispersions, and galaxies lacking direct $\sigma$ measurements from Lucey et al. (1997) relied on a Faber--Jackson calibration.[^raw]
- **Non-solar abundance ratios:** Worthey (1994) SSP models assume solar abundance ratios and fail to match $\mathrm{C}_24668 > 6\,\text{\AA}$ observations relative to $\mathrm{Fe}4383$, potentially inducing an artificial young-age trend in bright galaxies.[^raw]
- **Luminosity-weighted SSP interpretation:** Indices measure luminosity-weighted averages across composite stellar populations, so a small mass fraction of young stars can strongly bias inferred SSP ages downward.[^raw]

## Key Figures
- `CM.eps` — The $8.8\text{ arcsec}$ aperture $(V, U-V)$ colour--magnitude relation for the 101 Coma galaxies, coded by morphological type and $1\sigma$/$2\sigma$ blueward CMR offset.[^raw]
- `C_Fe.eps` — $\mathrm{C}_24668$ vs. $\mathrm{Fe}4383$ metal-line index diagram with Worthey (1994) SSP grids, illustrating $\mathrm{C}_24668$ overabundance above $6\,\text{\AA}$.[^raw]
- `C_H.eps` — $(\mathrm{C}_24668, \mathrm{H}\gamma_A + \mathrm{H}\delta_A)$ age--metallicity diagnostic plane with Worthey (1994) and Worthey & Ottaviani (1997) SSP model grids.[^raw]
- `Fe_H.eps` — $(\mathrm{Fe}4383, \mathrm{H}\gamma_A + \mathrm{H}\delta_A)$ age--metallicity diagnostic plane showing blue CMR outliers at younger luminosity-weighted ages.[^raw]
- `corr.eps` — Index--magnitude relations (IMRs) for $\mathrm{C}_24668$, $\mathrm{Fe}4383$, and $\mathrm{H}\gamma_A + \mathrm{H}\delta_A$ against $m_V$ with biweight and least-squares fits.[^raw]
- `deltas.eps` — Correlations between CMR colour residuals $\Delta(U-V)$ and IMR residuals $\Delta(\mathrm{C}_24668)$, $\Delta(\mathrm{Fe}4383)$, and $\Delta(\mathrm{H}\gamma_A + \mathrm{H}\delta_A)$ compared to SSP age and metallicity vectors.[^raw]

[^raw]: Terlevich, A. I. (1999). "Colour-magnitude relations and spectral line strengths in the Coma cluster." 1999MNRAS.310..445T.
