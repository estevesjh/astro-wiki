---
type: Source
title: "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters"
description: "Stacks eROSITA eFEDS X-ray photons around z < 0.2 GAMA galaxy groups using a total-luminosity halo mass proxy calibrated on Magneticum mocks to measure average surface brightness profiles and the L_X-M relation across three decades in mass."
tags: ["galaxy-groups", "x-ray-stacking", "baryonic-feedback"]
aliases: ["2025A&A...704A.278P", "2411.17120"]
bibcode: "2025A&A...704A.278P"
arxiv: "2411.17120"
doi: "10.1051/0004-6361/202453255"
year: 2025
first_author: "Popesso, P."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:15:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025A&A...704A.278P"
sources:
  - id: "raw"
    resource: "../../raw/2025A&A...704A.278P"
    title: "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters"
    author: "human:popesso"
    last_modified: "2025-01-01T00:00:00Z"
---

# Popesso (2025): Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters

## Summary

This paper measures the average X-ray properties of galaxy groups and clusters at $z < 0.2$ across the widest halo mass range probed to date, bridging Milky Way-like halos to poor clusters ($M_{200} \sim 10^{14}\,M_{\odot}$). Using X-ray stacking in the 140 deg$^2$ [eROSITA](../entities/erosita.md) Performance Verification eFEDS field ($\sim 2.5\text{ ks}$ unvignetted exposure, $\sim 11$ million photons) around optically selected [GAMA](../entities/gama.md) galaxy groups, the authors overcome eROSITA's low individual detection fraction below $10^{14}\,M_{\odot}$. To avoid selection biases and low-richness systematics associated with velocity-dispersion masses ($M_{\mathrm{fof}}$) and richness cuts, they adopt a halo mass proxy ($M_{\mathrm{lum}}$) based on total $r$-band group optical luminosity.[^raw]

To validate every step of the selection and stacking pipeline, the analysis is mirrored on a synthetic $30 \times 30\text{ deg}^2$ light-cone up to $z = 0.2$ from the [Magneticum](../entities/magneticum.md) hydrodynamical simulation, incorporating GAMA-like magnitude limits ($r < 19.8$), spectroscopic completeness ($95\%$), catastrophic redshift failures ($5\%$), and mock eROSITA observations. This mock framework quantifies optical group completeness, contamination, center offsets, and X-ray contamination from low-luminosity AGN and X-ray binaries (XRBs).[^raw]

The authors present average X-ray surface brightness profiles in six halo mass bins and new measurements of the $L_{X,500}-M_{500}$ and $L_{X,200}-M_{200}$ scaling relations. A single power law fits the $L_X-M$ relation across three decades in halo mass with a slope significantly flatter than self-similar expectations, highlighting the role of non-gravitational baryonic feedback. While [Magneticum](../entities/magneticum.md) reproduces the observed gas distribution across the full mass range—unlike simulations calibrated on $z=0$ galaxy properties such as [EAGLE](../entities/eagle.md), [IllustrisTNG](../entities/illustristng.md), [SIMBA](../entities/simba.md), and [FLAMINGO](../entities/flamingo.md)—an unresolved tension remains between simulation predictions and prior observations regarding whether X-ray undetected groups have higher or lower dark matter concentrations than detected ones.[^raw]

## Key Claims & Measurements

- **Cosmology & Samples:** Assumes Flat $\Lambda$CDM with $H_0 = 67.74\text{ km s}^{-1}\text{ Mpc}^{-1}$ and $\Omega_m(z=0) = 0.3089$; uses $\sim 7500$ [GAMA](../entities/gama.md) groups and pairs ($r = 19.8$ mag limit, $\sim 95\%$ completeness) stacked on $\sim 11$ million [eROSITA](../entities/erosita.md) eFEDS photons over $140\text{ deg}^2$.[^raw]
- **Mock Catalog Fidelity:** In the [Magneticum](../entities/magneticum.md) GAMA-like mock, optical group completeness remains $>90\%$ down to $M_{200} \sim 10^{13.5}\,M_{\odot}$ and $80\%$ at $M_{200} \sim 10^{12.5}\,M_{\odot}$, while contamination from spurious detections stays $<10\%$ across the entire mass range.[^raw]
- **Single Power-Law $L_{X,200}-M_{200}$ Relation:** Fitting data above $M_{200} = 10^{13}\,M_{\odot}$ yields a single power law significantly flatter than self-similar scaling, with no evidence for a break or double power law up to $M_{200} \sim 10^{15}\,M_{\odot}$: $L_{X,200} = 10^{22.19 \pm 0.05} \times (M_{200}/M_{\odot})^{1.47 \pm 0.03}$.[^raw]
- **Drivers of Scatter in $L_X-M$:** At fixed halo mass, systems undetected in eFEDS exhibit lower central gas concentration than detected systems, matching [Magneticum](../entities/magneticum.md) predictions and confirming that gas concentration drives scatter in the $L_X-M$ relation.[^raw]
- **Dark Matter Concentration Discrepancy:** [Magneticum](../entities/magneticum.md) predicts that X-ray undetected groups at fixed halo mass have *higher* dark matter concentration (older, more relaxed, AGN-feedback-shaped halos), whereas previous observational dynamical findings in Popesso et al. (2024) indicated *lower* dark matter concentration for undetected groups.[^raw]
- **Hydrodynamical Simulation Comparison:** [Magneticum](../entities/magneticum.md) (anchored only to the Magorrian relation, not $z=0$ galaxy properties) matches the observed $L_{X,500}-M_{500}$ relation within $1\sigma$ across three decades of halo mass, though it produces overly massive central galaxies. In contrast, [EAGLE](../entities/eagle.md), [IllustrisTNG](../entities/illustristng.md), and [FLAMINGO](../entities/flamingo.md) overestimate X-ray luminosity in massive groups/poor clusters, while [SIMBA](../entities/simba.md) predicts a much steeper relation (overestimating clusters and underestimating low-mass groups).[^raw]

## Key Equations & Formalism

- **Best-fit $L_{X,200}-M_{200}$ Scaling Relation** (fitted above $M_{200} = 10^{13}\,M_{\odot}$):
  $$L_{X,200} = 10^{22.19 \pm 0.05} \times \left(\frac{M_{200}}{M_{\odot}}\right)^{1.47 \pm 0.03}$$
  where $L_{X,200}$ is the X-ray luminosity within $r_{200}$ and $M_{200}$ is the halo mass within $r_{200}$.[^raw]

- **Halo Mass Proxy Residual:**
  $$\Delta = \log(M_{\mathrm{lum}}) - \log(M_{200})$$
  where $M_{\mathrm{lum}}$ is the halo mass proxy inferred from total $r$-band group optical luminosity and $M_{200}$ is the true input halo mass in the [Magneticum](../entities/magneticum.md) mock.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $L_{X,200}$ | X-ray luminosity within $r_{200}$ | erg s$^{-1}$ |
| $L_{X,500}$ | X-ray luminosity within $r_{500}$ | erg s$^{-1}$ |
| $M_{200}$ | Halo mass within $r_{200}$ | $M_{\odot}$ |
| $M_{500}$ | Halo mass within $r_{500}$ | $M_{\odot}$ |
| $M_{\mathrm{fof}}$ | Friends-of-Friends dynamical mass from velocity dispersion | $M_{\odot}$ |
| $M_{\mathrm{lum}}$ | Halo mass proxy from total $r$-band group luminosity | $M_{\odot}$ |
| $r_{200}$ | Halo radius enclosing 200 times reference density | kpc / Mpc |
| $r_{500}$ | Halo radius enclosing 500 times critical density | kpc / Mpc |
| $\sigma_v$ | Group galaxy velocity dispersion | km s$^{-1}$ |
| $T_X$ | Intra-group medium X-ray gas temperature | keV |
| $H_0$ | Hubble constant ($67.74$) | km s$^{-1}$ Mpc$^{-1}$ |
| $\Omega_m(z=0)$ | Present-day matter density parameter ($0.3089$) | dimensionless |

## Data, Mocks & Tools Used

- [eROSITA](../entities/erosita.md) — Early Data Release (EDR) event file of the eFEDS Performance Verification survey ($140\text{ deg}^2$, $\sim 2.5\text{ ks}$ exposure) used for X-ray stacking.[^raw]
- [eSASS](../entities/esass.md) — German eROSITA consortium software system used to process the eROSITA data.[^raw]
- [GAMA](../entities/gama.md) — Spectroscopic galaxy survey and optically selected Friends-of-Friends group catalog ($\sim 7500$ groups and pairs at $z < 0.2$, $r < 19.8$) used as the stacking prior.[^raw]
- [Magneticum](../entities/magneticum.md) — Cosmological hydrodynamical simulation (run with [P-GADGET3](../entities/p-gadget3.md)) providing the $30 \times 30\text{ deg}^2$ light-cone up to $z=0.2$ for mock GAMA catalogs and synthetic eROSITA observations.[^raw]
- [SubFind](../entities/subfind.md) — Halo and subhalo finder used to construct galaxy and halo catalogs in Magneticum.[^raw]
- **Phox** (`entities/phox`, candidate) — X-ray photon simulator used to generate synthetic eROSITA events from Magneticum groups and clusters.[^raw]
- [IllustrisTNG](../entities/illustristng.md), [FLAMINGO](../entities/flamingo.md), [EAGLE](../entities/eagle.md), [SIMBA](../entities/simba.md) — Hydrodynamical simulations compared against the observed $L_{X,500}-M_{500}$ scaling relation.[^raw]

## Entities Mentioned

- [eROSITA](../entities/erosita.md) — Soft X-ray instrument aboard SRG; primary X-ray dataset (eFEDS) and eRASS:1 context.[^raw]
- [GAMA](../entities/gama.md) — Galaxy And Mass Assembly spectroscopic survey providing the prior group catalog.[^raw]
- [Magneticum](../entities/magneticum.md) — Hydrodynamical simulation used for mock validation and $L_X-M$ comparison.[^raw]
- [IllustrisTNG](../entities/illustristng.md) — Hydrodynamical simulation compared in the $L_{X,500}-M_{500}$ plane.[^raw]
- [FLAMINGO](../entities/flamingo.md) — Hydrodynamical simulation compared in the $L_{X,500}-M_{500}$ plane.[^raw]
- [BAHAMAS](../entities/bahamas.md) — Hydrodynamical simulation (BahamasXL) cited in the context of single-mode AGN feedback models.[^raw]
- [EAGLE](../entities/eagle.md) — Hydrodynamical simulation compared in the $L_{X,500}-M_{500}$ plane.[^raw]
- [SIMBA](../entities/simba.md) — Hydrodynamical simulation compared in the $L_{X,500}-M_{500}$ plane.[^raw]
- [ROSAT](../entities/rosat.md) / [RASS](../entities/rass.md) — Previous X-ray all-sky survey used in earlier stacking studies of groups and clusters.[^raw]
- [SDSS](../entities/sdss.md) — Optical survey used in prior stacking studies and photometric band definitions ($u, g, r, i, z$).[^raw]
- [redMaPPer](../entities/redmapper.md) — Optical cluster finder referenced for prior RASS stacking constraints.[^raw]
- [Planck](../entities/planck.md) — Source of the adopted Flat $\Lambda$CDM cosmological parameters.[^raw]
- [KiDS](../entities/kids.md) / [WISE](../entities/wise.md) — Multi-wavelength imaging surveys supporting the GAMA regions.[^raw]

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback expelling hot gas from group potentials, flattening the $L_X-M$ slope below self-similar predictions.[^raw]
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Selection effects from velocity-dispersion mass proxies and richness cuts avoided by using total $r$-band luminosity ($M_{\mathrm{lum}}$).[^raw]
- [Miscentering](../concepts/miscentering.md) — Positional offsets ($\Delta\mathrm{RA}$, $\Delta\mathrm{Dec}$) between optically identified group centers and true input halo centers tested in mocks.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Mass profile combined with the concentration-mass relation to convert $M_{200}$ and $r_{200}$ estimates to $M_{500}$ and $r_{500}$.[^raw]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — Magneticum AGN halo occupation and conditional X-ray luminosity function used to model AGN contamination.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — Contrasted against total optical luminosity as a binning proxy for X-ray stacking.[^raw]
- [Galaxy Stellar Mass Function](../concepts/stellar-mass-function.md) — Used as a calibration benchmark in hydrodynamical simulations and discussed regarding the overproduction of massive central galaxies in Magneticum.[^raw]

## Limitations & Caveats

- **Mass Proxy Calibration & Conversion:** $M_{200}$ and $r_{200}$ are inferred from total $r$-band luminosity using the scaling relation of Popesso et al. (2005), and $M_{500}$/$r_{500}$ rely on assuming an NFW profile with the Dutton & Macciò (2014) concentration-mass relation.[^raw]
- **AGN & XRB Contamination:** Stacked X-ray surface brightness profiles require model-dependent corrections for low-luminosity AGN and X-ray binary emission calibrated against the Magneticum AGN halo occupation model.[^raw]
- **Sample Volume & Dark Matter Concentration Tension:** eFEDS covers $140\text{ deg}^2$ at $z < 0.2$; resolving the contradiction between Magneticum's higher dark matter concentration in undetected groups and the lower concentration inferred in Popesso et al. (2024) requires larger statistical samples across the eRASS footprint.[^raw]
- **Galaxy-Gas Calibration Tradeoff in Simulations:** Simulations calibrated on $z=0$ galaxy properties fail to match the observed group gas content, while Magneticum matches gas properties across three decades in mass but overproduces massive central galaxies at the high-mass end of the GSMF.[^raw]

## Key Figures

- `summary.png` — Three-panel validation of the Magneticum GAMA-like mock group catalog showing completeness and contamination (left), $M_{\mathrm{lum}}$ vs. input $M_{200}$ and residuals $\Delta$ (center), and $\Delta\mathrm{RA}$–$\Delta\mathrm{Dec}$ optical centering offsets in kpc (right).[^raw]
- `sim.png` — Comparison of the observed $L_{X,500}-M_{500}$ scaling relation against predictions from Magneticum, EAGLE, IllustrisTNG, SIMBA, and FLAMINGO.[^raw]
- `average_lx.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `concentration_NFW.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `det_vs_undet.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `kurtosis.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `lx_mass.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `stack_test.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `tinker.png` — Extracted paper figure (details in truncated middle section).[^raw]
- `zhang_profile.png` — Extracted paper figure (details in truncated middle section).[^raw]

[^raw]: Popesso, P. (2025). "Average X-ray properties of galaxy groups: From Milky Way-like halos to massive clusters." 2025A&A...704A.278P.
