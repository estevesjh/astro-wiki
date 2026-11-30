---
type: Source
title: "The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective"
description: "Uses Magneticum mock eRASS:4 and GAMA-like optical group catalogs to quantify stacking systematics in X-ray surface brightness profiles, L_X-mass, and f_gas-mass relations."
tags: ["galaxy-groups", "x-ray-stacking", "erosita", "magneticum"]
aliases: ["2025A&A...704A.277P", "2411.16546"]
bibcode: "2025A&A...704A.277P"
arxiv: "2411.16546"
doi: "10.1051/0004-6361/202453253"
year: 2025
first_author: "Popesso, P."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...704A.277P"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...704A.277P"
    title: "The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective"
    author: "human:popesso"
    last_modified: "2025-01-01T00:00:00Z"
---

# Popesso (2025): The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective

## Summary
This paper tests the reliability and systematic uncertainties of stacking [eROSITA](../entities/erosita.md) X-ray observations using optically selected galaxy group catalogs as priors.[^raw] Using the $30 \times 30\ \mathrm{deg}^2$ ($z < 0.2$) L30 lightcone from the [Magneticum](../entities/magneticum.md) magnetohydrodynamical simulation, the authors construct synthetic eRASS:4 X-ray observations alongside a [GAMA](../entities/gama.md)-like spectroscopic galaxy catalog ($r < 19.8$ mag) and apply three widely used Friends-of-Friends group-finding algorithms—Robotham et al. (2011; R11), Yang et al. (2005; Y05), and Tempel et al. (2017; T17)—to produce mock optical group priors.[^raw]

The authors decompose the predicted [Magneticum](../entities/magneticum.md) X-ray surface brightness profiles into Intra-Group Medium (IGM), Active Galactic Nuclei (AGN), and X-ray binary (XRB) components across halo mass bins from $\log(M_{200}/M_\odot) = 12.2$ to $14.0$.[^raw] They evaluate how completeness, contamination, optical [miscentering](../concepts/miscentering.md), temperature and metallicity assumptions in X-ray emissivity, AGN/XRB contamination, and scatter in the halo mass proxy propagate into stacked X-ray surface brightness profiles, electron density profiles, the $L_X$–mass relation, and the $f_{\rm gas}$–mass relation.[^raw]

The study finds that scatter between the total optical luminosity halo mass proxy ($M_{\rm lum}$) and the true input halo mass ($M_{200}$) is the dominant systematic, causing bin contamination that overestimates stacked surface brightness profiles below $10^{13}\ M_\odot$ and flattens the recovered $L_X$–mass slope relative to the input relation.[^raw] Above $10^{13}\ M_\odot$, stacked profiles agree well with input projected PHOX profiles, and the recovered $f_{\rm gas}$–$M_{500}$ relation agrees with both [Magneticum](../entities/magneticum.md) predictions and observational data.[^raw]

## Key Claims & Measurements
- **AGN and XRB contamination below $10^{13}\ M_\odot$:** In all halos with $M_{200} < 10^{13}\ M_\odot$, AGN and XRB emission dominates the X-ray surface brightness profile; across the $\Delta\log M_{200}$ bins $12.2-12.5$, $12.5-12.8$, and $12.8-13.1$, average contributions (all halos) are $63\%$, $64\%$, and $66\%$ from AGN, $15\%$, $11\%$, and $5\%$ from XRB, and $22\%$, $25\%$, and $30\%$ from IGM, respectively.[^raw]
- **IGM dominance above $10^{13.1}\ M_\odot$:** Above $10^{13.1}\ M_\odot$, IGM emission dominates, contributing $58\%$ ($13.1-13.4$), $74\%$ ($13.4-13.7$), and $73\%$ ($13.7-14.0$) in all halos, and rising to $61\%$, $78\%$, and $78\%$ when excluding [eSASS](../entities/esass.md)-detected point sources.[^raw]
- **Point-source-like contamination profile:** Both AGN and XRB contamination arise primarily from central galaxy activity and are well modeled by a PSF rescaled to the corresponding emission fraction and subtracted from the total X-ray emission.[^raw]
- **Mass-proxy bin contamination:** Binning by total optical luminosity ($M_{\rm lum}$) yields median input $\log M_{200}$ values close to bin centers (e.g., $12.43$ to $13.83$ for R11, $12.24$ to $13.80$ for T17, and $12.24$ to $13.81$ for Y05), with high/low-mass contamination levels of $16\%\text{–}32\%$ / $34\%\text{–}43\%$ (R11), $21\%\text{–}37\%$ / $10\%\text{–}22\%$ (T17), and $23\%\text{–}47\%$ / $9\%\text{–}27\%$ (Y05).[^raw]
- **Emissivity uncertainties from temperature and metallicity:** Inferring gas temperature from the $T_X$–mass relation via $M_{\rm lum}$ introduces a $40\%$ scatter in emissivity for R11, and an overestimation of $\sim 20\%$ below $0.6\text{ keV}$ and underestimation of $10\%$ above $0.6\text{ keV}$ for T17 and Y05; assuming a fixed metallicity of $0.3\,Z_\odot$ spans $85\%$ of halos (whose mean metallicities lie in $0.1\text{–}0.45\,Z_\odot$) and introduces a $37\%$ emissivity variation.[^raw]
- **Optical miscentering and selection:** Coordinate offsets ($\Delta\mathrm{RA}$, $\Delta\mathrm{DEC}$) between input halo centers and optical centers are much smaller than the [eROSITA](../entities/erosita.md) PSF at $z < 0.2$, and no significant selection effects from optical catalog completeness/contamination are observed.[^raw]
- **Recovered scaling relations:** Stacked $L_X$–mass ($0.5\text{–}2.0\text{ keV}$) slopes are flatter than the input [Magneticum](../entities/magneticum.md) relation ($M_{500} > 10^{13.5}\ M_\odot$) across all three priors (R11, T17, Y05) while remaining consistent with observational relations; the $f_{\rm gas}$–$M_{500}$ relation within $R_{500}$ is effectively recovered and agrees with observations.[^raw]

## Key Equations & Formalism
- **Mass-proxy logarithmic residual** (used to evaluate scatter and bin contamination between the optical luminosity mass proxy and true halo mass):
  $$\Delta = \log(M_{\rm lum}) - \log(M_{200})$$
  where $M_{\rm lum}$ is the group mass proxy derived from total optical luminosity and $M_{200}$ is the input halo mass.[^raw]
- **X-ray luminosity scaling with gas density** (explaining why [baryonic feedback](../concepts/baryonic-feedback.md) expelling gas lowers X-ray detectability):
  $$L_X \propto n_e^2$$
  where $L_X$ is the soft X-ray luminosity and $n_e$ is the hot gas electron density.[^raw]
- **Fiducial cosmological parameters** adopted throughout the analysis (flat $\Lambda$CDM):
  $$H_0 = 67.74\ \mathrm{km\ s^{-1}\ Mpc^{-1}}, \qquad \Omega_m(z=0) = 0.3089$$
  following [Planck](../entities/planck.md) 2016.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $M_{200}$ | Input halo mass within $R_{200}$ | $M_\odot$ |
| $M_{500}$ | Halo mass within $R_{500}$ | $M_\odot$ |
| $M_{\rm lum}$ | Group halo mass proxy from total optical luminosity | $M_\odot$ |
| $\Delta$ | Mass-proxy residual $\log(M_{\rm lum}) - \log(M_{200})$ | dex |
| $L_X$ | Soft X-ray luminosity ($0.5\text{–}2.0\text{ keV}$) | $\text{erg s}^{-1}$ |
| $T_X$ | Gas X-ray temperature | $\text{keV}$ |
| $f_{\rm gas}$ | Hot gas mass fraction within $R_{500}$ | dimensionless |
| $R_{500}$ | Radius enclosing mean overdensity $500$ | $\text{kpc}$ or $\text{Mpc}$ |
| $Z$ | Gas metallicity (fiducial fixed value $0.3\,Z_\odot$) | $Z_\odot$ |
| $\Delta\mathrm{RA}, \Delta\mathrm{DEC}$ | Positional offset between eSASS X-ray and input halo centers | $\text{kpc}$ |
| $H_0$ | Hubble constant ($67.74$) | $\mathrm{km\ s^{-1}\ Mpc^{-1}}$ |
| $\Omega_m(z=0)$ | Present-day matter density parameter ($0.3089$) | dimensionless |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — L30 lightcone ($30 \times 30\ \mathrm{deg}^2$, $z < 0.2$) providing optical galaxy/AGN emission and X-ray emission from hot gas, AGN, and XRBs.[^raw]
- [eROSITA](../entities/erosita.md) — Mock eRASS:4 X-ray observations and observational stacking comparison (including eFEDS context).[^raw]
- [eSASS](../entities/esass.md) — X-ray source detection algorithm applied to the synthetic eROSITA observations for extended and point-source detection.[^raw]
- [GAMA](../entities/gama.md) — Reference spectroscopic survey selection ($r < 19.8$ mag, $\sigma_z = 45\ \mathrm{km\ s^{-1}}$, $95\%$ completeness, $5\%$ catastrophic failures) replicated in the mock galaxy catalog.[^raw]
- [SDSS](../entities/sdss.md) — Reference survey for synthetic $u, g, r, i, z$ magnitudes and the Y05/T17 group-finder priors.[^raw]
- [SubFind](../entities/subfind.md) — Halo and galaxy finder used to extract input halo and subhalo properties in Magneticum.[^raw]
- [P-GADGET3](../entities/p-gadget3.md) — Cosmological hydrodynamical code used to run the Magneticum Pathfinder simulations.[^raw]
- **PHOX** (`entities/phox`, candidate) — X-ray photon simulator used to generate projected X-ray surface brightness profiles convolved with the eROSITA PSF.[^raw]

## Entities Mentioned
- [Magneticum](../entities/magneticum.md) — Primary hydrodynamical simulation suite used for the mock lightcone and predictions.[^raw]
- [eROSITA](../entities/erosita.md) — Primary X-ray survey instrument modeled at eRASS:4 depth.[^raw]
- [eSASS](../entities/esass.md) — Detection pipeline used to identify extended sources and point sources in the mock X-ray data.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic survey depth and group-finder (R11) benchmark.[^raw]
- [SDSS](../entities/sdss.md) — Photometric filter system and spectroscopic group-finder (Y05, T17) benchmark.[^raw]
- [ROSAT](../entities/rosat.md) — Historical X-ray survey compared for earlier group-stacking studies.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted flat $\Lambda$CDM cosmological parameters.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Referenced for two-mode AGN feedback implementation.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Referenced (as BahamasXL) for single-mode thermal AGN feedback.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Referenced for single-mode thermal AGN feedback.[^raw]
- [EAGLE](../entities/eagle.md) — Referenced for single-mode thermal AGN feedback.[^raw]
- [SubFind](../entities/subfind.md) — Halo finder for Magneticum catalogs.[^raw]

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback expelling gas and lowering group X-ray surface brightness and $L_X$.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Completeness, contamination, and mass-proxy scatter effects in optical FoF group priors.[^raw]
- [Miscentering](../concepts/miscentering.md) — Positional offsets between optical/eSASS centers and input halo centers relative to the eROSITA PSF.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Connecting optical group mass proxies ($M_{\rm lum}$) with X-ray observables ($L_X$, $T_X$, $f_{\rm gas}$).[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Scaling relations ($L_X$–mass, $T_X$–mass, $M_{\rm lum}$–$M_{200}$) and scatter-induced slope flattening.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Galaxy groups as cosmological probes of large-scale structure and baryonic physics.[^raw]

## Limitations & Caveats
- **High-temperature tail bias below $10^{13}\ M_\odot$:** The mean virial temperature of hot gas in halos below $10^{13}\ M_\odot$ lies below the eROSITA soft band, so predicted IGM profiles in these bins reflect only the high-temperature tail of gas particles rather than the full CGM/IGM.[^raw]
- **Single-distribution stacking assumption:** Stacking yields representative average properties only if the scatter around the mean follows a single normal or lognormal distribution; a dichotomic population can produce non-representative averages.[^raw]
- **Mass-proxy scatter and bin contamination:** Even the lowest-scatter optical proxy (total luminosity $M_{\rm lum}$) suffers from contamination by higher- and lower-mass halos in each bin, biasing stacked surface brightness profiles high below $10^{13}\ M_\odot$ and flattening the derived $L_X$–mass slope.[^raw]
- **Unresolved emissivity systematics:** Temperature estimation via $T_X$–mass and fixed $0.3\,Z_\odot$ metallicity introduce irreducible emissivity uncertainties ($10\%\text{–}40\%$) that must be propagated in quadrature into the error budget.[^raw]

## Key Figures
- `comp.png` — Completeness (solid) and contamination (dashed) of the R11, T17, and Y05 mock optical group catalogs alongside the eSASS-detected X-ray sample.[^raw]
- `gama_like_groups.png` — Comparison and logarithmic residuals $\Delta = \log(M_{\rm lum}) - \log(M_{200})$ between input halo mass $M_{200}$ and total-luminosity mass proxy $M_{\rm lum}$ for R11, T17, and Y05.[^raw]
- `mass_dist.png` — True input halo mass $M_{200}$ distributions within each $M_{\rm lum}$ bin for R11, T17, and Y05.[^raw]
- `emission_magneticum.png` — Predicted Magneticum X-ray surface brightness profiles per halo mass bin convolved with the eROSITA PSF, separated into total, AGN, XRB, and IGM components.[^raw]
- `Xray_input.png` — Positional offsets ($\Delta\mathrm{RA}$, $\Delta\mathrm{DEC}$ in kpc) between eSASS-detected extended emission centers and input halo centers.[^raw]
- `lx_mass_mgneticum.png` — Stacked $L_X$–mass ($0.5\text{–}2.0\text{ keV}$) relations for R11, T17, and Y05 priors compared with input Magneticum halos and literature fits.[^raw]
- `hot_fraction.png` — Stacked $f_{\rm gas}$–$M_{500}$ relation (integrated from the electron density profile fits) compared with Magneticum predictions, literature data, and the cosmic baryon fraction.[^raw]
- Additional figures present in the raw directory: `Xray_optical.png`, `after_stacking.png`, `mass_distribution.png`, `metallicity.png`, `my_profiles.png`, `ne_profile.png`, `optical_input.png`, and `stack_test.png`.[^raw]

[^raw]: Popesso, P. (2025). "The perils of stacking optically selected groups in eROSITA data: The Magneticum perspective." 2025A&A...704A.277P.
