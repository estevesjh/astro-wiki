---
type: Source
title: "Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations"
description: "Joint cosmological and hydrostatic mass bias constraints from the Planck PSZ2 cluster number counts calibrated simultaneously with Chandra X-ray hydrostatic masses and DES Y3 weak-lensing shear profiles."
tags: ["cluster-cosmology", "weak-lensing", "sz-clusters", "author-selection"]
author_selection: true
aliases: ["2026A&A...714A.127A", "2509.02068"]
bibcode: "2026A&A...714A.127A"
arxiv: "2509.02068"
doi: "10.1051/0004-6361/202556831"
year: 2026
first_author: "Aymerich, G."
journal: "A&A"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T14:24:50Z }
resource: "https://ui.adsabs.harvard.edu/abs/2026A&A...714A.127A"
sources:
  - id: "raw"
    resource: "../../raw/2026A&A...714A.127A"
    title: "Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations"
    author: "human:aymerich"
    last_modified: "2026-01-01T00:00:00Z"
---

# Aymerich (2026): Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations

## Summary
Aymerich et al. (2026) present cosmological constraints from the 439 galaxy clusters in the *Planck* PSZ2 cosmological sample, combining X-ray hydrostatic mass estimates calibrated with *Chandra* follow-up observations and tangential weak-lensing shear profiles from the Dark Energy Survey Year 3 (DES Y3) shape catalogue.[^raw] Building on earlier *Planck* cluster cosmology analyses, the authors first compute hydrostatic mass estimates for all PSZ2 clusters via a scaling relation between the integrated Sunyaev-Zeldovich (SZ) signal and *Chandra*-derived hydrostatic masses, and then simultaneously fit the PSZ2 cluster number counts and the hydrostatic mass bias $(1-b)$ using the DES Y3 shear profiles.[^raw]

In the baseline analysis combined with BAO data (using visually identified brightest cluster galaxy [BCG] centres and `BPZ` photometric redshifts), the authors obtain $S_8 = 0.791^{+0.023}_{-0.021}$ and $(1-b) = 0.844^{+0.055}_{-0.062}$, while freeing a mass-evolving hydrostatic bias yields $S_8 = 0.814^{+0.019}_{-0.020}$ and $\alpha = 0.272 \pm 0.094$.[^raw] They test the robustness of these constraints across three cluster centre definitions (SZ peak, automatic optical counterpart, and visual BCG identification), calibrating miscentering distributions against X-ray centres.[^raw] The results agree with most late-time probes and show only a mild $1.6\sigma$ tension with *Planck* CMB primary anisotropies, but exhibit a $2.9\sigma$ tension with the eROSITA eRASS1 cluster analysis despite sharing the same DES Y3 weak-lensing mass calibration framework; a cluster-by-cluster mass comparison confirms that mass calibration differences are not the source of this tension.[^raw]

## Key Claims & Measurements
- **Baseline cosmology + BAO (fixed $(1-b)$, BCG centres):** $\Omega_{\rm m} = 0.312^{+0.018}_{-0.024}$, $\sigma_8 = 0.777 \pm 0.024$, $S_8 \equiv \sigma_8 \sqrt{\Omega_{\rm m}/0.3} = 0.791^{+0.023}_{-0.021}$, and $(1-b) = 0.844^{+0.055}_{-0.062}$.[^raw]
- **Mass-evolving hydrostatic bias + BAO:** $\Omega_{\rm m} = 0.353^{+0.025}_{-0.031}$, $\sigma_8 = 0.751 \pm 0.023$, $S_8 = 0.814^{+0.019}_{-0.020}$, $(1-b) = 0.850^{+0.055}_{-0.062}$, and mass-evolution slope $\alpha = 0.272 \pm 0.094$ (favoured by the data).[^raw]
- **Comparison with CMB and eROSITA:** The baseline $S_8$ constraint is in mild $1.6\sigma$ tension with *Planck* 2020 primary CMB results ($S_8 = 0.832 \pm 0.013$) and in significant $2.9\sigma$ tension with eROSITA eRASS1 cluster cosmology ($S_8 = 0.86 \pm 0.01$).[^raw]
- **Cross-survey mass consistency:** Comparing masses for clusters present in both the *Planck* PSZ2 and eROSITA eRASS1 samples confirms that the mass calibrations of the two analyses are consistent, ruling out mass calibration as the origin of the $2.9\sigma$ cosmological tension.[^raw]
- **XMM-*Newton* vs. *Chandra* instrumental offset:** Rescaling an XMM-*Newton*-calibrated hydrostatic bias of $(1-b) = 0.62 \pm 0.04$ by $15\%$ to a *Chandra*-like calibration gives $(1-b)_{\rm scaled} = 0.72 \pm 0.05$, reducing the discrepancy with the baseline $(1-b) = 0.844^{+0.055}_{-0.062}$.[^raw]
- **Stage IV (LSST-Rubin) forecast:** Simulating LSST-like shear profiles for 266 *Planck* clusters at $\mathrm{DEC} < 15^\circ$ (source density $40\ \mathrm{arcmin}^{-2}$, median $z_{\rm s} = 0.8$, $b_{\rm WL} = 1 \pm 0.01$, $\sigma_{\rm WL} = 0.22$) strongly tightens constraints along $S_8$, bringing the PSZ2 sample close to the statistics-limited regime (removing mass-bias uncertainty yields essentially identical $S_8$ precision and $\sim 10\%$ / $\sim 25\%$ improvements on $\Omega_{\rm m}$ / $\sigma_8$).[^raw]

## Key Equations & Formalism
- **Lensing amplitude parameter ($S_8$):**
  $$S_8 \equiv \sigma_8 \sqrt{\frac{\Omega_{\rm m}}{0.3}}$$
  where $\Omega_{\rm m}$ is the matter density parameter and $\sigma_8$ is the amplitude of linear matter fluctuations on scales of $8\,h^{-1}\,\mathrm{Mpc}$.[^raw]
- *(Note: The detailed equations for the SZ–hydrostatic mass scaling relation, the shear profile extraction model, and the number-counts likelihood were in the truncated middle sections of the source text.)*[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\Omega_{\rm m}$ | Matter density parameter | dimensionless |
| $\sigma_8$ | Amplitude of matter fluctuations on $8\,h^{-1}\,\mathrm{Mpc}$ scales | dimensionless |
| $S_8$ | Combined clustering-density parameter, $\sigma_8 \sqrt{\Omega_{\rm m}/0.3}$ | dimensionless |
| $(1-b)$ | Hydrostatic mass bias factor | dimensionless |
| $\alpha$ | Mass-evolution exponent of the hydrostatic mass bias | dimensionless |
| $b_{\rm WL}$ | Weak-lensing mass bias | dimensionless |
| $\sigma_{\rm WL}$ | Weak-lensing mass scatter | dimensionless |
| $z$ | Cluster redshift | dimensionless |
| $z_{\rm s}$ | Median source galaxy redshift | dimensionless |

## Data, Mocks & Tools Used
- [Planck](../entities/planck.md) — PSZ2 cosmological cluster sample (439 SZ-selected clusters with $\mathrm{SNR} > 6$ over 65% of the sky) and ESZ sample (189 clusters)[^raw]
- [Chandra X-ray Observatory](../entities/chandra.md) — *Chandra-Planck* Legacy Program observations of 163 ESZ clusters at $z < 0.35$ ($\ge 10{,}000$ counts per cluster) for hydrostatic mass calibration[^raw]
- [DES Year 3](../entities/des-y3.md) — DES Y3 `Metacalibration` shape catalogue ($\sim 100$ million galaxies over $4{,}143\ \mathrm{deg}^2$ in $r,i,z$ bands) for tangential shear profiles[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Mock Stage IV weak-lensing shear profiles for 266 *Planck* clusters ($\mathrm{DEC} < 15^\circ$) in the future-constraints forecast[^raw]

## Entities Mentioned
- [Planck](../entities/planck.md) — PSZ2 cluster catalogue, ESZ sample, and 2020 CMB cosmological constraints
- [Dark Energy Survey (DES)](../entities/des.md) — Wide-field $grizY$ imaging survey ($\sim 5{,}000\ \mathrm{deg}^2$ at the 4m Blanco telescope with DECam)
- [DES Year 3](../entities/des-y3.md) — Weak-lensing shape catalogue used for cluster mass calibration
- [Chandra X-ray Observatory](../entities/chandra.md) — X-ray follow-up observations for hydrostatic mass calibration and X-ray centres
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — X-ray cluster cosmology comparison sample sharing the DES Y3 mass calibration methodology
- [South Pole Telescope (SPT-SZ)](../entities/spt-sz.md) — SZ cluster cosmology comparison sample sharing the DES Y3 mass calibration methodology
- [XMM-Newton](../entities/xmm-newton.md) — Referenced for X-ray hydrostatic mass calibration comparison ($15\%$ instrumental offset relative to *Chandra*)
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Stage IV weak-lensing survey used for forecasting future PSZ2 constraining power

## Concepts Covered
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Joint cosmological parameter inference from PSZ2 cluster number counts and weak-lensing mass calibration
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — Combining SZ cluster counts, *Chandra* X-ray hydrostatic masses, and DES Y3 weak-lensing shear profiles
- [Mass-Richness / Mass-Observable Scaling Relation](../concepts/mass-richness-relation.md) — Scaling relation between *Planck* SZ signal and *Chandra* hydrostatic mass, plus hydrostatic mass bias $(1-b)$
- [Cluster Miscentering](../concepts/miscentering.md) — Sensitivity of shear profiles to SZ peak, automatic optical, and visual BCG centre definitions calibrated against X-ray centres
- [Weak Lensing Shear / DeltaSigma](../concepts/weak-lensing-deltasigma.md) — Tangential shear profiles from wide-field galaxy surveys used to calibrate cluster masses
- [S_8 Tension](../concepts/s8-tension.md) — Comparison of PSZ2+DES $S_8$ constraints against *Planck* CMB, eROSITA eRASS1, SPT, and cosmic shear probes

## Limitations & Caveats
- The strong correlation between cluster mass and redshift in the *Planck* PSZ2 selection makes it challenging to cleanly separate mass and redshift trends in the hydrostatic mass bias $(1-b)$.[^raw]
- Current DES Y3 weak-lensing mass calibration carries a $2\text{--}4\%$ systematic uncertainty on the weak-lensing mass bias $b_{\rm WL}$; reaching the statistics-limited regime forecasted for Stage IV surveys will require reducing this uncertainty to $1\%$ through more extensive WL systematics studies.[^raw]
- The LSST-Rubin forecast assumes an optimistic source number density of $40\ \mathrm{arcmin}^{-2}$ without accounting for blending and masking losses.[^raw]
- Comparisons of $(1-b)$ across X-ray-calibrated studies require accounting for instrumental calibration offsets (e.g., $\sim 15\%$ between XMM-*Newton* and *Chandra*).[^raw]

## Key Figures
- `M_z_cosmo_DES.pdf` — Mass–redshift distribution of the *Planck* PSZ2 cluster sample illustrating the strong mass–redshift correlation.[^raw]
- `NC_Planck_DES.pdf` — *Planck* PSZ2 cluster number counts comparison.[^raw]
- `PSZ2vSPTveRASS.pdf` — Cosmological constraint comparison between PSZ2+DES, SPT, and eROSITA eRASS1.[^raw]
- `Pz-decomp.pdf` — Photo-$z$ / redshift decomposition diagnostic.[^raw]
- `S8_DES.pdf` — Comparison of $S_8$ constraints from this analysis with other cosmological probes.[^raw]
- `S8_DES_all_scenarios.pdf` — $S_8$ constraints across all explored analysis scenarios and systematic variations.[^raw]
- `eROSITA_mass.pdf` — Mass comparison for clusters common to both the *Planck* PSZ2 and eROSITA eRASS1 samples.[^raw]
- `evolving_constraints_DES.pdf` — Cosmological and $(1-b)$ constraints when allowing the hydrostatic mass bias to evolve with mass ($\alpha$).[^raw]
- `fcl.pdf` — Cluster-member contamination / $f_{\rm cl}$ diagnostic.[^raw]
- `full_triangle_DES.pdf` — Full posterior parameter triangle plot for the DES-calibrated PSZ2 analysis.[^raw]
- `future_constraints.pdf` — Forecasted cosmological constraints for LSST-Rubin-like Stage IV WL data compared to the DES baseline and zero mass-bias error.[^raw]
- `main_constraints_DES.pdf` — Baseline cosmological constraints in the $\Omega_{\rm m}$–$\sigma_8$ / $S_8$ plane.[^raw]
- `miscentering_constraints_DES.pdf` — Impact of cluster centre definitions (SZ peak, optical counterpart, visual BCG) on cosmological constraints.[^raw]
- `no_BAO_constraints_DES.pdf` — Cosmological constraints without external BAO priors.[^raw]
- `profiles.pdf` — Stacked DES Y3 tangential shear profiles around *Planck* clusters.[^raw]

[^raw]: Aymerich, G. (2026). "Cosmological constraints from the Planck cluster catalogue with DES shear profiles and Chandra observations." 2026A&A...714A.127A.
