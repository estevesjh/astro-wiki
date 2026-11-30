---
type: Source
title: "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the First 720 Square Degrees of the South Pole Telescope Survey"
description: "Presents a catalog of 224 SZ-selected galaxy cluster candidates above 4.5σ from the first 720 deg² of the SPT survey, tripling the number of confirmed SZ-discovered clusters and tightening constraints on σ₈, w, and Σm_ν."
tags: ["cluster-cosmology", "sunyaev-zeldovich", "spt-sz"]
aliases: ["2013ApJ...763..127R", "1203.5775"]
bibcode: "2013ApJ...763..127R"
arxiv: "1203.5775"
doi: "10.1088/0004-637X/763/2/127"
year: 2013
first_author: "Reichardt, C. L."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:00:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2013ApJ...763..127R"
sources:
  - id: "raw"
    resource: "../../raw/2013ApJ...763..127R"
    title: "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the First 720 Square Degrees of the South Pole Telescope Survey"
    author: "human:reichardt"
    last_modified: "2013-01-01T00:00:00Z"
---

# Reichardt (2013): Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the First 720 Square Degrees of the South Pole Telescope Survey

## Summary
This paper presents a catalog of 224 galaxy cluster candidates detected via their thermal Sunyaev-Zel'dovich (SZ) effect signature at signal-to-noise $> 4.5$ in the first $720\,\mathrm{deg}^2$ of the [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) survey, observed during the 2008 ($170\,\mathrm{deg}^2$ in two fields) and 2009 ($550\,\mathrm{deg}^2$ in three fields) austral winters.[^raw] The fields were mapped to a minimum depth of $\sim 18\,\mu\mathrm{K}_{\mathrm{CMB}}$-arcmin at $150\,$GHz (effective tSZ bandcenter $152.9\,$GHz), with the $550\,\mathrm{deg}^2$ 2009 area also mapped to $\sim 44\,\mu\mathrm{K}_{\mathrm{CMB}}$-arcmin at $95\,$GHz (effective tSZ bandcenter $97.6\,$GHz).[^raw] Using follow-up optical imaging for all candidates and near-infrared (NIR) imaging for the majority, the authors confirm optical and/or infrared counterparts with photometric or spectroscopic redshifts spanning $0.0552 < z < 1.37$, tripling the total number of confirmed SZ-discovered galaxy clusters.[^raw]

The authors characterize the SPT selection function using simulations and combine the high-purity subsample of 100 cluster candidates with signal-to-noise $> 5$ and $z > 0.3$ (including optically unconfirmed candidates) with X-ray-calibrated SZ mass scaling relations following Benson et al. (2011) to constrain cosmological parameters.[^raw] They extend the cosmological likelihood framework in two ways: by improving the statistical treatment of unconfirmed candidates and by developing a simulation-based recalibration of SZ detection significance across fields with different noise levels and scan strategies.[^raw] Combining the SPT cluster sample with external CMB, BAO, $H_0$, and SNe datasets tightens constraints on the amplitude of matter fluctuations $\sigma_8$, the dark energy equation of state $w$, and the sum of neutrino masses $\sum m_\nu$, though cosmological constraints remain limited by cluster mass calibration uncertainty rather than sample size.[^raw]

## Key Claims & Measurements
- **Catalog size and purity:** 224 SZ-selected cluster candidates are detected at $> 4.5\,\sigma$ in $720\,\mathrm{deg}^2$, with an overall observed purity of 71%; at signal-to-noise $> 5$, there are 121 candidates with a measured purity of 95%.[^raw]
- **Redshift range and counterparts:** Confirmed clusters span $0.0552 < z < 1.37$, and 45 clusters have counterparts in the [ROSAT](../entities/rosat.md) bright or faint source catalogs used to estimate X-ray fluxes.[^raw]
- **Completeness:** Based on simulations, the catalog is expected to be nearly 100% complete above a characteristic mass $M_{500}$ threshold at $z \gtrsim 0.6$.[^raw]
- **Dark energy constraints ($w$CDM):** Adding the 100-cluster cosmology subsample ($> 5\,\sigma$, $z > 0.3$) to $\mathrm{CMB} + \mathrm{BAO} + H_0 + \mathrm{SNe}$ reduces the uncertainty on $\sigma_8$ by a factor of 1.4 (from $\sigma_8 = 0.840 \pm 0.038$ without clusters) and the uncertainty on $w$ by a factor of 1.3, remaining consistent with a cosmological constant.[^raw]
- **Neutrino mass constraints ($\Lambda\mathrm{CDM} + \sum m_\nu$):** Adding the SPT cluster sample to $\mathrm{CMB} + \mathrm{BAO} + H_0$ tightens the $\sigma_8$ constraint by a factor of 1.4 and yields a mild preference for non-zero neutrino masses, with a 1-D Gaussian fit to the posterior giving $\sum m_\nu = 0.17 \pm 0.13\,\mathrm{eV}$ (assuming three degenerate mass neutrino species).[^raw]
- **Mass calibration bottleneck:** Simulating a 5% cluster mass calibration reduces projected uncertainties to $\sigma(w) = 0.043$ (with $\mathrm{CMB} + \mathrm{BAO} + H_0 + \mathrm{SNe}$) and $\sigma(\sum m_\nu) = 0.10\,\mathrm{eV}$ (with $\mathrm{CMB} + \mathrm{BAO} + H_0$), a factor of 1.3 improvement over the current calibration.[^raw]
- **Full survey forecast:** The completed $2500\,\mathrm{deg}^2$ SPT survey ($6\%$ of the sky, mapped to $\sim 40$, $18$, and $70\,\mu\mathrm{K}_{\mathrm{CMB}}$-arcmin at 95, 150, and $220\,$GHz) is projected to yield a median cluster mass of $M_{500} \sim 3 \times 10^{14}\,M_\odot\,h_{70}^{-1}$ and median redshift $z \sim 0.5$ at $> 4.5\,\sigma$.[^raw]

## Key Equations & Formalism
- No explicit display equations appear in the provided excerpt of the paper (the intermediate sections detailing the cluster extraction filter, SZ significance-to-mass scaling relation, and cosmological likelihood were truncated).[^raw]
- Cosmological parameter extensions evaluated in the provided text include a spatially flat $w$CDM model with constant dark energy equation of state $w$ and a $\Lambda\mathrm{CDM} + \sum m_\nu$ model assuming a thermal background of three degenerate-mass neutrino species with $\sum m_\nu \ge 0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{500}$ | Cluster mass within $r_{500}$ | $M_\odot\,h_{70}^{-1}$ |
| $z$ | Cluster redshift (photometric or spectroscopic) | dimensionless |
| $\sigma_8$ | RMS linear matter fluctuation amplitude at $8\,h^{-1}\,\mathrm{Mpc}$ | dimensionless |
| $w$ | Dark energy equation-of-state parameter | dimensionless |
| $\sum m_\nu$ | Sum of neutrino masses (three degenerate species) | eV |
| $\ell$ | Angular multipole (e.g., high-pass filter at $\ell = 400$) | dimensionless |
| $\mu\mathrm{K}_{\mathrm{CMB}}$ | CMB temperature fluctuation equivalent | $\mu\mathrm{K}$ |

## Data, Mocks & Tools Used
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — 95 and 150 GHz millimeter-wave survey maps over $720\,\mathrm{deg}^2$ ($2008 + 2009$ seasons) used to extract SZ cluster candidates.[^raw]
- [WMAP](../entities/wmap.md) — Cross-correlated with dedicated SPT observations to calibrate the 2008 SPT maps.[^raw]
- [ROSAT](../entities/rosat.md) — Bright and faint source catalogs providing X-ray counterparts and flux estimates for 45 SPT clusters.[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) — X-ray observations (ACIS and EPIC) used in mass calibration and follow-up programs.[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC near-infrared imaging for high-redshift cluster confirmation.[^raw]
- **Blanco 4 m Telescope** (`entities/blanco`, candidate), [Magellan Telescopes](../entities/magellan.md), **Gemini-South** (`entities/gemini-south`, candidate), **VLT** (`entities/vlt`, candidate), and **Swope Telescope** (`entities/swope`, candidate) — Optical and NIR imaging (MOSAIC, NEWFIRM, IMACS, CCD) and spectroscopy (GMOS, LDSS3, VLT) for cluster confirmation and redshifts.[^raw]

## Entities Mentioned
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Primary survey instrument and $720\,\mathrm{deg}^2$ ($2500\,\mathrm{deg}^2$ full) millimeter-wave cluster catalog source.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — Contemporary SZ cluster survey cited for comparison.
- [Planck Collaboration / CMB](../entities/planck.md) — SZ cluster catalog cited for comparison.
- [WMAP](../entities/wmap.md) — CMB dataset used for 2008 SPT map calibration.
- [ROSAT](../entities/rosat.md) — X-ray source catalogs yielding 45 cluster counterparts.
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray observatory supporting cluster mass calibration and scheduled follow-up of 80 $z > 0.4$ clusters.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory listed among project facilities.
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared follow-up facility for cluster confirmation.
- [Hubble Space Telescope (HST)](../entities/hst.md) — Awarded weak-lensing follow-up of SPT clusters ($0.30 < z < 1.3$).
- [Dark Energy Survey (DES)](../entities/des.md) — Future optical survey noted to provide weak-lensing mass estimates ($\mathrm{S/N} \sim 1$) for all SPT cluster candidates.

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constraining $\sigma_8$, $w$, and $\sum m_\nu$ from SZ-selected cluster counts as a function of mass and redshift.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining SZ detection significance with X-ray, weak-lensing, and velocity-dispersion data to calibrate cluster masses.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mass-observable scaling relation framework (here SZ signal-to-noise to $M_{500}$), including field-by-field noise/scan-strategy recalibration.
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Growth-based constraints on $w$ in a spatially flat $w$CDM cosmology.
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External distance-scale dataset combined with CMB, $H_0$, SNe, and SPT clusters.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Optical/NIR photometric redshift estimation and lower limits for SPT cluster candidates.
- [Weak Lensing DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Planned Magellan, HST, and DES weak-lensing mass calibration programs for SPT clusters.

## Limitations & Caveats
- **Mass calibration systematic floor:** Cosmological constraints from the 100-cluster sample are already limited by cluster mass calibration uncertainty rather than cluster sample size, requiring $\lesssim 5\%$ mass calibration to realize the full constraining power of the $2500\,\mathrm{deg}^2$ survey.[^raw]
- **Unconfirmed candidates & purity:** At $> 4.5\,\sigma$, the sample purity is 71%, meaning unconfirmed candidates may be either high-redshift clusters beyond current optical/NIR depth or spurious noise fluctuations; cosmological analysis is therefore restricted to $> 5\,\sigma$ (95% purity) and $z > 0.3$.[^raw]
- **Field-dependent filtering and scan strategy:** One 2009 field used a hybrid azimuth/elevation scan strategy and 2008/2009 data used slightly different high-pass and common-mode filters, altering the filtered point spread function and requiring simulation-based recalibration of the SZ signal-to-noise to mass relation.[^raw]
- **Point-source masking & pointing:** Bright point sources ($> 5\,\sigma$ at $150\,$GHz, $\gtrsim 6\,$mJy) are masked prior to filtering, and map pointing has a $3\,$arcsec absolute accuracy with $7\,$arcsec RMS uncertainty.[^raw]

## Key Figures
- `false_rate.pdf` — False detection rate / purity characterization as a function of detection significance.[^raw]
- `mass_vs_z_catalog.pdf` — Cluster mass $M_{500}$ versus redshift $z$ distribution of the SPT catalog.[^raw]
- `ncluster_z.pdf` — Redshift distribution of the SPT cluster sample.[^raw]
- `s8om_lcdm.pdf` — Cosmological constraints in the $\sigma_8$–$\Omega_m$ plane for $\Lambda$CDM.[^raw]
- `tri_mnu.pdf` — Posterior parameter contours for the $\Lambda\mathrm{CDM} + \sum m_\nu$ extension.[^raw]
- `tri_wcdm.pdf` — Posterior parameter contours for the flat $w$CDM cosmological model.[^raw]
- `zm.pdf` — Redshift-mass relation or completeness/distribution diagnostic.[^raw]
- `zsz_zerr.pdf` — Redshift uncertainty and comparison diagnostic for SPT clusters.[^raw]

[^raw]: Reichardt, C. L. (2013). "Galaxy Clusters Discovered via the Sunyaev-Zel'dovich Effect in the First 720 Square Degrees of the South Pole Telescope Survey." 2013ApJ...763..127R.
