---
type: Source
title: "Luminous red galaxies in clusters: central occupation, spatial distributions and miscentring"
description: "Direct counts of photometric SDSS LRGs and BOSS LOWZ galaxies in redMaPPer clusters reveal that the central LRG occupation converges to ~0.95 rather than unity and that the brightest cluster member is not the central galaxy in 20–30% of clusters."
tags: ["cluster-cosmology", "halo-occupation-distribution", "miscentering"]
aliases: ["2015MNRAS.452..998H", "1503.05200"]
bibcode: "2015MNRAS.452..998H"
arxiv: "1503.05200"
doi: "10.1093/mnras/stv1271"
year: 2015
first_author: "Hoshino, Hanako"
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:02:56Z }
resource: "https://ui.adsabs.harvard.edu/abs/2015MNRAS.452..998H"
sources:
  - id: "raw"
    resource: "../../raw/2015MNRAS.452..998H"
    title: "Luminous red galaxies in clusters: central occupation, spatial distributions and miscentring"
    author: "human:hoshino"
    last_modified: "2015-01-01T00:00:00Z"
---

# Hoshino (2015): Luminous red galaxies in clusters: central occupation, spatial distributions and miscentring

## Summary

This paper tests how Luminous Red Galaxies (LRGs) populate massive dark matter halos by directly counting LRGs in [redMaPPer](../entities/redmapper.md) v5.10 galaxy clusters from [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) DR8 over $0.16 < z < 0.33$ and richness $\lambda > 20$ ($M_{\text{200b}} > 2.44 \times 10^{14} M_\odot$).[^raw] To overcome SDSS spectroscopic fiber collisions—which leave 23% of LRG cluster members without spectroscopic redshifts—the authors construct three photometrically defined LRG samples from DR8 photometry: classical SDSS-I/II LRGs (`DR8PhotLRG`), a $g$-band-cut subsample (`DR8PhotLRG-MgCut`), and a photometric [BOSS](../entities/boss.md) LOWZ sample (`PhotLOWZ`), all showing $>95\%$ agreement with original target catalogs.[^raw]

Using redMaPPer's probabilistic centering ($P_{\text{cen}}$), the authors measure the central LRG occupation function $N_{\text{cen}}(\lambda)$ and convert it to $N_{\text{cen}}(M_{\text{200b}})$.[^raw] Contrary to standard [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) assumptions used in clustering analyses, $N_{\text{cen}}$ does not reach unity at high halo masses, instead converging to $\sim 0.95$ for both classical LRGs and LOWZ galaxies; at $M_{\text{200b}} = 10^{14.5} M_\odot$, direct counts yield $N_{\text{cen}} = 0.73$ compared to $0.89$ from correlation studies.[^raw] Reconciling classical LRG counts with clustering results requires a strong anti-correlation between central galaxy luminosity and cluster richness at fixed halo mass, though this does not resolve the discrepancy for LOWZ galaxies due to their bright magnitude cut.[^raw]

The authors also measure $P_{\text{BNC}}$, the probability that the brightest cluster member is not the central galaxy, finding $P_{\text{BNC}} \approx 20\text{--}30\%$.[^raw] This is roughly a factor of two lower than earlier estimates ($\sim 40\%$), likely aided by improved DR8 sky subtraction, and implies that using the brightest LRG as a cluster center tracer introduces non-negligible [Miscentering](../concepts/miscentering.md) in [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) studies.[^raw] Bright non-central LRGs are also shown to follow a radial distribution truncated at the cluster outskirts, distinct from the NFW-like distribution of red cluster members.[^raw]

## Key Claims & Measurements

- **Cluster and member sample:** 7,730 redMaPPer v5.10 clusters in SDSS DR8 ($i < 21.0$) with $\lambda > 20$ ($M_{\text{200b}} > 2.44 \times 10^{14} M_\odot$), $0.16 < z < 0.33$, and `mask_frac < 0.2`, containing 507,874 cluster member galaxies.[^raw]
- **Fiber collision impact and photometric LRG selection:** Due to SDSS fiber collision limits (55 arcsec in SDSS-I/II; 62 arcsec in SDSS-III), 23% of LRG cluster members lack spectroscopic redshifts.[^raw] Photometric DR8 LRG/LOWZ selections agree with original DR7/target catalogs at $>95\%$ (differing at the $\sim 5\%$ level near selection boundaries, with clipped RMS $\delta m_r = 0.07$ and no systematic offsets).[^raw]
- **Classified LRG fractions:** Applying all Cut I selection criteria classifies 12,001 cluster members (2.36%) and 5,823 central galaxies (75.3%) as classical LRGs.[^raw]
- **Sub-unity central occupation:** Assuming no correlation between central galaxy luminosity and cluster mass at fixed richness, $N_{\text{cen}} = 0.73$ at $M_{\text{200b}} = 10^{14.5} M_\odot$ (versus $N_{\text{cen}} = 0.89$ from two-point correlation studies), and $N_{\text{cen}}$ converges to $0.95$ at large halo masses for both classical LRGs and LOWZ galaxies.[^raw]
- **Luminosity–richness anti-correlation:** A strong anti-correlation between central galaxy brightness ($M_I^{\text{CG}}$) and cluster richness ($\lambda$) at fixed halo mass is required to bring classical LRG $N_{\text{cen}}$ into agreement with clustering studies, but this mechanism lowers $N_{\text{cen}}(M_{\text{200b}})$ for LOWZ galaxies because of the LOWZ bright cut.[^raw]
- **Brightest-not-central fraction:** The probability that the brightest cluster member is not the central galaxy is $P_{\text{BNC}} \approx 20\text{--}30\%$, roughly a factor of $\sim 2$ lower than the $\sim 40\%$ value from Skibba et al. (2011) and in rough agreement with the $30\text{--}40\%$ BLRG miscentering fraction from Hikage et al. (2013).[^raw]
- **Radial distribution of bright non-central LRGs:** Bright non-central LRGs follow a radial offset distribution truncated at the cluster outskirts, differing from the [NFW Profile](../concepts/nfw-profile.md) followed by all red cluster members.[^raw]

## Key Equations & Formalism

- **redMaPPer richness estimator:**
  $$\lambda = \sum_i p_{\text{free}, i} \, p_{\text{mem}, i}$$
  where $p_{\text{mem}, i}$ is the red-sequence membership probability and $p_{\text{free}, i}$ is the probability that galaxy $i$ is not a member of another cluster, summed within the richness-dependent aperture $R_\lambda$.[^raw]
- **redMaPPer probabilistic centering filter:**
  $$u_{\text{cen}} = \phi_{\text{cen}}(m_i \mid z_\lambda, \lambda) \, G_{\text{cen}}(z_{\text{red}}) \, f_{\text{cen}}(w \mid z_\lambda, \lambda), \qquad \sum_{i=1}^5 P_{\text{cen}, i} = 1$$
  where $\phi_{\text{cen}}$ is the luminosity filter in $i$-band apparent magnitude $m_i$, $G_{\text{cen}}$ is the broader photometric redshift filter in $z_{\text{red}}$, $f_{\text{cen}}$ is the local galaxy density filter in $w$, and $P_{\text{cen}, i}$ are normalized over the top five central candidates.[^raw]
- **SDSS LRG color locus coordinates:**
  $$c_\perp = (r_{\text{mod}} - i_{\text{mod}}) - \frac{g_{\text{mod}} - r_{\text{mod}}}{4} - 0.177, \qquad c_\parallel = 0.7 (g_{\text{mod}} - r_{\text{mod}}) + 1.2 \left[(r_{\text{mod}} - i_{\text{mod}}) - 0.177\right]$$
  where $g_{\text{mod}}, r_{\text{mod}}, i_{\text{mod}}$ are extinction-corrected SDSS model magnitudes; galaxies at $z \lesssim 0.4$ lie near $c_\perp = 0$ and advance along $c_\parallel$ with redshift.[^raw]
- **SDSS DR8 Cut I LRG selection:**
  $$r_{\text{Petro}} < 13.116 + \frac{c_\parallel}{0.3}, \quad r_{\text{Petro}} < 19.2, \quad |c_\perp| < 0.2, \quad \mu_{50} < 24.2\ \mathrm{mag\ arcsec^{-2}}, \quad r_{\text{psf}} - r_{\text{mod}} \geq 0.24$$
  where $r_{\text{Petro}}$ is the Petrosian $r$-band magnitude, $\mu_{50}$ is the mean surface brightness within the Petrosian half-light radius, and $r_{\text{psf}}$ is the PSF magnitude.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $\lambda$ | redMaPPer cluster optical richness | dimensionless |
| $R_\lambda$ | Richness-dependent cluster aperture radius | $\mathrm{Mpc}$ (physical) |
| $M_{\text{200b}}$ | Halo mass within $R_{\text{200b}}$ enclosing $200\bar{\rho}$ | $M_\odot$ |
| $z_\lambda$ | Cluster photometric redshift from redMaPPer | dimensionless |
| $p_{\text{mem}}$ | Probability a galaxy is a red cluster member | dimensionless |
| $p_{\text{free}}$ | Probability a galaxy is not a member of another cluster | dimensionless |
| $P_{\text{cen}}$ | redMaPPer probability a candidate is the cluster center | dimensionless |
| $N_{\text{cen}}$ | Mean central galaxy occupation function | dimensionless |
| $N_{\text{sat}}$ | Mean satellite galaxy occupation function | dimensionless |
| $P_{\text{BNC}}$ | Probability the brightest cluster member is not central | dimensionless |
| $c_\perp, c_\parallel$ | Colors perpendicular and parallel to the LRG locus | $\mathrm{mag}$ (AB) |
| $r_{\text{Petro}}$ | Extinction-corrected Petrosian $r$-band magnitude | $\mathrm{mag}$ (AB) |
| $M_I^{\text{CG}}$ | Central galaxy absolute magnitude | $\mathrm{mag}$ (AB) |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR8 photometry (`PhotoPrimary`), DR7 comparison, and SDSS-I/II classical LRG target selection.[^raw]
- [BOSS](../entities/boss.md) — SDSS-III LOWZ ($z < 0.4$) LRG target selection used to define `PhotLOWZ`.[^raw]
- [redMaPPer](../entities/redmapper.md) — v5.10 probabilistic optical cluster catalog ($\lambda > 20$, $0.16 < z < 0.33$).[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary photometric and spectroscopic survey providing DR8 photometry and classical LRGs.[^raw]
- [BOSS](../entities/boss.md) — SDSS-III survey providing the LOWZ LRG sample.[^raw]
- [redMaPPer](../entities/redmapper.md) — Probabilistic red-sequence cluster finder supplying membership and centering probabilities.[^raw]
- [MaxBCG](../entities/maxbcg.md) — Earlier SDSS cluster catalog cited for $\sim 30\%$ central misidentification.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray survey cited for earlier direct LRG HOD counts in 47 clusters.[^raw]
- [DESI](../entities/desi.md) — Future spectroscopic survey cited as sensitive to BLRG miscentering in RSD analyses.[^raw]
- [eBOSS](../entities/boss.md) — Future spectroscopic survey cited alongside PFS and DESI.[^raw]
- **Prime Focus Spectrograph (PFS)** (`entities/pfs`, candidate) — Future spectroscopic survey cited alongside eBOSS and DESI.[^raw]

## Concepts Covered

- [Halo Occupation Distribution (HOD)](../concepts/halo-occupation-distribution.md) — Central and satellite LRG occupation $N_{\text{cen}}(M_{\text{200b}})$ and $N_{\text{sat}}$ tested against direct cluster counts.[^raw]
- [Miscentering](../concepts/miscentering.md) — Brightest-not-central fraction $P_{\text{BNC}}$, redMaPPer $P_{\text{cen}}$, and impact on RSD and lensing.[^raw]
- [Cluster Richness](../concepts/cluster-richness.md) — redMaPPer $\lambda$ definition and richness-dependent central occupation $N_{\text{cen}}(\lambda)$.[^raw]
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Mapping between $\lambda$ and $M_{\text{200b}}$, and sensitivity to central luminosity–richness correlation at fixed halo mass.[^raw]
- [Redshift-Space Distortions (RSD)](../concepts/redshift-space-distortions.md) — Sensitivity of higher-order LRG power spectrum multipoles to satellite BLRGs and Finger-of-God effects.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Cosmological application of SDSS LRG samples.[^raw]
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Weak gravitational lensing cited for halo mass calibration and upcoming Paper II centering tests.[^raw]
- [Percolation](../concepts/percolation.md) — Probabilistic percolation ($p_{\text{free}}$) in the redMaPPer cluster finder.[^raw]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Cluster $z_\lambda$ and galaxy $z_{\text{red}}$ filtering in redMaPPer.[^raw]
- [Halo Model](../concepts/halo-model.md) — 1-halo and 2-halo clustering terms discussed in relation to $N_{\text{cen}}$ constraints.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Distinction between BCGs/BLRGs and true central galaxies ($P_{\text{BNC}}$).[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Radial profile followed by red cluster members, contrasted with bright non-central LRGs.[^raw]

## Limitations & Caveats

- The analysis assumes that redMaPPer centering probabilities ($P_{\text{cen}}$) are accurate; existing X-ray-to-optical comparisons supporting them rely on small, X-ray-selected subsamples, with weak-lensing and cross-correlation tests deferred to Paper II.[^raw]
- Converting $N_{\text{cen}}(\lambda)$ to $N_{\text{cen}}(M_{\text{200b}})$ is sensitive to potential correlations between central galaxy luminosity and cluster richness at fixed halo mass, which cannot be uniquely broken by direct counts alone without a joint conditional luminosity function (CLF), clustering, and galaxy-galaxy lensing analysis.[^raw]
- DR7-selected and DR8-selected LRG samples differ at the $\sim 5\%$ level due to photometric scatter near the color and magnitude selection boundaries.[^raw]
- Counts-in-cylinders and clustering constraints on $N_{\text{cen}}$ at both low and high halo masses may be influenced by standard HOD modeling priors (e.g., requiring a central LRG before hosting satellites, or $N_{\text{cen}} \to 1$ at high mass).[^raw]

## Key Figures

- `P_bnc_mock.pdf` — Impact of two luminosity–richness correlation models (`MOD1` and `MOD2`) versus no correlation on the inferred $P_{\text{BNC}}$, showing that `MOD1` moves results closer to Reid et al. (2009) while increasing tension with Skibba et al. (2011).[^raw]
- `LOWZ_magnitude.pdf` — Magnitude distribution figure for the LOWZ sample (caption not included in extracted text).[^raw]
- `LRG_magnitude.pdf` — Magnitude distribution figure for the classical LRG sample (caption not included in extracted text).[^raw]
- `Ncen_test_luminosity_M200b.pdf` — Test of $N_{\text{cen}}(M_{\text{200b}})$ under central luminosity correlations (caption not included in extracted text).[^raw]
- `P_brightest_not_central.pdf` — Measurement of $P_{\text{BNC}}$ (caption not included in extracted text).[^raw]
- `lrg_ncen_sig07.pdf` — Classical LRG central occupation $N_{\text{cen}}$ figure (caption not included in extracted text).[^raw]
- `offset_distribution.pdf` — Radial offset distribution figure for bright non-central LRGs (caption not included in extracted text).[^raw]
- `rm_clus_870.pdf` — Example redMaPPer cluster figure (caption not included in extracted text).[^raw]
- `rmcg_imag.pdf` — redMaPPer central galaxy $i$-band magnitude distribution figure (caption not included in extracted text).[^raw]

[^raw]: Hoshino, Hanako (2015). "Luminous red galaxies in clusters: central occupation, spatial distributions and miscentring." 2015MNRAS.452..998H.
