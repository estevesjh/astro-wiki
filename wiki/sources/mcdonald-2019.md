---
type: Source
title: "Anatomy of a Cooling Flow: The Feedback Response to Pure Cooling in the Core of the Phoenix Cluster"
description: "Deep Chandra, HST, and VLA observations of the Phoenix cluster core reveal a pure-cooling radial entropy profile alongside asymmetric multiphase condensation stimulated by AGN-driven uplift and turbulence."
tags: ["cluster-astrophysics", "cooling-flows", "agn-feedback"]
aliases: ["2019ApJ...885...63M", "1904.08942"]
bibcode: "2019ApJ...885...63M"
arxiv: "1904.08942"
doi: "10.48550/arXiv.1904.08942"
year: 2019
first_author: "McDonald, M."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:07:10Z }
resource: "https://ui.adsabs.harvard.edu/abs/2019ApJ...885...63M"
sources:
  - id: "raw"
    resource: "../../raw/2019ApJ...885...63M"
    title: "Anatomy of a Cooling Flow: The Feedback Response to Pure Cooling in the Core of the Phoenix Cluster"
    author: "human:mcdonald"
    last_modified: "2019-01-01T00:00:00Z"
---

# McDonald (2019): Anatomy of a Cooling Flow: The Feedback Response to Pure Cooling in the Core of the Phoenix Cluster

## Summary

This paper presents deep, high-angular-resolution observations of the core of the Phoenix cluster (SPT-CLJ2344-4243 at $z = 0.597$) using 551 ks of [Chandra X-ray Observatory](../entities/chandra.md) ACIS-I data, [Hubble Space Telescope](../entities/hst.md) ACS/WFC broadband and [O II]$\lambda\lambda$3726,3729 ramp-filter imaging, and Karl G. Jansky Very Large Array (VLA) radio observations.[^raw] By carefully modeling the heavily obscured central type-II QSO using `MYTorus` and ray-tracing simulations (`ChaRT` and `MARX`), the authors separate the central point source from the surrounding intracluster medium (ICM) to map thermodynamic properties on $\lesssim 10\text{ kpc}$ scales.[^raw]

Azimuthally averaged one-dimensional temperature and entropy profiles match expectations from pure-cooling hydrodynamic simulations and homogeneous, steady-state cooling flow models, with the entropy profile following a single power law ($K \propto r^{1.4}$) at all radii and showing no central entropy excess.[^raw] In the inner $\sim 5\text{ kpc}$, the cooling time drops to a minimum of $10\text{ Myr}$, and the ratio of cooling time to free-fall time ($t_{\mathrm{cool}}/t_{\mathrm{ff}}$) approaches unity, removing the buoyancy barrier against multiphase condensation.[^raw]

Two-dimensional thermodynamic and emission-line maps reveal that cooling in the inner $\sim 20\text{ kpc}$ is strongly asymmetric: the lowest-entropy gas, soft X-ray absorption, and $\sim 10^4\text{ K}$ [O II]-emitting filaments align along a northern filament trailing behind X-ray cavities inflated by newly detected kpc-scale radio jets, whereas the entropy in the orthogonal (off-jet) direction is elevated by a factor of $\sim 2$.[^raw] The authors conclude that AGN feedback is both stimulating condensation along the jet axis via buoyant uplift and turbulence, and heating the off-jet ICM via a cocoon shock, while an initially undersized central supermassive black hole may explain why feedback has only weakly suppressed the global cooling flow.[^raw]

## Key Claims & Measurements

- **VLA radio jets and mechanical power:** Kpc-scale radio jets are detected coincident with previously identified X-ray cavities, inflating bubbles with a total mechanical power of $0.5_{-0.2}^{+0.6} \times 10^{46}\text{ erg s}^{-1}$ (sound-speed rise) or $1.0_{-0.4}^{+1.5} \times 10^{46}\text{ erg s}^{-1}$ (buoyant rise), comparable to the unobscured cooling luminosity of $1.1 \pm 0.1 \times 10^{46}\text{ erg s}^{-1}$ within $\sim 100\text{ kpc}$.[^raw]
- **Pure-cooling 1D temperature and entropy profiles:** The projected temperature peaks at $\sim 14\text{ keV}$ and declines to $2\text{ keV}$ at the center (with a 3D inner temperature of $\sim 1\text{ keV}$ over $r \sim 10\text{--}20\text{ kpc}$), while the entropy profile follows a single power law $K \propto r^{1.4}$ at all radii with no core entropy excess.[^raw]
- **Extreme central cooling time and $t_{\mathrm{cool}}/t_{\mathrm{ff}}$:** The cooling time reaches a minimum of $10\text{ Myr}$ at $r \lesssim 5\text{ kpc}$—an order of magnitude shorter than any other known cluster—and $t_{\mathrm{cool}}/t_{\mathrm{ff}}$ reaches $\sim 1$ within $\sim 5\text{ kpc}$ and remains $< 10$ within $\sim 30\text{ kpc}$.[^raw]
- **Cool [O II] nebula and X-ray absorption:** HST narrow-band imaging reveals a complex $\sim 10^4\text{ K}$ [O II]$\lambda\lambda$3726,3729 filament network extending $\sim 40\text{ kpc}$ south and $\sim 60\text{ kpc}$ north, coincident with $1.2 \times 10^{10}\,M_\odot$ of cool X-ray-absorbing gas along the northern filament (which could accumulate in $\sim 34\text{ Myr}$ at the $\sim 350\,M_\odot\text{ yr}^{-1}$ spectroscopic cooling rate).[^raw]
- **Asymmetric feedback and cocoon shock:** Along the northern jet/filament axis, $t_{\mathrm{cool}}/t_{\mathrm{ff}} \sim 1$ persists along the $\sim 20\text{ kpc}$ filament, whereas in the off-jet direction the ICM entropy is increased by a factor of $\sim 2$, consistent with a cocoon shock.[^raw]
- **Central AGN X-ray spectrum:** The inner $1.5^{\prime\prime}$ spectrum above $2\text{ keV}$ is dominated by a heavily obscured QSO ($N_{\mathrm{H}} \sim 3 \times 10^{23}\text{ cm}^{-2}$ in a simple absorbed power-law fit) with a $\sim 4\sigma$ detection of a rest-frame $6.4\text{ keV}$ Fe K emission line, well-modeled by `MYTorus` with $\sim 10\%$ pileup ($\chi^2/\mathrm{dof} = 1.02$).[^raw]
- **Strong lensing identification of radial arcs:** Strong lensing modeling with `Lenstool` (using 9 multiply imaged sources) constrains the 2D/3D mass profile over $1\text{--}300\text{ kpc}$ and confirms that a previously reported $100\text{ kpc}$ star-forming filament is a lensed background source at $z = 1.513$.[^raw]
- **Thermal bremsstrahlung dominance:** Compton cooling is ruled out as a significant contributor in the Phoenix core, with thermal bremsstrahlung dominating cooling at all radii by several orders of magnitude.[^raw]

## Key Equations & Formalism

- **ICM Entropy Definition and Power-Law Profile:**
  $$K \equiv kT \, n_e^{-2/3} \propto r^{1.4}$$
  where $kT$ is the gas temperature in $\text{keV}$ and $n_e$ is the electron number density in $\text{cm}^{-3}$; the Phoenix cluster entropy profile is well-fit by a single power law of slope $1.4$ across all probed radii without a core floor.[^raw]
- **Multiphase Condensation Criterion:**
  $$\frac{t_{\mathrm{cool}}}{t_{\mathrm{ff}}} \sim 1$$
  where $t_{\mathrm{cool}}$ is the radiative cooling time of the hot ICM and $t_{\mathrm{ff}}$ is the gravitational free-fall time derived from the strong-lensing mass profile; values approaching unity in the inner $\sim 5\text{ kpc}$ and along the $\sim 20\text{ kpc}$ northern filament indicate that buoyancy no longer suppresses thermal instability.[^raw]
- **Eddington-Limited Mechanical Feedback Saturation:**
  $$P_{\mathrm{mech}} \sim 10^{-2} L_{\mathrm{Edd}}$$
  where $P_{\mathrm{mech}}$ is the mechanical jet power and $L_{\mathrm{Edd}}$ is the Eddington luminosity of the central supermassive black hole (following Russell et al. 2013); for an undersized $10^9\,M_\odot$ black hole accreting near Eddington ($\dot{M}_{\mathrm{acc}}/\dot{M}_{\mathrm{Edd}} > 5\%$), mechanical power plateaus at $\sim 10^{45}\text{ erg s}^{-1}$, whereas growth to $10^{10}\,M_\odot$ raises the cap to $\sim 10^{46}\text{ erg s}^{-1}$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift ($z = 0.597$ for Phoenix) | dimensionless |
| $H_0$ | Hubble constant ($70\text{ km s}^{-1}\text{ Mpc}^{-1}$) | $\text{km s}^{-1}\text{ Mpc}^{-1}$ |
| $\Omega_M, \Omega_\Lambda$ | Matter and dark energy density parameters ($0.27, 0.73$) | dimensionless |
| $r$ | Cluster-centric radius | $\text{kpc}$ |
| $kT$ | Intracluster medium gas temperature | $\text{keV}$ |
| $n_e$ | Electron number density | $\text{cm}^{-3}$ |
| $K$ | Gas entropy ($K \equiv kT n_e^{-2/3}$) | $\text{keV cm}^2$ |
| $t_{\mathrm{cool}}$ | Radiative cooling time of the ICM | $\text{Myr}$ |
| $t_{\mathrm{ff}}$ | Gravitational free-fall time | $\text{Myr}$ |
| $N_{\mathrm{H}}$ | Equivalent hydrogen absorbing column density | $\text{cm}^{-2}$ |
| $L_{\mathrm{Edd}}$ | Eddington luminosity of central SMBH | $\text{erg s}^{-1}$ |
| $\dot{M}_{\mathrm{acc}} / \dot{M}_{\mathrm{Edd}}$ | Black hole mass accretion rate in Eddington units | dimensionless |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — 551 ks of ACIS-I observations across 12 OBSIDs (Cycles 12, 15, and 18) yielding $\sim 300{,}000$ counts in $0.7\text{--}7.0\text{ keV}$ for central point-source modeling and 1D/2D thermodynamic mapping.[^raw]
- [Hubble Space Telescope](../entities/hst.md) — ACS/WFC broadband imaging (F475W, F775W, F850LP) and FR601N ramp-filter narrow-band imaging of [O II]$\lambda\lambda$3726,3729 from program GO15315.[^raw]
- **Karl G. Jansky Very Large Array (VLA)** (`entities/vla`, candidate) — High-resolution radio observations detecting kpc-scale radio jets coincident with X-ray cavities.[^raw]
- [CIAO](../entities/ciao.md) — X-ray data reprocessing (v4.10, CALDB v4.8.0) and flare filtering.[^raw]
- [SExtractor](../entities/sextractor.md) — Point-source catalog generation for HST astrometric alignment with `tweakreg` and `AstroDrizzle` (v2.2.4).[^raw]
- **Starburst99** (`entities/starburst99`, candidate) — 10 Myr and 6 Gyr stellar population templates used for pixel-by-pixel SED continuum subtraction of the HST ramp-filter image.[^raw]
- **Lenstool** (`entities/lenstool`, candidate) — Parametric MCMC strong-lensing mass modeling over $1\text{--}300\text{ kpc}$ to compute $t_{\mathrm{ff}}(r)$.[^raw]
- **ChaRT / MARX** (`entities/chart`, candidate) — Ray-tracing and detector-plane PSF simulation of the central QSO for each Chandra OBSID.[^raw]
- **MYTorus / APEC** (`entities/mytorus`, candidate) — X-ray spectral models for the obscured central AGN torus and thermal ICM plasma, respectively.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray dataset (551 ks ACIS-I)
- [Hubble Space Telescope](../entities/hst.md) — Primary optical broadband and [O II] narrow-band dataset
- **Karl G. Jansky Very Large Array (VLA)** (`entities/vla`, candidate) — Radio observations of kpc-scale AGN jets
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — Discovery survey for the Phoenix cluster (SPT-CLJ2344-4243)
- [XMM-Newton](../entities/xmm-newton.md) — Prior RGS spectroscopic cooling-rate measurements ($\sim 500\,M_\odot\text{ yr}^{-1}$)
- [CIAO](../entities/ciao.md) — Chandra X-ray reduction pipeline
- [SExtractor](../entities/sextractor.md) — Source detection for HST image registration
- [JWST](../entities/jwst.md) — Future facility noted for mapping $10^5\text{--}10^6\text{ K}$ gas (alongside proposed **Athena** and **Lynx** missions)

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Mechanical radio-mode and radiative quasar-mode AGN feedback, cocoon shocks, and Eddington-limited feedback saturation
- **Cooling Flows** (`concepts/cooling-flows`, candidate) — Homogeneous steady-state cooling flow profiles and radiative losses in cluster cores
- **Multiphase Condensation** (`concepts/multiphase-condensation`, candidate) — Thermal instability triggered when $t_{\mathrm{cool}}/t_{\mathrm{ff}} \sim 1$ via buoyant uplift and turbulence
- [Navarro-Frenk-White (NFW) Profile](../concepts/nfw-profile.md) — Combined with a pseudo-isothermal sphere to model the 3D radial mass profile for $t_{\mathrm{ff}}(r)$
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Extreme central starburst ($500\text{--}800\,M_\odot\text{ yr}^{-1}$) and central SMBH growth in Phoenix
- **Strong Gravitational Lensing** (`concepts/strong-lensing`, candidate) — Multiple-image mass reconstruction and identification of a $z = 1.513$ radial arc

## Limitations & Caveats

- Because the central type-II QSO dominates the X-ray emission within the inner $\sim 10\text{ kpc}$ and contributes PSF wings out to $r < 1500\text{ kpc}$, thermodynamic measurements at small radii depend on accurate `MYTorus` + `ChaRT`/`MARX` point-source and pileup ($\sim 10\%$) modeling.[^raw]
- The Eddington-saturation explanation for why Phoenix cools rapidly—positing an initially undersized central supermassive black hole resulting from rapid cool-core growth during mergers—remains speculative without direct black hole mass measurements across a large sample of clusters spanning a range of cooling efficiencies.[^raw]
- Current X-ray and optical observations probe the $\sim 10^7\text{ K}$ hot ICM and $\sim 10^4\text{ K}$ warm ionized gas, leaving the intermediate $10^5\text{--}10^6\text{ K}$ mixing-layer phase unmapped pending future observatories such as *Athena*, *Lynx*, and [JWST](../entities/jwst.md).[^raw]

## Key Figures

- `hst_rgb.pdf` — HST ACS/WFC three-color (F475W, F775W, F850LP) image of the Phoenix cluster core showing the central giant elliptical galaxy, dusty starburst, and lensed radial arcs.[^raw]
- `hst_oii.pdf` — Continuum-subtracted HST [O II]$\lambda\lambda$3726,3729 narrow-band image revealing complex warm-ionized filaments extending $\sim 40\text{ kpc}$ south and $\sim 60\text{ kpc}$ north along the X-ray cavity axis.[^raw]
- `nucspec.pdf` — Observed-frame Chandra X-ray spectrum of the inner $1.5^{\prime\prime}$, decomposed into $<2\text{ keV}$ thermal ICM emission (`apec`) and $>2\text{ keV}$ obscured AGN emission (`MYTorus` with $6.4\text{ keV}$ Fe K line).[^raw]
- `Kprof.pdf` — One-dimensional radial entropy profile $K(r)$ of the Phoenix cluster core.[^raw]
- `Kprof_wedges.pdf` — Azimuthal wedge radial entropy profiles comparing jet and off-jet directions.[^raw]
- `excess_entropy.pdf` — Radial excess entropy comparison relative to pure-cooling expectations.[^raw]
- `tctff_v2.pdf` — Radial profile of the cooling-to-freefall time ratio $t_{\mathrm{cool}}/t_{\mathrm{ff}}$.[^raw]
- `tctff_teddy.pdf` — Comparison of $t_{\mathrm{cool}}/t_{\mathrm{ff}}$ across sectors or models.[^raw]
- `dmdt_voit11_wlabels.pdf` — Mass cooling/deposition rate profile compared against Voit (2011) models.[^raw]
- `compton_both.pdf` — Comparison of Compton cooling versus thermal bremsstrahlung cooling rates.[^raw]
- `cavims_v2.pdf` — X-ray cavity imaging in the Phoenix cluster core.[^raw]
- `multiband_image.pdf` — Multi-wavelength composite image of the Phoenix core (X-ray, optical, radio).[^raw]
- `nH.pdf` — Radial profile of X-ray absorbing column density $N_{\mathrm{H}}$.[^raw]
- `nHzmap.pdf` — Two-dimensional map of intrinsic X-ray absorbing column density $N_{\mathrm{H}}$ highlighting the northern cool-gas filament.[^raw]
- `specmaps_zoom.pdf` — Zoomed two-dimensional WVT-binned X-ray thermodynamic maps of the inner cluster core.[^raw]

[^raw]: McDonald, M. (2019). "Anatomy of a Cooling Flow: The Feedback Response to Pure Cooling in the Core of the Phoenix Cluster." 2019ApJ...885...63M.
