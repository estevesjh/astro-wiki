---
type: Concept
title: "Intracluster Light (ICL)"
description: "Diffuse stellar component bound to the gravitational potential of galaxy groups and clusters rather than individual member galaxies, built up through tidal stripping and hierarchical mergers."
tags: ["observable", "galaxy-clusters"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:27:23Z }
sources:
  - id: "behroozi-2013b"
    resource: "../sources/behroozi-2013b.md"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "golden-marx-2022"
    resource: "../sources/golden-marx-2022.md"
    title: "The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies"
    author: "human:golden-marx-jesse-b"
    last_modified: 2022-01-01T00:00:00Z
  - id: "golden-marx-2023"
    resource: "../sources/golden-marx-2023.md"
    title: "Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2023-01-01T00:00:00Z
  - id: "golden-marx-2025"
    resource: "../sources/golden-marx-2025.md"
    title: "The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap"
    author: "human:golden-marx-jesse-b"
    last_modified: 2025-01-01T00:00:00Z
  - id: "gruen-2019"
    resource: "../sources/gruen-2019.md"
    title: "Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing"
    author: "human:gruen-d"
    last_modified: 2019-01-01T00:00:00Z
  - id: "kravtsov-2018"
    resource: "../sources/kravtsov-2018.md"
    title: "Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos"
    author: "human:kravtsov-a-v"
    last_modified: 2018-01-01T00:00:00Z
  - id: "kwiecien-2025"
    resource: "../sources/kwiecien-2025.md"
    title: "Improving galaxy cluster selection with the outskirt stellar mass of galaxies"
    author: "human:kwiecien-matthew"
    last_modified: 2025-01-01T00:00:00Z
  - id: "pillepich-2018b"
    resource: "../sources/pillepich-2018b.md"
    title: "First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies"
    author: "human:pillepich-annalisa"
    last_modified: 2018-01-01T00:00:00Z
  - id: "sampaio-santos-2021"
    resource: "../sources/sampaio-santos-2021.md"
    title: "Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?"
    author: "human:sampaio-santos-h"
    last_modified: 2021-01-01T00:00:00Z
  - id: "schaye-2015"
    resource: "../sources/schaye-2015.md"
    title: "The EAGLE project: simulating the evolution and assembly of galaxies and their environments"
    author: "human:schaye-joop"
    last_modified: 2015-01-01T00:00:00Z
  - id: "zhang-2016"
    resource: "../sources/zhang-2016.md"
    title: "Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2"
    author: "human:zhang-y"
    last_modified: 2016-01-01T00:00:00Z
  - id: "zhang-2026b"
    resource: "../sources/zhang-2026b.md"
    title: "A Splashback-like Feature of Central Galaxies in Galaxy Clusters"
    author: "human:zhang-yuanyuan"
    last_modified: 2026-01-01T00:00:00Z
  - id: "zhou-2023b"
    resource: "../sources/zhou-2023b.md"
    title: "The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters"
    author: "human:zhou-c"
    last_modified: 2023-01-01T00:00:00Z
---

# Intracluster Light (ICL)

## Definition
Intracluster light (ICL) is the diffuse stellar component of galaxy groups and clusters composed of unbound stars orbiting in the cluster gravitational potential rather than within individual satellite galaxies.[^gruen-2019][^pillepich-2018b] Because the surface brightness profile of **Brightest Cluster Galaxies (BCGs)** (`concepts/brightest-cluster-galaxy`, candidate) blends smoothly into this extended diffuse stellar envelope without a population-wide physical break, observational and simulation studies frequently treat the central galaxy and ICL as a linked BCG+ICL system partitioned by fixed physical apertures.[^pillepich-2018b][^sampaio-santos-2021][^golden-marx-2025]

## Mathematical Formulation
Because decomposing the central galaxy from the surrounding diffuse envelope is ambiguous, the BCG+ICL stellar distribution is commonly quantified either through fixed projected physical apertures or through parametric surface-brightness fits.[^pillepich-2018b][^kravtsov-2018][^golden-marx-2025]

In optical imaging analyses, the combined BCG+ICL light is partitioned radially into:
- **BCG core** ($0\text{--}30\,\mathrm{kpc}$), which encompasses at least $2\,R_{\rm eff}$ for the vast majority of massive cluster BCGs;[^golden-marx-2025]
- **BCG+ICL transition region** ($30\text{--}80\,\mathrm{kpc}$) or **outskirt stellar mass** $M_{\mathrm{out}}$ within $[50, 100]\,\mathrm{kpc}$;[^golden-marx-2025][^kwiecien-2025]
- **Outer ICL** ($>80\,\mathrm{kpc}$, or integrated across $50\text{--}300\,\mathrm{kpc}$).[^golden-marx-2023][^golden-marx-2025]

Across stacked cluster profiles, the logarithmic radial gradient $g(r)$ of the combined central galaxy and ICL surface brightness profile $S(r)$ exhibits a local minimum ("dip") between $40$ and $60\,\mathrm{kpc}$ that marks the outer edge of the central galaxy and the onset of the actively accreting ICL region.[^zhang-2026b] In the outer regions of massive halos, 3D radial stellar mass density profiles follow shallow power-law slopes comparable to dark matter:[^pillepich-2018b]

$$-3.5 \lesssim \alpha_{\rm 3D} \lesssim -3$$

The stellar mass contained in the central galaxy and extended envelope scales sub-linearly with host halo mass:[^kravtsov-2018][^pillepich-2018b]

$$M_{\ast,\rm BCG} \propto M_{500}^{\alpha_{\rm BCG}}$$

with $\alpha_{\rm BCG} \approx 0.4 \pm 0.1$ (scatter $\approx 0.17\text{--}0.2\,\mathrm{dex}$) when including extended outer envelopes out to $\gtrsim 100\text{--}300\,\mathrm{kpc}$ via triple Sérsic modeling,[^kravtsov-2018] while fixed $30\,\mathrm{kpc}$ apertures in [IllustrisTNG](../entities/illustristng.md) yield $M_{\ast,<30\,\mathrm{kpc}} \propto (M_{\rm 500c})^{0.49}$ ($\sim 0.12\,\mathrm{dex}$ scatter) at $z = 0$.[^pillepich-2018b] Extending the radial aperture increases the stellar mass–halo mass (SMHM) slope $\beta$, demonstrating that outer diffuse light traces host halo mass more strongly than the inner core.[^golden-marx-2023]

## How It Works
The buildup of the ICL is driven by hierarchical accretion, galaxy mergers, and tidal stripping of infalling satellite galaxies within the cluster potential.[^behroozi-2013b][^pillepich-2018b][^zhang-2026b] Empirical SMHM modeling indicates that in halos above $10^{13}\,M_\odot$, less than $10\%$ of the stellar mass from merging satellites since $z = 1$ reaches the central galaxy, with most disrupted stars entering the ICL instead (compared to $\sim 70\%$ reaching the central galaxy in $\sim 10^{12}\,M_\odot$ halos).[^behroozi-2013b]

This two-phase assembly picture explains why BCG stellar mass within inner apertures ($50\,\mathrm{kpc}$) shows little growth below $z \sim 0.6\text{--}1.0$, whereas late-time mergers deposit stellar mass into the transition region and outer ICL ($> 50\,\mathrm{kpc}$).[^zhang-2016][^golden-marx-2022][^golden-marx-2023] In [IllustrisTNG](../entities/illustristng.md) simulations, density bumps, shells, and accretion streaks appear in the diffuse stellar component at central galaxy outskirts ($40\text{--}60\,\mathrm{kpc}$), directly linking the splashback-like slope minimum in $g(r)$ to recent disruption and accretion.[^zhang-2026b] In optical observations, the magnitude gap $\mathrm{M14}$ between the BCG (within $30\,\mathrm{kpc}$) and the fourth-brightest member within $0.5\,R_{200,c}$ correlates positively with both the $30\text{--}80\,\mathrm{kpc}$ transition light and the ICL fraction, indicating that the same mergers growing the BCG simultaneously populate the ICL and trace dynamically relaxed clusters.[^golden-marx-2025]

## Key Points
- **Substantial cluster stellar mass budget:** In [DES Year 1](../entities/des-y1.md) [redMaPPer](../entities/redmapper.md) clusters ($z_{\rm fid} = 0.25$, $M_{200m}^{\rm fid} = 3\times 10^{14}\,M_\odot$), pure ICL plus the central galaxy accounts for $\sim 40\%$ of the total cluster stellar mass.[^gruen-2019] In the richest [IllustrisTNG](../entities/illustristng.md) clusters ($M_{\rm 200c} \sim 10^{15}\,M_\odot$), half of the total stellar mass resides in central galaxy plus ICL (the other half in satellites), with up to $90\%$ ($80\%$) of total stellar mass lying beyond $30\,\mathrm{kpc}$ ($100\,\mathrm{kpc}$); above $\sim 5 \times 10^{14}\,M_\odot$, more diffuse stellar mass lies outside $100\,\mathrm{kpc}$ than inside $100\,\mathrm{kpc}$.[^pillepich-2018b]
- **Self-similarity and radial colour gradients:** Stacked [DES](../entities/des.md) diffuse light profiles exhibit a clear mass dependence at large radii while remaining similar in the core, and follow a universal self-similar radial profile when scaled by $R_{\rm 200m}$.[^sampaio-santos-2021] The ICL also exhibits a negative radial colour gradient (bluer outskirts than core), with lower-mass clusters ($\log_{10}(M_{\rm 200m,SZ}/M_\odot) < 14.59$) showing modest evolution in the colour-gradient slope with lookback time.[^golden-marx-2023]
- **Low-scatter halo mass proxy:** In [IllustrisTNG](../entities/illustristng.md) (TNG300), the simulated diffuse stellar component is more centrally concentrated than the total dark matter distribution—in mild tension with [DES](../entities/des.md) observations where diffuse light profiles roughly track weak-lensing matter profiles—yet diffuse light at large radii scales tightly with $M_{\rm 200m}$ with lower scatter than satellite stellar mass.[^sampaio-santos-2021] Similarly, outskirt stellar mass $M_{\mathrm{out}}$ within $[50, 100]\,\mathrm{kpc}$ exhibits halo-mass scatter comparable to [Cluster Richness](../concepts/cluster-richness.md) $\lambda$ while carrying independent mass information.[^kwiecien-2025]
- **Systematic impact on sky subtraction, weak lensing, and alignments:** Standard survey photometry (such as early [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) measurements or fixed $30\,\mathrm{kpc}$ apertures) misses extended outer envelopes and underestimates massive BCG stellar masses by factors of $\sim 2\text{--}4$, requiring careful global background subtraction (e.g., beyond $500\,\mathrm{kpc}$) and deep masking ($3.5$ Kron radius apertures reduce unmasked galaxy residue to $\lesssim 7\%$).[^schaye-2015][^kravtsov-2018][^sampaio-santos-2021][^golden-marx-2023] Furthermore, ICL flux contaminates nearby satellite shapes within $0.2\,R_\lambda$ (or $0.25\,\mathrm{Mpc}/h$)[^zhou-2023b] and adds a cluster rest-frame D4000 break to background lensing source SEDs, biasing [Photometric Redshifts](../concepts/photometric-redshifts.md) and the lensing distance ratio $\beta = D_{ds}/D_s$.[^gruen-2019]

## Measurement & Model Evolution
- **2026:** Using stacked [DES Year 6](../entities/des-y6.md) $r, i, z$ imaging of $>4,000$ [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($0.2 \le z \le 0.5$, $\lambda \ge 20$), the logarithmic slope $g(r)$ of CG+ICL surface brightness identifies a splashback-like dip at $40\text{--}60\,\mathrm{kpc}$ ($42\text{--}52\,\mathrm{kpc}$ across redshift bins with no $z$ evolution; richness scaling exponent $b = 0.229 \pm 0.073$ at $3.1\sigma$ under a $5\,\mathrm{kpc}$ uncertainty floor, or $b = 0.22 \pm 0.15$ at $1.5\sigma$ under a $10\,\mathrm{kpc}$ floor), corroborated by accretion shells and streaks in [IllustrisTNG](../entities/illustristng.md).[^zhang-2026b]
- **2025:** Deep [DES Year 6](../entities/des-y6.md) coadd imaging of 2,800 [DES Year 3](../entities/des-y3.md) [redMaPPer](../entities/redmapper.md) clusters ($0.20 < z < 0.60$, median $3\sigma$ surface brightness limits $r = 28.32^{+0.06}_{-0.12}$ and $i = 27.87^{+0.06}_{-0.09}\ \mathrm{mag\,arcsec^{-2}}$, $\sim 0.5\ \mathrm{mag\,arcsec^{-2}}$ deeper than DES Y3) establishes that the $30\text{--}80\,\mathrm{kpc}$ transition region correlates most strongly with halo mass and shows a strong positive correlation between magnitude gap $\mathrm{M14}$ and ICL fraction.[^golden-marx-2025] Separately, outskirt stellar mass $M_{\mathrm{out}}$ ($[50, 100]\,\mathrm{kpc}$) in [HSC](../entities/hsc.md) S16A ($0.19 < z < 0.51$) avoids the $R \sim 1\,\mathrm{Mpc}$ weak-lensing $\Delta\Sigma$ excess seen in $\lambda$-selected [redMaPPer](../entities/redmapper.md) clusters.[^kwiecien-2025]
- **2023:** Analysis of 511 volume-complete clusters ($0.20 < z < 0.80$, $\log_{10}(M_{\rm 200m,SZ}/M_\odot) > 14.4$) in the [DES Year 3](../entities/des-y3.md)–[Atacama Cosmology Telescope (ACT)](../entities/act.md) DR5 overlap using [DES Year 6](../entities/des-y6.md) coadds without local sky subtraction finds no redshift evolution in $50\text{--}300\,\mathrm{kpc}$ ICL stellar content and a negative radial colour gradient; TNG300-1 predicts a steeper SMHM slope and lower intrinsic scatter, likely due to absent [Projection Effects](../concepts/projection-effects.md).[^golden-marx-2023] In [DES Year 1](../entities/des-y1.md), correcting satellite ellipticity biases caused by central galaxy and ICL flux uncovers a $\sim 6\sigma$ satellite radial alignment signal inside $0.2\,R_\lambda$.[^zhou-2023b]
- **2022:** Joint [SDSS](../entities/sdss.md) DR12 and [DES Year 3](../entities/des-y3.md) analysis of 2,323 clusters ($0.03 \le z \le 0.60$) finds no BCG stellar mass growth within $50\,\mathrm{kpc}$ at fixed mass ($14.4 < \log_{10}(M_{\mathrm{halo}}/(M_\odot/h)) < 14.7$), implying late-time mergers deposit stellar mass beyond $50\,\mathrm{kpc}$ into the ICL; TNG300-1 lacks the observed redshift evolution in SMHM slope ($\beta$, $-3.5\sigma$), stretch ($\gamma$, $-4.0\sigma$), and offset ($\alpha$, $+5.8\sigma$).[^golden-marx-2022]
- **2021:** [DES Year 1](../entities/des-y1.md)/[DES Year 3](../entities/des-y3.md) $r$-band single-epoch stacking of 528 clusters ($0.2 \le z \le 0.35$) demonstrates $R_{\rm 200m}$ self-similarity and weak-lensing-comparable profiles while highlighting TNG300's overly concentrated diffuse stellar profile *(superseded in imaging depth by [DES Year 6](../entities/des-y6.md) coadd studies in [golden-marx-2023](../sources/golden-marx-2023.md) and [golden-marx-2025](../sources/golden-marx-2025.md))*.[^sampaio-santos-2021]
- **2019:** Two-component diffuse light modeling (pure ICL plus extrapolated Schechter undetected members) on $\sim 300$ [DES Year 1](../entities/des-y1.md) clusters quantifies ICL photo-$z$ bias in cluster weak lensing, showing $< 1\%\text{--}2\%$ bias beyond $200\,\mathrm{kpc}$ for DES-like depths ($i' \le 23.5$) but larger radial impact at [Rubin Observatory / LSST](../entities/rubin-lsst.md) depths ($i' = 25$).[^gruen-2019]
- **2018:** Triple Sérsic fits to 21 nearby ($z \lesssim 0.1$) clusters with dedicated sky subtraction recover outer BCG+ICL light to $100\text{--}300\,\mathrm{kpc}$ *(superseding standard SDSS pipeline photometry that underestimated massive BCG masses by $2\text{--}4\times$)*,[^kravtsov-2018] while [IllustrisTNG](../entities/illustristng.md) (TNG100/TNG300) establishes fixed $30\,\mathrm{kpc}$ and $100\,\mathrm{kpc}$ aperture benchmarks across $\sim 4,000$ simulated groups and clusters.[^pillepich-2018b]
- **2016:** X-ray selected DES-XCS BCG growth ($0.13 \pm 0.11\,\mathrm{dex}$ since $z = 1.0$) reveals a $\sim 2.5\sigma$ deficit relative to the $0.40\,\mathrm{dex}$ prediction of the De Lucia & Blaizot (2007) semi-analytic model on the **Millennium Simulation** (`entities/millennium`, candidate), reconciled by adding $20\text{--}40\,M_\odot\,\mathrm{yr}^{-1}$ of stellar mass stripping into ICL after $z = 1.0$ *(models omitting ICL deposition superseded by ICL-incorporating assembly prescriptions)*.[^zhang-2016]
- **2013:** Empirical SMHM modeling across $z = 0\text{--}8$ quantifies that $>90\%$ of disrupted satellite stellar mass from mergers since $z = 1$ in halos $> 10^{13}\,M_\odot$ enters the ICL rather than the central galaxy.[^behroozi-2013b]

## Applications
- **Low-scatter, projection-resistant cluster selection and mass estimation:** Outskirt stellar mass $M_{\mathrm{out}}$ ($[50, 100]\,\mathrm{kpc}$) provides a halo mass proxy with scatter comparable to optical richness $\lambda$ while avoiding the $R \sim 1\,\mathrm{Mpc}$ excess in [Stacked Cluster Weak Lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) profiles caused by [Optical Selection Bias](../concepts/optical-selection-bias.md) and [Projection Effects](../concepts/projection-effects.md); combining $M_{\mathrm{out}}$ and $\lambda$ promises higher purity and lower scatter at low halo masses.[^kwiecien-2025]
- **Latent assembly-history and relaxation diagnostics:** Pairing the magnitude gap $\mathrm{M14}$ with the $30\text{--}80\,\mathrm{kpc}$ BCG+ICL transition luminosity reduces scatter in the [Mass-Richness Relation](../concepts/mass-richness-relation.md)/SMHM framework and identifies dynamically relaxed clusters with high ICL fractions.[^golden-marx-2025]
- **Weak-lensing and intrinsic alignment systematic mitigation:** Characterizing ICL surface brightness profiles sets minimum radial and magnitude cuts (e.g., $> 200\,\mathrm{kpc}$ for [DES](../entities/des.md), wider cuts or composite SED modeling for [Rubin Observatory / LSST](../entities/rubin-lsst.md)) to control ICL-induced photo-$z$ biases in [Stacked Cluster Weak Lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) and satellite shape biases in intracluster [Intrinsic Alignments](../concepts/intrinsic-alignments.md).[^gruen-2019][^zhou-2023b]
- **Subgrid feedback and hydrodynamic simulation validation:** Total cluster stellar mass fractions, SMHM slopes across apertures, and diffuse-to-matter radial profiles benchmark AGN feedback efficiency and merger/stripping physics in simulations such as [IllustrisTNG](../entities/illustristng.md) and **EAGLE** (`entities/eagle`, candidate).[^schaye-2015][^kravtsov-2018][^pillepich-2018b][^sampaio-santos-2021][^golden-marx-2023]

## Related Concepts
- **Brightest Cluster Galaxies (BCGs)** (`concepts/brightest-cluster-galaxy`, candidate) — Central cluster galaxy smoothly transitioning into the ICL around $30\text{--}80\,\mathrm{kpc}$, co-growing via hierarchical dry mergers.
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — Cluster mass calibration framework in which outskirt stellar mass $M_{\mathrm{out}}$ and BCG+ICL+$\mathrm{M14}$ observables offer complementary low-scatter halo mass proxies.
- [Stacked Cluster Weak Lensing ($\Delta\Sigma$)](../concepts/weak-lensing-deltasigma.md) — Total matter profile benchmark compared against diffuse light profiles and subject to ICL-induced background photo-$z$ bias at small radii.
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Source redshift estimation biased by passive ICL D4000-break contamination along cluster lines of sight.
- [Intrinsic Alignments](../concepts/intrinsic-alignments.md) — Satellite radial alignment measurements at $< 0.2\,R_\lambda$ contaminated by central galaxy and ICL flux.
- [Splashback Radius](../concepts/splashback-radius.md) — Analogous outer halo accretion boundary, mirrored at $40\text{--}60\,\mathrm{kpc}$ by the splashback-like slope dip separating the central galaxy from the actively accreting ICL.
- [Optical Selection Bias](../concepts/optical-selection-bias.md) — Richness-driven selection bias in $\Delta\Sigma$ avoided by selecting massive galaxies via outskirt/ICL stellar mass $M_{\mathrm{out}}$.
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Scattered light from the PSF wings, which alters inner ($< 20\,\mathrm{kpc}$) slopes and contributes $< 5\%$ to the [DECam](../entities/decam.md) ICL profile at larger radii.

## Source History
- [zhang-2026b](../sources/zhang-2026b.md) — Discovered a splashback-like dip in the CG+ICL surface brightness slope at $40\text{--}60\,\mathrm{kpc}$ in [DES Year 6](../entities/des-y6.md) imaging and linked it to accretion features in [IllustrisTNG](../entities/illustristng.md).
- [golden-marx-2025](../sources/golden-marx-2025.md) — Partitioned DES Y6 BCG+ICL into $0\text{--}30\,\mathrm{kpc}$, $30\text{--}80\,\mathrm{kpc}$, and $>80\,\mathrm{kpc}$ apertures and showed $\mathrm{M14}$ correlates with ICL fraction and tightens the SMHM relation.
- [kwiecien-2025](../sources/kwiecien-2025.md) — Demonstrated that outskirt stellar mass $M_{\mathrm{out}}$ ($[50, 100]\,\mathrm{kpc}$) traces *ex-situ*/ICL stars and avoids the $R \sim 1\,\mathrm{Mpc}$ $\Delta\Sigma$ selection-bias bump.
- [golden-marx-2023](../sources/golden-marx-2023.md) — Measured no $50\text{--}300\,\mathrm{kpc}$ ICL stellar mass evolution over $0.20 < z < 0.80$, rising SMHM slope with radius, and negative radial colour gradients in DES-ACT clusters.
- [zhou-2023b](../sources/zhou-2023b.md) — Identified and corrected ICL and central galaxy flux bias in satellite ellipticity measurements within $0.2\,R_\lambda$ in [DES Year 1](../entities/des-y1.md).
- [golden-marx-2022](../sources/golden-marx-2022.md) — Found constant BCG mass within $50\,\mathrm{kpc}$ over $0.03 \le z \le 0.60$ alongside evolving SMHM parameters, attributing late-time merger mass to the ICL.
- [sampaio-santos-2021](../sources/sampaio-santos-2021.md) — Tested whether DES diffuse light traces weak-lensing total matter profiles, establishing $R_{\rm 200m}$ self-similarity and contrasting with TNG300's steeper diffuse stellar profile.
- [gruen-2019](../sources/gruen-2019.md) — Built a two-component ICL surface brightness model to quantify ICL-induced photo-$z$ and lensing $\beta$ biases for DES and LSST depths.
- [kravtsov-2018](../sources/kravtsov-2018.md) — Recovered extended triple-Sérsic BCG+ICL envelopes to $100\text{--}300\,\mathrm{kpc}$, revising massive-cluster stellar fractions upward by $2\text{--}4\times$ over standard SDSS photometry.
- [pillepich-2018b](../sources/pillepich-2018b.md) — Provided the [IllustrisTNG](../entities/illustristng.md) cluster stellar mass census across fixed apertures ($30$ and $100\,\mathrm{kpc}$) and characterized outer 3D stellar density slopes ($-3.5 \lesssim \alpha_{\rm 3D} \lesssim -3$).
- [zhang-2016](../sources/zhang-2016.md) — Reconciled slow observed BCG stellar mass growth since $z = 1.0$ in DES-XCS with semi-analytic models by introducing $20\text{--}40\,M_\odot\,\mathrm{yr}^{-1}$ mass loss into the ICL.
- [schaye-2015](../sources/schaye-2015.md) — Showed in **EAGLE** (`entities/eagle`, candidate) that $30\,\mathrm{proper\ kpc}$ apertures match SDSS Petrosian masses while larger apertures capture substantial extended light at $M_\ast > 10^{11}\,M_\odot$.
- [behroozi-2013b](../sources/behroozi-2013b.md) — Quantified via empirical SMHM modeling ($z = 0\text{--}8$) that $>90\%$ of disrupted satellite mass in mergers since $z = 1$ in halos $> 10^{13}\,M_\odot$ enters the ICL rather than the central galaxy.

[^behroozi-2013b]: The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8. human:behroozi-peter-s. 2013.
[^golden-marx-2022]: The Observed Evolution of the Stellar Mass-Halo Mass Relation for Brightest Central Galaxies. human:golden-marx-jesse-b. 2022.
[^golden-marx-2023]: Characterizing the intracluster light over the redshift range 0.2 &lt; z &lt; 0.8 in the DES-ACT overlap. human:golden-marx-jesse-b. 2023.
[^golden-marx-2025]: The hierarchical growth of bright central galaxies and intracluster light as traced by the magnitude gap. human:golden-marx-jesse-b. 2025.
[^gruen-2019]: Dark Energy Survey Year 1 results: the effect of intracluster light on photometric redshifts for weak gravitational lensing. human:gruen-d. 2019.
[^kravtsov-2018]: Stellar Mass—Halo Mass Relation and Star Formation Efficiency in High-Mass Halos. human:kravtsov-a-v. 2018.
[^kwiecien-2025]: Improving galaxy cluster selection with the outskirt stellar mass of galaxies. human:kwiecien-matthew. 2025.
[^pillepich-2018b]: First results from the IllustrisTNG simulations: the stellar mass content of groups and clusters of galaxies. human:pillepich-annalisa. 2018.
[^sampaio-santos-2021]: Is diffuse intracluster light a good tracer of the galaxy cluster matter distribution?. human:sampaio-santos-h. 2021.
[^schaye-2015]: The EAGLE project: simulating the evolution and assembly of galaxies and their environments. human:schaye-joop. 2015.
[^zhang-2016]: Galaxies in X-Ray Selected Clusters and Groups in Dark Energy Survey Data. I. Stellar Mass Growth of Bright Central Galaxies since z~1.2. human:zhang-y. 2016.
[^zhang-2026b]: A Splashback-like Feature of Central Galaxies in Galaxy Clusters. human:zhang-yuanyuan. 2026.
[^zhou-2023b]: The intrinsic alignment of red galaxies in DES Y1 redMaPPer galaxy clusters. human:zhou-c. 2023.
