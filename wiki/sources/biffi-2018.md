---
type: Source
title: "AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations"
description: "Models AGN X-ray emission with torus obscuration in the Magneticum Pathfinder Simulation using PHOX and SIXTE to predict AGN luminosity functions and eROSITA galaxy-cluster flux contamination out to redshift z ~ 2."
tags: ["cluster-astrophysics", "x-ray-agn", "cosmological-simulations"]
aliases: ["2018MNRAS.481.2213B", "1804.01096"]
bibcode: "2018MNRAS.481.2213B"
arxiv: "1804.01096"
doi: "10.1093/mnras/sty2436"
year: 2018
first_author: "Biffi, V."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:37Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.481.2213B"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.481.2213B"
    title: "AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations"
    author: "human:biffi"
    last_modified: "2018-01-01T00:00:00Z"
---

# Biffi (2018): AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations

## Summary
This study models the X-ray emission of supermassive black holes (SMBHs) in the *Magneticum Pathfinder Simulation* ($352\,h^{-1}\,\mathrm{Mpc}$ comoving volume) to evaluate both the statistical evolution of the Active Galactic Nuclei (AGN) population and the contamination of galaxy-cluster intra-cluster medium (ICM) X-ray fluxes in future eROSITA observations.[^raw] Bolometric AGN luminosities are computed from simulated black hole masses and accretion rates using both a standard constant-efficiency prescription ($\varepsilon_r = 0.1$) and a black hole accretion rate (BHAR)-dependent radiatively efficient/inefficient scheme, then converted to intrinsic soft ($0.5\text{--}2\,\mathrm{keV}$, SXR) and hard ($2\text{--}10\,\mathrm{keV}$, HXR) X-ray luminosities via template-based bolometric corrections.[^raw]

To enable direct comparison with observations, synthetic X-ray photon lists are generated with the PHOX simulator incorporating an observationally motivated torus column-density distribution and a luminosity- and redshift-dependent Compton-thick obscuration fraction.[^raw] The resulting absorbed SXR and HXR AGN luminosity functions (LFs) reproduce observational constraints up to $z \sim 2$, with a residual discrepancy in the SXR LF at $z = 2.3$.[^raw]

Using full 10\,ks pointed eROSITA mock observations generated with PHOX and SIXTE for simulated clusters with $M_{500} > 3 \times 10^{13}\,h^{-1}\,M_\odot$ over $0 \lesssim z \lesssim 2$, the paper quantifies how often central or projected AGN outshine the diffuse ICM.[^raw] While AGN contamination is small at low redshift ($z \lesssim 0.3$), at $z \sim 1\text{--}1.5$ AGN counts frequently dominate the observed SXR flux of low- and intermediate-mass clusters, whereas massive clusters ($M_{500} > 10^{14}\,h^{-1}\,M_\odot$) remain predominantly ICM-dominated except in $15\text{--}25\%$ of cases at $z \sim 1\text{--}1.2$.[^raw]

## Key Claims & Measurements
- **Simulation & Cosmology:** Uses a *Magneticum Pathfinder* high-resolution run ($2 \times 1564^3$ initial particles in a $352\,h^{-1}\,\mathrm{Mpc}$ box; $m_{\rm DM} = 6.9 \times 10^8\,h^{-1}\,M_\odot$, $m_{\rm g} = 1.4 \times 10^8\,h^{-1}\,M_\odot$) assuming WMAP-7 cosmology ($h_0 = 0.704$, $\Omega_m = 0.272$, $\Omega_\Lambda = 0.728$, $n = 0.963$, $\sigma_8 = 0.809$).[^raw]
- **Bolometric & X-ray AGN LFs:** The simulated bolometric AGN LF matches observations in the range $0.47 < z < 2$ (tending to overestimate low-luminosity sources at $z > 1$), and the absorbed SXR ($0.5\text{--}2\,\mathrm{keV}$) and HXR ($2\text{--}10\,\mathrm{keV}$) LFs reproduce observed LFs up to $z \sim 2$ once torus absorption and a luminosity-/redshift-dependent obscuration fraction are included, though a discrepancy persists for the SXR LF at $z = 2.3$.[^raw]
- **Low-Redshift Cluster Contamination ($z \lesssim 0.3$):** For clusters with $M_{500} > 3 \times 10^{13}\,h^{-1}\,M_\odot$, only $\sim 5\text{--}10\%$ have projected AGN X-ray flux within $R_{500}$ comparable to or exceeding the total ICM flux.[^raw]
- **High-Redshift SXR Contamination ($z \sim 1\text{--}1.5$):** For $20\text{--}40\%$ of clusters with $M_{500} > 3 \times 10^{13}\,h^{-1}\,M_\odot$, AGN photon counts in the observed SXR band exceed the entire ICM counts by more than a factor of 2.[^raw]
- **Extreme AGN-Dominated Fraction ($z \sim 1\text{--}1.5$):** Total AGN+ICM flux exceeds ICM-only flux by more than a factor of 5 in $20\text{--}45\%$ of clusters, and in the observed SXR band $\sim 34\%$ of clusters have AGN+ICM flux at least 10 times larger than the ICM flux alone (consistent with central AGN within 5% of the virial radius emitting up to $10\times$ the ICM $L_X$).[^raw]
- **Massive Cluster Subsample ($M_{500} \gtrsim 10^{14}\,M_\odot$):** The vast majority of massive clusters are not AGN-dominated, except for $15\text{--}25\%$ of systems at $z \sim 1\text{--}1.2$ (among sources with $\ge 20$ SXR counts in 10\,ks) where the AGN count rate exceeds the ICM count rate by $f_{\rm cts} \gtrsim 5$.[^raw]
- **eROSITA Resolution Context:** In scanning mode, eROSITA has a large PSF Half-Energy Width ($\sim 26\text{--}28''$ average, $28''$ soft band, $\sim 40''$ hard band; point-source positional accuracy $\sim 7\text{--}15''$), making it difficult to separate central cool-core ICM peaks from BCG AGN at high redshift.[^raw]

## Key Equations & Formalism
- **Standard AGN bolometric luminosity:**
  $$L_{\rm rad} = \varepsilon_r \dot{M} c^2$$
  where $\varepsilon_r = 0.1$ is the radiative efficiency and $\dot{M}$ is the black hole mass accretion rate.[^raw]
- **BHAR-dependent radiatively efficient/inefficient luminosity (Churazov et al. 2005 scheme):**
  $$\frac{L_{\rm rad}}{L_{\rm Edd}} = \begin{cases} \varepsilon_r \left(10 \frac{\dot{M}}{\dot{M}_{\rm Edd}}\right), & \text{if } \mathrm{BHAR} > 0.1 \\ \varepsilon_r \left(10 \frac{\dot{M}}{\dot{M}_{\rm Edd}}\right)^2, & \text{if } \mathrm{BHAR} < 0.1 \end{cases}$$
  where $\mathrm{BHAR} = \dot{M}/\dot{M}_{\rm Edd}$, $L_{\rm Edd} = \frac{4\pi G m_p c}{\sigma_t} M_{\rm BH}$, and $\dot{M}_{\rm Edd} = \frac{L_{\rm Edd}}{\varepsilon_r c^2}$; a modified transition at $\mathrm{BHAR} = 0.05$ with coefficient $14.1$ in the quadratic branch is also tested.[^raw]
- **Intrinsic X-ray bolometric corrections (Marconi et al. 2004, valid for $8.5 < \log(L_{\rm bol}/L_\odot) < 13$):**
  $$\log(L_{\rm HXR}/L_{\rm bol}) = -1.54 - 0.24\mathcal{L} - 0.012\mathcal{L}^2 + 0.0015\mathcal{L}^3$$
  $$\log(L_{\rm SXR}/L_{\rm bol}) = -1.65 - 0.22\mathcal{L} - 0.012\mathcal{L}^2 + 0.0015\mathcal{L}^3$$
  where $\mathcal{L} = \log(L_{\rm bol}/L_\odot) - 12$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{\rm rad}$, $L_{\rm bol}$ | AGN bolometric radiated luminosity | $\mathrm{erg\,s^{-1}}$ or $L_\odot$ |
| $\varepsilon_r$ | Black hole radiative efficiency | dimensionless ($\varepsilon_r = 0.1$) |
| $\dot{M}$ | Black hole mass accretion rate | $M_\odot\,\mathrm{yr^{-1}}$ / simulation units |
| $\mathrm{BHAR}$ | Eddington-normalized accretion rate ($\dot{M}/\dot{M}_{\rm Edd}$) | dimensionless |
| $L_{\rm Edd}$, $\dot{M}_{\rm Edd}$ | Eddington luminosity and Eddington accretion rate | $\mathrm{erg\,s^{-1}}$, $M_\odot\,\mathrm{yr^{-1}}$ |
| $M_{\rm BH}$ | Supermassive black hole mass | $M_\odot$ |
| $L_{\rm SXR}$ | Soft X-ray luminosity ($0.5\text{--}2\,\mathrm{keV}$) | $\mathrm{erg\,s^{-1}}$ |
| $L_{\rm HXR}$ | Hard X-ray luminosity ($2\text{--}10\,\mathrm{keV}$) | $\mathrm{erg\,s^{-1}}$ |
| $M_{500}$, $R_{500}$ | Cluster mass and radius within overdensity $500\rho_c$ | $h^{-1}\,M_\odot$ (or $M_\odot$), $\mathrm{kpc}$/$\mathrm{Mpc}$ |
| $f_{\rm cts}$ | Ratio of AGN to ICM X-ray photon count rates | dimensionless |

## Data, Mocks & Tools Used
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical simulation suite ($352\,h^{-1}\,\mathrm{Mpc}$ high-resolution box) providing dark matter, gas, and SMBH populations.[^raw]
- [Gadget-3](../entities/gadget-3.md) — Parallel TreePM-SPH hydrodynamical code used to run the *Magneticum* simulation.[^raw]
- **PHOX** (`entities/phox`, candidate) — X-ray photon simulator used to generate synthetic ICM and torus-obscured AGN X-ray emission.[^raw]
- **SIXTE** (`entities/sixte`, candidate) — Instrument simulator used to produce 10\,ks pointed mock [SRG/eROSITA](../entities/erosita.md) observations.[^raw]
- [XSPEC](../entities/xspec.md) — X-ray spectral fitting package whose embedded models are used for AGN spectral modelling.[^raw]

## Entities Mentioned
- [Magneticum](../entities/magneticum.md) — Primary cosmological hydrodynamical simulation analyzed.[^raw]
- [SRG/eROSITA](../entities/erosita.md) — Target X-ray survey instrument for mock cluster/AGN contamination predictions.[^raw]
- [WMAP](../entities/wmap.md) — 7-year CMB cosmology adopted in the simulation.[^raw]
- [ROSAT](../entities/rosat.md) — Referenced via optical red-sequence follow-up of ROSAT X-ray AGN to identify hidden clusters.[^raw]
- [XMM-Newton](../entities/xmm-newton.md) — Referenced via comparative mock X-ray AGN clustering studies.[^raw]
- [OWLS / cosmo-OWLS](../entities/owls.md) — Simulation suite used in comparative AGN X-ray LF and clustering studies.[^raw]
- [SDSS](../entities/sdss.md) — Referenced via planned SDSS-V spectroscopic follow-up of eROSITA X-ray sources.[^raw]
- [4MOST](../entities/4most.md) — Planned spectroscopic follow-up survey for eROSITA X-ray AGN identification.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Host galaxies of central cluster SMBHs where AGN outbursts can mimic or mask cool-core X-ray peaks.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback regulating ICM cooling flows, core entropy, and star formation.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — High-redshift cluster detection completeness and AGN-induced selection bias for X-ray surveys.[^raw]
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining X-ray detections with optical red-sequence overdensities and spectroscopic follow-up to recover AGN-contaminated clusters.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Analogous survey selection bias when AGN-dominated clusters are misclassified as point sources and omitted from X-ray cluster catalogs.[^raw]

## Limitations & Caveats
- Sub-grid time-scales for gas accretion onto SMBHs are much shorter than cosmological simulation time-steps, so simulated AGN luminosities must be interpreted statistically rather than on an object-by-object instantaneous basis.[^raw]
- The assumed torus column-density distribution and luminosity-/redshift-dependent obscuration fraction moderately affect the predicted absorbed LFs and contamination fractions.[^raw]
- A residual discrepancy remains between the simulated and observed SXR AGN luminosity function at $z = 2.3$.[^raw]
- Mock eROSITA images in the appendix use pointed 10\,ks SIXTE setups (without background and projected along the full $500\,\mathrm{Mpc}$ box) rather than scanning-mode survey observations, where off-axis PSF degradation yields an effective $\sim 28''$ ($\sim 40''$) Half-Energy Width in the soft (hard) band.[^raw]

## Key Figures
- `fig_sim_56.eps` — Mock 10\,ks eROSITA image of a simulated cluster at $z = 1$ (ICM+AGN vs. ICM-only, full FoV and central zoom) where the ICM dominates over the AGN.[^raw]
- `fig_sim_84.eps` — Mock 10\,ks eROSITA image of a simulated cluster at $z = 0.62$ (ICM+AGN vs. ICM-only, full FoV and central zoom) where the ICM dominates over the AGN.[^raw]
- `fig_sim_56_agn.eps` — Mock 10\,ks eROSITA image of an AGN-dominated simulated cluster at $z = 1$, illustrating the sharp central surface-brightness excess when AGN emission is included.[^raw]
- `fig_sim_84_agn.eps` — Mock 10\,ks eROSITA image of an AGN-dominated simulated cluster at $z = 0.62$, illustrating central AGN dominance over the diffuse ICM.[^raw]

[^raw]: Biffi, V. (2018). "AGN contamination of galaxy-cluster thermal X-ray emission: predictions for eRosita from cosmological simulations." 2018MNRAS.481.2213B.
