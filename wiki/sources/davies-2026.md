---
type: Source
title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
description: "Presents predictions for the halo gas mass fraction–halo mass relation in the COLIBRE cosmological hydrodynamical simulations, comparing fiducial thermal and hybrid thermal/jet AGN feedback models against X-ray, kSZ, and contemporary simulation benchmarks."
tags: ["galaxy-formation", "baryonic-feedback", "cosmological-simulations"]
aliases: ["2026arXiv260727319D", "2607.27319"]
bibcode: "2026arXiv260727319D"
arxiv: "2607.27319"
doi: "10.48550/arXiv.2607.27319"
year: 2026
first_author: "Davies, Jonathan J."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:19:44Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260727319D"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260727319D"
    title: "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations"
    author: "human:davies"
    last_modified: "2026-01-01T00:00:00Z"
---

# Davies (2026): The influence of feedback on the baryonic content of haloes in the COLIBRE simulations

## Summary
This paper investigates the relationship between halo gas mass fraction and halo mass ($f_{\rm gas}^{200}-M_{200}$) in the COLIBRE suite of cosmological hydrodynamical simulations, run with the {\sc Swift} code using the {\sc Sphenix} SPH scheme and a [DES Year 3](../entities/des-y3.md) $\Lambda$CDM cosmology.[^raw] Unlike its predecessor EAGLE, COLIBRE models a cold, multiphase interstellar medium (ISM) down to $\approx 10\ {\rm K}$ via the \textsc{chimes} non-equilibrium chemical network coupled to a dust grain evolution model, alongside updated subgrid prescriptions for supernova (SN) and active galactic nucleus (AGN) feedback.[^raw] The authors examine simulations at three mass resolutions (m7, m6, m5) in volumes up to $400\ {\rm cMpc}$ (`L400m7`, `L200m6`, `L025m5`) and compare the fiducial thermal AGN feedback model against an alternative hybrid thermal/jet AGN feedback model (`L200m7h`, `L100m6h`), both independently calibrated to reproduce the present-day galaxy stellar mass function and galaxy size–mass relation.[^raw]

The resulting $f_{\rm gas}^{200}-M_{200}$ relation in COLIBRE is non-monotonic: SN feedback depletes dwarf-galaxy haloes ($M_{200} \lesssim 10^{11}\ {\rm M}_\odot$), gas fractions peak at $M_{200} \sim 10^{11.5-12}\ {\rm M}_\odot$, expulsive AGN feedback drives a minimum at $M_{200} \sim 10^{12.5-13}\ {\rm M}_\odot$, and fresh accretion plus re-accretion of previously expelled gas cause gas fractions to rise again at $M_{200} \gtrsim 10^{13}\ {\rm M}_\odot$.[^raw] At m6 resolution, the fiducial COLIBRE model matches group and cluster gas fractions derived from [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) data, whereas the hybrid AGN model injects $\approx 25\%$ more total AGN energy by $z=0$ and couples more effectively to the circumgalactic medium via jets, yielding lower gas fractions in better agreement with recent [SRG/eROSITA](../entities/erosita.md) stacking analyses and kinetic Sunyaev-Zel'dovich (kSZ) + baryonification constraints.[^raw]

## Key Claims & Measurements
- **Adopted Cosmology:** COLIBRE adopts the [DES Year 3](../entities/des-y3.md) `3x2pt + all external constraints` $\Lambda$CDM cosmology: $\Omega_{{\rm M},0} = 0.306$, $\Omega_{{\rm b},0} = 0.0486$, $\sigma_8 = 0.807$, $h = 0.681$, $n_{\rm s} = 0.967$, and a single massive neutrino species of mass $0.06\ {\rm eV}$, initialized at $z=63$.[^raw]
- **Resolution Levels & Volumes:** The suite spans three resolution levels with $4\times$ more dark matter particles than baryonic particles: m7 ($m_{\rm gas}=1.47\times10^7\ {\rm M}_\odot$, $m_{\rm DM}=1.94\times10^7\ {\rm M}_\odot$; `L400m7` and `L200m7h`), m6 ($m_{\rm gas}=1.8\times10^6\ {\rm M}_\odot$, $m_{\rm DM}=2.4\times10^6\ {\rm M}_\odot$; `L200m6` and `L100m6h`), and m5 ($m_{\rm gas}=2.3\times10^5\ {\rm M}_\odot$, $m_{\rm DM}=3.0\times10^5\ {\rm M}_\odot$; `L025m5`).[^raw]
- **Non-Monotonic $f_{\rm gas}^{200}-M_{200}$ Shape:** $f_{\rm gas}^{200}$ is low for $M_{200} \lesssim 10^{11}\ {\rm M}_\odot$ due to SN expulsion, peaks at $M_{200} \sim 10^{11.5-12}\ {\rm M}_\odot$, drops to a minimum at $M_{200} \sim 10^{12.5-13}\ {\rm M}_\odot$ due to AGN feedback, and rises for $M_{200} \gtrsim 10^{13}\ {\rm M}_\odot$ as AGN expulsion becomes less efficient and gas is re-accreted.[^raw]
- **Multiphase Gas Breakdown:** Gas from $T \sim 10\ {\rm K}$ to $\gtrsim 10^7\ {\rm K}$ contributes significantly for $M_{200} \lesssim 10^{12.5}\ {\rm M}_\odot$; cold gas ($T \lesssim 10^4\ {\rm K}$) reaches up to $50\%$ of the halo gas mass at $M_{200} \approx 10^{11.4}\ {\rm M}_\odot$, and cold ISM gas ($T < 10^{2.5}\ {\rm K}$) reaches up to $11\%$ at $M_{200} \approx 10^{11.6}\ {\rm M}_\odot$, while haloes with $M_{200} > 10^{12.5}\ {\rm M}_\odot$ are dominated by hot virial-temperature gas.[^raw]
- **Resolution Convergence:** $f_{\rm gas}^{200}$ increases with increasing mass resolution at fixed halo mass because higher-resolution feedback events are individually less energetic and heated AGN gas particles are denser (suffering greater radiative cooling losses), though scatter overlaps across resolutions.[^raw]
- **Fiducial vs. Hybrid AGN Feedback:** The hybrid thermal/jet AGN model injects $\approx 25\%$ more total AGN energy by $z=0$ than the fiducial model and produces consistently lower gas fractions; at m7 resolution it matches [SRG/eROSITA](../entities/erosita.md) stack and kSZ+baryonification constraints and closely tracks the [FLAMINGO simulations](../entities/flamingo.md) $f_{\rm gas}-8\sigma$ model, whereas the fiducial m6 model matches [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) constraints.[^raw]
- **Re-accretion in Groups vs. Clusters:** Clusters ($M_{200} > 10^{14}\ {\rm M}_\odot$) always re-accrete expelled gas by $z=0$, whereas higher-mass groups ($M_{200}^{z=0} = 10^{13.5-14}\ {\rm M}_\odot$) re-accrete in the fiducial model but continue to be depleted in the hybrid model.[^raw]
- **Comparison to EAGLE & Other Simulations:** For $M_{500} \gtrsim 10^{12}\ {\rm M}_\odot$, COLIBRE predicts lower gas fractions than [EAGLE simulations](../entities/eagle.md) and [IllustrisTNG simulations](../entities/illustristng.md) because COLIBRE's AGN heating temperature $\Delta T_{\rm AGN}$ (or jet kick velocity) increases with $M_{\rm BH}$. For $M_{500} \lesssim 10^{12}\ {\rm M}_\odot$, COLIBRE gas fractions are lower than in [IllustrisTNG simulations](../entities/illustristng.md) and SIMBA-C but higher than in [EAGLE simulations](../entities/eagle.md) due to variable SN and AGN heating temperatures.[^raw]

## Key Equations & Formalism
- **Pressure-dependent core-collapse supernova energy per SN ($f_{\rm E}$):**
  $$f_{\rm E} = f_{\rm E,min} + \frac{f_{\rm E,max} - f_{\rm E,min}}{1 + \exp\left(-\frac{\log_{10} P_{\rm birth} - \log_{10} P_{\rm E,pivot}}{\sigma_{\rm P}}\right)}$$
  where $f_{\rm E}$ is the energy injected per supernova in units of $10^{51}\ {\rm erg}$, $f_{\rm E,min}$ and $f_{\rm E,max}$ are the minimum and maximum energies per CCSN, $P_{\rm birth}$ is the thermal gas pressure at star particle birth, $\sigma_{\rm P}$ sets the transition width, and $P_{\rm E,pivot}$ is the pivot birth pressure (with $10\%$ of CCSN energy injected kinetically as $50\ {\rm km\,s^{-1}}$ opposite-direction kicks and the remainder thermally and stochastically).[^raw]
- *(Note: Additional equations defining $f_{\rm gas}^{200}$, $f_{\rm gas}^{500}$, and the AGN feedback prescriptions appear in the middle sections of the source manuscript omitted from the provided excerpt.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $f_{\rm gas}^{200}$ | Halo gas mass fraction within $r_{200}$ | dimensionless |
| $f_{\rm gas}^{500}$ | Halo gas mass fraction within $r_{500}$ | dimensionless |
| $M_{200}$ | Total halo mass enclosed within $r_{200}$ | $\mathrm{M}_\odot$ |
| $M_{500}$ | Total halo mass enclosed within $r_{500}$ | $\mathrm{M}_\odot$ |
| $r_{200}$ | Halo boundary radius enclosing $200\times$ reference density | length |
| $M_{\rm BH}$ | Central supermassive black hole mass | $\mathrm{M}_\odot$ |
| $m_{\rm gas}$ | Simulation gas particle mass | $\mathrm{M}_\odot$ |
| $m_{\rm DM}$ | Simulation dark matter particle mass | $\mathrm{M}_\odot$ |
| $f_{\rm E}$ | Energy injected per core-collapse supernova | $10^{51}\ \mathrm{erg}$ |
| $P_{\rm birth}$ | Thermal gas pressure at star particle birth | pressure units |
| $\Delta T_{\rm SN}$ | Supernova thermal heating temperature increment | $\mathrm{K}$ |
| $\Delta T_{\rm AGN}$ | AGN thermal heating temperature increment | $\mathrm{K}$ |

## Data, Mocks & Tools Used
- **COLIBRE simulations** (`entities/colibre`, candidate) — primary cosmological hydrodynamical simulation suite (`L400m7`, `L200m6`, `L025m5`, `L200m7h`, `L100m6h`) analyzed at $z=0$ and across cosmic history.[^raw]
- [SWIFT simulation code](../entities/swift.md) — hydrodynamics and gravity solver using the {\sc Sphenix} SPH scheme.[^raw]
- [monofonIC](../entities/monofonic.md) — initial conditions generator starting at $z=63$.[^raw]
- **CHIMES chemical network** (`entities/chimes`, candidate) — non-equilibrium H/He chemistry and radiative cooling/heating down to $\approx 10\ {\rm K}$.[^raw]
- **swiftsimio** (`entities/swiftsimio`, candidate) and **swiftgalaxy** (`entities/swiftgalaxy`, candidate) — open-source Python analysis tools used to process simulation outputs.[^raw]

## Entities Mentioned
- **COLIBRE simulations** (`entities/colibre`, candidate) — subject of this study (fiducial and hybrid AGN suites).
- [EAGLE simulations](../entities/eagle.md) — predecessor simulation suite compared extensively against COLIBRE.
- [FLAMINGO simulations](../entities/flamingo.md) — large-scale structure hydrodynamical suite; its $f_{\rm gas}-8\sigma$ model closely matches COLIBRE hybrid m7.
- [IllustrisTNG simulations](../entities/illustristng.md) — contemporary simulation suite compared for $f_{\rm gas}-M_{\rm halo}$.
- [BAHAMAS simulations](../entities/bahamas.md) — simulation suite calibrated to halo gas fractions.
- [SIMBA simulations](../entities/simba.md) — contemporary galaxy formation suite (and SIMBA-C) compared in $f_{\rm gas}$.
- [Chandra X-ray Observatory](../entities/chandra.md) — pre-eROSITA X-ray observatory providing group/cluster $f_{\rm gas}$ constraints.
- [XMM-Newton](../entities/xmm-newton.md) — X-ray observatory providing group/cluster $f_{\rm gas}$ constraints.
- [SRG/eROSITA](../entities/erosita.md) — X-ray survey providing recent stacked group $f_{\rm gas}$ measurements.
- [Planck Collaboration](../entities/planck.md) — full-sky CMB data combined with higher-resolution SZ surveys.
- [Atacama Cosmology Telescope (ACT)](../entities/act.md) — CMB experiment providing tSZ/kSZ constraints on halo gas.
- [SPT-SZ](../entities/spt-sz.md) / [SPTpol](../entities/sptpol.md) — South Pole Telescope CMB experiments providing tSZ/kSZ constraints.
- [DES Year 3](../entities/des-y3.md) — source of the adopted $\Lambda$CDM cosmological parameters.

## Concepts Covered
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — central topic: how SN and AGN feedback expel and redistribute halo gas.
- **Halo Gas Mass Fraction** (`concepts/halo-gas-fraction`, candidate) — $f_{\rm gas}^{200}$ and $f_{\rm gas}^{500}$ as integrated probes of feedback history.
- **AGN Feedback** (`concepts/agn-feedback`, candidate) — comparison of thermal ($\Delta T_{\rm AGN}$) and hybrid thermal/jet feedback modes.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — connection between halo baryon expulsion, cooling-time increase, and quenching.
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — calibration target that leaves $f_{\rm gas}-M_{\rm halo}$ degenerate across models.
- **Kinetic Sunyaev-Zel'dovich (kSZ) Effect** (`concepts/kinetic-sunyaev-zeldovich`, candidate) and **Thermal Sunyaev-Zel'dovich (tSZ) Effect** (`concepts/thermal-sunyaev-zeldovich`, candidate) — SZ tracers of halo gas mass and thermal energy.
- [Hydrostatic Mass Bias](../concepts/hydrostatic-mass-bias.md) — systematic uncertainty in X-ray halo mass estimates affecting $f_{\rm gas}$ constraints.
- [Halo Model](../concepts/halo-model.md) — framework used with FRB dispersion measures and baryonification to infer $f_{\rm gas}$.
- [Cosmic Shear](../concepts/cosmic-shear.md) — weak-lensing probe cross-correlated with X-ray and tSZ signals to constrain baryon expulsion.

## Limitations & Caveats
- **Incomplete Resolution Convergence:** Because COLIBRE was calibrated to galaxy-scale observables rather than halo gas fractions, $f_{\rm gas}^{200}$ is not fully converged with resolution and increases toward higher resolution (m7 $\to$ m6 $\to$ m5).[^raw]
- **Observational Systematics:** Available group-scale ($M_{500} \sim 10^{13-14}\ {\rm M}_\odot$) observational constraints on $f_{\rm gas}$ are mutually inconsistent—with pre-eROSITA X-ray and FRB analyses favouring higher gas fractions (closer to fiducial COLIBRE) and recent eROSITA stacks plus kSZ+baryonification studies favouring lower gas fractions (closer to hybrid COLIBRE)—so no single dataset is treated as definitive.[^raw]
- **Calibration Degeneracy:** Models calibrated solely to galaxy stellar masses and sizes can produce realistic galaxy populations while predicting substantially different $f_{\rm gas}-M_{\rm halo}$ relations.[^raw]
- **Group/Cluster Scatter Deferred:** The physical origin of scatter in $f_{\rm gas}$ at group and cluster scales in COLIBRE is left to a forthcoming study.[^raw]

## Key Figures
- `fig1.pdf` — fiducial COLIBRE baryon, stellar, and gas mass fraction ($f_{\rm gas}^{200}$) relations as a function of $M_{200}$ across resolutions (`fig:flagship`).[^raw]
- `fig2.pdf` — breakdown of halo gas mass fractions by gas temperature phase as a function of $M_{200}$ (`fig:temperature`).[^raw]
- `fig3.pdf` — comparison of fiducial COLIBRE $f_{\rm gas}^{500}-M_{500}$ predictions with X-ray and kSZ+baryonification observational constraints (`fig:flagship_xray_ksz`).[^raw]
- `fig4.pdf` — comparison between the fiducial thermal AGN model and the hybrid thermal/jet AGN model (`fig:hybrid`).[^raw]
- `fig5.pdf` — comparison of COLIBRE $f_{\rm gas}^{500}-M_{500}$ with contemporary cosmological simulations including EAGLE, IllustrisTNG, and FLAMINGO (`fig:simcompare`).[^raw]
- `fig6.pdf` — cosmic evolution of the $f_{\rm gas}^{200}-M_{200}$ relation (`fig:fgas_relation_ev`).[^raw]
- `fig7.pdf` — evolution of halo gas fractions binned by $z=0$ halo mass, illustrating early depletion and cluster re-accretion (`fig:fgas_massbinned_ev`).[^raw]
- `figA1.pdf` — appendix figure (multiphase gas distribution / Appendix A, `sec:app:multiphase`).[^raw]
- `figB1.pdf` — appendix figure (Appendix B).[^raw]
- `figC1.pdf` — appendix figure (Appendix C).[^raw]
- `figD1.pdf` — appendix figure (Appendix D).[^raw]

[^raw]: Davies, Jonathan J. (2026). "The influence of feedback on the baryonic content of haloes in the COLIBRE simulations." 2026arXiv260727319D.
