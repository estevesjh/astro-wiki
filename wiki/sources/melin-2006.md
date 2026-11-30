---
type: Source
title: "Catalog extraction in SZ cluster surveys: a matched filter approach"
description: "Presents a fast matched multifrequency filter algorithm for Sunyaev-Zel'dovich cluster catalog extraction and quantifies completeness, contamination, and photometric recovery for AMI-, SPT-, and Planck-like surveys."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "matched-filter"]
aliases: ["2006A&A...459..341M", "astro-ph/0602424"]
bibcode: "2006A&A...459..341M"
arxiv: "astro-ph/0602424"
doi: "10.48550/arXiv.astro-ph/0602424"
year: 2006
first_author: "Melin, J.-B."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:51:30Z }
resource: "https://ui.adsabs.harvard.edu/abs/2006A&A...459..341M"
sources:
  - id: "raw"
    resource: "../../raw/2006A&A...459..341M"
    title: "Catalog extraction in SZ cluster surveys: a matched filter approach"
    author: "human:melin"
    last_modified: "2006-01-01T00:00:00Z"
---

# Melin (2006): Catalog extraction in SZ cluster surveys: a matched filter approach

## Summary
This paper presents a fast catalog extraction method based on matched multifrequency filters for Sunyaev-Zel'dovich (SZ) galaxy cluster surveys and evaluates its selection function using Monte Carlo simulations.[^raw] The algorithm extends earlier single-cluster matched filter approaches by iteratively identifying and removing candidates one by one from filtered maps to account for source blending, enabling rapid simulation of large ensembles of survey realizations.[^raw]

The method is tested on three representative SZ survey configurations: a high-resolution single-frequency radio interferometer survey modeled on AMI, a high-resolution ground-based multiband bolometric survey modeled on SPT, and the space-based all-sky Planck survey.[^raw] The authors evaluate catalog completeness, contamination rate, and photometric flux recovery first in an idealized regime with a spherical $\beta$-profile ($\beta = 2/3$) matching the filter template, and then investigate the impacts of non-trivial cluster morphology from N-body simulations and radio/infrared point-source confusion.[^raw]

A central finding is that SZ surveys—particularly high-resolution ground-based surveys—are not purely flux-limited and lose completeness significantly above their point-source detection thresholds.[^raw] Furthermore, observational photometric scatter dominates over the intrinsic scatter in the $Y$–$M$ scaling relation predicted by hydrodynamical simulations, and single-frequency surveys suffer severe photometric degradation due to confusion with primary cosmic microwave background (CMB) anisotropies unless external follow-up (e.g., X-ray or a second radio frequency) constrains cluster core radii.[^raw]

## Key Claims & Measurements
- **Catalog contamination:** At a detection threshold of $\mathrm{S/N} = 5$, overall catalog contamination remains below $5\%$, rising to between $20\%$ and $30\%$ at $\mathrm{S/N} > 3$, and is always larger than expected from pure instrumental noise due to astrophysical confusion.[^raw]
- **Non-flux-limited selection:** High-resolution ground-based surveys (AMI, SPT) have filter noise $\sigma_Y$ that rises significantly with cluster core radius $\theta_c$, causing integrated counts to roll off well before the point-source flux limit; changing the template slope from $\beta = 2/3$ to $\beta = 0.6$ increases the SPT filter noise curve by $2.5\%$ to $13\%$ depending on $\theta_c$.[^raw]
- **Photometric dispersion in multiband surveys:** At $\mathrm{S/N} = 5$, the recovered SZ flux in multiband surveys is slightly biased due to the flux cut, with a log-flux dispersion of $\sigma_{\log y_0} = 0.17$ for SPT and $\sigma_{\log y_0} = 0.13$ for Planck—both larger than the intrinsic $Y$–$M$ scatter predicted by hydrodynamical simulations.[^raw]
- **Single-frequency photometric breakdown:** In the AMI-like single-frequency survey (1.5 arcmin beam, $8\,\mu\mathrm{K}$ instrumental noise per beam), primary CMB confusion prevents accurate core-radius determination, yielding a bimodal distribution of recovered SZ flux; external measurement of $\theta_c$ (e.g., via X-ray follow-up) or follow-up at a second frequency (e.g., $90\,\mathrm{GHz}$) restores photometric precision comparable to multiband surveys.[^raw]
- **Cluster morphology impact:** Using N-body simulations (with gas assumed to follow dark matter), non-spherical morphology and substructure have little effect on completeness, modestly increase contamination from residual unmodeled flux, and systematically bias recovered SZ flux low when the true profile is more centrally peaked than the $\beta = 2/3$ filter template, while adding little extra scatter.[^raw]
- **Point-source confusion:** Extragalactic IR point sources only slightly reduce completeness and barely affect contamination or photometry in multiband surveys (SPT and Planck); conversely, radio point-source confusion substantially reduces completeness in the AMI-like single-frequency survey even after subtracting sources brighter than $100\,\mu\mathrm{Jy}$ at $15\,\mathrm{GHz}$, though faint radio counts remain highly uncertain.[^raw]

## Key Equations & Formalism
- **Thermal SZ surface brightness profile:**
  $$\Delta i_\nu(\vec{x}) = y(\vec{x})\, j_\nu$$
  where $y(\vec{x})$ is the Compton $y$ parameter at 2D sky position $\vec{x}$ and $j_\nu$ is the universal non-relativistic thermal SZ spectral function at observing frequency $\nu$.[^raw]
- **Projected spherical $\beta$-profile spatial template:**
  $$y(\vec{x}) = y_0 \left(1 + \frac{|\vec{x}|^2}{\theta_c^2}\right)^{-(3\beta-1)/2}$$
  with central Compton parameter $y_0$, core radius $\theta_c$, fiducial slope $\beta = 2/3$, and truncation at $10\theta_c$.[^raw]
- **Multifrequency sky map data model:**
  $$\vec{M}(\vec{x}) = y_0 \vec{j}_\nu T_{\theta_c}(\vec{x} - \vec{x}_{\rm o}) + \vec{N}(\vec{x})$$
  where $\vec{M}(\vec{x})$ is the column vector of maps across $N$ frequencies, $T_{\theta_c}(\vec{x}) = \langle y(\vec{x})/y_0 \rangle_C$ is the normalized spatial template centered at $\vec{x}_{\rm o}$, and $\vec{N}(\vec{x})$ combines instrumental noise and non-SZ astrophysical foregrounds.[^raw]
- **Matched multifrequency filter and minimum-variance estimator:**
  $$\hat{y}_0 = \int d^2x\; \vec{\Psi}_{\theta_c}^t(\vec{x} - \vec{x}_{\rm o}) \cdot \vec{M}(\vec{x}), \qquad \vec{\Psi}_{\theta_c}(\vec{k}) = \sigma_{\theta_c}^2 \vec{P}^{-1}(\vec{k}) \cdot \vec{F}_{\theta_c}(\vec{k})$$
  where $\vec{F}_{\theta_c}(\vec{k}) \equiv \vec{j}_\nu T_{\theta_c}(\vec{k})$ and $\vec{P}(\vec{k})$ is the frequency-space noise power spectrum matrix $P_{ij} = P_i^{\rm noise}\delta_{ij} + B_i(\vec{k})B_j^*(\vec{k}) P_{ij}^{\rm sky}$ with beam $B_i(\vec{k})$.[^raw]
- **Filter noise variance:**
  $$\sigma_{\theta_c} \equiv \left[\int d^2k\; \vec{F}_{\theta_c}^t(\vec{k}) \cdot \vec{P}^{-1}(\vec{k}) \cdot \vec{F}_{\theta_c}(\vec{k})\right]^{-1/2}$$
  defining the detection signal-to-noise ratio $q = \hat{y}_0 / \sigma_{\theta_c}$ and equivalent integrated-flux noise $\sigma_Y \equiv \sigma_{\theta_c} \int T_{\theta_c}(\vec{x})\,d\vec{x}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Delta i_\nu(\vec{x})$ | Thermal SZ brightness relative to mean CMB | surface brightness |
| $y(\vec{x})$ | Compton $y$ parameter at sky position $\vec{x}$ | dimensionless |
| $y_0$ | Central Compton $y$ parameter of a cluster | dimensionless |
| $\hat{y}_0$ | Matched-filter estimate of central Compton $y$ | dimensionless |
| $j_\nu$ | Thermal SZ spectral function at frequency $\nu$ | brightness per unit $y$ |
| $\theta_c$ | Cluster core radius in projected $\beta$-profile | arcmin |
| $\beta$ | Slope parameter of $\beta$-profile | dimensionless (fiducial $2/3$) |
| $T_{\theta_c}(\vec{x})$ | Normalized spatial cluster template | dimensionless (truncated at $10\theta_c$) |
| $\vec{\Psi}_{\theta_c}(\vec{x})$ | Matched multifrequency filter vector | $y$ per map unit |
| $\sigma_{\theta_c}$ | Total noise standard deviation through filter | dimensionless ($y$ units) |
| $\sigma_Y$ | Equivalent filter noise on integrated SZ flux $Y$ | $\mathrm{arcmin}^2$ |
| $q$ | Detection signal-to-noise ratio ($\hat{y}_0 / \sigma_{\theta_c}$) | dimensionless |
| $P_{ij}(\vec{k})$ | Noise power spectrum matrix between channels $i, j$ | $\mathrm{map\ units}^2$ |
| $\sigma_{\log y_0}$ | Dispersion in recovered log SZ flux | dex |

## Data, Mocks & Tools Used
- **Arcminute MicroKelvin Imager (AMI)** (`entities/ami`, candidate) — Modeled as a representative single-frequency ($15\,\mathrm{GHz}$) radio interferometer survey with a $1.5\,\mathrm{arcmin}$ beam and $8\,\mu\mathrm{K}$ noise/beam, assuming Ryle Telescope source subtraction above $100\,\mu\mathrm{Jy}$.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Modeled as a representative 3-band ground-based bolometric survey (including $150\,\mathrm{GHz}$) for Monte Carlo selection and photometry tests.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Modeled as a representative space-based all-sky multifrequency SZ survey.[^raw]
- **N-body Cluster Simulations (Schulz & White)** (`entities/schulz-white-nbody`, candidate) — Used in Section 5 to test the effect of realistic non-spherical cluster morphology and substructure by assuming gas traces dark matter.[^raw]
- [SExtractor](../entities/sextractor.md) — Discussed in Section 2.1 as a standard extended-source extraction tool used in competing SZ detection pipelines.[^raw]
- [WMAP](../entities/wmap.md) — Used alongside **CBI** (`entities/cbi`, candidate), **DASI** (`entities/dasi`, candidate), and **VSA** (`entities/vsa`, candidate) in the Knox et al. (2004) radio point-source counts fit; **SCUBA** (`entities/scuba`, candidate) $850\,\mu\mathrm{m}$ counts (Borys et al. 2003) are used for IR point sources.[^raw]

## Entities Mentioned
- **Arcminute MicroKelvin Imager (AMI)** (`entities/ami`, candidate) — Single-frequency radio interferometer survey benchmark.[^raw]
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Ground-based multiband bolometric survey benchmark.[^raw]
- [Planck Collaboration / CMB](../entities/planck.md) — Space-based all-sky survey benchmark.[^raw]
- [SExtractor](../entities/sextractor.md) — Extended-source detection algorithm contrasted with matched filtering.[^raw]
- [WMAP](../entities/wmap.md) — CMB experiment contributing to the radio point-source counts model.[^raw]
- **Ryle Telescope** (`entities/ryle-telescope`, candidate) — Long-baseline interferometer providing $15\,\mathrm{GHz}$ point-source subtraction for AMI.[^raw]

## Concepts Covered
- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Core physical observable ($\Delta i_\nu = y j_\nu$) targeted by the matched filter.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Motivating science case requiring well-characterized selection functions and mass calibration.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) and [Dark Energy](../concepts/dark-energy.md) — Cosmological probes enabled by deep, statistically pure cluster catalogs.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Empirical calibration of the $Y$–$M$ relation (via lensing or self-calibration) needed to absorb profile-mismatch biases and photometric scatter.[^raw]
- [Percolation](../concepts/percolation.md) — Iterative candidate removal addresses cluster-cluster blending in crowded ground-based maps.[^raw]
- **Matched Multifrequency Filter** (`concepts/matched-filter`, candidate) — Optimal linear spatial-spectral filter minimizing noise variance $\sigma_{\theta_c}^2$.[^raw]

## Limitations & Caveats
- **Template mismatch and unknown cluster astrophysics:** The fiducial Monte Carlo analysis assumes clusters follow a spherical $\beta = 2/3$ profile truncated at $10\theta_c$; real deviations in profile shape bias both the selection function and recovered SZ flux.[^raw]
- **No gas physics in N-body tests:** The N-body simulations used to assess morphology assume gas traces dark matter without radiative cooling, feedback, or non-thermal pressure support.[^raw]
- **Simplified foregrounds:** Simulations include only thermal SZ, primary CMB, and point sources (with fixed IR spectral index $\alpha = 3$ and no dispersion), omitting diffuse Galactic emission and kinetic SZ.[^raw]
- **Uncertain faint radio counts:** Predictions for radio point-source confusion in single-frequency surveys rely on extrapolating counts from $\mathrm{mJy}$ down to $\sim 100\,\mu\mathrm{Jy}$, where observational constraints are weak.[^raw]

## Key Figures
- `ami_spt_filters.eps` — Radial profiles of the $\theta_c = 1\,\mathrm{arcmin}$ matched filter for the AMI-like single-frequency survey (left) and the 3-band SPT-like survey normalized to unity at $150\,\mathrm{GHz}$ (right).[^raw]
- `cy_vs_tc_beta.eps` — Filter noise $\sigma_Y$ as a function of template core radius $\theta_c$ for AMI, SPT ($\beta = 2/3$ and $\beta = 0.6$), and Planck, illustrating non-flux-limited selection.[^raw]
- `integrated_counts_sources_reass.eps` — Integrated cluster counts for AMI, SPT, and Planck comparing the source-free fiducial case against simulations with radio/IR point-source confusion.[^raw]
- `completeness_purity_pssens_reass_true.eps`, `contamination_5_zoom_reass.eps`, `integrated_counts_inset_reass.eps`, `mz_limit_lin_lin.eps` — Survey completeness, purity, contamination at $\mathrm{S/N}=5$, integrated counts, and mass-redshift limits.[^raw]
- `spt_photometry_dots_conf.eps`, `plk_photometry_dots_conf.eps`, `ami_photometry_dots_reass.eps`, `ami_photometry_tc_dots_reass.eps`, `ami_histogram_cy_back_1_reass.eps`, `spt_photometry_nbody_dots_sca_reass.eps` — Recovered versus true SZ flux scatter plots, AMI bimodal flux histogram, core-radius-fixed AMI recovery, and N-body morphology photometry comparison.[^raw]

[^raw]: Melin, J.-B. (2006). "Catalog extraction in SZ cluster surveys: a matched filter approach." 2006A&A...459..341M.
