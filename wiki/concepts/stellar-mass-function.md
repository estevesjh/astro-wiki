---
type: Concept
title: "Galaxy Stellar Mass Function and Luminosity Function"
description: "Number density distribution of galaxies as a function of stellar mass or luminosity across cosmic time and environment."
tags: ["observable", "galaxy-evolution"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T17:28:42Z }
sources:
  - id: "baldry-2006"
    resource: "../sources/baldry-2006.md"
    title: "Galaxy bimodality versus stellar mass and environment"
    author: "human:baldry-i-k"
    last_modified: 2006-01-01T00:00:00Z
  - id: "barnes-2017"
    resource: "../sources/barnes-2017.md"
    title: "The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies"
    author: "human:barnes-david-j"
    last_modified: 2017-01-01T00:00:00Z
  - id: "behroozi-2010"
    resource: "../sources/behroozi-2010.md"
    title: "A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4"
    author: "human:behroozi-peter-s"
    last_modified: 2010-01-01T00:00:00Z
  - id: "behroozi-2013b"
    resource: "../sources/behroozi-2013b.md"
    title: "The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8"
    author: "human:behroozi-peter-s"
    last_modified: 2013-01-01T00:00:00Z
  - id: "bigwood-2026"
    resource: "../sources/bigwood-2026.md"
    title: "The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT"
    author: "human:bigwood-leah"
    last_modified: 2026-01-01T00:00:00Z
  - id: "blanton-2003"
    resource: "../sources/blanton-2003.md"
    title: "The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1"
    author: "human:blanton-michael-r"
    last_modified: 2003-01-01T00:00:00Z
  - id: "bower-2006"
    resource: "../sources/bower-2006.md"
    title: "Breaking the hierarchy of galaxy formation"
    author: "human:bower-r-g"
    last_modified: 2006-01-01T00:00:00Z
  - id: "chabrier-2003"
    resource: "../sources/chabrier-2003.md"
    title: "Galactic Stellar and Substellar Initial Mass Function"
    author: "human:chabrier-gilles"
    last_modified: 2003-01-01T00:00:00Z
  - id: "conroy-2006"
    resource: "../sources/conroy-2006.md"
    title: "Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time"
    author: "human:conroy-charlie"
    last_modified: 2006-01-01T00:00:00Z
  - id: "dvornik-2023"
    resource: "../sources/dvornik-2023.md"
    title: "KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing"
    author: "human:dvornik-andrej"
    last_modified: 2023-01-01T00:00:00Z
  - id: "leauthaud-2012"
    resource: "../sources/leauthaud-2012.md"
    title: "New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1"
    author: "human:leauthaud-alexie"
    last_modified: 2012-01-01T00:00:00Z
  - id: "lin-2004a"
    resource: "../sources/lin-2004a.md"
    title: "K-Band Properties of Galaxy Clusters and Groups: Luminosity Function, Radial Distribution, and Halo Occupation Number"
    author: "human:lin-yen-ting"
    last_modified: 2004-01-01T00:00:00Z
  - id: "lin-2004b"
    resource: "../sources/lin-2004b.md"
    title: "K-band Properties of Galaxy Clusters and Groups: Brightest Cluster Galaxies and Intracluster Light"
    author: "human:lin-yen-ting"
    last_modified: 2004-01-01T00:00:00Z
  - id: "moster-2013"
    resource: "../sources/moster-2013.md"
    title: "Galactic star formation and accretion histories from matching galaxies to dark matter haloes"
    author: "human:moster-benjamin-p"
    last_modified: 2013-01-01T00:00:00Z
  - id: "murphy-2012"
    resource: "../sources/murphy-2012.md"
    title: "ORCA: The Overdense Red-sequence Cluster Algorithm"
    author: "human:murphy-d-n-a"
    last_modified: 2012-01-01T00:00:00Z
  - id: "peng-2010"
    resource: "../sources/peng-2010.md"
    title: "Mass and Environment as Drivers of Galaxy Evolution in SDSS and zCOSMOS and the Origin of the Schechter Function"
    author: "human:peng-ying-jie"
    last_modified: 2010-01-01T00:00:00Z
  - id: "weinmann-2006b"
    resource: "../sources/weinmann-2006b.md"
    title: "Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation"
    author: "human:weinmann-simone-m"
    last_modified: 2006-01-01T00:00:00Z
  - id: "zhang-2017"
    resource: "../sources/zhang-2017.md"
    title: "Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function"
    author: "human:zhang-y"
    last_modified: 2017-01-01T00:00:00Z
---

# Galaxy Stellar Mass Function and Luminosity Function

## Definition
The galaxy stellar mass function (GSMF, or SMF) and the galaxy luminosity function (LF) measure the comoving number density of galaxies as a function of stellar mass $M_*$ and optical or near-infrared luminosity $L$, respectively[^blanton-2003][^baldry-2006][^behroozi-2010][^dvornik-2023]. Converting an observed luminosity function into a stellar mass distribution requires mass-magnitude relationships and an assumed stellar initial mass function (IMF), which in the Milky Way follows a Salpeter-like power law above $\sim 1\,M_\odot$ joined to a lognormal form at lower masses[^chabrier-2003]. Within galaxy groups and clusters, specialized variants such as the conditional red-sequence galaxy luminosity function (RSLF) isolate the abundance of red-sequence member galaxies as a function of host halo mass and redshift[^zhang-2017].

## Mathematical Formulation
In empirical galaxy-evolution models, the bright or high-mass end of the galaxy luminosity function and stellar mass function exhibits an exponential cut-off characteristic of a Schechter function[^weinmann-2006b][^peng-2010]. To connect galaxy abundance to dark matter structure, abundance matching monotonically maps the observed GSMF or luminosity function to the theoretical [Halo Mass Function](../concepts/halo-mass-function.md) by preserving cumulative number densities[^conroy-2006][^behroozi-2010][^moster-2013].

- **Single-epoch central abundance matching:** Assigns central galaxies to halos and subhalos using six independent parameters—five specifying the empirical stellar mass–halo mass (SM–HM) relation and one specifying scatter—while propagating uncertainties in the observed GSMF, the [Halo Mass Function](../concepts/halo-mass-function.md), and the scatter[^behroozi-2010].
- **Multi-epoch abundance matching (MEAM):** Parameterizes a redshift-dependent stellar-to-halo mass relation $m_*(M_{\rm h}, z)$ across haloes of mass $M_{\rm h}$ and subhaloes simultaneously across cosmic time to match observed SMFs over $0 < z < 4.5$[^moster-2013].
- **Velocity-based luminosity matching:** Monotonically maps galaxy luminosity $L$ to halo maximum circular velocity by matching cumulative number densities, adopting the maximum circular velocity at accretion $V_{\rm max}^{\rm acc}$ for subhalos within larger hosts and the present-epoch maximum circular velocity $V_{\rm max}^{\rm now}$ for distinct halos[^conroy-2006].
- **Conditional cluster luminosity function:** In groups and clusters, the conditional red-sequence luminosity function is modeled jointly over redshift and cluster mass $M_{200\mathrm{crit}}$ using hierarchical Bayesian inference to overcome low member counts in individual low-mass groups[^zhang-2017], while [2MASS](../entities/2mass.md) $K_s$-band cluster studies pair stacked luminosity functions with the central BCG luminosity–mass scaling relation $L_b \propto M^{0.26 \pm 0.04}$[^lin-2004a][^lin-2004b].

## How It Works
Measuring the galaxy luminosity function or GSMF requires large, flux-limited or stellar-mass-complete galaxy samples with calibrated photometry, redshifts, and selection limits[^blanton-2003][^baldry-2006][^dvornik-2023]. In spectroscopic surveys such as [SDSS](../entities/sdss.md), maximum-likelihood estimators account for flux uncertainties, luminosity and number-density evolution, and survey flux and surface-brightness limits[^blanton-2003], while fibre-collision incompleteness and survey edges are corrected using calibrated [Photometric Redshifts](../concepts/photometric-redshifts.md)[^baldry-2006]. In photometric lensing surveys such as [KiDS](../entities/kids.md), stellar masses and photometric redshifts are inferred via neural networks (`ANNz2`) trained on spectroscopic overlap with [GAMA](../entities/gama.md)[^dvornik-2023]. For stacked cluster luminosity functions in [2MASS](../entities/2mass.md), foreground and background galaxies are subtracted statistically using all-sky $\log N$–$\log S$ counts[^lin-2004a].

Physically, the shape of the luminosity function and GSMF reflects the interplay between halo assembly, gas cooling, star formation, and feedback[^bower-2006][^weinmann-2006b][^peng-2010]. Without strong feedback in massive haloes ($M \gtrsim 10^{12}\,h^{-1}\,M_\odot$), gas reheated in low-mass halos later cools in massive systems and overpredicts the abundance of bright, blue galaxies; introducing self-regulating active galactic nucleus (AGN) feedback suppresses quasi-hydrostatic cooling flows and reproduces the sharp bright-end break of the local luminosity function[^bower-2006][^weinmann-2006b]. Observationally, stellar mass and local environmental density act as separable channels driving **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) and shaping the Schechter function out to $z \sim 1$[^peng-2010].

## Key Points
- **Primary simulation calibration target:** Cosmological hydrodynamical simulation suites—including [FLAMINGO](../entities/flamingo.md), **ANTILLES** (`entities/antilles`, candidate), [BAHAMAS](../entities/bahamas.md), **SIMBA** (`entities/simba`, candidate), **FABLE** (`entities/fable`, candidate), and **EAGLE** (`entities/eagle`, candidate)—calibrate their subgrid stellar and AGN feedback efficiencies against the observed galaxy stellar mass function alongside X-ray gas fractions or galaxy size–mass and black-hole mass relations[^barnes-2017][^bigwood-2026].
- **Feedback degeneracies beyond the GSMF:** Global statistics such as the overall luminosity function or GSMF can be matched by substantially different feedback parameterizations that diverge in central versus satellite blue fractions $f_{\rm blue}(L, M)$[^weinmann-2006b] or in gas expulsion outside the virial radius[^bigwood-2026].
- **Environmental dependence:** In the local Universe ($z < 0.1$), the GSMF and rest-frame $u - r$ colour bimodality depend jointly on stellar mass and local projected neighbour density $\Sigma$[^baldry-2006].
- **Abundance-matching error budget:** Uncertainties in inferring the SM–HM relation from GSMFs over $0 < z < 4$ stem from stellar mass estimation systematics, statistical errors, sample variance, and [Photometric Redshifts](../concepts/photometric-redshifts.md) errors in the GSMF, alongside theoretical [Halo Mass Function](../concepts/halo-mass-function.md) uncertainties and SM–HM scatter[^behroozi-2010].
- **Avoiding optical selection biases:** Measuring the conditional cluster luminosity function in X-ray-selected systems, such as [XCS](../entities/xcs.md) clusters in [DES](../entities/des.md) imaging, avoids the red-sequence selection biases present in optically selected cluster catalogs[^zhang-2017].

## Measurement & Model Evolution
- **2026:** Hydrodynamical simulations calibrated to the galaxy stellar mass function and X-ray cluster gas fractions—including [FLAMINGO](../entities/flamingo.md), **ANTILLES** (`entities/antilles`, candidate), [BAHAMAS](../entities/bahamas.md), **SIMBA** (`entities/simba`, candidate), and **FABLE** (`entities/fable`, candidate)—exhibit wide divergence in predicted gas expulsion beyond the virial radius when tested against [DESI](../entities/desi.md) Year 1 + [ACT](../entities/act.md) stacked kinetic Sunyaev–Zel'dovich measurements[^bigwood-2026].
- **2023:** [KiDS](../entities/kids.md)-1000 combines the stellar mass function with galaxy clustering and galaxy-galaxy lensing (`2x2pt+SMF`) using the magnitude-limited ($r < 19.8$) KiDS-Bright foreground sample calibrated on [GAMA](../entities/gama.md), deriving flat $\Lambda$CDM cosmological constraints that incorporate non-linear scales[^dvornik-2023].
- **2017:** The Cluster-EAGLE (`C-EAGLE`) zoom-in suite applies the **EAGLE** (`entities/eagle`, candidate) AGNdT9 model—calibrated to the field galaxy stellar mass function—to 30 massive clusters ($10^{14} < M_{200}/\mathrm{M}_\odot < 10^{15.4}$) without cluster-scale recalibration[^barnes-2017]. In parallel, hierarchical Bayesian modeling of 93 X-ray-selected [XCS](../entities/xcs.md) clusters and groups in [DES](../entities/des.md) Science Verification data constrains the conditional red-sequence luminosity function across $0.1 < z < 1.05$ and $13.5 \le \log_{10}(M_{200\mathrm{crit}}/M_\odot) \lesssim 15.0$[^zhang-2017].
- **2013:** Multi-epoch abundance matching calibrates $m_*(M_{\rm h}, z)$ across 19 observed SMFs spanning $0 < z < 4.5$ in **Millennium** (`entities/millennium`, candidate) and Millennium-II to separate *in-situ* star formation from *ex-situ* accretion[^moster-2013], while empirical SMHM modeling combines observed SMFs down to $M_\ast \sim 10^{7.25}\,M_\odot$ with specific and cosmic star formation rates over $z = 0$–$8$ to constrain star formation histories and **Intracluster Light** (`concepts/intracluster-light`, candidate) buildup[^behroozi-2013b].
- **2012:** [COSMOS](../entities/cosmos.md) performs a joint analysis of galaxy SMFs, galaxy-galaxy weak lensing, and spatial clustering within a modified [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) framework over $z = 0.2$–$1.0$, constraining the stellar-to-halo mass relation across two to three orders of magnitude in $M_*$[^leauthaud-2012] *(later extended to full $\Lambda$CDM cosmological constraints on larger areas by [KiDS](../entities/kids.md)-1000 `2x2pt+SMF`[^dvornik-2023])*.
- **2010:** Empirical abundance matching over $0 < z < 4$ quantifies GSMF, [Halo Mass Function](../concepts/halo-mass-function.md), and scatter uncertainties in the SM–HM relation[^behroozi-2010] *(later *superseded by* multi-epoch and star-formation-rate-coupled evolutionary models[^behroozi-2013b][^moster-2013])*. Separately, [SDSS](../entities/sdss.md) DR7 and **zCOSMOS** (`entities/zcosmos`, candidate) analyses link separable mass- and environment-quenching channels to the origin of the Schechter function out to $z \sim 1$[^peng-2010].
- **2006:** [SDSS](../entities/sdss.md) DR4 (151,642 galaxies at $z < 0.1$) measures the joint dependence of the GSMF and $u - r$ colour bimodality on stellar mass and local density[^baldry-2006]. Theoretically, `GALFORM` on **Millennium** (`entities/millennium`, candidate) adds AGN feedback to match the local $B$- and $K$-band luminosity function break[^bower-2006], while subhalo abundance matching maps $L$ to $V_{\rm max}^{\rm acc}$ from $z \sim 5$ to $z \sim 0$[^conroy-2006] *(later *superseded by* stellar-mass multi-epoch abundance matching[^moster-2013])*.
- **2004:** Stacked [2MASS](../entities/2mass.md) $K_s$-band imaging of 93 X-ray-selected clusters and groups ($3 \times 10^{13}\,M_\odot$ to $2 \times 10^{15}\,M_\odot$, $z \lesssim 0.09$) measures near-infrared cluster luminosity functions and compares high- and low-mass cluster LFs with BCGs and intracluster light[^lin-2004a][^lin-2004b].
- **2003:** [SDSS](../entities/sdss.md) (`sample10`, 147,986 galaxies) measures the $z = 0.1$ galaxy luminosity function and luminosity density in five shifted bandpasses ($^{0.1}u$, $^{0.1}g$, $^{0.1}r$, $^{0.1}i$, $^{0.1}z$) via maximum likelihood[^blanton-2003], while Galactic stellar mass function reviews connect $V$- and $JHK$-band luminosity functions to the PDMF and IMF[^chabrier-2003].

## Applications
- **Cosmological parameter inference:** Combining the GSMF with galaxy clustering and galaxy-galaxy weak lensing (`2x2pt+SMF`) constrains the stellar-to-halo mass connection and flat $\Lambda$CDM cosmological parameters down to non-linear scales[^leauthaud-2012][^dvornik-2023].
- **Calibrating hydrodynamical simulations:** Observed field GSMFs provide baseline calibration constraints for stellar and AGN feedback subgrid models in **EAGLE** (`entities/eagle`, candidate), [BAHAMAS](../entities/bahamas.md), **SIMBA** (`entities/simba`, candidate), **FABLE** (`entities/fable`, candidate), **ANTILLES** (`entities/antilles`, candidate), and [FLAMINGO](../entities/flamingo.md)[^barnes-2017][^bigwood-2026].
- **Mapping the galaxy–halo connection and SFHs:** Abundance matching and multi-epoch SMF constraints reconstruct central and satellite stellar mass assembly, *in-situ* versus *ex-situ* growth, average star formation histories, and **Intracluster Light** (`concepts/intracluster-light`, candidate) buildup across cosmic time[^conroy-2006][^behroozi-2010][^behroozi-2013b][^moster-2013].
- **Cluster galaxy demography and cluster-finding priors:** Group and cluster luminosity functions quantify red-sequence and near-infrared member populations across halo mass and redshift[^lin-2004a][^lin-2004b][^zhang-2017], and serve as assumed priors in matched-filter optical cluster finders (in contrast to red-sequence density algorithms such as ORCA)[^murphy-2012].

## Related Concepts
- [Halo Mass Function](../concepts/halo-mass-function.md) — theoretical halo abundance matched to observed GSMFs in abundance matching[^behroozi-2010]
- [Halo Occupation Distribution](../concepts/halo-occupation-distribution.md) — joint modeling framework linking SMFs, galaxy clustering, and weak lensing[^leauthaud-2012]
- [Halo Model](../concepts/halo-model.md) — framework used to extract cosmological constraints from joint `2x2pt+SMF` probes[^dvornik-2023]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and stellar feedback calibrated to the GSMF and responsible for the bright-end cut-off[^bower-2006][^weinmann-2006b][^bigwood-2026]
- **Galaxy Quenching** (`concepts/galaxy-quenching`, candidate) — mass- and environment-driven star-formation cessation shaping the Schechter function and red/blue GSMFs[^baldry-2006][^peng-2010]
- **Brightest Cluster Galaxies** (`concepts/brightest-cluster-galaxy`, candidate) — central galaxies contrasted with cluster satellite luminosity functions in [2MASS](../entities/2mass.md) groups and clusters[^lin-2004b]
- **Intracluster Light** (`concepts/intracluster-light`, candidate) — diffuse stellar mass tied to cluster luminosity function comparisons and multi-epoch SMHM modeling[^lin-2004b][^behroozi-2013b]
- [Photometric Redshifts](../concepts/photometric-redshifts.md) — redshift uncertainties that propagate into observed GSMFs and abundance-matching inferences[^behroozi-2010][^dvornik-2023]

## Source History
- [bigwood-2026](../sources/bigwood-2026.md) — notes that hydrodynamical simulations calibrated to the GSMF and X-ray gas fractions diverge in kSZ-probed outer gas expulsion
- [dvornik-2023](../sources/dvornik-2023.md) — derives flat $\Lambda$CDM cosmology from a joint `2x2pt+SMF` halo-model analysis in [KiDS](../entities/kids.md)-1000
- [barnes-2017](../sources/barnes-2017.md) — applies the field-GSMF-calibrated **EAGLE** (`entities/eagle`, candidate) AGNdT9 model to 30 `C-EAGLE` massive clusters
- [zhang-2017](../sources/zhang-2017.md) — constrains the conditional red-sequence luminosity function in 93 X-ray-selected [XCS](../entities/xcs.md) clusters in [DES](../entities/des.md)-SV via hierarchical Bayesian modeling
- [behroozi-2013b](../sources/behroozi-2013b.md) — combines SMFs down to $M_\ast \sim 10^{7.25}\,M_\odot$ with SFRs over $z = 0$–$8$ to constrain SMHM, SFHs, and ICL buildup
- [moster-2013](../sources/moster-2013.md) — introduces multi-epoch abundance matching across 19 observed SMFs over $0 < z < 4.5$
- [leauthaud-2012](../sources/leauthaud-2012.md) — performs the first joint HOD analysis of galaxy-galaxy lensing, clustering, and SMFs in [COSMOS](../entities/cosmos.md)
- [murphy-2012](../sources/murphy-2012.md) — contrasts ORCA with matched-filter cluster finders that assume a luminosity function
- [behroozi-2010](../sources/behroozi-2010.md) — quantifies GSMF, HMF, and scatter uncertainties in abundance matching over $0 < z < 4$
- [peng-2010](../sources/peng-2010.md) — connects separable mass and environmental quenching in [SDSS](../entities/sdss.md) and **zCOSMOS** (`entities/zcosmos`, candidate) to the Schechter function
- [baldry-2006](../sources/baldry-2006.md) — measures the joint dependence of the GSMF and colour bimodality on stellar mass and environment in [SDSS](../entities/sdss.md) DR4
- [bower-2006](../sources/bower-2006.md) — reproduces the bright-end break of the local $B$- and $K$-band luminosity functions via AGN feedback in `GALFORM`
- [conroy-2006](../sources/conroy-2006.md) — maps luminosity $L$ to $V_{\rm max}^{\rm acc}$ and $V_{\rm max}^{\rm now}$ by preserving the observed galaxy luminosity function
- [weinmann-2006b](../sources/weinmann-2006b.md) — shows global luminosity functions alone leave AGN feedback and satellite strangulation parameterizations degenerate
- [lin-2004a](../sources/lin-2004a.md) — measures stacked $K_s$-band cluster luminosity functions across 93 [2MASS](../entities/2mass.md) clusters and groups
- [lin-2004b](../sources/lin-2004b.md) — compares $K_s$-band cluster luminosity functions across halo mass alongside BCGs and intracluster light
- [blanton-2003](../sources/blanton-2003.md) — measures the $z = 0.1$ optical galaxy luminosity function across five shifted [SDSS](../entities/sdss.md) bands
- [chabrier-2003](../sources/chabrier-2003.md) — reviews transformations between optical/NIR luminosity functions and Galactic stellar PDMF/IMF determinations

[^baldry-2006]: Galaxy bimodality versus stellar mass and environment. human:baldry-i-k. 2006.
[^barnes-2017]: The Cluster-EAGLE project: global properties of simulated clusters with resolved galaxies. human:barnes-david-j. 2017.
[^behroozi-2010]: A Comprehensive Analysis of Uncertainties Affecting the Stellar Mass-Halo Mass Relation for 0 &lt; z &lt; 4. human:behroozi-peter-s. 2010.
[^behroozi-2013b]: The Average Star Formation Histories of Galaxies in Dark Matter Halos from z = 0-8. human:behroozi-peter-s. 2013.
[^bigwood-2026]: The kinetic Sunyaev Zeldovich effect as a benchmark for AGN feedback models in hydrodynamical simulations: insights from DESI + ACT. human:bigwood-leah. 2026.
[^blanton-2003]: The Galaxy Luminosity Function and Luminosity Density at Redshift z = 0.1. human:blanton-michael-r. 2003.
[^bower-2006]: Breaking the hierarchy of galaxy formation. human:bower-r-g. 2006.
[^chabrier-2003]: Galactic Stellar and Substellar Initial Mass Function. human:chabrier-gilles. 2003.
[^conroy-2006]: Modeling Luminosity-dependent Galaxy Clustering through Cosmic Time. human:conroy-charlie. 2006.
[^dvornik-2023]: KiDS-1000: Combined halo-model cosmology constraints from galaxy abundance, galaxy clustering, and galaxy-galaxy lensing. human:dvornik-andrej. 2023.
[^leauthaud-2012]: New Constraints on the Evolution of the Stellar-to-dark Matter Connection: A Combined Analysis of Galaxy-Galaxy Lensing, Clustering, and Stellar Mass Functions from z = 0.2 to z =1. human:leauthaud-alexie. 2012.
[^lin-2004a]: K-Band Properties of Galaxy Clusters and Groups: Luminosity Function, Radial Distribution, and Halo Occupation Number. human:lin-yen-ting. 2004.
[^lin-2004b]: K-band Properties of Galaxy Clusters and Groups: Brightest Cluster Galaxies and Intracluster Light. human:lin-yen-ting. 2004.
[^moster-2013]: Galactic star formation and accretion histories from matching galaxies to dark matter haloes. human:moster-benjamin-p. 2013.
[^murphy-2012]: ORCA: The Overdense Red-sequence Cluster Algorithm. human:murphy-d-n-a. 2012.
[^peng-2010]: Mass and Environment as Drivers of Galaxy Evolution in SDSS and zCOSMOS and the Origin of the Schechter Function. human:peng-ying-jie. 2010.
[^weinmann-2006b]: Properties of galaxy groups in the Sloan Digital Sky Survey - II. Active galactic nucleus feedback and star formation truncation. human:weinmann-simone-m. 2006.
[^zhang-2017]: Galaxies in X-ray Selected Clusters and Groups in Dark Energy Survey Data II: Hierarchical Bayesian Modeling of the Red-Sequence Galaxy Luminosity Function. human:zhang-y. 2017.
