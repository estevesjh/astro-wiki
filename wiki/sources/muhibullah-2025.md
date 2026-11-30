---
type: Source
title: "The Massive and Distant Clusters of WISE Survey. XII. Exploring X-Ray Active Galactic Nuclei in Dynamically Active Massive Galaxy Clusters at z ∼ 1"
description: "Chandra X-ray study of nine massive MaDCoWS galaxy clusters at z ~ 1 relating X-ray photon asymmetry, cluster mass, and excess X-ray AGN densities."
tags: ["cluster-astrophysics", "x-ray-agn", "cluster-mergers"]
aliases: ["2025ApJ...983...47M", "2502.19535"]
bibcode: "2025ApJ...983...47M"
arxiv: "2502.19535"
doi: "10.48550/arXiv.2502.19535"
year: 2025
first_author: "Muhibullah, Mustafa"
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T19:21:33Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025ApJ...983...47M"
sources:
  - id: "raw"
    resource: "../../raw/2025ApJ...983...47M"
    title: "The Massive and Distant Clusters of WISE Survey. XII. Exploring X-Ray Active Galactic Nuclei in Dynamically Active Massive Galaxy Clusters at z ∼ 1"
    author: "human:muhibullah"
    last_modified: "2025-01-01T00:00:00Z"
---

# Muhibullah (2025): The Massive and Distant Clusters of WISE Survey. XII. Exploring X-Ray Active Galactic Nuclei in Dynamically Active Massive Galaxy Clusters at z ∼ 1

## Summary
This paper investigates the X-ray morphology and X-ray active galactic nucleus (AGN) populations of nine massive galaxy clusters at $0.819 \leqslant z \leqslant 1.230$ from the Massive and Distant Clusters of *WISE* Survey (MaDCoWS), using [Chandra X-ray Observatory](../entities/chandra.md) ACIS observations in the 0.7--7.0 keV band.[^raw] Cluster masses $M_{500}$ are derived iteratively from the $Y_X$--$M$ scaling relation ($1.84 \times 10^{14}\,M_\odot$ to $6.02 \times 10^{14}\,M_\odot$), while X-ray point sources are detected with `wavdetect` and filtered against pixel-by-pixel sensitivity maps defined by a binomial no-source probability $P_B < 0.004$.[^raw]

Using photon asymmetry ($A_{\text{phot}}$) to classify intracluster medium (ICM) morphology and a survey luminosity cut of $L_X = 7.6 \times 10^{42}\text{ erg s}^{-1}$ paired with $\log N$--$\log S$ modeling, the authors show that most clusters in the sample host excess X-ray AGN relative to local background fields.[^raw] Excess AGN surface density correlates positively with $A_{\text{phot}}$ at $> 2\sigma$, while excess AGN space density within $1.0r_{500}$ isophotes scales inversely with cluster mass as $\Phi_{\textup{AGN}} \propto M^{-0.5^{+0.18}_{-0.18}}$ ($3.18\sigma$ against zero mass dependence).[^raw] Splitting the sample into disturbed ($A_{\text{phot}} > 0.6$) and relaxed ($A_{\text{phot}} < 0.6$) systems reveals diverging mass trends when cluster outskirts ($1.5r_{500}$ isophotes) are included, pointing to merger-driven AGN triggering or suppression in dynamically active high-redshift clusters.[^raw]

## Key Claims & Measurements
- **Cluster sample and masses:** Nine MaDCoWS clusters at $0.819 \leqslant z \leqslant 1.230$ with X-ray masses $M_{500}$ spanning $1.84^{+0.93}_{-0.32} \times 10^{14}\,M_\odot$ (MOO J1514+1346) to $6.02^{+0.72}_{-0.70} \times 10^{14}\,M_\odot$ (MOO J1142+1527), assuming a flat $\Lambda$CDM cosmology ($\Omega_{\textup{m}} = 0.307$, $\Omega_{\Lambda} = 0.693$, $H_0 = 67.7\text{ km s}^{-1}\text{ Mpc}^{-1}$); a tenth cluster, MOO J1155+3901, was excluded due to insufficient S/N.[^raw]
- **Sensitivity and completeness:** Cluster-specific 50% flux limits in the 0.7--7.0 keV band range from $1.78 \times 10^{-15}\text{ erg cm}^{-2}\text{ s}^{-1}$ (MOO J1046+2758) to $6.30 \times 10^{-15}\text{ erg cm}^{-2}\text{ s}^{-1}$ (MOO J0105+1323), yielding point-source completeness of 89%--100% within $\leqslant 3r_{500}$ and 54%--90% in the local field ($> 3r_{500}$) at $L_X = 7.6 \times 10^{42}\text{ erg s}^{-1}$.[^raw]
- **Dynamically disturbed mergers:** Four clusters with $A_{\text{phot}} > 0.6$ are classified as dynamically disturbed mergers: MOO J1142+1527 (ongoing merger), MOO J0105+1323 and MOO J2206+0906 (early-stage major mergers), and MOO J1059+5454 (suspected major merger within the past $\sim 1$--$2\text{ Gyr}$).[^raw]
- **Morphology--AGN correlation:** Excess AGN surface density correlates positively with $A_{\text{phot}}$ at $> 2\sigma$, and several clusters show mild positive correlations between ICM surface brightness and AGN incidence.[^raw]
- **Cluster mass scaling ($1.0r_{500}$):** Within $1.0r_{500}$ isophotes (combining MOO J1014+0038 with MOO J0319$-$0025), excess AGN space density scales with cluster mass as $\Phi_{\textup{AGN}} \propto M^{\zeta}$ with $\zeta = -0.5^{+0.18}_{-0.18}$, ruling out zero mass dependence ($\zeta = 0$) at $3.18\sigma$ via Spearman's $\rho$.[^raw]
- **Morphology-dependent mass scaling in outskirts ($1.5r_{500}$):** Within $1.0r_{500}$ isophotes, disturbed and relaxed clusters show similar shallow negative or near-zero mass slopes; when $1.5r_{500}$ isophotes are included, disturbed clusters ($A_{\text{phot}} > 0.6$) follow $\zeta = -0.98^{+0.33}_{-0.33}$ ($\sim M^{-1}$), whereas relaxed clusters ($A_{\text{phot}} < 0.6$) exhibit $\zeta = 0.3^{+0.39}_{-0.39}$ (consistent out to at least $2.0r_{500}$ circular annuli).[^raw]

## Key Equations & Formalism
- **Binomial no-source probability for X-ray point-source sensitivity:**
  $$P_B (X \geqslant S) = \sum_{X=S}^{N} \frac{N!}{X!(N-X)!} p^{X} (1-p)^{N-X}$$
  where $S$ is the counts in the source extraction region $\Omega_{\text{src}}$, $B_{\text{ext}}$ is the counts in the external background region $\Omega_{\text{ext}}$, $N = S + B$, and $p = 1/(1 + \Omega_{\text{ext}}/\Omega_{\text{src}})$, with $P_B < 0.004$ adopted for detection reliability.[^raw]
- **X-ray mass proxy and overdensity radius:**
  $$Y_X \equiv M_g \times kT, \qquad r_{500} \equiv \left(\frac{M_{500}}{500 \times \frac{4}{3}\pi\rho_{\text{crit}}}\right)^{1/3}$$
  where $M_g$ is the gas mass, $kT$ is the core-excised ($0.15$--$1.0r_{500}$) ICM temperature, and $\rho_{\text{crit}}$ is the critical density at the cluster redshift.[^raw]
- **Power-law mass scaling of excess AGN space density:**
  $$\Phi_{\textup{AGN}} \propto M^{\zeta}$$
  where $\Phi_{\textup{AGN}}$ is the completeness-corrected excess AGN space density within $1.0r_{500}$ isophotes and $\zeta = -0.5^{+0.18}_{-0.18}$ is the best-fit power-law index.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster redshift | dimensionless |
| $M_{500}$ | Enclosed mass within $r_{500}$ | $10^{14}\,M_\odot$ |
| $r_{500}$ | Radius enclosing mean density $500\,\rho_{\text{crit}}(z)$ | Mpc |
| $Y_X$ | X-ray mass proxy ($M_g \times kT$) | $M_\odot\,\text{keV}$ |
| $N_{\textup{H}}$ | Galactic hydrogen column density | $10^{20}\text{ cm}^{-2}$ |
| $P_B$ | Binomial no-source probability | dimensionless ($P_B < 0.004$) |
| $\Gamma$ | Absorbed power-law photon index | dimensionless ($\Gamma = 1.4$) |
| $L_X$ | X-ray luminosity cut (0.7--7.0 keV) | $\text{erg s}^{-1}$ ($7.6 \times 10^{42}$) |
| $A_{\text{phot}}$ | X-ray photon asymmetry statistic | dimensionless ($> 0.6$ disturbed) |
| $\Phi_{\textup{AGN}}$ | Excess AGN space density in $1.0r_{500}$ isophotes | $\text{Mpc}^{-3}$ |
| $\zeta$ | Power-law slope of AGN density vs. cluster mass | dimensionless |
| $\rho$ | Spearman's rank correlation coefficient | dimensionless |

## Data, Mocks & Tools Used
- [Chandra X-ray Observatory](../entities/chandra.md) — ACIS-I and ACIS-S X-ray imaging observations (0.7--7.0 keV) for the nine MaDCoWS clusters.[^raw]
- **MaDCoWS** (`entities/madcows`, candidate) — Infrared-selected high-redshift galaxy cluster catalog providing the target sample and cluster centers/redshifts.[^raw]
- [WISE](../entities/wise.md) — Wide-field Infrared Survey Explorer mission data underlying the MaDCoWS cluster selection.[^raw]
- [Planck](../entities/planck.md) — Cosmological parameters ($\Omega_{\textup{m}} = 0.307$, $\Omega_{\Lambda} = 0.693$, $H_0 = 67.7\text{ km s}^{-1}\text{ Mpc}^{-1}$) and cross-identification of MOO J1229+6521 as PSZ2 G126.57+51.61.[^raw]
- [CIAO](../entities/ciao.md) — Version 4.17 with CALDB v4.11.6 used for `chandra_repro`, `fluximage`, `merge_obs`, `wavdetect`, and `dmextract`.[^raw]
- **MARX** (`entities/marx`, candidate) — Simulation tool cited in software acknowledgments.[^raw]
- [emcee](../entities/emcee.md) and [Astropy](../entities/astropy.md) — Python packages used for MCMC modeling and astronomical calculations.[^raw]

## Entities Mentioned
- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory for ICM morphology and AGN point-source detection.
- **MaDCoWS** (`entities/madcows`, candidate) — Source survey for the nine $z \sim 1$ massive clusters.
- [WISE](../entities/wise.md) — Infrared survey used to identify MaDCoWS clusters.
- [Planck](../entities/planck.md) — Reference cosmology and PSZ2 counterpart catalog.
- [CIAO](../entities/ciao.md) — X-ray data reduction and analysis suite.
- [emcee](../entities/emcee.md) — MCMC sampling library.
- [Astropy](../entities/astropy.md) — Core Python astronomy library.

## Concepts Covered
- **X-Ray AGN Activity** (`concepts/x-ray-agn`, candidate) — Excess X-ray point-source populations in $z \sim 1$ massive clusters relative to local fields.
- **Photon Asymmetry** (`concepts/photon-asymmetry`, candidate) — $A_{\text{phot}}$ X-ray morphological statistic used to separate disturbed mergers ($A_{\text{phot}} > 0.6$) from relaxed clusters.
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Regulation of star formation and cold gas reservoirs in cluster galaxies via AGN feedback and environmental stripping.
- [Ram-Pressure Stripping](../concepts/ram-pressure-stripping.md) — ICM ram pressure potentially driving gas toward galaxy centers to trigger AGN in cluster outskirts or exhausting cold gas.
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN triggering and feedback regulating host-galaxy star formation.
- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — X-ray $Y_X$--$M_{500}$ mass estimation for IR-selected clusters.

## Limitations & Caveats
- Small sample size (nine clusters, with MOO J1155+3901 excluded due to low S/N) limits statistical power, making p-values unreliable in morphology-split subsamples.[^raw]
- Optical imaging does not resolve galaxy-galaxy interactions or mergers directly, preventing an independent test of merger-rate vs. ram-pressure scenarios.[^raw]
- X-ray selection in the 0.7--7.0 keV band has reduced sensitivity to Compton-thick AGN, which can bias the measured AGN census.[^raw]
- Limited X-ray telescope sensitivity at $z \sim 1$ and lack of complete spectroscopic redshifts for all X-ray point sources motivate larger multiwavelength spectroscopic follow-up.[^raw]

## Key Figures
- `sensitivity_maps.pdf` — 0.7--7.0 keV flux sensitivity maps ($\text{erg cm}^{-2}\text{ s}^{-1}$) for the nine MaDCoWS cluster fields at $P_B = 0.004$ and $\Gamma = 1.4$.[^raw]
- `agn_space_den_vs_mass_field_mass_binned.pdf` — Completeness-corrected excess AGN space density in $1.0r_{500}$ isophotes versus cluster mass $M_{500}$, showing the best-fit $M^{-0.5^{+0.18}_{-0.18}}$ power law.[^raw]
- `agn_den_vs_mass_field_lum_iso_slice_1.0_1.5_mass_bins.pdf` — Completeness-corrected excess AGN surface density versus cluster mass in $1.0r_{500}$ (left) and $1.5r_{500}$ (right) isophotes split by disturbed ($A_{\text{phot}} > 0.6$) and relaxed ($A_{\text{phot}} < 0.6$) morphologies, with Spearman's $\rho$ KDE insets.[^raw]
- `agn_den_vs_aphot_field_aphot_bins.pdf` — Excess AGN surface density as a function of photon asymmetry $A_{\text{phot}}$.[^raw]
- `agn_den_vs_sb.pdf` — AGN surface density as a function of cluster X-ray surface brightness.[^raw]
- `aphots.pdf` and `aphots_masked.pdf` — Cluster X-ray photon asymmetry ($A_{\text{phot}}$) maps and point-source-masked cluster isophotes.[^raw]
- `combined_dN-dS_logN-logS.pdf` and `logN-logS_iso_1r500_1.5r500_aphot_bins.pdf` — Cumulative $\log N$--$\log S$ and differential $dN/dS$ number-count models across cluster isophotes and $A_{\text{phot}}$ bins.[^raw]

[^raw]: Muhibullah, Mustafa (2025). "The Massive and Distant Clusters of WISE Survey. XII. Exploring X-Ray Active Galactic Nuclei in Dynamically Active Massive Galaxy Clusters at z ∼ 1." 2025ApJ...983...47M.
