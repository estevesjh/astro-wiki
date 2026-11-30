---
type: Source
title: "Revisiting the cosmic cooling crisis"
description: "Reviews observational constraints on global and cluster cold baryon fractions and demonstrates that cosmological hydrodynamical simulations without effective sub-grid feedback overcool gas in a resolution-dependent manner."
tags: ["galaxy-formation", "baryonic-feedback", "cosmological-simulations"]
aliases: ["2001MNRAS.326.1228B", "astro-ph/0104041"]
bibcode: "2001MNRAS.326.1228B"
arxiv: "astro-ph/0104041"
doi: "10.48550/arXiv.astro-ph/0104041"
year: 2001
first_author: "Balogh, Michael L."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:50:04Z }
resource: "https://ui.adsabs.harvard.edu/abs/2001MNRAS.326.1228B"
sources:
  - id: "raw"
    resource: "../../raw/2001MNRAS.326.1228B"
    title: "Revisiting the cosmic cooling crisis"
    author: "human:balogh"
    last_modified: "2001-01-01T00:00:00Z"
---

# Balogh (2001): Revisiting the cosmic cooling crisis

## Summary
Because radiative gas cooling is unstable—cooling increases gas density, which in turn accelerates the cooling rate—hierarchical cold dark matter (CDM) models predict that almost all baryons should cool into galaxies by the present day unless reheating or feedback mechanisms intervene.[^raw] Using $K$-band luminosity function measurements combined with Big Bang nucleosynthesis deuterium constraints, this paper establishes that only $\sim 5\%$ of cosmic baryons are currently in a cold phase (stars plus neutral and molecular gas), while the remaining baryons reside in a warm or hot phase that is directly observable in X-rays within galaxy clusters.[^raw]

Examining cluster and group samples with X-ray measurements extending to at least $25\%$ of the virial radius, the paper finds no convincing evidence that the cold baryon fraction $f_{\rm c,cluster}$ is significantly higher in clusters than globally, nor any strong trend with X-ray temperature—contrary to earlier claims that may have been biased by limited X-ray radial coverage.[^raw] In contrast, hydrodynamical simulations that include radiative cooling without an effective feedback prescription consistently overcool $\sim 30\%$–$40\%$ of the gas, with the cooled fraction rising as mass resolution improves.[^raw] Resolving this "cosmic cooling crisis" requires physically motivated, sub-grid feedback models that regulate cooling gradually across halo mass and redshift rather than relying on an unphysically high numerical resolution threshold.[^raw]

## Key Claims & Measurements
- **Global stellar mass density:** From the $K$-band luminosity function of $>17{,}000$ galaxies in 2dF and 2MASS, $\Omega_{\rm stars} = 0.0014h^{-1}$ for a Kennicutt IMF (mean $M/L_K = 0.73$) and $\Omega_{\rm stars} = 0.0026h^{-1}$ for a Salpeter IMF (mean $M/L_K = 1.32$); dynamical measurements of early-type galaxies favour $M/L_K \lesssim 1.1h$ as an upper limit, supporting the Kennicutt IMF value.[^raw]
- **Neutral and molecular gas contribution:** HIPASS measurements give $\Omega_{\rm atomic} \approx 0.000188h^{-1}$, and adopting $\rho_{H_2}/\rho_{HI} = 0.81$ implies neutral and molecular gas add $\sim 10\%$ to the stellar mass, yielding $\Omega_{\rm cold} = 1.1\Omega_{\rm stars}$.[^raw]
- **Global cold baryon fraction:** Combining $\Omega_{\rm cold}$ with the deuterium-derived baryon density $\Omega_b = 0.019h^{-2}$ gives $f_{\rm c,global} = \Omega_{\rm cold}/\Omega_b \approx 0.073h$, or only $\sim 5\%$ for $h \approx 0.7$ (compared to the wider optical $B$-band range $0.062 < f_{\rm c,global} < 0.167$).[^raw] Adopting the higher $\Omega_b = 0.039h^{-2}$ indicated by combined BOOMERANG and MAXIMA CMB data would reduce $f_{\rm c,global}$ by a factor of two.[^raw]
- **Cluster baryon budget:** Observed baryons in rich clusters (stars, cold gas, and hot plasma) yield $\Omega_b/\Omega_\circ = 0.112 \pm 0.05$ ($h=0.7$), or $\Omega_b = 0.034 \pm 0.019$ for $\Omega_\circ = 0.3 \pm 0.1$, consistent with nucleosynthesis determinations.[^raw]
- **No strong halo-mass trend in clusters:** Using the Roussel et al. (2000) compilation (requiring X-ray data to $\ge 25\%$ of the virial radius) and 15 CNOC clusters with $M/L_B = 4.5 \pm 1$, $f_{\rm c,cluster}$ shows at most a weak temperature trend when computed from $M_{\rm hot}$ and virtually no trend—with substantially reduced scatter—when normalized to total dynamical mass $M_{\rm total}$ and nucleosynthesis $\Omega_b$.[^raw]
- **Overcooling in simulations:** Simulations with radiative cooling but no effective feedback (e.g., Katz & White 1993; Lewis et al. 2000; Dav\'e et al. 2000) cool $\sim 30\%$–$40\%$ of the baryons, whereas tuning mass resolution to cool $\sim 15\%$ (Pearce et al. 1999, 2000) or matching the observed $\sim 5\%$ fraction requires an unphysically high resolution limit of $M_{\rm th} \sim 10^{11}\ M_\odot$ or larger, suppressing small-galaxy formation.[^raw]
- **Characteristic cooling mass:** In standard CDM ($\sigma_8 = 0.8$, $\Gamma = \Omega_\circ h = 0.5$) with one-third solar metallicity line cooling, the efficient cooling mass threshold is $M_{\rm cool} \sim 10^{12}\ M_\odot$, nearly independent of redshift for $z < 10$.[^raw]

## Key Equations & Formalism
- **Global cold baryon density and fraction:**
  $$\Omega_{\rm cold} = 1.1\Omega_{\rm stars}, \qquad f_{\rm c,global} = \frac{\Omega_{\rm cold}}{\Omega_b} \approx 0.073h$$
  where $\Omega_{\rm stars}$ is the stellar mass density from the $K$-band luminosity function, the $1.1$ factor accounts for neutral and molecular gas, and $\Omega_b$ is the cosmic baryon density from deuterium abundances.[^raw]
- **Cluster cold baryon fraction (gas-plus-galaxy normalization):**
  $$f_{\rm c,cluster} = \frac{M_{\rm cold}}{M_{\rm cold} + M_{\rm hot}}$$
  where $M_{\rm cold}$ ($\propto h^{-1}$) is the cold baryon mass and $M_{\rm hot}$ ($\propto h^{-1.5}$) is the X-ray-emitting hot plasma mass extrapolated to the virial radius, giving $f_{\rm cool} \propto h^{0.5}$ when $M_{\rm hot} \gg M_{\rm cold}$.[^raw]
- **Cluster cold baryon fraction (dynamical-mass normalization):**
  $$f_{\rm c,cluster} = \frac{M_{\rm cold}}{M_{\rm total}} \frac{\Omega_\circ}{\Omega_b}$$
  where $M_{\rm total}$ is the total dynamical mass of the cluster, $\Omega_\circ$ is the matter density parameter, and $\Omega_b$ is the nucleosynthesis baryon density, avoiding uncertainties in $M_{\rm hot}$ and scaling as $f_{\rm c,cluster} \propto \Omega_\circ h$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $H_\circ$ | Hubble constant | $100h\ \mathrm{km\ s^{-1}\ Mpc^{-1}}$ |
| $h$ | Dimensionless Hubble parameter | $H_\circ / (100\ \mathrm{km\ s^{-1}\ Mpc^{-1}})$ |
| $\Omega_\circ$ | Present-day total matter density parameter | dimensionless (relative to critical density) |
| $\Lambda$ | Cosmological constant density parameter | dimensionless |
| $\Omega_b$ | Cosmic baryon density parameter | dimensionless (relative to critical density) |
| $\Omega_{\rm stars}$ | Cosmic mass density of baryons in stars | dimensionless (relative to critical density) |
| $\Omega_{\rm cold}$ | Cosmic mass density of cooled baryons (stars + cold gas) | dimensionless |
| $f_{\rm c,global}$ | Global fraction of baryons in the cold phase | dimensionless ($\Omega_{\rm cold}/\Omega_b$) |
| $f_{\rm c,cluster}$ | Cluster fraction of baryons in the cold phase | dimensionless |
| $M_{\rm cold}$ | Cold baryon mass in a cluster | $M_\odot$ (scales as $h^{-1}$) |
| $M_{\rm hot}$ | Hot X-ray plasma mass in a cluster | $M_\odot$ (scales as $h^{-1.5}$) |
| $M_{\rm total}$ | Total dynamical mass of a cluster | $M_\odot$ |
| $M_{\rm cool}$ | Efficient cooling mass threshold within a Hubble time at redshift $z$ | $M_\odot$ ($\sim 10^{12}\ M_\odot$) |
| $M_{\rm th}$ | Numerical resolution mass threshold below which cooling cannot occur | $M_\odot$ |

## Data, Mocks & Tools Used
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Provided $>17{,}000$ galaxy redshifts paired with 2MASS photometry to measure the $K$-band luminosity and stellar mass function (Cole et al. 2000).[^raw]
- [2MASS](../entities/2mass.md) — Provided $K$-band magnitudes for the local galaxy stellar mass function and $\Omega_{\rm stars}$ determination.[^raw]
- **HIPASS** (`entities/hipass`, candidate) — Provided the neutral atomic hydrogen density $\Omega_{\rm atomic} \approx 0.000188h^{-1}$.[^raw]
- **CNOC** (`entities/cnoc`, candidate) — Provided 15 rich clusters with reliable velocity dispersions and X-ray data (Carlberg et al. 1996; Lewis et al. 1999).[^raw]
- **BOOMERANG & MAXIMA** (`entities/boomerang-maxima`, candidate) — Referenced for CMB constraints indicating a higher $\Omega_b = 0.039h^{-2}$ (Jaffe et al. 2000).[^raw]
- **SPH & Eulerian grid cosmological simulations** — Reviewed cooling fractions from Katz & White (1993), Pearce et al. (1999, 2000), Lewis et al. (2000), Dav\'e et al. (2000), Kay (2000), and Cen & Ostriker (1999).[^raw]

## Entities Mentioned
- [2dF Galaxy Redshift Survey](../entities/2df.md) — Redshift survey used in the $K$-band stellar mass function constraint.[^raw]
- [2MASS](../entities/2mass.md) — Near-infrared survey providing $K$-band galaxy magnitudes.[^raw]
- **HIPASS** (`entities/hipass`, candidate) — HI survey constraining $\Omega_{\rm atomic}$.[^raw]
- **CNOC** (`entities/cnoc`, candidate) — Optical cluster survey providing dynamical masses for 15 rich clusters.[^raw]
- **MACHO** (`entities/macho`, candidate) — Microlensing project whose reanalysis ruled out a large halo population of dark compact objects.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Central physical mechanism required (via supernovae, AGN, UV background, or entropy thresholds) to prevent excessive gas cooling in simulations.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Local $K$-band luminosity and stellar mass function used to anchor $\Omega_{\rm stars}$ and $f_{\rm c,global}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Press-Schechter and numerical halo mass functions used to track collapsed mass fractions and resolution-dependent cooling.[^raw]
- **Cooling Catastrophe** (`concepts/cooling-catastrophe`, candidate) — Runaway radiative cooling of baryons in hierarchical CDM haloes at high redshift ($z \gtrsim 1$) when $M < M_{\rm cool}$.[^raw]

## Limitations & Caveats
- **IMF and $M/L$ uncertainties:** The global $\Omega_{\rm stars}$ estimate depends on the assumed IMF (differing by nearly a factor of two between Kennicutt and Salpeter), while cluster stellar masses rely on optical $M/L_B = 4.5 \pm 1$ rather than $K$-band data; assuming a pure elliptical population increases cluster stellar mass estimates by $\sim 45\%$.[^raw]
- **Low-temperature group X-ray extrapolation:** Even in the Roussel et al. (2000) compilation, groups with $kT < 5\ \mathrm{keV}$ do not have X-ray emission detected beyond half the virial radius, leaving $M_{\rm hot}$ extrapolations and $f_{\rm c,cluster}$ susceptible to radial-extent bias and large uncertainties.[^raw]
- **Unobserved warm gas and cosmology dependence:** Equation (1) overestimates $f_{\rm c,cluster}$ if an unobserved warm baryon component exists outside the X-ray-emitting phase, whereas Equation (2) depends on $\Omega_\circ$ (a lower $\Omega_\circ \approx 0.2$ would bring cluster and global fractions into closer concordance).[^raw]
- **Sub-grid physics intractability:** Current SPH thermal feedback rapidly re-radiates in dense gas, kinetic feedback may rely on unresolved shocks, and fixed-grid semi-analytic sub-grid schemes (e.g., $\sim 100h^{-1}\ \mathrm{kpc}$ cells) lack galaxy-scale resolution and resolution robustness.[^raw]

## Key Figures
- None extracted in raw directory.

[^raw]: Balogh, Michael L. (2001). "Revisiting the cosmic cooling crisis." 2001MNRAS.326.1228B.
