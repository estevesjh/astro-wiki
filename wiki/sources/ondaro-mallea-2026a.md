---
type: Source
title: "Interpreting the stacked kinetic SZ effect I: velocity reconstruction and non-linear velocity effects"
description: "Decomposes the velocity-weighted stacked kSZ estimator using FLAMINGO hydrodynamical simulations and DESI-like mocks to quantify non-linear velocity and velocity-reconstruction effects."
tags: ["cosmology", "kinetic-sunyaev-zeldovich", "baryonic-feedback"]
aliases: ["2026arXiv260723339O", "2607.23339"]
bibcode: "2026arXiv260723339O"
arxiv: "2607.23339"
doi: "10.48550/arXiv.2607.23339"
year: 2026
first_author: "Ondaro-Mallea, Lurdes"
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:23:32Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026arXiv260723339O"
sources:
  - id: "raw"
    resource: "../../raw/2026arXiv260723339O"
    title: "Interpreting the stacked kinetic SZ effect I: velocity reconstruction and non-linear velocity effects"
    author: "human:ondaro-mallea"
    last_modified: "2026-01-01T00:00:00Z"
---

# Ondaro-Mallea (2026): Interpreting the stacked kinetic SZ effect I: velocity reconstruction and non-linear velocity effects

## Summary

The velocity-weighted stacked kinetic Sunyaev–Zel'dovich (kSZ) signal probes the projected gas momentum around galaxies and is increasingly used to constrain halo gas fractions and baryonic feedback.[^raw] Standard interpretations assume that peculiar velocities are coherent over large scales and uncorrelated with the small-scale gas density distribution, so that the stacked kSZ profile directly traces the mean optical depth up to an overall velocity normalization.[^raw] Using the $L = 1000\,\mathrm{Mpc}$ FLAMINGO hydrodynamical simulations and DESI-like galaxy mocks (LRGs, BGS, and ELGs), this paper tests this assumption by deriving all mathematically allowed contributions to the stacked kSZ estimator and evaluating them with both true halo velocities and linearly reconstructed velocities.[^raw]

The authors decompose the stacked kSZ signal into a dominant mean bulk-flow term—proportional to the mean optical depth—and two non-linear terms: a density–bulk flow correlation term and a velocity decorrelation term.[^raw] When stacking velocities are linearly reconstructed in real space, these non-linear terms cancel and the stacked signal recovers the mean optical depth to within a few per cent ($\approx 5\%$).[^raw] However, when the stacking velocity retains small-scale non-linear information (such as true halo velocities) or is affected by redshift-space distortions (RSD), the non-linear terms suppress the signal by $10\text{--}20\%$, with weak sensitivity to baryonic feedback.[^raw] This reveals a fundamental observational trade-off between maximizing signal-to-noise with smaller reconstruction smoothing scales and keeping theoretical modelling simple with larger smoothing scales ($R_s \geq 30\,h^{-1}\mathrm{Mpc}$).[^raw]

## Key Claims & Measurements

- **Three-term kSZ decomposition:** The velocity-weighted stacked kSZ estimator splits into a mean bulk flow term, a density–bulk flow correlation term, and a velocity decorrelation term; although each non-linear term can individually reach $\approx 50\%$ of the total signal at large projected distances (and $\approx 10\%$ on small scales for velocity decorrelation when satellites are present), they largely compensate each other to yield a net $10\text{--}20\%$ effect.[^raw]
- **True-velocity stacking:** Stacking with true host-halo centre-of-mass velocities in the DESI LRG-like sample ($z=0.7$, $\langle M \rangle = 10^{13.2}\,h^{-1}\mathrm{M}_{\odot}$, $f_{\rm sat} = 0.23$) suppresses the kSZ profile relative to the mean bulk flow by $\approx 5\%$ on small angular scales and up to $\approx 15\%$ at $\theta = 6\,\mathrm{arcmin}$.[^raw]
- **Satellite vs. central stacking velocities:** Stacking with satellite subhalo velocities instead of host halo or central subhalo velocities produces a stronger scale-dependent suppression, reaching $\approx 20\%$ at $\theta = 6\,\mathrm{arcmin}$.[^raw]
- **Linear reconstruction in real space vs. redshift space:** Real-space linear velocity reconstruction washes out the non-linear terms so the signal traces the mean optical depth to within $\approx 5\%$, whereas including RSD introduces scale-dependent modifications that suppress the small-scale amplitude by $\approx 10\%$.[^raw]
- **Smoothing-scale mitigation:** Increasing the velocity-reconstruction smoothing scale to $R_s \geq 30\,h^{-1}\mathrm{Mpc}$ reduces RSD-induced small-scale suppression to $\approx 5\%$, at the cost of lowering the velocity cross-correlation coefficient $r$ and overall signal-to-noise ratio.[^raw]
- **Insensitivity to baryonic feedback:** Non-linear velocity contributions are driven by gravitational dynamics and vary by $< 5\text{--}10\%$ across FLAMINGO feedback variants; baryonic effects on the gas velocities alone change the kSZ signal by $< 1\%$.[^raw]
- **Survey significance:** Mismatches between true-velocity and reconstructed-velocity modelling induce $10\text{--}20\%$ scale-dependent differences, corresponding to a $1\text{--}2\sigma$ bias at current precision ($>10\sigma$ detections) and several $\sigma$ for next-generation surveys ($>30\sigma$).[^raw]

## Key Equations & Formalism

- **Projected kSZ temperature fluctuation:**
  $$\frac{\Delta \mathcal{T}_{\rm kSZ}}{T_{\rm CMB}}(r_{\rm p}) \propto \int_{z=0}^{z_{\rm CMB}} \rho(\chi, r_{\rm p}) \, v(\chi, r_{\rm p}) \, d\chi$$
  where $\rho$ is the gas density, $v$ is the line-of-sight gas velocity, $\chi$ is the line-of-sight coordinate, and $r_{\rm p}$ is the projected distance to the galaxy.[^raw]
- **Velocity-weighted stacked kSZ estimator:**
  $$T_{\rm ksz}(r_{\rm p}) = \frac{1}{r\,v_{\rm rms}^{\rm stack}}\left \langle \Delta \mathcal{T}_{\rm kSZ}(r_{\rm p}) \, v_{\rm stack} \right \rangle, \qquad r = \frac{\langle v_0 v_{\rm stack}\rangle}{v_{\rm rms}^0 v_{\rm rms}^{\rm stack}}$$
  where $v_{\rm stack}$ is the stacking velocity with rms $v_{\rm rms}^{\rm stack}$, $v_0$ is the true gas bulk flow with rms $v_{\rm rms}^0$, and $r$ is their cross-correlation coefficient.[^raw]
- **Exact three-component decomposition:** Writing $v(\chi, r_{\rm p}) = v_0 + v'(\chi, r_{\rm p})$, $\tau(r_{\rm p}) = \int d\chi\,\rho(\chi, r_{\rm p})$, and $p'(r_{\rm p}) = \int d\chi\,\rho(\chi, r_{\rm p})\,v'(\chi, r_{\rm p})$ gives
  $$T_{\rm ksz}(r_{\rm p}) = \left\langle \tau(r_{\rm p}) \right\rangle v_{\rm rms}^{0} + \frac{1}{r\,v_{\rm rms}^{\rm stack}} \left[\mathrm{Cov}\!\left(\tau(r_{\rm p}),\, v_{0} v_{\rm stack}\right) + \mathrm{Cov}\!\left( p^{\prime}(r_{\rm p}),\, v_{\rm stack}\right) \right]$$
  comprising the mean bulk flow, density–bulk flow correlation, and velocity decorrelation terms.[^raw]
- **Compensated aperture (CAP) filter:**
  $$T_{\rm ksz}^{\rm CAP}(<r_{\rm p}) = T_{\rm ksz}(<r_{\rm p}) - T_{\rm ksz}(r_{\rm p}<r<\sqrt{2}\,r_{\rm p})$$
  which subtracts an equal-area outer annulus to remove uncorrelated background contributions and primary CMB fluctuations.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $T_{\rm ksz}(r_{\rm p})$ | Velocity-weighted stacked kSZ profile | arbitrary / normalized |
| $T_{\rm ksz}^{\rm CAP}(<r_{\rm p})$ | Compensated-aperture filtered stacked kSZ profile | arbitrary / normalized |
| $r_{\rm p}$ | Projected distance from the galaxy centre | $\mathrm{Mpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $\chi$ | Line-of-sight comoving coordinate | $\mathrm{Mpc}$ or $h^{-1}\,\mathrm{Mpc}$ |
| $\tau(r_{\rm p})$ | Projected gas mass / optical depth | $\int d\chi\,\rho(\chi, r_{\rm p})$ |
| $v_0$ | True line-of-sight bulk flow velocity of gas at galaxy centre | $\mathrm{km\,s^{-1}}$ |
| $v'(\chi, r_{\rm p})$ | Deviation of gas line-of-sight velocity from $v_0$ | $v(\chi, r_{\rm p}) - v_0$ |
| $p'(r_{\rm p})$ | Projected gas momentum relative to bulk flow | $\int d\chi\,\rho(\chi, r_{\rm p})\,v'(\chi, r_{\rm p})$ |
| $v_{\rm stack}$ | Line-of-sight stacking velocity assigned to each galaxy | $\mathrm{km\,s^{-1}}$ |
| $v_{\rm rms}^0,\, v_{\rm rms}^{\rm stack}$ | Root-mean-square of $v_0$ and $v_{\rm stack}$ | $\mathrm{km\,s^{-1}}$ |
| $r$ | Cross-correlation coefficient between $v_0$ and $v_{\rm stack}$ | dimensionless |
| $R_s$ | Smoothing scale used in linear velocity reconstruction | $h^{-1}\,\mathrm{Mpc}$ |
| $f_{\rm sat}$ | Satellite galaxy fraction in the mock sample | dimensionless |
| $M_{\rm 200m},\, R_{\rm 200m}$ | Halo mass and radius enclosing 200 times mean matter density | $h^{-1}\,\mathrm{M}_{\odot}$, $h^{-1}\,\mathrm{Mpc}$ |

## Data, Mocks & Tools Used

- [FLAMINGO](../entities/flamingo.md) — $L = 1000\,\mathrm{Mpc}$ hydrodynamical simulation box ($m_{\rm p} = 1.07 \times 10^9\,\mathrm{M}_{\odot}$), fiducial $f_{\rm gas}-8\sigma$ variant and feedback variations.[^raw]
- [DESI](../entities/desi.md) — Mock LRG ($z=0.7$), BGS ($z=0.25$), and ELG ($z=1.1$) galaxy selections matched to DESI clustering and CMB-lensing halo masses.[^raw]
- **HBT-HERONS** (`entities/hbt-herons`, candidate) — Primary subhalo finder used to identify centrals and satellites within 3D FoF haloes.[^raw]
- **VelociRaptor** (`entities/velociraptor`, candidate) — Alternative subhalo finder used to verify robustness of qualitative conclusions.[^raw]
- **SOAP (Spherical Overdensity & Aperture Processor)** (`entities/soap`, candidate) — Used to compute halo and galaxy properties ($M_{\rm 200m}$, $R_{\rm 200m}$).[^raw]

## Entities Mentioned

- [FLAMINGO](../entities/flamingo.md) — Primary cosmological hydrodynamical simulation suite.[^raw]
- [DESI](../entities/desi.md) — Target galaxy survey for LRG, BGS, and ELG mock samples and DESI DR2 $\times$ ACT uncertainty benchmarks.[^raw]
- [ACT](../entities/act.md) — High-resolution CMB experiment providing stacked kSZ measurements (ACTPol / DESI DR2 $\times$ ACT).[^raw]
- [BOSS](../entities/boss.md) — Earlier spectroscopic galaxy survey combined with CMB data for stacked kSZ.[^raw]
- [Simons Observatory](../entities/simons-observatory.md) — Upcoming CMB experiment expected to reach $>30\sigma$ stacked kSZ significance.[^raw]
- [DES](../entities/des.md) — Weak-lensing survey motivating small-scale baryonic feedback constraints.[^raw]
- [KiDS](../entities/kids.md) — Weak-lensing survey referenced for small-scale matter clustering constraints.[^raw]
- [Subaru](../entities/subaru.md) — Weak-lensing survey context cited in the introduction.[^raw]
- [Euclid](../entities/euclid.md) — Stage-IV weak-lensing survey context.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage-IV weak-lensing survey context.[^raw]

## Concepts Covered

- [Sunyaev-Zel'dovich Effect](../concepts/sunyaev-zeldovich-effect.md) — Stacked kinetic SZ estimator, CAP filtering, and physical decomposition into bulk flow and non-linear terms.[^raw]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Sensitivity of kSZ non-linear velocity terms to AGN/stellar feedback variants ($f_{\rm gas}-8\sigma$) and gas-velocity modifications.[^raw]
- [Redshift-Space Distortions](../concepts/redshift-space-distortions.md) — Impact of RSD on linear velocity reconstruction and resulting $10\%$ small-scale kSZ suppression.[^raw]
- [Halo Model](../concepts/halo-model.md) — Central vs. satellite halo occupation and host-halo vs. subhalo velocity definitions.[^raw]

## Limitations & Caveats

- **Subhalo finder sensitivity:** Switching from `HBT-HERONS` to `VelociRaptor` preserves all qualitative conclusions but introduces subdominant quantitative differences due to central/satellite classification.[^raw]
- **Gas centre-of-mass velocity cut:** Halo gas centre-of-mass velocities in the simulation are only computed for haloes with $>100$ bound gas particles, though restricting to unaffected haloes yields equivalent results to host-halo centre-of-mass velocities.[^raw]
- **Satellite velocity reconstruction:** Satellite subhalo velocities are subject to strong non-linear dynamics and are difficult to reconstruct observationally, motivating host-halo or central velocities as the simulation baseline.[^raw]
- **Analytic vs. simulation-based modelling:** Analytic kSZ models that include only the mean bulk-flow term neglect $5\text{--}10\%$ scale-dependent non-linear corrections unless large smoothing scales ($R_s \geq 30\,h^{-1}\mathrm{Mpc}$) are used; conversely, including only $\mathrm{Cov}(\tau, v_h^2)$ without velocity decorrelation overestimates the error at $\approx 50\%$ instead of $\approx 10\text{--}20\%$.[^raw]

## Key Figures

- `kSZ_compare_stacking_velocities_log_desi_dr2_lrg_pi_until_10_sub200000_CAP_beam_allgal_nohvelgas.png` — Compares stacked CAP kSZ profiles and their ratios to the mean bulk flow for the DESI LRG-like sample using host halo, central subhalo, host stellar, and satellite subhalo velocities against DESI DR2 $\times$ ACT uncertainties.[^raw]
- `halo_diagram.png` — Schematic illustration from the paper.[^raw]
- `kSZ_terms_total_log_desi_dr2_lrg_pi_until_10_sub200000_CAP.png` — Total stacked kSZ decomposition terms for the DESI LRG-like sample.[^raw]
- `kSZ_terms_cen_sat_log_desi_dr2_lrg_pi_until_10_sub200000_CAP.png` — Central vs. satellite contributions to the kSZ decomposition terms for the DESI LRG-like sample.[^raw]
- `kSZ_baryons_non_linear_terms_log_desi_dr2_lrg_pi_until_10_sub200000_CAP.png` — Impact of baryonic feedback on the non-linear kSZ terms for the DESI LRG-like sample.[^raw]
- `kSZ_compare_hvel_vrec_CAP_beam.png` — Comparison of stacked CAP kSZ profiles between true halo velocities and reconstructed velocities.[^raw]
- `kSZ_vrecz_vs_smoothing_CAP_beam.png` — Redshift-space reconstructed velocity kSZ profiles as a function of smoothing scale.[^raw]
- `corrcoef_maps_lin_desi_dr2_lrg_sub200000_all_host_los_ordered_smoothing10.0.png` — Velocity cross-correlation maps for linear reconstruction at $R_s = 10.0\,h^{-1}\mathrm{Mpc}$ in the DESI LRG-like sample.[^raw]

[^raw]: Ondaro-Mallea, Lurdes (2026). "Interpreting the stacked kinetic SZ effect I: velocity reconstruction and non-linear velocity effects." 2026arXiv260723339O.
