---
type: Source
title: "Revisiting the Cooling Flow Problem in Galaxies, Groups, and Clusters of Galaxies"
description: "Empirical measurement of the intracluster medium cooling efficiency across 107 galaxies, groups, and clusters, finding a steepening SFR-cooling rate relation above 30 M_sun/yr and uncorrelated star formation below."
tags: ["cluster-astrophysics", "cooling-flows", "agn-feedback"]
aliases: ["2018ApJ...858...45M", "1803.04972"]
bibcode: "2018ApJ...858...45M"
arxiv: "1803.04972"
doi: "10.48550/arXiv.1803.04972"
year: 2018
first_author: "McDonald, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:58:27Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018ApJ...858...45M"
sources:
  - id: "raw"
    resource: "../../raw/2018ApJ...858...45M"
    title: "Revisiting the Cooling Flow Problem in Galaxies, Groups, and Clusters of Galaxies"
    author: "human:mcdonald"
    last_modified: "2018-01-01T00:00:00Z"
---

# McDonald (2018): Revisiting the Cooling Flow Problem in Galaxies, Groups, and Clusters of Galaxies

## Summary
This paper investigates how tightly the cooling--feedback loop is regulated in the cores of 107 galaxies, groups, and clusters spanning $\sim 3$ orders of magnitude in mass, $\sim 4$ orders of magnitude in classical intracluster medium (ICM) cooling rate ($\dot{M}_{cool}$), $\sim 5$ orders of magnitude in brightest cluster galaxy (BCG) star formation rate (SFR), and $\sim 5$ orders of magnitude in central black hole accretion rate.[^raw] Combining archival [Chandra X-ray Observatory](../entities/chandra.md) thermodynamic profiles (70 from the ACCEPT database and 37 newly deprojected with [CIAO](../entities/ciao.md) v4.7) with over 330 literature SFR estimates, the authors measure the cooling efficiency $\epsilon_{cool} \equiv \mathrm{SFR}/\dot{M}_{cool}$ across diverse subsamples.[^raw]

The study finds a dichotomy at $\dot{M}_{cool} = 30\,\mathrm{M_\odot\,yr^{-1}}$.[^raw] Above this threshold, $\epsilon_{cool}$ follows a log-normal distribution with a peak of $1.4 \pm 0.4\%$ and an intrinsic scatter of $0.52 \pm 0.06\,\mathrm{dex}$, while the $\mathrm{SFR}$--$\dot{M}_{cool}$ relation has a slope greater than unity ($1.59 \pm 0.18$), indicating higher cooling efficiency in the strongest cool cores.[^raw] Below $30\,\mathrm{M_\odot\,yr^{-1}}$, SFR and $\dot{M}_{cool}$ are uncorrelated ($\mathrm{SFR} \propto \dot{M}_{cool}^{0.00 \pm 0.15}$), consistent with star formation fueled at a low level by recycled interstellar medium (ISM) gas from AGB stellar mass loss rather than ICM cooling.[^raw]

To explain the increased cooling efficiency and large short-timescale scatter in the most massive systems, the authors propose that higher black hole accretion rates ($\dot{M}_{BH}/\dot{M}_{edd}$) in the strongest cool cores cause feedback power to saturate near the Eddington limit or transition from mechanical to less efficient radiative feedback.[^raw] A comparison of the otherwise similar RBS797 and Phoenix clusters illustrates how short-lived accretion spikes and jet precession can drive order-of-magnitude variations in BCG star formation over short timescales even when long-term cooling is self-regulated.[^raw]

## Key Claims & Measurements
- **Sample size and dynamic range:** The combined sample contains 107 cool-core ($t_{cool,0} < 3\,\mathrm{Gyr}$) galaxies, groups, and clusters drawn from Russell et al. (2013; 51 systems), ACCEPT (33 systems at $z<0.4$), [CLASH](../entities/clash.md) / Fogarty et al. (2017; 11 massive systems with $M_{500} \sim 5$--$30 \times 10^{14}\,\mathrm{M_\odot}$), Perseus, Phoenix, and a luminosity-complete ($z<0.1$, $L_X > 3.3 \times 10^{44}\,\mathrm{erg\,s^{-1}}$) sample from Fraser-McKelvie et al. (2014; 12 additional systems, 33 total in the complete subsample).[^raw]
- **Peak cooling efficiency ($\dot{M}_{cool} > 30\,\mathrm{M_\odot\,yr^{-1}}$):** $\epsilon_{cool} \equiv \mathrm{SFR}/\dot{M}_{cool} = 1.4 \pm 0.4\%$, distributed log-normally with an intrinsic $1\sigma$ RMS scatter of $0.52 \pm 0.06\,\mathrm{dex}$.[^raw]
- **Super-linear slope above $30\,\mathrm{M_\odot\,yr^{-1}}$:** The $\mathrm{SFR}$--$\dot{M}_{cool}$ relation has a slope of $1.59 \pm 0.18$.[^raw] Systems with $\dot{M}_{cool} < 140\,\mathrm{M_\odot\,yr^{-1}}$ have a median cooling efficiency of $0.8_{-0.2}^{+0.3}\%$, whereas systems with $530 < \dot{M}_{cool} < 2000\,\mathrm{M_\odot\,yr^{-1}}$ have a median cooling efficiency of $3.7_{-1.2}^{+1.7}\%$ (nearly a factor of five increase).[^raw]
- **Flat slope below $30\,\mathrm{M_\odot\,yr^{-1}}$:** $\mathrm{SFR} \propto \dot{M}_{cool}^{0.00 \pm 0.15}$, which is not driven by selection effects or omitted upper limits and matches predictions for re-cooling of AGB stellar mass loss in the central galaxy.[^raw]
- **Scatter and feedback balance:** The intrinsic scatter in $\epsilon_{cool}$ is constant with $\dot{M}_{cool}$ and independent of central cooling time, but shows weak evidence of narrowing to $\sim 0.4\,\mathrm{dex}$ when mechanical feedback power is within a factor of two of the cooling luminosity.[^raw]
- **RBS797 vs. Phoenix comparison:** Both clusters have similar ICM properties and mechanical jet power ($P_{cav} \sim 5 \times 10^{45}\,\mathrm{erg\,s^{-1}}$) and bubble buoyant rise times ($\sim 30\,\mathrm{Myr}$), yet differ by a factor of $\sim 100$ in BCG SFR and $\sim 25$ in nuclear X-ray luminosity; Phoenix has $P_{rad}/(P_{rad}+P_{mech}) \sim 60\%$ compared to $\sim 4\%$ radiative fraction in RBS797, which also exhibits $90^\circ$ jet precession.[^raw]
- **Redshift evolution ($0 < z \lesssim 0.5$):** No statistically significant evolution in $\epsilon_{cool}$ is detected over $0 < z \lesssim 0.5$.[^raw]
- **ACCEPT profile cross-check:** Re-fitting ACCEPT profiles with Vikhlinin et al. (2006) analytic models and comparing $\dot{M}_{cool}$ against Vikhlinin et al. (2009) yields an average difference of $10.0 \pm 9.6\%$.[^raw]

## Key Equations & Formalism
- **Classical ICM cooling rate:**
  $$\dot{M}_{cool} = \frac{M_{gas}(r<r_{cool})}{t_{cool}}$$
  where $r_{cool}$ is the radius within which the cooling time is less than $t_{cool} = 3\,\mathrm{Gyr}$, and $M_{gas}(r<r_{cool})$ is the gas mass enclosed within a sphere of radius $r_{cool}$.[^raw]
- **ICM radiative cooling time:**
  $$t_{cool} = \frac{3}{2}\frac{(n_e+n_p)kT}{n_en_H\Lambda(T,Z)}$$
  where $n_e$, $n_p = 0.92\,n_e$, and $n_H = 0.83\,n_e$ are the electron, proton, and hydrogen number densities, $kT$ is the gas temperature, and $\Lambda(T,Z)$ is the cooling function evaluated at $Z_{\odot}/3$ metallicity.[^raw]
- **Cooling efficiency:**
  $$\epsilon_{cool} \equiv \frac{\mathrm{SFR}}{\dot{M}_{cool}}$$
  where $\mathrm{SFR}$ is the BCG star formation rate and $\dot{M}_{cool}$ is the classical cooling rate.[^raw]
- **Quenched cooling rate from mechanical feedback:**
  $$\frac{dM}{dt} = \frac{2L_{cool}\mu m}{5kT}$$
  used to estimate that converting Phoenix's radiative AGN power into purely mechanical feedback could quench an additional $\sim 1000\,\mathrm{M_\odot\,yr^{-1}}$ of cooling.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\dot{M}_{cool}$ | Classical ICM cooling rate within $r_{cool}$ | $\mathrm{M_\odot\,yr^{-1}}$ |
| $M_{gas}(r<r_{cool})$ | Total ICM gas mass enclosed within $r_{cool}$ | $\mathrm{M_\odot}$ |
| $r_{cool}$ | Cooling radius where $t_{cool} = 3\,\mathrm{Gyr}$ | $\mathrm{kpc}$ |
| $t_{cool}$ | ICM radiative cooling time ($3\,\mathrm{Gyr}$ threshold; $t_{cool,0} < 3\,\mathrm{Gyr}$ for cool cores) | $\mathrm{Gyr}$ |
| $\mathrm{SFR}$ | Central galaxy (BCG) star formation rate | $\mathrm{M_\odot\,yr^{-1}}$ |
| $\epsilon_{cool}$ | Cooling efficiency, $\mathrm{SFR}/\dot{M}_{cool}$ | dimensionless (or $\%$) |
| $\dot{M}_{BH}/\dot{M}_{edd}$ | Central black hole accretion rate normalized to Eddington rate | dimensionless |
| $P_{rad}$ | AGN radiative power output | $\mathrm{erg\,s^{-1}}$ |
| $P_{mech}$ ($P_{cav}$) | AGN mechanical (X-ray cavity) feedback power | $\mathrm{erg\,s^{-1}}$ |
| $n_e, n_p, n_H$ | Electron, proton ($0.92\,n_e$), and hydrogen ($0.83\,n_e$) number densities | $\mathrm{cm^{-3}}$ |
| $\Lambda(T,Z)$ | Radiative cooling function assuming $Z_{\odot}/3$ metallicity | $\mathrm{erg\,cm^3\,s^{-1}}$ |
| $L_X, L_{cool}$ | X-ray luminosity and cooling luminosity | $\mathrm{erg\,s^{-1}}$ |
| $M_{500}$ | Cluster total mass within $r_{500}$ | $\mathrm{M_\odot}$ |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — archival X-ray observations used to derive deprojected ICM density, temperature, and cooling-time profiles for all 107 systems (37 newly analyzed, 70 via ACCEPT).[^raw]
- **ACCEPT Database** (`entities/accept`, candidate) — source of deprojected thermodynamic profiles for 70 systems in the sample.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reduction software (v4.7, with **CALDB** (`entities/caldb`, candidate) v4.7.3) used to extract deprojected profiles for 37 systems.[^raw]
- [WISE](../entities/wise.md) — mid-infrared $W1 - W2$ colors used to identify systems with potential AGN contamination in SFR estimates.[^raw]
- [CLASH](../entities/clash.md) — source of 11 massive clusters ($M_{500} \sim 5$--$30 \times 10^{14}\,\mathrm{M_\odot}$) with 16-filter [Hubble Space Telescope](../entities/hst.md) SFR measurements.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — primary X-ray observatory for ICM cooling rates and X-ray cavity jet powers.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Reflection Grating Spectrograph (RGS) soft X-ray cooling constraints discussed in the introduction.[^raw]
- [Hubble Space Telescope](../entities/hst.md) — Cosmic Origins Spectrograph far-UV O VI cooling constraints and 16-filter CLASH photometry for BCG SFRs.[^raw]
- **FUSE** (`entities/fuse`, candidate) — far-UV O VI spectroscopic upper limits on ICM cooling rates cited in the introduction.[^raw]
- [CLASH](../entities/clash.md) — cluster survey contributing 11 massive high-$\dot{M}_{cool}$ systems.[^raw]
- [CIAO](../entities/ciao.md) — X-ray analysis software (v4.7) used for profile deprojection.[^raw]
- [WISE](../entities/wise.md) — mid-IR survey used for AGN color selection ($W1-W2$).[^raw]
- **ACCEPT Database** (`entities/accept`, candidate) — archival Chandra cluster thermodynamic profile catalog.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — central galaxies hosting the observed star formation and radio AGN.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — suppression of ICM cooling and star formation in cluster cores via AGN heating.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — mechanical (radio-jet bubble/shock/turbulent) and radiative AGN feedback regulating core cooling.[^raw]
- **Cooling Flow** (`concepts/cooling-flow`, candidate) — classical ICM cooling rate prediction vs. observed star formation deficit.[^raw]
- **Chaotic Cold Accretion** (`concepts/chaotic-cold-accretion`, candidate) — thermally unstable condensation feeding variable SMBH accretion and flicker-noise duty cycles.[^raw]

## Limitations & Caveats
- The combined 107-system sample is inhomogeneous and relies on literature SFR compilations, which can bias detections high near sensitivity limits ($\lesssim 0.1\,\mathrm{M_\odot\,yr^{-1}}$) and favor "exciting" high-$\epsilon_{cool}$ systems; the $z<0.1$, $L_X > 3.3 \times 10^{44}\,\mathrm{erg\,s^{-1}}$ subsample is used to control for this bias.[^raw]
- Classical cooling rates ($\dot{M}_{cool}$ within $t_{cool} < 3\,\mathrm{Gyr}$) represent maximum allowed cooling rates and should not be conflated with spectroscopic cooling rates measuring gas actually cooling through a given temperature phase.[^raw]
- Two AGN-contaminated systems (3C295 and 3C388) lack spatially or spectrally decomposed SFR measurements and are treated only as upper limits.[^raw]
- The sample contains few systems at $z \gtrsim 0.3$ and is biased toward high-mass clusters at higher redshift, limiting the ability to measure redshift evolution in $\epsilon_{cool}$.[^raw]

## Key Figures
- `sfr_dmdt_redshift.eps` — Cooling efficiency $\epsilon_{cool}$ as a function of redshift ($0 < z \lesssim 0.5$), showing individual systems, binned means, and $1\sigma$ scatter with no statistically significant evolution.[^raw]
- `dmdt_mdotmedd.eps` — Extracted figure file in the raw directory (filename indicates $\dot{M}_{cool}$ vs. $\dot{M}_{BH}/\dot{M}_{edd}$ relation; caption not present in provided text excerpt).[^raw]
- `fig1.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `fig2.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `fig3.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `fig6.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `mcmc_2chunks.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `mcmc_4chunks.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `mcmc_chunks_freefix.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]
- `mcmc_fmchunks.eps` — Extracted figure file in the raw directory (referenced in text as `fig:mcmc_fmchunks` testing the $\dot{M}_{cool} < 30\,\mathrm{M_\odot\,yr^{-1}}$ slope against selection effects and upper limits).[^raw]
- `residuals_agn.eps` — Extracted figure file in the raw directory (caption not present in provided text excerpt).[^raw]

[^raw]: McDonald, M. (2018). "Revisiting the Cooling Flow Problem in Galaxies, Groups, and Clusters of Galaxies." 2018ApJ...858...45M.
