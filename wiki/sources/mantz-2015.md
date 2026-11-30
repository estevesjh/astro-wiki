---
type: Source
title: "Weighing the giants - IV. Cosmology and neutrino mass"
description: "Incorporates Weighing the Giants weak-lensing mass calibration for 50 massive clusters into an X-ray selected RASS cluster-counts and gas-mass-fraction cosmological analysis, tightening constraints on Omega_m, sigma_8, dark energy, and neutrino mass."
tags: ["cluster-cosmology", "weak-lensing", "neutrino-mass"]
aliases: ["2015MNRAS.446.2205M", "1407.4516"]
bibcode: "2015MNRAS.446.2205M"
arxiv: "1407.4516"
doi: "10.48550/arXiv.1407.4516"
year: 2015
first_author: "Mantz, Adam B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.446.2205M"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.446.2205M"
    title: "Weighing the giants - IV. Cosmology and neutrino mass"
    author: "human:mantz"
    last_modified: "2015-01-01T00:00:00Z"
---

# Mantz (2015): Weighing the giants - IV. Cosmology and neutrino mass

## Summary
This paper incorporates weak gravitational lensing mass measurements from the *Weighing the Giants* (WtG) project into a cosmological analysis of galaxy cluster abundance and evolution using X-ray selected clusters from the [ROSAT](../entities/rosat.md) All-Sky Survey (RASS) spanning $0 < z < 0.5$.[^raw] The WtG lensing analysis constrains the absolute cluster mass scale at the 8 per cent level (including both statistical and systematic uncertainties) using 50 massive clusters observed with [Subaru](../entities/subaru.md) SuprimeCam and CFHT MegaCam/MegaPrime.[^raw]

The cluster-counts data set comprises 224 clusters drawn from the BCS, REFLEX, and Bright MACS catalogs, supplemented by deeper [ROSAT](../entities/rosat.md) and [Chandra](../entities/chandra.md) X-ray follow-up observations for 94 clusters and cluster gas mass fraction ($f_{\mathrm{gas}}$) measurements at $0.8$--$1.2\,r_{2500}$ for relaxed clusters.[^raw] Combining these cluster data with external priors on $h$ and $\Omega_{\mathrm{b}} h^2$ (or with CMB, Type Ia supernova, and BAO probes) breaks the degeneracy between $\Omega_{\mathrm{m}}$ and $\sigma_8$, yielding factor-of-two tighter constraints on $(\Omega_{\mathrm{m}}, \sigma_8)$ compared to earlier X-ray cluster studies.[^raw]

## Key Claims & Measurements
- **Absolute mass calibration:** Weak lensing measurements for 50 WtG clusters (27 inside the flux-limited sample and 23 additional X-ray selected clusters used to calibrate the gas-mass--total-mass relation) constrain the absolute cluster mass scale to 8 per cent precision, including statistical and systematic uncertainties.[^raw]
- **$\Omega_{\mathrm{m}}$ and $\sigma_8$ constraints:** From the baseline cluster data, $\sigma_8 (\Omega_{\mathrm{m}} / 0.3)^{0.17} = 0.81 \pm 0.03$, with marginalized 1D constraints $\Omega_{\mathrm{m}} = 0.26 \pm 0.03$ and $\sigma_8 = 0.83 \pm 0.04$ (a factor-of-two precision improvement over previous work).[^raw]
- **CMB concordance:** Under flat $\Lambda\mathrm{CDM}$ with minimal neutrino mass, the cluster $(\Omega_{\mathrm{m}}, \sigma_8)$ constraints agree well with both [WMAP](../entities/wmap.md) 9-year and [Planck](../entities/planck.md)+WP CMB data.[^raw]
- **Neutrino mass:** Combining the cluster data with CMB ([WMAP](../entities/wmap.md) or [Planck](../entities/planck.md)+WP), Union 2.1 supernovae, and 6dF+[SDSS](../entities/sdss.md) BAO yields no evidence for non-minimal species-summed neutrino mass $\sum m_\nu$.[^raw]
- **Dark energy constraints:** For flat, constant-$w$ models, cluster data alone yield $w = -0.98 \pm 0.15$ ($\sim 15$ per cent precision), tightening to $\sim 6$ per cent when combined with CMB, supernova, and BAO data; for flat, evolving-$w$ models, cluster data alone give $w_0 = -1.0^{+1.5}_{-1.4}$ and $w_{\mathrm{et}} = -1.4^{+0.8}_{-1.1}$ after marginalizing over the transition redshift.[^raw]
- **Future survey projections:** Expanding the weak-lensing sample by $2$--$4\times$ would reduce constant-$w$ uncertainties by 28 (25) per cent with [WMAP](../entities/wmap.md) ([Planck](../entities/planck.md)+WP) and cut 95.4 per cent upper limits on $\sum m_\nu$ in $\Lambda\mathrm{CDM}+\sum m_\nu$ by $\sim 60$ (30) per cent to $\sum m_\nu = 0.09^{+0.14}_{-0.09}$ ($0^{+0.15}_{-0.00}$)~eV; combining RASS with a 2500 sq deg [SPT](../entities/spt-sz.md)-like SZ survey out to $z \approx 1.5$ is projected to improve evolving dark energy constraints by a factor of two or more.[^raw]

## Key Equations & Formalism
- Evolving dark energy equation of state parametrized with present value $w_0$, high-redshift limit $w_{\mathrm{et}} = w_0 + w_a$, and transition scale factor $a_{\mathrm{tr}} = (1 + z_{\mathrm{tr}})^{-1}$:
  $$w = w_0 + w_a \left( \frac{z}{z + z_{\mathrm{tr}}} \right) = w_0 + w_a \left( \frac{a^{-1} - 1}{a^{-1} + a_{\mathrm{tr}}^{-1} - 2} \right)$$
  where $a = (1+z)^{-1}$ is the cosmic scale factor.[^raw]
- Variance of the linearly evolved density field smoothed with a spherical top-hat window $W_R(k)$ of comoving radius $R$:
  $$\sigma^2(R, z) = \frac{1}{2\pi^2} \int_0^\infty k^2 P(k, z) |W_R(k)|^2 \, dk$$
  where $P(k, z)$ is the linear matter power spectrum (excluding neutrinos) and $\sigma_8 = \sigma(R = 8\,h^{-1}\,\mathrm{Mpc}, z = 0)$.[^raw]
- Halo mass function expressing expected cluster comoving number density per unit mass:
  $$\left\langle \frac{dn(M, z)}{dM} \right\rangle = \frac{\rho}{M} \frac{d\ln \sigma^{-1}}{dM} f(\sigma, z)$$
  where $\rho$ is the mean density of baryons plus cold dark matter and $f(\sigma, z)$ follows the Tinker et al. (2008) parametrization with 10 per cent marginalized systematic priors.[^raw]
- Spherical overdensity mass definition relative to the critical density $\rho_{\mathrm{cr}}(z)$:
  $$M_\Delta = \frac{4\pi}{3} \Delta \rho_{\mathrm{cr}}(z) r_\Delta^3$$
  where $\Delta$ is the overdensity threshold (e.g., 500 or 2500) and $r_\Delta$ is the corresponding cluster radius.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\mathrm{m}}$ | Mean total matter density in units of critical density | dimensionless |
| $\Omega_{\mathrm{b}}$ | Cosmic baryon density in units of critical density | dimensionless |
| $\Omega_\Lambda$ | Cosmological constant energy density in units of critical density | dimensionless |
| $\Omega_k$ | Global spatial curvature density parameter | dimensionless |
| $h$ | Dimensionless Hubble parameter, $H_0 / (100\,\mathrm{km\,s^{-1}\,Mpc^{-1}})$ | dimensionless |
| $\sigma_8$ | Linear rms matter density fluctuation in $8\,h^{-1}\,\mathrm{Mpc}$ spheres at $z=0$ | dimensionless |
| $n_{\mathrm{s}}$ | Scalar spectral index of primordial density perturbations | dimensionless |
| $\sum m_\nu$ | Species-summed neutrino mass | $\mathrm{eV}$ |
| $w_0, w_a, w_{\mathrm{et}}$ | Present, evolutionary amplitude, and early-time ($w_0+w_a$) dark energy equation-of-state parameters | dimensionless |
| $z_{\mathrm{tr}}, a_{\mathrm{tr}}$ | Transition redshift and scale factor in evolving-$w$ parametrization | dimensionless |
| $M_\Delta, r_\Delta$ | Spherical overdensity mass and radius at overdensity $\Delta$ relative to $\rho_{\mathrm{cr}}(z)$ | $M_\odot$, $\mathrm{Mpc}$ |
| $f_{\mathrm{gas}}$ | Cluster gas mass fraction (measured at $0.8$--$1.2\,r_{2500}$ and $r_{500}$) | dimensionless |

## Data, Mocks & Tools Used
- [ROSAT](../entities/rosat.md) — RASS-based X-ray flux-limited cluster catalogs (BCS, REFLEX, Bright MACS; 224 clusters total) and follow-up X-ray luminosities/gas masses.[^raw]
- [Chandra](../entities/chandra.md) — Follow-up X-ray observations for 94 clusters providing gas mass proxies and $f_{\mathrm{gas}}(0.8\text{--}1.2\,r_{2500})$ measurements.[^raw]
- [Subaru](../entities/subaru.md) — SuprimeCam wide-field optical imaging for *Weighing the Giants* weak-lensing shear profiles (paired with CFHT MegaCam/MegaPrime).[^raw]
- [WMAP](../entities/wmap.md) — 9-year all-sky CMB data (and polarization used in [Planck](../entities/planck.md)+WP).[^raw]
- [Planck](../entities/planck.md) — 1-year all-sky CMB temperature data combined with WMAP polarization.[^raw]
- [ACT](../entities/act.md) & [SPT](../entities/spt-sz.md) — High-multipole CMB data included in external cosmological combinations.[^raw]
- [SDSS](../entities/sdss.md) — BAO measurements at $z = 0.35$ and $z = 0.57$ (combined with 6dF at $z = 0.106$ and Union 2.1 Type Ia supernovae).[^raw]

## Entities Mentioned
- [ROSAT](../entities/rosat.md) — All-sky X-ray survey (RASS) providing the primary BCS, REFLEX, and Bright MACS cluster catalogs.[^raw]
- [Chandra](../entities/chandra.md) — X-ray observatory providing follow-up gas mass and $f_{\mathrm{gas}}$ measurements.[^raw]
- [Subaru](../entities/subaru.md) — Ground-based telescope used for wide-field weak-lensing imaging.[^raw]
- [Planck](../entities/planck.md) — CMB satellite mission used for concordance tests and joint cosmological fits.[^raw]
- [WMAP](../entities/wmap.md) — CMB satellite mission used for concordance tests and joint cosmological fits.[^raw]
- [ACT](../entities/act.md) — CMB experiment providing high-multipole data and future Advanced ACT-Pol context.[^raw]
- [SPT](../entities/spt-sz.md) — Millimeter-wave CMB and SZ cluster survey experiment used for high-$\ell$ CMB data and $z \approx 1.5$ forecast projections.[^raw]
- [SPT-3G](../entities/spt-3g.md) — Next-generation SZ survey noted in future prospects.[^raw]
- [SDSS](../entities/sdss.md) — Optical spectroscopic survey providing BAO constraints.[^raw]
- [DES](../entities/des.md) — Upcoming wide-field optical survey noted in future prospects.[^raw]
- [eROSITA](../entities/erosita.md) — Upcoming X-ray all-sky survey noted in future prospects.[^raw]
- [Rubin Observatory / LSST](../entities/rubin-lsst.md) — Upcoming wide-field optical survey noted in future prospects.[^raw]
- [LSST DESC](../entities/lsst-desc.md) — Collaboration developing weak-lensing mass-calibration systematics control.[^raw]
- [WFIRST](../entities/wfirst.md) — Space-based survey (WFIRST-AFTA) noted in future prospects.[^raw]
- [Euclid](../entities/euclid.md) — Space-based survey noted in future prospects.[^raw]

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Constrains $\Omega_{\mathrm{m}}$, $\sigma_8$, dark energy, modified gravity, primordial non-Gaussianity, and $\sum m_\nu$ from RASS cluster counts and $f_{\mathrm{gas}}$.[^raw]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Uses the Tinker et al. (2008) mass function with 10 per cent marginalized priors on baseline amplitude and redshift evolution.[^raw]
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — Motivates weak-lensing mass calibration because X-ray hydrostatic masses carry theoretically uncertain bias.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combines X-ray survey selection, X-ray follow-up gas masses, and optical weak-lensing mass calibration, and forecasts X-ray+SZ synergy.[^raw]
- [Dark Energy Equation of State](../concepts/dark-energy-equation-of-state.md) — Constrains both constant-$w$ and evolving $(w_0, w_{\mathrm{et}}, a_{\mathrm{tr}})$ models.[^raw]
- [Baryon Acoustic Oscillations](../concepts/baryon-acoustic-oscillations.md) — External geometric probe from 6dF and [SDSS](../entities/sdss.md) combined with cluster and CMB data.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Five-band photometry enables individual-galaxy $p(z)$ calibration to characterize bias and scatter of the color-cut lensing masses.[^raw]
- [S8 Tension](../concepts/s8-tension.md) — Tests concordance between cluster $\sigma_8(\Omega_{\mathrm{m}}/0.3)^{0.17}$ and [WMAP](../entities/wmap.md)/[Planck](../entities/planck.md)+WP CMB constraints.[^raw]

## Limitations & Caveats
- Bright MACS ($0.3 < z < 0.5$) requires an expanded $\pm 10$ per cent allowance for overall incompleteness/impurity (up from $\pm 5$ per cent), and BCS uses a raised $5\times 10^{-12}\,\mathrm{erg\,s^{-1}\,cm^{-2}}$ flux limit to avoid low-flux incompleteness.[^raw]
- Three AGN-dominated sources (Abell 2318, RX J0250.2$-$2129, RX J1050.6$-$2405) had to be removed from the RASS sample, and Abell 370 was excluded from the 51-cluster WtG sample because it is not X-ray selected.[^raw]
- Only 27 of the 50 WtG clusters belong to the flux-limited sample; the remaining 23 lack a quantified selection function and can only calibrate the gas-mass--total-mass relation under the assumption of small correlation between luminosity and gas-mass intrinsic scatters at fixed mass.[^raw]
- The baseline lensing input uses ``color-cut'' shear profiles (available for all 50 clusters) cross-calibrated against ``$p(z)$'' masses available for just over half the sample, because 5-band optical imaging is lacking for the full archival sample.[^raw]
- The RASS cluster sample is limited to $z < 0.5$, restricting dark energy, modified gravity, and inflation leverage compared to $z \approx 1.5$ SZ surveys.[^raw]

## Key Figures
- `flcdm__om_s8__cluster_data.pdf` — Flat $\Lambda\mathrm{CDM}$ constraints in the $\Omega_{\mathrm{m}}$--$\sigma_8$ plane from the cluster data.[^raw]
- `flcdm__om_s8__clusters__old2_new.pdf` — Comparison of flat $\Lambda\mathrm{CDM}$ $(\Omega_{\mathrm{m}}, \sigma_8)$ constraints between the previous analysis and this work.[^raw]
- `flcdm__om_s8__clusters_wmap_planck.pdf` — Flat $\Lambda\mathrm{CDM}$ $(\Omega_{\mathrm{m}}, \sigma_8)$ constraints from clusters compared with [WMAP](../entities/wmap.md) and [Planck](../entities/planck.md)+WP.[^raw]
- `flcdm_gamma__s8_g__clusters_cmbPAS_gal.pdf` — Modified gravity growth-index $\gamma$ versus $\sigma_8$ constraints combining clusters, [Planck](../entities/planck.md)+WP+ACT+SPT, and galaxy data.[^raw]
- `flcdm_gamma__s8_g__clusters_cmbWAS_gal.pdf` — Modified gravity growth-index $\gamma$ versus $\sigma_8$ constraints combining clusters, [WMAP](../entities/wmap.md)+ACT+SPT, and galaxy data.[^raw]
- `lcdm__om_ol__clusters_cmbPAS_union_sdss_all.pdf` — Non-flat $\Lambda\mathrm{CDM}$ $(\Omega_{\mathrm{m}}, \Omega_\Lambda)$ constraints combining clusters, [Planck](../entities/planck.md)+WP+ACT+SPT, Union 2.1, and [SDSS](../entities/sdss.md)/6dF BAO.[^raw]
- `lcdm__om_ol__clusters_cmbWAS_union_sdss_all.pdf` — Non-flat $\Lambda\mathrm{CDM}$ $(\Omega_{\mathrm{m}}, \Omega_\Lambda)$ constraints combining clusters, [WMAP](../entities/wmap.md)+ACT+SPT, Union 2.1, and [SDSS](../entities/sdss.md)/6dF BAO.[^raw]
- `w__om_w__clusters_cmbPAS_union_sdss_all.pdf` — Flat constant-$w$ $(\Omega_{\mathrm{m}}, w)$ constraints combining clusters, [Planck](../entities/planck.md)+WP+ACT+SPT, Union 2.1, and BAO.[^raw]
- `w__om_w__clusters_cmbWAS_union_sdss_all.pdf` — Flat constant-$w$ $(\Omega_{\mathrm{m}}, w)$ constraints combining clusters, [WMAP](../entities/wmap.md)+ACT+SPT, Union 2.1, and BAO.[^raw]
- `mnu.pdf` — Cosmological constraints on the species-summed neutrino mass $\sum m_\nu$.[^raw]
- `mnuPlus__mnu_s8__combPAS.pdf` — Joint $(\sum m_\nu, \sigma_8)$ constraints for the [Planck](../entities/planck.md)+WP+ACT+SPT combination.[^raw]
- `mnuPlus__mnu_s8__combWAS.pdf` — Joint $(\sum m_\nu, \sigma_8)$ constraints for the [WMAP](../entities/wmap.md)+ACT+SPT combination.[^raw]
- `feed_M3fnl_s8.pdf` — Primordial non-Gaussianity ($f_{\mathrm{NL}}$) versus $\sigma_8$ constraints.[^raw]
- `hier_M3fnl_s8.pdf` — Hierarchical primordial non-Gaussianity ($f_{\mathrm{NL}}$) versus $\sigma_8$ constraints.[^raw]
- `compare.pdf` — Comparison of cluster cosmological constraints across recent analyses.[^raw]

[^raw]: Mantz, Adam B. (2015). "Weighing the giants - IV. Cosmology and neutrino mass." 2015MNRAS.446.2205M.
