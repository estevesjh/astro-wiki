---
type: Source
title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
description: "Uses 2,800 DES clusters at 0.20 < z < 0.60 to show that the magnitude gap M14 is a latent variable in the BCG+ICL stellar mass–halo mass relation and correlates strongly with the ICL fraction."
tags: ["cluster-galaxy-evolution", "bcg-icl", "magnitude-gap"]
aliases: ["2025MNRAS.538..622G", "2409.02184"]
bibcode: "2025MNRAS.538..622G"
arxiv: "2409.02184"
doi: "10.1093/mnras/staf277"
year: 2025
first_author: "Golden-Marx, Jesse B."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:16:52Z }
resource: "https://ui.adsabs.harvard.edu/abs/2025MNRAS.538..622G"
sources:
  - id: "raw"
    resource: "../../raw/2025MNRAS.538..622G"
    title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
    author: "human:golden-marx"
    last_modified: "2025-01-01T00:00:00Z"
---

# Golden-Marx (2025): The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap

## Summary
This paper investigates the hierarchical assembly of Bright Central Galaxies (BCGs) and the surrounding intracluster light (ICL) using a sample of 2,800 galaxy clusters at $0.20 < z < 0.60$ drawn from the [Dark Energy Survey (DES)](../entities/des.md) [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) catalog combined with deeper [DES Year 6](../entities/des-y6.md) co-added imaging.[^raw] Because observationally disentangling the BCG from the diffuse ICL is ambiguous, the authors treat BCG+ICL as a linked system partitioned by fixed radial apertures: the BCG core ($0\text{--}30\,\mathrm{kpc}$), the BCG+ICL transition region ($30\text{--}80\,\mathrm{kpc}$), and the outer ICL ($>80\,\mathrm{kpc}$).[^raw] Stellar masses are derived from DES $i$-band aperture magnitudes using passive spectral energy distribution modeling, while halo masses are estimated via the [Mass-Richness Relation](../concepts/mass-richness-relation.md).[^raw]

By incorporating the magnitude gap ($\mathrm{M14}$)—the $r$-band brightness difference between the BCG (within $30\,\mathrm{kpc}$) and the fourth-brightest cluster member within $0.5\,R_{200,c}$—as a third parameter in a hierarchical Bayesian stellar mass–halo mass (SMHM) relation, the study demonstrates that $\mathrm{M14}$ acts as a latent variable that increases the SMHM slope and reduces intrinsic scatter.[^raw] Furthermore, in non-overlapping radial bins, the transition region ($30\text{--}80\,\mathrm{kpc}$) exhibits both the strongest correlation with halo mass and a statistically significant correlation with $\mathrm{M14}$ comparable to that of the BCG core, even though $\mathrm{M14}$ and the $30\text{--}80\,\mathrm{kpc}$ light are independent measurements.[^raw] Using stacked measurements, the authors also establish a strong positive correlation between $\mathrm{M14}$ and the ICL fraction, supporting a picture in which mergers that build the BCG simultaneously grow the transition region and ICL, and suggesting that high $\mathrm{M14}$ combined with high ICL fraction traces dynamically relaxed clusters.[^raw]

## Key Claims & Measurements
- **Sample & Imaging Depth:** Analyzes 2,800 clusters at $0.20 < z < 0.60$ selected from [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) v6.5.22+2 ($\lambda > 20$, corresponding to $M_{\rm halo} \gtrsim 10^{14.1}\,M_\odot$) on [DES Year 6](../entities/des-y6.md) co-added imaging, which reaches median $3\sigma$ surface brightness limits of $r = 28.32^{+0.06}_{-0.12}\ \mathrm{mag\,arcsec^{-2}}$ and $i = 27.87^{+0.06}_{-0.09}\ \mathrm{mag\,arcsec^{-2}}$ ($\sim 0.5\ \mathrm{mag\,arcsec^{-2}}$ deeper than DES Y3).[^raw]
- **BCG Aperture Validation:** Single-Sérsic fits to the inner light profiles show that the $30\,\mathrm{kpc}$ inner aperture encompasses at least $2\,R_{\rm eff}$ for the vast majority of BCGs in the sample, with no observed trend in $R_{\rm eff}$ against halo mass or $\mathrm{M14}$ over this high-mass regime.[^raw]
- **$\mathrm{M14}$ as a Latent SMHM Parameter (Cumulative Apertures):** Including $\mathrm{M14}$ when measuring BCG+ICL stellar mass from the core outward increases the SMHM slope $\beta$ by $0.1\text{--}0.15$ and decreases the intrinsic scatter $\sigma_{\rm int}$ by $0.01\text{--}0.04\ \mathrm{dex}$ depending on the outer aperture radius, while the $\mathrm{M14}$ correlation $\gamma$ weakens toward larger radii.[^raw]
- **Transition Region Dominance (Unique Apertures):** In non-overlapping radial bins, the $30\text{--}80\,\mathrm{kpc}$ transition region shows the strongest correlation between stellar mass and halo mass, and its SMHM slope $\beta$ increases by $30\%$ when $\mathrm{M14}$ is included.[^raw]
- **Radial Extent of $\mathrm{M14}$ Correlation:** The stellar mass–$\mathrm{M14}$ correlation parameter $\gamma$ is statistically significant in the $0\text{--}30\,\mathrm{kpc}$, $30\text{--}80\,\mathrm{kpc}$, and $80\text{--}150\,\mathrm{kpc}$ bins, drops significantly beyond $80\,\mathrm{kpc}$, and is statistically equivalent across $0\text{--}30\,\mathrm{kpc}$, $0\text{--}80\,\mathrm{kpc}$, and $30\text{--}80\,\mathrm{kpc}$, indicating that the transition region grows via BCG hierarchical mergers while the outer ICL grows via processes such as tidal stripping.[^raw]
- **ICL Fraction vs. $\mathrm{M14}$:** Clusters with large magnitude gaps ($\mathrm{M14} > 2.0$) exhibit mean stacked ICL fractions more than $50\%$ higher than clusters with small magnitude gaps ($\mathrm{M14} < 1.0$).[^raw]

## Key Equations & Formalism
- **Logarithmic Stellar Mass–Halo Mass (SMHM) Scaling:**
  $$\log_{10}(M_*) \propto \beta \times \log_{10}(M_{\rm halo})$$
  where $M_*$ is the BCG+ICL stellar mass within a specified radial aperture, $M_{\rm halo}$ is the cluster dark matter halo mass (estimated from [Cluster Richness](../concepts/cluster-richness.md) $\lambda$), and $\beta$ is the SMHM slope (augmented by a third linear term $\gamma$ for $\mathrm{M14}$ and intrinsic scatter $\sigma_{\rm int}$ in the hierarchical Bayesian model; the explicit three-parameter likelihood equations reside in the truncated middle sections of the source text).[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Cluster photometric redshift | dimensionless ($0.20 < z < 0.60$) |
| $\lambda$ | redMaPPer optical richness | dimensionless ($\lambda > 20$) |
| $M_{\rm halo}$ | Cluster dark matter halo mass | $M_\odot / h$ ($h = 0.7$, flat $\Lambda$CDM) |
| $M_*$ | BCG+ICL stellar mass within an aperture | $M_\odot$ |
| $\mathrm{M14}$ | $r$-band magnitude gap between BCG ($<30\,\mathrm{kpc}$) and 4th brightest member within $0.5\,R_{200,c}$ | mag |
| $R_{200,c}$ | Radius enclosing 200 times the critical density of the Universe | $\mathrm{kpc}$ or $\mathrm{Mpc}$ |
| $R_{\rm eff}$ | BCG effective radius from single-Sérsic fit | $\mathrm{kpc}$ |
| $R_{\rm Kron}$ | Kron radius used for elliptical galaxy masking ($3.5\,R_{\rm Kron}$) | arcsec / kpc |
| $P_{\rm mem}$ | redMaPPer cluster member probability | dimensionless |
| $P_{\rm Cen}$ | redMaPPer central galaxy probability | dimensionless |
| $\beta$ | SMHM relation slope with respect to $\log_{10}(M_{\rm halo})$ | dimensionless |
| $\gamma$ | SMHM correlation coefficient with $\mathrm{M14}$ at fixed halo mass | $\mathrm{dex\,mag^{-1}}$ |
| $\sigma_{\rm int}$ | Intrinsic scatter in stellar mass at fixed halo mass | $\mathrm{dex}$ |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) / [DES Year 6](../entities/des-y6.md) — deep $riz$ co-added imaging ($5\sigma$ detection threshold, global FOV background subtraction) used to extract individual BCG+ICL surface brightness profiles.[^raw]
- [DECam](../entities/decam.md) — 570-megapixel, $2.2\,\mathrm{deg}$ FOV imager on the Victor M. Blanco 4-m telescope providing the DES Y6 photometry.[^raw]
- [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) (v6.5.22+2) — provides the parent cluster catalog ($\lambda > 20$), central galaxy candidates ($P_{\rm Cen}$), and cluster membership probabilities ($P_{\rm mem}$) and $r$-band model magnitudes for $\mathrm{M14}$.[^raw]
- **EzGal** (`entities/ezgal`, candidate) — SED modeling software used to convert $i$-band aperture magnitudes to stellar masses assuming a Bruzual & Charlot (2003) SPS model, Salpeter (1955) IMF, $z_{\rm form} = 4.9$, and metallicity $Z = 0.008$ ($66\%\,Z_\odot$).[^raw]
- [Source Extractor](../entities/sextractor.md) & **SWarp** (`entities/swarp`, candidate) — standard local background tools explicitly avoided in favor of single-exposure global FOV background subtraction to preserve diffuse ICL.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — wide-field $5,000\,\mathrm{deg}^2$ optical survey providing the cluster sample and deep imaging.[^raw]
- [DES Year 3](../entities/des-y3.md) — Gold photometric data underlying the redMaPPer cluster catalog.[^raw]
- [DES Year 6](../entities/des-y6.md) — co-added imaging (including DES DR2) used for ICL profile measurements.[^raw]
- [DECam](../entities/decam.md) — wide-field CCD camera used for DES observations.[^raw]
- [redMaPPer](../entities/redmapper.md) — optical cluster finder supplying cluster richness, BCG candidates, and member probabilities.[^raw]
- [GAMA](../entities/gama.md) — galaxy group/cluster survey referenced for $\mathrm{M12}$ stellar mass offset comparisons.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Frontier Fields observations cited in ICL fraction vs. dynamical state comparisons.[^raw]
- [Magneticum](../entities/magneticum.md) — hydrodynamic simulation suite compared against for ICL fraction and dynamical state trends.[^raw]
- **The 300 Project** (`entities/the-300-project`, candidate) — cluster simulation suite compared against for ICL fraction vs. dynamical state.[^raw]
- [Euclid](../entities/euclid.md), [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md), and [JWST](../entities/jwst.md) — future/current facilities identified for extending BCG+ICL and $\mathrm{M14}$ studies to $z \approx 1.5$ and IR wavelengths.[^raw]

## Concepts Covered
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — central massive elliptical galaxies growing via two-phase (in-situ core + ex-situ merger envelope) assembly.[^raw]
- [Intracluster Light (ICL)](../concepts/intracluster-light.md) — diffuse stellar halo surrounding BCGs, measured here in fixed radial apertures ($>80\,\mathrm{kpc}$) and via stacked ICL fractions.[^raw]
- **Stellar Mass–Halo Mass (SMHM) Relation** (`concepts/stellar-mass-halo-mass-relation`, candidate) — linear log-log relation linking BCG+ICL $M_*$ to cluster $M_{\rm halo}$, extended with $\mathrm{M14}$.[^raw]
- **Magnitude Gap (M14)** (`concepts/magnitude-gap`, candidate) — $r$-band brightness gap between the BCG and 4th brightest member within $0.5\,R_{200,c}$, tracing hierarchical growth and dynamical relaxation.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer $\lambda > 20$ richness used to select clusters and infer halo masses.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — scaling relation used to estimate $M_{\rm halo}$ from $\lambda$.[^raw]
- [Miscentering](../concepts/miscentering.md) — acknowledged in redMaPPer BCG selection ($\sim 80\%$ central accuracy), tested via high- vs. low-$P_{\rm Cen}$ subsamples in the appendix.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — used to select the $0.20 < z < 0.60$ cluster sample and set redshift-dependent $0.2\,L^*$ masking limits.[^raw]
- [Bayesian Inference](../concepts/bayesian-inference.md) — hierarchical Bayesian framework used to fit $\beta$, $\gamma$, and $\sigma_{\rm int}$ of the SMHM relation.[^raw]

## Limitations & Caveats
- **BCG–ICL Separation:** Fixed circular radial apertures ($0\text{--}30$, $30\text{--}80$, $>80\,\mathrm{kpc}$) are used instead of morphological or kinematic decomposition, because disentangling BCG and ICL light observationally is ambiguous; furthermore, ICL fraction values depend on the chosen aperture definition, complicating direct comparisons with CICLE-based X-ray studies.[^raw]
- **Redshift & Mass Range:** Analysis is restricted to $0.20 < z < 0.60$ and $\lambda > 20$ ($M_{\rm halo} \gtrsim 10^{14.1}\,M_\odot$) due to DES redMaPPer completeness, which prevents detecting $R_{\rm eff}$ trends with halo mass or $\mathrm{M14}$ over the restricted mass range.[^raw]
- **Passive SED Assumptions:** Stellar masses rely on single-band ($i$-band) passive EzGal modeling with fixed formation redshift ($z = 4.9$) and fixed subsolar metallicity ($0.008 = 66\%\,Z_\odot$), as DES photometry cannot independently constrain star-formation histories or radial metallicity gradients.[^raw]
- **Miscentering & Masking:** redMaPPer BCG identification is correct at $\sim 80\%$ frequency and no explicit miscentering correction is applied during image reduction (though appendix splits on $P_{\rm Cen}$ show no impact on SMHM parameters). Bright foreground stars and nearby galaxies ($< 526\arcsec$) are removed, and residual background beyond $500\,\mathrm{kpc}$ is subtracted.[^raw]
- **Truncated Middle Sections:** Detailed parameter tables and exact likelihood equations in Sections 3.2–6 were truncated in the supplied text extract, so only values explicitly stated in the abstract, Sections 1–3.1, and Sections 6–7 are reported here.[^raw]

## Key Figures
- `Sersic_paramemters_vs_Mhalo_M14_v2.pdf` — Single-Sérsic effective radius $R_{\rm eff}$ versus halo mass and $\mathrm{M14}$, showing that the $30\,\mathrm{kpc}$ BCG aperture encloses $\ge 2\,R_{\rm eff}$ for most of the sample with no trend against $M_{\rm halo}$ or $\mathrm{M14}$.[^raw]
- `ICL_Fraction_multiple_versions.pdf` — Stacked ICL and BCG+ICL fractions as a function of $\mathrm{M14}$, demonstrating that large-$\mathrm{M14}$ clusters ($\mathrm{M14} > 2.0$) have mean ICL fractions $>50\%$ higher than low-$\mathrm{M14}$ clusters ($\mathrm{M14} < 1.0$).[^raw]
- `M14_Mhalo_dist_all.pdf` — Distribution of $\mathrm{M14}$ and halo mass across the cluster sample.[^raw]
- `Example_Posterior2.pdf` — Example posterior parameter constraints from the hierarchical Bayesian SMHM model.[^raw]
- `M14_noM14_SMHM_params.pdf` — Comparison of SMHM parameters ($\beta$, $\sigma_{\rm int}$) with and without $\mathrm{M14}$ across apertures.[^raw]
- `Core_noCore_M14_SMHM_params.pdf` — Comparison of SMHM parameters with $\mathrm{M14}$ for cumulative (core-included) versus core-excluded apertures.[^raw]
- `Overplot_SMHM_uniquebins.pdf` — Overplot of SMHM relations in unique, non-overlapping radial bins ($0\text{--}30$, $30\text{--}80$, $80\text{--}150$, $150\text{--}225$, $225\text{--}300\,\mathrm{kpc}$).[^raw]
- `SMHM_M14_ICL_core_v2_21_overplot.pdf` — Overplot of the SMHM+$\mathrm{M14}$ relation across cumulative core-included apertures.[^raw]
- `SMHM_M14_ICL_nocore_v2_21_overplot.pdf` — Overplot of the SMHM+$\mathrm{M14}$ relation across core-excluded apertures.[^raw]

[^raw]: Golden-Marx, Jesse B. (2025). "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap." 2025MNRAS.538..622G.
