---
type: Source
title: "Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter"
description: "Compares Dark Energy Survey (DES) Science Verification 5-band and HST-CLASH 17-band catalogues of the galaxy cluster RXC J2248.7-4431, calibrating DES photometric redshifts, star/galaxy separation, and stellar mass estimates to measure a cluster stellar-to-total mass fraction of $f_\\star = (6.8 \\pm 1.7)\\times 10^{-3}$ within $r_{200c}$."
tags: ["galaxy-clusters", "stellar-mass", "weak-lensing", "photometric-redshifts"]
aliases: ["2016MNRAS.463.1486P", "1601.00589"]
bibcode: "2016MNRAS.463.1486P"
arxiv: "1601.00589"
doi: "10.48550/arXiv.1601.00589"
year: 2016
first_author: "Palmese, A."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:03:55Z }
resource: "https://ui.adsabs.harvard.edu/abs/2016MNRAS.463.1486P"
sources:
  - id: "raw"
    resource: "../../raw/2016MNRAS.463.1486P"
    title: "Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter"
    author: "human:palmese"
    last_modified: "2016-01-01T00:00:00Z"
---

# Palmese (2016): Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter

## Summary
This paper tests the catalogue-level performance of early [Dark Energy Survey (DES)](../entities/des.md) Science Verification (SV) observations of the massive galaxy cluster RXC J2248.7--4431 ($z = 0.3475$, also known as Abell S1063 or MACS 2248--4431) by using deeper, space-based [CLASH](../entities/clash.md) observations from the [Hubble Space Telescope (HST)](../entities/hst.md) as a validation truth table.[^raw] The authors compare 5-band optical/NIR DES ($grizY$) photometry against 17-band CLASH ($2000\text{--}17000\,\mathrm{\AA}$) data across detectability, star/galaxy separation, and [Photometric Redshifts](../concepts/photometric-redshifts.md) computed with **LePhare** (`entities/lephare`, candidate).[^raw]

To overcome a $z \sim 0.1$ photometric-redshift offset in DES caused by a colour--redshift degeneracy without UV bands below $z = 0.4$ (which would otherwise bias stellar masses by $\sim 0.16$ dex), the authors develop a method that fixes the cluster redshift (using the spectroscopic redshift or [redMaPPer](../entities/redmapper.md) cluster photo-$z$), treats red-sequence galaxies from redMaPPer separately from blue galaxies, and uses the wide [Dark Energy Camera (DECam)](../entities/decam.md) field of view to perform statistical background subtraction for blue cluster members.[^raw] Combining these stellar mass measurements with DES weak-lensing total mass profiles and aperture-mass maps from Melchior et al., they derive the radial stellar-to-total mass fraction $f_\star$ out to and beyond $r_{200c} \simeq 2$ Mpc.[^raw]

## Key Claims & Measurements
- **Catalogue matching and completeness:** Spatial matching within $1.5''$ between the DES SV catalogue ($374\,294$ sources over $\sim 3\;\mathrm{deg}^2$) and the CLASH catalogue ($3\,471$ sources over $\sim 5'\times 4'$) yields 609 matched sources, meaning DES recovers 18% of CLASH sources (rising to 20% with enhanced deblending), primarily limited by the $\gtrsim 2$ mag deeper CLASH $10\sigma$ depth.[^raw]
- **Photometric consistency:** For matched galaxies with $S/N > 10$ (after removing saturated/corrupted objects and accounting for filter differences), mean isophotal magnitude offsets between DES and CLASH satisfy $|\Delta m| \leq 0.13$ across all $griz$ bands.[^raw]
- **Star/galaxy separation:** Using CLASH `CLASS_STAR < 0.08` as truth, a DES `CLASS_STAR_I` cut between $0.7$ and $0.9$ achieves $>90\%$ galaxy purity and completeness, outperforming the default DESDM `SPREAD_MODEL_I > 0.003` cut (which yields $77.4\%$ completeness and $97.3\%$ purity).[^raw]
- **Stellar mass accuracy:** Assuming the cluster spectroscopic redshift ($z = 0.3475$), DES 5-filter stellar masses agree within 25% of CLASH 17-filter stellar masses; without fixing the cluster redshift, the $z \sim 0.1$ DES photo-$z$ offset biases stellar masses by $\sim 0.16$ dex.[^raw]
- **Stellar-to-total mass fraction:** Within the projected radius $r_{200c} \simeq 2$ Mpc, the DES stellar-to-total mass fraction is $f_\star (< r_{200c}) = (6.8 \pm 1.7) \times 10^{-3}$ ($\sim 0.7\%$).[^raw]
- **Cosmic baryon fraction in stars:** Comparing $f_\star \sim 0.7\%$ in the cluster core to the cosmological baryon fraction $\Omega_b / \Omega_m \approx 16\%$ implies that only $\sim 4\%$ of baryons are locked into stars.[^raw]
- **DES vs. CLASH $f_\star$ profile agreement:** When adopting the same [NFW Profile](../concepts/nfw-profile.md) parameterization for the total dark matter halo mass, the DES and CLASH $f_\star$ radial profiles agree within $1\sigma$, and outside $r_{200c}$ DES recovers the cosmic average $f_{\star,\mathrm{cosmic}} = (9 \pm 1) \times 10^{-3}$.[^raw]
- **Weak-lensing vs. stellar mass map correlation:** Pixel-by-pixel cross-correlation between the DES stellar mass density map ($\log M_\star$) and the DES weak-lensing aperture-mass signal-to-noise map ($M_{\mathrm{ap}} / \sigma_{\mathrm{ap}}$) over $30'\times 30'$ yields a Pearson correlation coefficient of $r = 0.30$, diluted by line-of-sight [Projection Effects](../concepts/projection-effects.md) in lensing.[^raw]

## Key Equations & Formalism
- **Overdensity mass and radius convention** (assuming $\Omega_m = 0.3$, $\Omega_\Lambda = 0.7$, $h = 0.7$, where $\Delta = 200$):
  $$M_{\Delta m} = \Delta \frac{4\pi}{3} r_{\Delta m}^3 \rho_m$$
  where $r_{\Delta m}$ is the sphere radius enclosing overdensity $\Delta$ relative to the mean matter density $\rho_m$ (and analogously $M_{\Delta c}$, $r_{\Delta c}$ relative to critical density $\rho_c$ at cluster redshift).[^raw]
- **Galaxy completeness ($c_g$) and purity ($p_g$)** in star/galaxy separation:
  $$c_g = \frac{N_G}{N_G + M_G}\;, \qquad p_g = \frac{N_G}{N_G + M_S}\;$$
  where $N_G$ is the number of true galaxies classified as galaxies in DES, $M_G$ is the number of true galaxies misclassified as stars, and $M_S$ is the number of stars misclassified as galaxies (using CLASH `CLASS_STAR < 0.08` as true galaxies).[^raw]
- **Weak-lensing aperture mass ($M_{\mathrm{ap}}$) and its variance ($\sigma_{M_{\mathrm{ap}}}^2$):**
  $$M_{\mathrm{ap}}(\vartheta) = \sum_j Q(|\vartheta - \vartheta_j|)\,\epsilon_t(\vartheta_j)\;, \qquad \sigma_{M_{\mathrm{ap}}}^2 = \frac{\sigma_\epsilon^2}{2}\sum_j Q^2(|\vartheta - \vartheta_j|)\;$$
  where $\epsilon_t(\vartheta_j)$ is the tangential ellipticity of source galaxy $j$ with respect to aperture centre $\vartheta$, $Q$ is the radial weight function, and $\sigma_\epsilon$ is the intrinsic ellipticity dispersion.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $r_{\Delta c}, r_{\Delta m}$ | Cluster overdensity radius relative to critical ($c$) or mean matter ($m$) density | Mpc (or kpc) |
| $M_{\Delta c}, M_{\Delta m}$ | Total mass enclosed within $r_{\Delta c}$ or $r_{\Delta m}$ | $M_\odot$ |
| $M_\star$ | Galaxy or cluster stellar mass | $M_\odot$ |
| $f_\star$ | Stellar-to-total mass fraction ($M_\star / M_{\mathrm{tot}}$) | dimensionless |
| $f_{\star,\mathrm{cosmic}}$ | Cosmic average stellar-to-total mass fraction | dimensionless |
| $c_g$ | Galaxy completeness in star/galaxy separation | dimensionless |
| $p_g$ | Galaxy purity in star/galaxy separation | dimensionless |
| $M_{\mathrm{ap}}(\vartheta)$ | Weak-lensing aperture mass at angular position $\vartheta$ | dimensionless |
| $\sigma_{M_{\mathrm{ap}}}^2$ | Variance of the weak-lensing aperture mass | dimensionless |
| $\epsilon_t(\vartheta_j)$ | Tangential ellipticity of source galaxy $j$ | dimensionless |
| $Q(|\vartheta - \vartheta_j|)$ | Circular aperture weight function | dimensionless |

## Data, Mocks & Tools Used
- [Dark Energy Survey (DES)](../entities/des.md) — Science Verification (SVA1) $grizY$ imaging and photometry over $\sim 3\;\mathrm{deg}^2$ around RXC J2248.7--4431 ($10\sigma$ depths: $g\sim 24.45$, $r\sim 24.30$, $i\sim 23.50$, $z\sim 22.90$, $Y\sim 21.70$).[^raw]
- [CLASH](../entities/clash.md) — 17-band [Hubble Space Telescope (HST)](../entities/hst.md) ACS/WFC3 photometry ($2000\text{--}17000\,\mathrm{\AA}$) over $\sim 5'\times 4'$ used as the validation truth table.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Wide-field ($\sim 3\;\mathrm{deg}^2$) camera on the Blanco 4-m telescope at CTIO enabling single-pointing cluster and background measurements.[^raw]
- [SExtractor](../entities/sextractor.md) — Source detection, `MAG_AUTO` / isophotal photometry, `CLASS_STAR`, and `SPREAD_MODEL` measurements in both DES and CLASH.[^raw]
- [Balrog](../entities/balrog.md) — Artificial galaxy injection on DES SV images to measure $riz$ completeness and $10\sigma$ magnitude limits.[^raw]
- [redMaPPer](../entities/redmapper.md) — Identification of red-sequence cluster member galaxies and cluster photometric redshift.[^raw]
- **LePhare** (`entities/lephare`, candidate) — Template-fitting code used to compute photometric redshifts and galaxy stellar masses for both DES and CLASH.[^raw]

## Entities Mentioned
- [Dark Energy Survey (DES)](../entities/des.md) — Primary wide-field optical/NIR survey under validation.[^raw]
- [Hubble Space Telescope (HST)](../entities/hst.md) — Space-based observatory providing CLASH validation data.[^raw]
- [CLASH](../entities/clash.md) — 25-cluster HST multi-cycle treasury programme providing 17-band photometry of RXC J2248.7--4431.[^raw]
- [Dark Energy Camera (DECam)](../entities/decam.md) — Instrument used for DES observations.[^raw]
- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Referenced as a benchmark wide-field photometric survey.[^raw]
- [ROSAT](../entities/rosat.md) — X-ray observatory whose REFLEX survey catalogued RXC J2248.7--4431.[^raw]
- [Subaru Telescope](../entities/subaru.md) — Referenced via Umetsu et al. (2015) wide-field lensing observations of CLASH clusters.[^raw]
- [Planck](../entities/planck.md) — Referenced for the cosmological baryon-to-matter density ratio $\Omega_b/\Omega_m \approx 16\%$.[^raw]
- [redMaPPer](../entities/redmapper.md) — Red-sequence cluster finder used to separate red cluster members.[^raw]
- [SExtractor](../entities/sextractor.md) — Photometry and morphology catalogue software.[^raw]
- [Balrog](../entities/balrog.md) — Image simulation pipeline for DES completeness tests.[^raw]

## Concepts Covered
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Comparison of 5-band DES vs. 5-, 8-, and 17-band CLASH photo-$z$'s and characterization of the $z\sim 0.1$ UV-dropout degeneracy.[^raw]
- [NFW Profile](../concepts/nfw-profile.md) — Parametric dark matter halo profile used to compare DES and CLASH $f_\star$ radial profiles.[^raw]
- [Brightest Cluster Galaxies (BCGs)](../concepts/brightest-cluster-galaxy.md) — Contributes to $M_\star$ at small radii ($R \to 0$) where parametric NFW $M_{\mathrm{tot}}$ drops toward zero.[^raw]
- [Projection Effects](../concepts/projection-effects.md) — Line-of-sight mass structures (including a background cluster at $z \sim 0.6$) diluting the pixel-level correlation between weak-lensing $M_{\mathrm{ap}}/\sigma_{\mathrm{ap}}$ and cluster $\log M_\star$.[^raw]
- [Stellar Mass Function](../concepts/stellar-mass-function.md) — Discussed as a future application of the background-subtracted DES cluster stellar mass method.[^raw]
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Explored via separate accounting of red-sequence and blue star-forming cluster galaxies.[^raw]

## Limitations & Caveats
- **DES depth and completeness:** Because CLASH is $\gtrsim 2$ mag deeper in $griz$ and detects on ACS+IR images (whereas DES detects on optical $riz$), DES recovers only 18% of CLASH sources.[^raw]
- **No direct DES vs. CLASH weak-lensing shape comparison:** Weak-lensing shear calibration for faint DES galaxies in the crowded cluster core is noisy and affected by ground-based blending, so shear comparison was not performed.[^raw]
- **Photo-$z$ degeneracy below $z = 0.4$:** Without UV bands, DES photo-$z$'s suffer a colour--redshift degeneracy producing a $z \sim 0.1$ offset that biases individual galaxy stellar masses by $\sim 0.16$ dex unless the cluster redshift is fixed.[^raw]
- **Aperture differences:** DES uses `MAG_AUTO` while CLASH uses isophotal apertures, motivating future comparisons using stellar mass-to-light ratios.[^raw]
- **Single-cluster statistical uncertainties:** Large radial $f_\star$ error bars—dominated by weak-lensing mass uncertainties and line-of-sight projection—prevent detecting a subtle radial trend in a single cluster.[^raw]

## Key Figures
- `clash_F625.jpeg` — $1'\times 1'$ CLASH F625W image cutout of RXC J2248.7--4431.[^raw]
- `des_r.jpeg` — $1'\times 1'$ DES $r$-band image cutout of the same region for visual resolution/blending comparison.[^raw]
- `des_vs_clash_5filt.pdf` — DES vs. CLASH LePhare photo-$z$ comparison using only the 5 HST filters analogous to DES $grizY$.[^raw]
- `des_vs_clash_17filt.pdf` — DES vs. CLASH LePhare photo-$z$ comparison using all 17 CLASH filters.[^raw]
- `WLbothmaps_melchior.eps` — $30'\times 30'$ DES total stellar mass density map overlaid with DES weak-lensing aperture-mass ($M_{\mathrm{ap}}/\sigma_{\mathrm{ap}}$) contours from Melchior et al.[^raw]
- `all_profiles.png` — Radial stellar mass and stellar-to-total mass fraction profiles.[^raw]
- `clashvsdes.pdf` — Comparison of DES and CLASH stellar mass estimates.[^raw]
- `clashvsdes_zcl.pdf` — Comparison of DES and CLASH stellar mass estimates when assuming the cluster redshift.[^raw]

[^raw]: Palmese, A. (2016). "Comparing Dark Energy Survey and HST-CLASH observations of the galaxy cluster RXC J2248.7-4431: implications for stellar mass versus dark matter." 2016MNRAS.463.1486P.
