---
type: Source
title: "A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4"
description: "Quantifies statistical and systematic uncertainties in abundance-matching determinations of the galaxy stellar mass-halo mass relation across 0 < z < 4."
tags: ["galaxy-evolution", "abundance-matching", "halo-mass-function", "stellar-mass-function"]
aliases: ["2010ApJ...717..379B", "1001.0015"]
bibcode: "2010ApJ...717..379B"
arxiv: "1001.0015"
doi: "10.1088/0004-637X/717/1/379"
year: 2010
first_author: "Behroozi, Peter S."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T16:59:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010ApJ...717..379B"
sources:
  - id: "raw"
    resource: "../../raw/2010ApJ...717..379B"
    title: "A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4"
    author: "human:behroozi"
    last_modified: "2010-01-01T00:00:00Z"
---

# Behroozi (2010): A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4

## Summary
Behroozi, Conroy, and Wechsler (2010) perform a systematic analysis of the uncertainties affecting the stellar mass--halo mass (SM--HM) relation for central galaxies derived via the abundance matching technique over $0 < z < 4$[^raw]. Abundance matching assigns galaxies to dark matter halos and subhalos monotonically by matching observed galaxy stellar mass functions (GSMFs) to theoretical halo mass functions, using only six independent parameters (five for the empirical SM--HM relation and one for scatter)[^raw]. The authors propagate three classes of error: uncertainties in the observed GSMF (stellar mass estimation systematics, statistical errors, sample variance, and photometric redshift errors), uncertainties in the halo mass function (cosmological parameters, baryon condensation, and substructure), and uncertainties in the galaxy--halo assignment itself (primarily intrinsic scatter)[^raw].

At $z < 1$, the shape and evolution of the SM--HM relation are well constrained, with the dominant error budget arising from systematic assumptions in converting galaxy luminosities into stellar masses ($\sim 0.25\text{ dex}$ in normalization)[^raw]. However, failing to account for scatter ($\approx 0.16\text{ dex}$ at high masses) introduces an Eddington-like bias of comparable magnitude ($0.17\text{--}0.25\text{ dex}$) at the massive end ($M_h > 10^{14.5}\,M_\odot$)[^raw]. Integrated star formation efficiency peaks at $10\text{--}20\%$ of available baryons across $0 \le z \le 4$, while at $z > 2$ statistical uncertainties and lack of data below $M^\ast$ leave the shape of the relation poorly constrained[^raw].

## Key Claims & Measurements
- **Fiducial Cosmology & Stellar Mass Assumptions:** Main results assume a Chabrier (2003) IMF, Bruzual & Charlot (2003) SPS models, Blanton & Roweis (2007) age/dust models, and a WMAP5+SN+BAO concordance $\Lambda$CDM cosmology ($\Omega_M = 0.27$, $\Omega_\Lambda = 1 - \Omega_M$, $h = 0.7$, $\sigma_8 = 0.8$, $n_s = 0.96$)[^raw].
- **Peak Star Formation Efficiency:** Integrated star formation at a given halo mass peaks at $10\text{--}20\%$ of available baryons for all redshifts $0 \le z \le 4$ ($20\%$ at $z=0$, implying $30\text{--}40\%$ of baryons converted into stars over the lifetime of a $10^{12}\,M_\odot$ halo)[^raw].
- **Peak Halo Mass Evolution:** At $z=0$, peak efficiency occurs at a halo mass of $7 \times 10^{11}\,M_\odot$, increasing by a factor of $5$ out to $z=4$[^raw].
- **Low- and High-Mass Slopes ($z=0$):** Stellar mass scales steeply at low halo masses as $M_\ast \sim M_h^{2.3}$ and shallowly at high halo masses (around $10^{14}\,M_\odot$) as $M_\ast \sim M_h^{0.29}$, with the high-mass slope decreasing further with increasing halo mass[^raw].
- **Evolution Since $z \sim 1$:** For halos with $M_h < 10^{12}\,M_\odot$, typical stellar mass has increased by $0.3\text{--}0.45\text{ dex}$ since $z \sim 1$; for $M_h > 10^{13}\,M_\odot$, best-fit results indicate more growth in halo mass than stellar mass, consistent with no evolution in stellar mass fraction[^raw].
- **Stellar Mass Systematics ($z < 1$):** Assumptions in stellar mass estimation (IMF, SPS model, SFH parameterization, dust attenuation) produce $\sim 0.25\text{ dex}$ uncertainty in the normalization of the SM--HM relation[^raw].
  - Comparing Maraston (2005) to Bruzual & Charlot (2003) SPS models yields $0.1\text{ dex}$ differences; Charlot & Bruzual (2007) TP-AGB differences range from $0.05\text{ dex}$ ($10^{11}\,M_\odot$) to $0.3\text{ dex}$ ($10^{9.5}\,M_\odot$), and TP-AGB luminosity uncertainties can shift masses by $\pm 0.2\text{ dex}$[^raw].
  - Single-population exponential SFHs ($e^{-t/\tau}$) underpredict stellar masses by $0.18\text{ dex}$ relative to double-population models, and chaotic SFHs at $z \sim 4\text{--}5$ yield $\sim \pm 50\%$ biases[^raw].
  - Dust attenuation law choices (e.g., Calzetti vs. Charlot & Fall 2000 or SMC/LMC) introduce $\sim 0.10\text{ dex}$ offsets; comparing Calzetti to `kcorrect` yields a $0.02\text{ dex}$ median offset and a compressed dynamic range ($0.92\text{ dex}$ per $1.0\text{ dex}$ separation)[^raw].
- **Scatter & Eddington Bias:** Intrinsic plus measurement scatter between stellar mass and halo mass is $\approx 0.16\text{ dex}$ at high masses; neglecting scatter overpredicts average central stellar masses by $0.17\text{--}0.25\text{ dex}$ for halos above $10^{14.5}\,M_\odot$[^raw].
- **Subdominant Uncertainties:** Cosmological parameter uncertainties are subdominant to stellar mass systematics overall, though larger than other statistical errors for $M_h \lesssim 10^{12}\,M_\odot$ at $z < 0.2$; satellite treatment assumptions are subdominant for the mean central SM--HM relation[^raw].

## Key Equations & Formalism
- Asymptotic power-law scalings of the $z=0$ stellar mass--halo mass relation at low and high halo masses:
  $$M_\ast \sim M_h^{2.3} \quad (\text{low } M_h), \qquad M_\ast \sim M_h^{0.29} \quad (M_h \sim 10^{14}\,M_\odot)$$
  where $M_\ast$ is central galaxy stellar mass and $M_h$ is host halo mass[^raw].
- Stellar initial mass function (IMF) and stellar mass-to-light scaling governing IMF sensitivity:
  $$\xi \propto M^{-2.3}, \qquad \frac{\mathrm{d}\ln L}{\mathrm{d}\ln M} \sim 3.5$$
  where $\xi$ is the Salpeter (1955) IMF number density per unit stellar mass $M$, and $L$ is stellar luminosity, illustrating why low-mass stars ($M \lesssim 0.5\,M_\odot$) dominate total mass while massive stars dominate light[^raw].
- Standard single-component star formation history (SFH) parameterization compared against two-component SFHs:
  $$\mathrm{SFR} \propto e^{-t/\tau}$$
  where $\tau$ is the exponential decay timescale[^raw].
- Fiducial WMAP5+SN+BAO concordance $\Lambda$CDM cosmological parameter set:
  $$\Omega_M = 0.27, \qquad \Omega_\Lambda = 1 - \Omega_M, \qquad h = 0.7, \qquad \sigma_8 = 0.8, \qquad n_s = 0.96$$
  used for the baseline halo mass function and abundance matching results[^raw].

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_\ast$ | Galaxy stellar mass | $M_\odot$ (Chabrier IMF, BC03 SPS) |
| $M_h$ | Dark matter halo mass | $M_\odot$ |
| $M_{\mathrm{vir}}$ | Halo virial mass | $M_\odot$ |
| $z$ | Redshift | dimensionless ($0 < z < 4$) |
| $\Omega_M, \Omega_\Lambda$ | Present-day matter and dark energy density parameters | dimensionless ($0.27$, $1 - \Omega_M$) |
| $h$ | Dimensionless Hubble parameter | $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ ($0.7$) |
| $\sigma_8$ | Linear matter power spectrum rms amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless ($0.8$) |
| $n_s$ | Primordial scalar spectral index | dimensionless ($0.96$) |
| $\sigma(z)$ | Redshift scaling of photometric stellar mass errors | dex |
| $\mu, \kappa$ | Systematic stellar mass normalization offset and slope/evolution parameters | dex |
| $\xi$ | Stellar IMF ($\mathrm{d}N/\mathrm{d}M$) or luminosity-halo mass scatter | $\mathrm{d}N/\mathrm{d}M$ or dex |
| $P(N|M_h)$ | Halo occupation distribution for $N$ galaxies in a halo of mass $M_h$ | dimensionless |
| $\phi(L, M_h)$ | Conditional luminosity function at luminosity $L$ and halo mass $M_h$ | $\mathrm{Mpc^{-3}\,mag^{-1}}$ |

## Data, Mocks & Tools Used
- [SDSS](../entities/sdss.md) — discussed as a low-redshift spectroscopic/photometric benchmark, noting that SDSS fiber spectra sample on average $1/3$ of total galaxy flux at $z=0.1$ and motivating photometric-based stellar masses[^raw].
- [WMAP](../entities/wmap.md) — WMAP5+SN+BAO cosmological parameter set adopted as the fiducial $\Lambda$CDM model[^raw].
- **LasDamas** (`entities/lasdamas`, candidate) — N-body simulation halo catalogs used to estimate sample variance errors[^raw].
- **ART (L80G)** (`entities/art-l80g`, candidate) — N-body simulation run by Anatoly Klypin used in the halo analysis[^raw].
- **kcorrect** (`entities/kcorrect`, candidate) — Blanton & Roweis (2007) SED-fitting package used for baseline age/dust modeling and compared against Calzetti dust attenuation[^raw].

## Entities Mentioned
- [SDSS](../entities/sdss.md) — Sloan Digital Sky Survey; referenced for low-redshift volume and spectroscopic aperture bias[^raw].
- [WMAP](../entities/wmap.md) — Wilkinson Microwave Anisotropy Probe; WMAP5+SN+BAO concordance cosmology[^raw].
- **LasDamas** (`entities/lasdamas`, candidate) — Large Suite of Dark Matter Simulations; halo catalogs for sample variance[^raw].
- **ART (L80G)** (`entities/art-l80g`, candidate) — Adaptive Refinement Tree N-body simulation[^raw].
- **kcorrect** (`entities/kcorrect`, candidate) — photometric template-fitting code for stellar mass and dust estimation[^raw].

## Concepts Covered
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — primary observational input to abundance matching; analyzed for IMF, SPS, SFH, dust, Eddington bias, sample variance, and photo-$z$ errors[^raw].
- [Halo Mass Function](../concepts/halo-mass-function.md) — theoretical dark matter halo and subhalo abundance input, including cosmological and substructure uncertainties[^raw].
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — contrasted with abundance matching (45 parameters in Zheng et al. 2007 vs. 6 independent parameters in abundance matching)[^raw].
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — photo-$z$ scatter blurs GSMFs across redshift bins and artificially inflates faint-end slopes due to volume-limited lightcone effects[^raw].
- **Abundance Matching** (`concepts/abundance-matching`, candidate) — monotonic mapping (with scatter) of central and satellite galaxies to dark matter halos and subhalos[^raw].

## Limitations & Caveats
- Systematic uncertainties in converting luminosities to stellar masses ($\sim 0.25\text{ dex}$) dominate the SM--HM error budget at $z < 1$, and any redshift-dependent evolution in these systematics would broaden evolutionary uncertainties[^raw].
- At $z > 2$, statistical uncertainties and sample variance equal systematic uncertainties, leaving the shape of the SM--HM relation fairly unconstrained due to insufficient GSMF data below $M^\ast$[^raw].
- Abundance matching relies on a monotonic mean relation and assumes every halo and subhalo above a mass threshold hosts one galaxy; matching small-scale clustering of satellite galaxies may require more complex satellite prescriptions[^raw].
- High-redshift ($1 < z < 4$) constraints suffer from unresolved discrepancies between cosmic star formation rate density and integrated stellar mass functions[^raw].

## Key Figures
- `figure_13a.eps` — Evolution of derived stellar mass fractions for central galaxies from $z=4$ to $z=0$ over mass ranges with constraining data, showing combined systematic and statistical error bars for three redshift bins and illustrating increasing uncertainty at high redshift due to lack of data beyond the GSMF knee[^raw].
- `figure_1a.eps`, `figure_1b.eps`, `figure_1c.eps`, `figure_2a.eps`, `figure_3a.eps`, `figure_3b.eps`, `figure_4a.eps`, `figure_4b.eps`, `figure_5a.eps`, `figure_5b.eps`, `figure_6a.eps`, `figure_10a.eps`, `figure_11a.eps`, `figure_12a.eps` — additional figures present in the raw directory corresponding to intermediate methodology and results sections[^raw].

[^raw]: Behroozi, Peter S. (2010). "A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4." 2010ApJ...717..379B.
