---
type: Relationship
title: "SPT-3G vs. Planck CMB Anisotropies and Lensing"
description: "SPT-3G delivers deeper high-multipole primary polarization and complementary small-scale CMB lensing that agree with Planck in LCDM while relying on Planck large-scale EE priors for the reionization optical depth."
tags: ["relationship", "compares"]
relation: "compares"
between: ["entities/spt-3g", "entities/planck"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:38:01Z }
sources:
  - id: "camphuis-2026"
    resource: "../sources/camphuis-2026.md"
    title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field"
    author: "human:camphuis-e"
    last_modified: 2026-01-01T00:00:00Z
  - id: "qu-2026b"
    resource: "../sources/qu-2026b.md"
    title: "Unified and Consistent Structure Growth Measurements from Joint ACT, SPT, and Planck CMB Lensing"
    author: "human:qu-frank-j"
    last_modified: 2026-01-01T00:00:00Z
---

# SPT-3G vs. Planck CMB Anisotropies and Lensing

## Summary

[SPT-3G](../entities/spt-3g.md) and [Planck](../entities/planck.md) are complementary ground-based and space-based cosmic microwave background (CMB) experiments that jointly anchor modern precision constraints on $\Lambda\mathrm{CDM}$ primary anisotropies and [CMB lensing](../concepts/cmb-lensing.md).[^camphuis-2026][^qu-2026b] From 2019–2020 observations of the $1500\,\mathrm{deg}^2$ Main field (~4% of the sky) at 95, 150, and 220 GHz, [SPT-3G](../entities/spt-3g.md) D1 reaches coadded white noise levels of $3.3\,\mu\mathrm{K\text{-}arcmin}$ in temperature and $5.1\,\mu\mathrm{K\text{-}arcmin}$ in polarization, delivering the tightest measurements to date of the lensed $EE$ ($\ell = 1800$–$4000$) and $TE$ ($\ell = 2200$–$4000$) power spectra.[^camphuis-2026]

Across both primary CMB spectra and gravitational lensing reconstruction, [SPT-3G](../entities/spt-3g.md) and [Planck](../entities/planck.md) are mutually consistent within $\Lambda\mathrm{CDM}$, with [SPT-3G](../entities/spt-3g.md) D1 alone achieving $H_0$ precision within ~25% of [Planck](../entities/planck.md) and matching [Planck](../entities/planck.md)'s constraining power on several parameters when combined with [ACT](../entities/act.md) DR6.[^camphuis-2026] At the same time, [SPT-3G](../entities/spt-3g.md) depends on [Planck](../entities/planck.md) large-scale $EE$ measurements for the reionization optical depth $\tau_{\mathrm{reio}}$, while ground-based primary spectra from [SPT-3G](../entities/spt-3g.md) and [ACT](../entities/act.md) exhibit no $A_{\mathrm{lens}}$ excess relative to $\Lambda\mathrm{CDM}$, differing at $\sim 2\,\sigma$ from the mild $A_{\mathrm{lens}}$ anomaly in [Planck](../entities/planck.md).[^camphuis-2026] In CMB lensing, combining [SPT-3G](../entities/spt-3g.md) M2PM, [Planck](../entities/planck.md) PR4, and [ACT](../entities/act.md) DR6 (APS) yields mutually consistent $\sim 2\%$ individual $S^{\mathrm{CMBL}}_8$ measurements and a joint $1.6\%$ constraint on structure growth.[^qu-2026b]

## Key Differences

| Property / Metric | [SPT-3G](../entities/spt-3g.md) | [Planck](../entities/planck.md) |
|---|---|---|
| Platform & Role | Ground-based ~16,000-detector camera at 95, 150, and 220 GHz[^camphuis-2026] | Space-based CMB benchmark (PR3 $TT$/$TE$/$EE$, PR4/`CamSpec` lensing and low-$\ell$ $EE$)[^camphuis-2026][^qu-2026b] |
| Sky & Multipole Regime (D1) | $1500\,\mathrm{deg}^2$ Main field (~4% of the sky); $TT$ over $\ell \in [400, 3000]$, $TE$/$EE$ over $\ell \in [400, 4000]$[^camphuis-2026] | Captures the large-scale reionization bump in low-$\ell$ $EE$ (`SRoll2`) alongside PR3/NPIPE `CamSpec` primary and PR4 lensing spectra[^camphuis-2026][^qu-2026b] |
| Map Depth & High-$\ell$ Precision | Deepest $TT$/$TE$/$EE$ maps to date ($3.3\,\mu\mathrm{K\text{-}arcmin}$ $T$, $5.1\,\mu\mathrm{K\text{-}arcmin}$ $P$); tightest $EE$ ($\ell = 1800$–$4000$) and $TE$ ($\ell = 2200$–$4000$)[^camphuis-2026] | Primary CMB benchmark whose parameter constraining power is matched only when combining ground-based [SPT-3G](../entities/spt-3g.md) + [ACT](../entities/act.md)[^camphuis-2026] |
| Reionization Optical Depth ($\tau$) | Does not measure the large-scale $EE$ reionization bump; adopts external [Planck](../entities/planck.md) PR4 $\tau_{\mathrm{reio}}$ prior[^camphuis-2026] | Directly constrains $\tau$ via low-$\ell$ $EE$ (`SRoll2`), breaking the $\Sigma m_\nu$–$\tau$ degeneracy in joint fits[^camphuis-2026][^qu-2026b] |
| Lensing Smoothing Amplitude ($A_{\mathrm{lens}}$) | Ground-based [SPT-3G](../entities/spt-3g.md) + [ACT](../entities/act.md) $TT$/$TE$/$EE$ gives $A_{\mathrm{lens}} = 1.016^{+0.048}_{-0.054}$, consistent with $\Lambda\mathrm{CDM}$ ($A_{\mathrm{lens}} = 1$)[^camphuis-2026] | Exhibits a mild $A_{\mathrm{lens}}$ anomaly differing at $\sim 2\,\sigma$ from the ground-based [SPT-3G](../entities/spt-3g.md) + [ACT](../entities/act.md) value[^camphuis-2026] |
| CMB Lensing Dataset (APS) | [SPT-3G](../entities/spt-3g.md) M2PM (and D1 $\phi\phi$), constraining $S^{\mathrm{CMBL}}_8$ at the $\sim 2\%$ level[^camphuis-2026][^qu-2026b] | [Planck](../entities/planck.md) PR4 $\phi\phi$, likewise constraining $S^{\mathrm{CMBL}}_8$ at the $\sim 2\%$ level[^qu-2026b] |

## Evidence

- **Primary CMB $H_0$ comparison:** Combining [SPT-3G](../entities/spt-3g.md) D1 $TT$/$TE$/$EE$ band powers with [SPT-3G](../entities/spt-3g.md) CMB lensing gives $H_0 = 66.66 \pm 0.60\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ (within ~25% of [Planck](../entities/planck.md)'s constraining power), agreeing with both [Planck](../entities/planck.md) and [ACT](../entities/act.md) DR6 while sitting $6.2\,\sigma$ from **SH0ES** (`entities/sh0es`, candidate).[^camphuis-2026]
- **Ground-based parity and joint CMB precision:** Combining [SPT-3G](../entities/spt-3g.md) and [ACT](../entities/act.md) yields $H_0 = 66.59 \pm 0.46\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$—matching [Planck](../entities/planck.md)'s constraining power on several $\Lambda\mathrm{CDM}$ and extended-model parameters for the first time—while combining [SPT-3G](../entities/spt-3g.md), [ACT](../entities/act.md), and [Planck](../entities/planck.md) tightens constraints to $H_0 = 67.19 \pm 0.38\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$ ($6.4\,\sigma$ from **SH0ES** (`entities/sh0es`, candidate)), $\sigma_8 = 0.8137 \pm 0.0037$, and $n_s = 0.9679 \pm 0.0033$ ($9.9\,\sigma$ from $n_s = 1$).[^camphuis-2026]
- **Primary-spectrum lensing smoothing ($A_{\mathrm{lens}}$):** Ground-based [SPT-3G](../entities/spt-3g.md) + [ACT](../entities/act.md) $TT$/$TE$/$EE$ spectra yield $A_{\mathrm{lens}} = 1.016^{+0.048}_{-0.054}$, consistent with $\Lambda\mathrm{CDM}$ ($A_{\mathrm{lens}} = 1$) and differing at $\sim 2\,\sigma$ from the mild $A_{\mathrm{lens}}$ anomaly seen in [Planck](../entities/planck.md).[^camphuis-2026]
- **Joint CMB lensing consistency (APS):** In the joint APS analysis of [ACT](../entities/act.md) DR6, [Planck](../entities/planck.md) PR4, and [SPT-3G](../entities/spt-3g.md) M2PM, the three lensing measurements are mutually consistent, each constraining $S^{\mathrm{CMBL}}_8$ at the $\sim 2\%$ level and jointly constraining $S^{\mathrm{CMBL}}_8$ to $1.6\%$ (and $\sigma_8$ to $1.1\%$ when paired with [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) over $z \approx 0.9$–$5$).[^qu-2026b]
- **Dependence of neutrino mass limits on [Planck](../entities/planck.md) $\tau$:** Combining primary CMB, APS lensing, and [DESI](../entities/desi.md) DR2 BAO under $\Lambda\mathrm{CDM} + \Sigma m_\nu$ yields $\Sigma m_\nu < 0.062\,\mathrm{eV}$ ($95\%$ C.L.; $< 0.061\,\mathrm{eV}$ with [Planck](../entities/planck.md) NPIPE `CamSpec`), whereas dropping [Planck](../entities/planck.md) low-$\ell$ $EE$ (`SRoll2`, leaving $\tau$ free) relaxes the bound to $\Sigma m_\nu < 0.150\,\mathrm{eV}$ ($95\%$ C.L.).[^qu-2026b]
- **Combined CMB vs. BAO tension:** The joint [SPT-3G](../entities/spt-3g.md) + [ACT](../entities/act.md) + [Planck](../entities/planck.md) $\Lambda\mathrm{CDM}$ fit differs from [DESI](../entities/desi.md) DR2 BAO at $2.8\,\sigma$ in the $\Omega_m$–$h r_d$ plane, driving $2$–$3\,\sigma$ shifts in curvature, $A_{\mathrm{lens}}$, or the [dark energy equation of state](../concepts/dark-energy-equation-of-state.md) when combined.[^camphuis-2026]

## Tradeoffs / Physical Mechanism

- **Sky coverage vs. angular depth:** [SPT-3G](../entities/spt-3g.md) D1 trades wide sky coverage for deep sensitivity over $1500\,\mathrm{deg}^2$ (~4% of the sky), which restricts $TT$ to $\ell \in [400, 3000]$ and $TE$/$EE$ to $\ell \in [400, 4000]$ while outperforming space-based and wider-field surveys in high-$\ell$ polarization ($\ell \gtrsim 1800$–$2200$).[^camphuis-2026]
- **Reionization optical depth degeneracy:** Because atmospheric and survey-area limitations prevent [SPT-3G](../entities/spt-3g.md) D1 from measuring the large-scale $EE$ reionization bump ($\ell < 400$), [SPT-3G](../entities/spt-3g.md) parameter inferences and joint APS + BAO **neutrino mass sum** (`concepts/neutrino-mass-sum`, candidate) constraints rely on [Planck](../entities/planck.md) low-$\ell$ $EE$ priors on $\tau_{\mathrm{reio}}$ to break amplitude degeneracies.[^camphuis-2026][^qu-2026b]
- **Independent cross-check of systematics:** Comparing [SPT-3G](../entities/spt-3g.md) (and [ACT](../entities/act.md)) against [Planck](../entities/planck.md) provides an independent test of $A_{\mathrm{lens}}$ peak smoothing in primary spectra—finding $A_{\mathrm{lens}} \approx 1$ on the ground—and confirms consistent linear structure growth over $z \approx 0.9$–$5$ in [CMB lensing](../concepts/cmb-lensing.md).[^camphuis-2026][^qu-2026b]

## Related

- [SPT-3G](../entities/spt-3g.md) — Ground-based high-resolution CMB experiment delivering D1 $TT$/$TE$/$EE$ and M2PM/D1 lensing measurements.[^camphuis-2026][^qu-2026b]
- [Planck](../entities/planck.md) — Space-based CMB benchmark providing PR3/`CamSpec` primary spectra, PR4 $\phi\phi$ lensing, and low-$\ell$ $EE$ (`SRoll2`) $\tau$ constraints.[^camphuis-2026][^qu-2026b]
- [ACT](../entities/act.md) — Ground-based CMB experiment (ACT DR6) combined with [SPT-3G](../entities/spt-3g.md) and [Planck](../entities/planck.md) in both primary `CMB-all` and APS lensing analyses.[^camphuis-2026][^qu-2026b]
- [CMB Lensing](../concepts/cmb-lensing.md) — Observable jointly reconstructed by [SPT-3G](../entities/spt-3g.md) M2PM/D1, [Planck](../entities/planck.md) PR4, and [ACT](../entities/act.md) DR6.[^camphuis-2026][^qu-2026b]
- [S8 Tension](../concepts/s8-tension.md) — Structure growth consistency between [SPT-3G](../entities/spt-3g.md), [Planck](../entities/planck.md), and joint APS CMB lensing.[^camphuis-2026][^qu-2026b]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — [DESI](../entities/desi.md) DR2 and [BOSS](../entities/boss.md) BAO measurements compared and combined with [SPT-3G](../entities/spt-3g.md) + [Planck](../entities/planck.md) CMB datasets.[^camphuis-2026][^qu-2026b]

## Source History

- [camphuis-2026](../sources/camphuis-2026.md) — Compares [SPT-3G](../entities/spt-3g.md) D1 $TT$/$TE$/$EE$ + lensing constraints ($H_0$, $A_{\mathrm{lens}}$, $n_s$, $\sigma_8$) against [Planck](../entities/planck.md) PR3/PR4, adopts the [Planck](../entities/planck.md) PR4 $\tau_{\mathrm{reio}}$ prior, and presents joint SPT+ACT+Planck `CMB-all` cosmology.[^camphuis-2026]
- [qu-2026b](../sources/qu-2026b.md) — Combines [SPT-3G](../entities/spt-3g.md) M2PM, [Planck](../entities/planck.md) PR4, and [ACT](../entities/act.md) DR6 CMB lensing (APS), demonstrating mutual $\sim 2\%$ $S^{\mathrm{CMBL}}_8$ consistency and quantifying the role of [Planck](../entities/planck.md) low-$\ell$ $EE$ (`SRoll2`) in $\Sigma m_\nu$ bounds.[^qu-2026b]

[^camphuis-2026]: SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations of the SPT-3G main field. human:camphuis-e. 2026.
[^qu-2026b]: Unified and Consistent Structure Growth Measurements from Joint ACT, SPT, and Planck CMB Lensing. human:qu-frank-j. 2026.
