---
type: Relationship
title: "Projection Effects on the Mass-Richness Relation"
description: "Line-of-sight projection effects asymmetrically boost observed optical richness at low mass and high redshift, flattening the inferred mass-richness slope, increasing non-Gaussian scatter, and biasing cosmological constraints if modeled only with log-normal scatter."
tags: ["cluster-cosmology", "projection-effects", "mass-richness-relation"]
relation: "biases"
between: ["concepts/projection-effects", "concepts/mass-richness-relation"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:49:43Z }
sources:
  - id: "cao-2025"
    resource: "../sources/cao-2025.md"
    title: "Association between optically identified galaxy clusters and the underlying dark matter halos"
    author: "human:cao-shulei"
    last_modified: 2025-01-01T00:00:00Z
  - id: "costanzi-2019"
    resource: "../sources/costanzi-2019.md"
    title: "Modelling projection effects in optically selected cluster catalogues"
    author: "human:costanzi-m"
    last_modified: 2019-01-01T00:00:00Z
  - id: "grandis-2021a"
    resource: "../sources/grandis-2021a.md"
    title: "Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters"
    author: "human:grandis-s"
    last_modified: 2021-01-01T00:00:00Z
  - id: "grandis-2025"
    resource: "../sources/grandis-2025.md"
    title: "Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections"
    author: "human:grandis-s"
    last_modified: 2025-01-01T00:00:00Z
  - id: "lee-2025"
    resource: "../sources/lee-2025.md"
    title: "Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters"
    author: "human:lee-andy"
    last_modified: 2025-01-01T00:00:00Z
  - id: "myles-2021a"
    resource: "../sources/myles-2021a.md"
    title: "Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue"
    author: "human:myles-j"
    last_modified: 2021-01-01T00:00:00Z
  - id: "myles-2025"
    resource: "../sources/myles-2025.md"
    title: "Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI"
    author: "human:myles-j"
    last_modified: 2025-01-01T00:00:00Z
  - id: "rozo-2015a"
    resource: "../sources/rozo-2015a.md"
    title: "redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues"
    author: "human:rozo-e"
    last_modified: 2015-01-01T00:00:00Z
  - id: "rozo-2015b"
    resource: "../sources/rozo-2015b.md"
    title: "redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision"
    author: "human:rozo-e"
    last_modified: 2015-01-01T00:00:00Z
  - id: "wetzell-2022"
    resource: "../sources/wetzell-2022.md"
    title: "Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue"
    author: "human:wetzell-v"
    last_modified: 2022-01-01T00:00:00Z
---

# Projection Effects on the Mass-Richness Relation

## Summary

Line-of-sight [Projection Effects](../concepts/projection-effects.md) arise because photometric red-sequence cluster finders such as [redMaPPer](../entities/redmapper.md) have finite line-of-sight redshift resolution and therefore assign non-zero membership probabilities to foreground and background galaxies.[^costanzi-2019][^myles-2021a][^myles-2025] This contamination perturbs the observed optical [Cluster Richness](../concepts/cluster-richness.md) $\lambda^{\rm ob}$ relative to the true intrinsic richness $\lambda^{\rm tr}$ of the host halo, introducing an asymmetric, non-Gaussian tail in the conditional [Mass-Richness Relation](../concepts/mass-richness-relation.md) $P(\lambda \mid M, z)$ and scattering low-mass galaxy groups into richness-selected cluster samples.[^costanzi-2019][^grandis-2021a][^cao-2025]

Because the relative contribution of projected galaxies is strongest at low richness and higher redshift—where photometric redshift uncertainties widen and host halos contain fewer true members—unmodeled projection effects flatten the apparent richness–mass slope, depress stacked weak-lensing mass estimates at low richness, and create high-velocity-dispersion outlier populations.[^grandis-2021a][^myles-2021a][^wetzell-2022][^cao-2025][^myles-2025] Explicitly incorporating projection kernels into $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ or correcting richness spectroscopically recovers an approximately linear scaling between intrinsic 3D richness and halo mass ($B_\lambda \sim 1$), whereas marginalizing over pure log-normal scatter alone is strongly rejected by multiwavelength data and biases cosmological constraints on $S_8$.[^costanzi-2019][^grandis-2021a][^myles-2021a][^grandis-2025][^myles-2025]

## Key Differences

Projection effects transform the [Mass-Richness Relation](../concepts/mass-richness-relation.md) from a symmetric log-normal scatter relation around a single-halo power law into a skewed, richness- and redshift-dependent distribution linking observed richness to multiple halos along the line of sight:[^costanzi-2019][^grandis-2021a][^cao-2025][^grandis-2025]

- **Pure log-normal scatter vs. projection-modeled $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$:** Modeling richness scatter as purely log-normal fails to capture the asymmetric positive tail of projected interlopers, is decisively rejected by [DES Year 3](../entities/des-y3.md)–SPT cross-matching ($\Delta\mathrm{AIC} \approx 85$, $\Delta\mathrm{DIC} \approx 78$), and biases inferred $S_8 \equiv \sigma_8 (\Omega_{\rm m}/0.3)^{1/2}$ by $\Delta S_8 = 0.05$ in abundance analyses targeting $\approx 5\%$ mass calibration precision.[^costanzi-2019][^grandis-2025]
- **Apparent flattened slope vs. intrinsic linear richness–mass scaling:** Without accounting for low-mass group contamination and projected member fractions, optical analyses infer a shallower richness–mass slope ($B \sim 0.75$) and lower stacked weak-lensing masses; once contamination or projection fractions are modeled or removed, both multiwavelength calibration ($B_\lambda \sim 1$) and spectroscopic velocity-dispersion scalings recover an approximately linear scaling between 3D richness and halo mass.[^grandis-2021a][^myles-2021a][^myles-2025]
- **Single-halo richness vs. multi-halo and unresolved contributions:** Rather than tracing a single virialized dark matter halo, observed richness receives contributions from secondary projected halos along the line of sight and unresolved host halos, with main-halo richness dominance declining sharply at lower richness and higher redshift.[^cao-2025]

## Evidence

- **Direct spectroscopic richness boost in [SDSS](../entities/sdss.md) DR8:** Cross-matching [redMaPPer](../entities/redmapper.md) v5.10 members against [SDSS](../entities/sdss.md) DR10 and [GAMA](../entities/gama.md) DR2 spectroscopy ($z \in [0.1, 0.3]$) yields an average correlated projection contribution to richness of $c = 6.2\% \pm 2.2\%$ after correcting for blue cluster galaxies and a $\approx 25\%$ photometric noise bias in template-fitting $\chi^2$.[^rozo-2015b]
- **Steep richness dependence and linear 3D scaling in [SDSS](../entities/sdss.md):** Using double-Gaussian line-of-sight velocity mixture modeling for 2,849 [SDSS](../entities/sdss.md) DR8 clusters at $0.08 \leq z \leq 0.12$ ($L \geq 0.55\,L_*$), projections account for $\sim 40\%$ of candidate members and $\sim 16\%$ of weighted richness at $5 \leq \lambda < 20$, dropping several-fold by $69.3 \leq \lambda \leq 140$; correcting to a spectroscopic richness $\lambda_{\mathrm{spec}}$ produces a velocity dispersion–richness slope consistent with a linear 3D richness–mass relation.[^myles-2021a]
- **Redshift evolution and faint-galaxy projections with [DESI](../entities/desi.md):** Combining [DESI](../entities/desi.md) DR2 and [SDSS](../entities/sdss.md) DR17 spectroscopy down to $L \geq 0.20 L^*$ ($z \sim 0.1$) and $L \geq 0.40 L^*$ ($z \sim 0.2$) confirms that the projected member fraction $f_{\mathrm{proj}}$ is more than twice as large at low richness as at high richness, increases by up to $25\%$ from $z \sim 0.1$ to $z \sim 0.2$, shows fainter galaxies lying farther behind clusters in projection, and preserves a linear mean spectroscopic richness–halo mass scaling.[^myles-2025]
- **Low-mass group contamination in [DES Year 1](../entities/des-y1.md) $\times$ [SPT-SZ](../entities/spt-sz.md):** Out of 1,005 [DES Year 1](../entities/des-y1.md) clusters ($\hat{\lambda} > 40$) overlapping [SPT-SZ](../entities/spt-sz.md), only 207 are SZe-confirmed ($\xi > 4$); the confirmation deficit implies $>12\%$ ($>22\%$) contamination by galaxy-group-scale halos ($\sim 3\text{--}5 \times 10^{13}\,M_\odot$) at richness 40 (20), reconciling abundances and restoring a linear slope ($B_\lambda \sim 1$) with intrinsic log-normal scatter $\sigma_\lambda = 0.22 \pm 0.06$.[^grandis-2021a]
- **Rejection of pure log-normal scatter in [DES Year 3](../entities/des-y3.md) $\times$ SPT:** Cross-matching 13,354 [DES Year 3](../entities/des-y3.md) clusters ($\hat{\lambda} > 20$) against [SPT-SZ](../entities/spt-sz.md) and [SPTpol](../entities/sptpol.md) yields 418 SZe matches, decisively ruling out pure log-normal richness–mass scatter ($\Delta\mathrm{AIC} \approx 85$, $\Delta\mathrm{DIC} \approx 78$) and ruling out significant unvirialized contamination at $\hat{\lambda} > 100$, while revealing residual redshift trends (stronger projections at low redshift/high richness and weaker at high redshift) not captured by simulation priors.[^grandis-2025]
- **Bimodal velocity dispersions in [DES Year 3](../entities/des-y3.md):** Spectroscopic velocity dispersions for 126 [DES Year 3](../entities/des-y3.md) clusters ($\lambda > 20$) reveal a bimodal $\sigma_G$–$\lambda$ residual distribution relative to the SDSS $\sigma \propto \lambda^{0.44}$ scaling, with high-$\sigma_G$ outliers (residual peak $492\textrm{ km s}^{-1}$) comprising $17\%$ of the sample, $22\%$ at $\lambda < 70$, and $55\%$ at $\lambda < 70$, $z > 0.5$; [Chandra X-ray Observatory](../entities/chandra.md) and [XMM-Newton](../entities/xmm-newton.md) follow-up shows most outliers are X-ray faint or undetected.[^wetzell-2022]
- **Multi-halo dilution in [Cardinal](../entities/cardinal.md) DES-Y6 mocks:** Matching [redMaPPer](../entities/redmapper.md) clusters to [Rockstar](../entities/rockstar.md) halos shows the median top-ranked halo richness fraction drops from $92\%$ ($100\%$ clean at $f_{\mathrm{h,top}} \geq 50\%$) for $\lambda > 60$ to $67\%$ ($73\%$ clean at $\lambda \approx 20$) for $\lambda \in [20, 30)$ at $z \in [0.2, 0.35)$, and falls further at $z \in [0.5, 0.65)$ to $74\%$ for $\lambda > 60$ and $26\%$ ($\approx 20\%$ clean) for $\lambda \in [20, 30)$, while unresolved halos contribute $19\%$ of richness at $z = 0.3$ and $\approx 40\%$ at $z \geq 0.5$, $\lambda < 60$.[^cao-2025]
- **SZ scatter and line-of-sight blends with [Planck](../entities/planck.md):** Comparing [Planck](../entities/planck.md) 2013 PSZ clusters with [SDSS](../entities/sdss.md) DR8 [redMaPPer](../entities/redmapper.md) yields a tight $\lambda$–$M_{SZ}$ relation (slope $\alpha = 0.965 \pm 0.067$, intrinsic scatter $\sigma_{\ln \lambda|M_{SZ}} = 0.266 \pm 0.017$, corresponding to $\sigma_{\ln M|\lambda} \approx 17\%\text{--}21\%$), with five PSZ detections affected by line-of-sight projections of multiple rich clusters.[^rozo-2015a]

## Tradeoffs / Physical Mechanism

- **Photometric redshift window and correlated large-scale structure:** Photometric color-selection cuts admit galaxies across tens to hundreds of megaparsecs along the line of sight—for example, $\sigma_z \approx 0.006$ ($\approx 24.5\text{ Mpc}$) at $z \approx 0.1$ in [SDSS](../entities/sdss.md) and an effective color-cut limit $\chi_{\rm color}^2 < 20$ reaching $\approx 200~h^{-1}\mathrm{Mpc}$—merging unassociated field galaxies and nearby filaments/halos into a single cluster richness measurement.[^costanzi-2019][^myles-2021a][^lee-2025]
- **Kernel shape and variance underestimation:** In **Uchuu** (`entities/uchuu`, candidate) counts-in-cylinders mocks validated against [SDSS](../entities/sdss.md) member $\mathcal{P}(z)$ and $\lambda(z)$, projections are well described by a quadratic projection kernel of depth $q_{\rm proj} \approx 180~h^{-1}\mathrm{Mpc}$ ($\Delta z \approx 0.06$), whereas a uniform kernel fails to match $\mathcal{P}(z)$ and $\lambda(z)$ even though counts and abundance-matched lensing are insensitive to kernel shape.[^lee-2025] Similarly, analytic Poisson projection models capture the mean richness shift $\bar{\Delta}^{\rm prj}$ but underpredict ${\rm Var}(\Delta^{\rm prj})$ by $\sim 10\%\text{--}20\%$ because projected halos are clustered along the line of sight.[^costanzi-2019]
- **Photometric noise coupling and redshift degradation:** In [SDSS](../entities/sdss.md) DR8, photometric measurement noise biases red-sequence $\chi^2$ values by $\approx 25\%$, inflating membership weights unless calibrated against deeper imaging, while at higher redshift ($z \geq 0.5$) broader photometric redshift uncertainties increase both multi-halo blending and unresolved-halo contributions.[^rozo-2015b][^cao-2025]
- **Calibration tradeoffs in cosmology:** Relying strictly on simulation-calibrated projection priors risks mismodeling redshift-dependent projection trends seen in [DES Year 3](../entities/des-y3.md) $\times$ SPT data, making joint fitting of projection strength with cosmological data or direct multiwavelength/spectroscopic calibration essential for unbiased [Cluster Cosmology](../concepts/cluster-cosmology.md).[^grandis-2025][^myles-2025]

## Related

- [Projection Effects](../concepts/projection-effects.md) — physical origin and decomposition into uncorrelated background and correlated large-scale structure
- [Mass-Richness Relation](../concepts/mass-richness-relation.md) — target scaling relation $P(\lambda \mid M, z)$ whose slope, scatter, and tail are biased by projections
- [Projection Effects Biases Cluster Richness](../relationships/projection-effects-biases-cluster-richness.md) — member-level mechanism perturbing observed richness $\lambda^{\rm ob}$
- [Projection Effects Biases Optical Selection Bias](../relationships/projection-effects-biases-optical-selection-bias.md) — link between projection-boosted low-mass halos and selection bias
- [Projection Effects Biases Weak Lensing DeltaSigma](../relationships/projection-effects-biases-weak-lensing-deltasigma.md) — correlated lensing impact of projected large-scale structure
- [Optical Selection Bias Biases Mass-Richness Relation](../relationships/optical-selection-bias-biases-mass-richness-relation.md) — complementary bias on mass calibration from selection effects
- [Weak Lensing DeltaSigma Calibrates Mass-Richness Relation](../relationships/weak-lensing-deltasigma-calibrates-mass-richness-relation.md) — primary calibration channel affected by projected contaminants

## Source History

- [rozo-2015a](../sources/rozo-2015a.md) — established the [SDSS](../entities/sdss.md)–[Planck](../entities/planck.md) $\lambda$–$M_{SZ}$ scaling relation and identified multi-cluster line-of-sight projections in PSZ detections.
- [rozo-2015b](../sources/rozo-2015b.md) — measured a $6.2\% \pm 2.2\%$ correlated projection contribution to [SDSS](../entities/sdss.md) [redMaPPer](../entities/redmapper.md) richness and identified photometric $\chi^2$ noise bias.
- [costanzi-2019](../sources/costanzi-2019.md) — formulated the empirical plus $N$-body $P(\lambda^{\rm ob} \mid \lambda^{\rm tr}, z)$ projection model and demonstrated a $\Delta S_8 = 0.05$ bias when projections are ignored.
- [grandis-2021a](../sources/grandis-2021a.md) — used [DES Year 1](../entities/des-y1.md) $\times$ [SPT-SZ](../entities/spt-sz.md) cross-matching to reveal $>12\%$ ($>22\%$) low-mass group contamination at $\hat{\lambda}=40$ ($20$) and reconcile $B_\lambda \sim 1$.
- [myles-2021a](../sources/myles-2021a.md) — spectroscopically measured the steep richness dependence of $f_{\mathrm{proj}}$ in [SDSS](../entities/sdss.md) DR8 and recovered a linear 3D richness–mass scaling after projection correction.
- [wetzell-2022](../sources/wetzell-2022.md) — uncovered a bimodal velocity dispersion–richness relation in [DES Year 3](../entities/des-y3.md) with high-$\sigma_G$ projection outliers reaching $55\%$ at $\lambda < 70$, $z > 0.5$.
- [cao-2025](../sources/cao-2025.md) — quantified main-halo richness fractions, multi-halo blending, and unresolved host contributions across richness and redshift in [Cardinal](../entities/cardinal.md) DES-Y6 mocks.
- [grandis-2025](../sources/grandis-2025.md) — decisively rejected pure log-normal scatter via [DES Year 3](../entities/des-y3.md) $\times$ SPT Bayesian modeling and exposed residual redshift-dependent projection trends.
- [lee-2025](../sources/lee-2025.md) — constrained the line-of-sight projection kernel shape (quadratic, $q_{\rm proj} \approx 180~h^{-1}\mathrm{Mpc}$) using [SDSS](../entities/sdss.md) $\mathcal{P}(z)$ and $\lambda(z)$ in HOD mocks.
- [myles-2025](../sources/myles-2025.md) — provided the first spectroscopic evidence of redshift evolution in projection effects (up to $25\%$ from $z \sim 0.1$ to $z \sim 0.2$) using [DESI](../entities/desi.md) DR2.

[^cao-2025]: Association between optically identified galaxy clusters and the underlying dark matter halos. Cao, Shulei. 2025.
[^costanzi-2019]: Modelling projection effects in optically selected cluster catalogues. Costanzi, M. 2019.
[^grandis-2021a]: Exploring the contamination of the DES-Y1 cluster sample with SPT-SZ selected clusters. Grandis, S. 2021.
[^grandis-2025]: Selection function of clusters in Dark Energy Survey year 3 data from cross-matching with South Pole Telescope detections. Grandis, S. 2025.
[^lee-2025]: Optical galaxy cluster mock catalogs with realistic projection effects: Validations with the SDSS clusters. Lee, Andy. 2025.
[^myles-2021a]: Spectroscopic quantification of projection effects in the SDSS redMaPPer galaxy cluster catalogue. Myles, J. 2021.
[^myles-2025]: Spectroscopic Characterization of redMaPPer Galaxy Clusters with DESI. Myles, J. 2025.
[^rozo-2015a]: redMaPPer - III. A detailed comparison of the Planck 2013 and SDSS DR8 redMaPPer cluster catalogues. Rozo, E. 2015.
[^rozo-2015b]: redMaPPer - IV. Photometric membership identification of red cluster galaxies with 1 per cent precision. Rozo, E. 2015.
[^wetzell-2022]: Velocity dispersions of clusters in the Dark Energy Survey Y3 redMaPPer catalogue. Wetzell, V. 2022.
