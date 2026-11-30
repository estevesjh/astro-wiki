---
type: Concept
title: "Splashback Radius"
description: "The physical boundary of a dark matter halo defined by the first orbital apocenter of recently accreted matter, appearing as a sharp steepening in outer cluster density profiles."
tags: ["physical-effect", "cluster-cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T14:40:01Z }
sources:
  - id: "busch-2017"
    resource: "../sources/busch-2017.md"
    title: "Assembly bias and splashback in galaxy clusters"
    author: "human:busch-philipp"
    last_modified: 2017-01-01T00:00:00Z
  - id: "chang-2018"
    resource: "../sources/chang-2018.md"
    title: "The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles"
    author: "human:chang-c"
    last_modified: 2018-01-01T00:00:00Z
  - id: "fu-2024"
    resource: "../sources/fu-2024.md"
    title: "Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions"
    author: "human:fu-shenming"
    last_modified: 2024-01-01T00:00:00Z
  - id: "more-2015"
    resource: "../sources/more-2015.md"
    title: "The Splashback Radius as a Physical Halo Boundary and the Growth of Halo Mass"
    author: "human:more-surhud"
    last_modified: 2015-01-01T00:00:00Z
  - id: "more-2016"
    resource: "../sources/more-2016.md"
    title: "Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters"
    author: "human:more-surhud"
    last_modified: 2016-01-01T00:00:00Z
  - id: "shin-2019"
    resource: "../sources/shin-2019.md"
    title: "Measurement of the splashback feature around SZ-selected Galaxy clusters with DES, SPT, and ACT"
    author: "human:shin-t"
    last_modified: 2019-01-01T00:00:00Z
  - id: "sunayama-2020"
    resource: "../sources/sunayama-2020.md"
    title: "The impact of projection effects on cluster observables: stacked lensing and projected clustering"
    author: "human:sunayama-tomomi"
    last_modified: 2020-01-01T00:00:00Z
  - id: "varga-2019"
    resource: "../sources/varga-2019.md"
    title: "Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition"
    author: "human:varga-t-n"
    last_modified: 2019-01-01T00:00:00Z
---

# Splashback Radius

## Definition
The splashback radius ($R_{\rm sp}$ or $r_{\rm sp}$) is a physically motivated dark matter halo boundary defined as the radius at which newly accreted matter reaches its first orbital apocenter after turnaround from the Hubble flow.[^more-2015] Unlike standard spherical overdensity boundaries $R_\Delta$—which enclose a fixed density contrast $\Delta$ relative to the evolving mean ($\rho_{\rm m}$) or critical ($\rho_{\rm c}$) background density and therefore undergo *pseudo-evolution* even when no physical mass is accreted—$R_{\rm sp}$ separates the multi-stream virialized halo interior from the outer first-infall region.[^more-2015] In simulated $\Lambda$CDM halos and observed galaxy clusters, $R_{\rm sp}$ manifests as a sharp steepening (caustic) in the outer radial density profile of dark matter and satellite galaxies.[^more-2015][^more-2016][^chang-2018]

## Mathematical Formulation
The physical mass enclosed within the splashback boundary is defined directly by the splashback radius:
$$M_{\rm sp} \equiv M(<R_{\rm sp})$$
which can be contrasted with the inner halo mass enclosed within four scale radii, $M_{\rm 4r_s}$, to isolate physical accretion in the halo outskirts from quiescent halo interiors without reference to an evolving background density.[^more-2015]

In spherical secondary infall collapse models, the outermost caustic occurs at $r \approx 0.1\text{--}0.4$ times the turnaround radius of the material at apocenter, depending on the initial perturbation profile slope and mass accretion rate $\Gamma$.[^more-2015] In $\Lambda$CDM $N$-body simulations, $R_{\rm sp}/R_{\rm 200m}$ and $M_{\rm sp}/M_{\rm 200m}$ depend primarily on the mass accretion rate $\Gamma$, peak height $\nu_{\rm 200m}$, and redshift $z$, with individual cluster-sized halos reaching logarithmic density slopes as steep as $-7$ near $R_{\rm sp}$.[^more-2015]

Observationally, $R_{\rm sp}$ is identified as the minimum of the logarithmic derivative of the 3D density profile inferred by forward-modeling either the background-subtracted projected galaxy surface density $\Sigma_{\rm g}(R)$ or the stacked **weak lensing excess surface mass density** (`concepts/weak-lensing-deltasigma`, candidate) $\Delta\Sigma(R)$ using a three-dimensional Diemer & Kravtsov (2014) density profile or a truncated Einasto profile plus a power-law infall component.[^more-2016][^chang-2018][^shin-2019] Accurate recovery of outer $\Delta\Sigma(R)$ profiles in photometric surveys additionally requires correcting for radial cluster member contamination $f_{\rm cl}(R)$ via the boost factor:
$$\mathcal{B} = (1 - f_{\rm cl})^{-1}$$
estimated from $P(z)$ decomposition of source galaxies into cluster member and field components.[^varga-2019]

## How It Works
As collisionless dark matter and galaxies fall onto a growing cluster halo, particles pass through pericenter and travel back outward until reaching their first apocenter, where their radial velocity drops to zero and material piles up into a phase-space caustic.[^more-2015][^more-2016] Because the outer profile transitions abruptly from the multi-stream collapsed halo to the infalling stream beyond apocenter, the logarithmic slope steepens sharply past the canonical Navarro–Frenk–White (NFW) outer slope before flattening into the 2-halo/infall regime.[^more-2015][^chang-2018]

Rapidly accreting halos experience stronger deepening of their gravitational potential during infall, pulling first apocenters inward to $R_{\rm sp} \approx 0.8\text{--}1\,R_{\rm 200m}$, whereas slowly accreting halos exhibit more extended splashback boundaries reaching $R_{\rm sp} \approx 1.5\text{--}1.6\,R_{\rm 200m}$ (up to $\approx 2\,R_{\rm 200c}$).[^more-2015] Because galaxy tracers of different stellar populations enter the cluster at different times, red and green cluster galaxies—which have orbited long enough to pass pericenter—exhibit a clear splashback steepening, whereas the bluest galaxies follow a nearly featureless power-law profile consistent with first infall prior to pericentric passage.[^shin-2019] Along cluster major and minor axes traced by central galaxy orientation, halo triaxiality also produces a characteristic "necking" feature in anisotropic weak-lensing and galaxy-density profiles near the effective splashback radius ($\sim 2\text{--}4\text{ Mpc}$).[^fu-2024]

## Key Points
- **Physical vs. overdensity halo growth:** At low redshift, halos can maintain nearly constant inner masses ($M_{\rm 4r_s}$) while $M_{\rm sp}$ continues to grow faster than $M_{\rm 200c}$, $M_{\rm vir}$, and $M_{\rm 200m}$, accounting for pseudo-evolution and resolving apparent discrepancies between central and satellite stellar-to-halo mass relations.[^more-2015]
- **Detection in both galaxies and dark matter:** The splashback steepening has been detected in projected galaxy number density around **SDSS** (`entities/sdss`, candidate) and **DES Year 1** (`entities/des-y1`, candidate) clusters, and directly in stacked weak-lensing matter profiles in **DES Year 1** (`entities/des-y1`, candidate) at $3.0\sigma$ ($2.0\sigma$) total and $4.6\sigma$ ($2.9\sigma$) collapsed-only significance relative to NFW for galaxies (weak lensing).[^more-2016][^chang-2018]
- **Optical selection and projection systematics:** In optically selected **redMaPPer** (`entities/redmapper`, candidate) samples, aperture cutoffs ($R_0$ or cluster limiting radius $R_c$), member-concentration ($c_{\rm gal}$) splitting, and line-of-sight **projection effects** (`concepts/projection-effects`, candidate) can imprint artificial slope minima near $R_c$, bias $r_{\rm sp}$ low by $\sim 20\%$ ($\sim 2\sigma$) relative to $\Lambda$CDM simulations, and inflate apparent 2D **halo assembly bias** (`concepts/assembly-bias`, candidate) ($b_{\rm lo}/b_{\rm hi} \sim 1.5$ vs. $\sim 1.15$ in 3D).[^more-2016][^busch-2017][^chang-2018][^shin-2019]
- **Consistency with $\Lambda$CDM under SZ selection:** Clusters selected via the Sunyaev–Zel'dovich (SZ) effect—which avoids optical aperture and galaxy-density selection biases—yield $r_{\rm sp}$ values in statistical agreement with $\Lambda$CDM $N$-body simulations ($r_{\rm sp}/r_{\rm 200m} = 1.07 \pm 0.02$).[^shin-2019]
- **Anisotropic structure around $R_{\rm sp}$:** Optical cluster finders preferentially select halos aligned with line-of-sight filaments (generating up to $1.2\times$ lensing and $1.4\times$ clustering 2-halo boosts from a $\sim 30\%$ heavily projected subsample), while intrinsic halo triaxiality drives $\sim \pm 10\text{--}20\%$ axis-aligned splits extending from cluster cores through the $\sim 2\text{--}4\text{ Mpc}$ splashback regime into large-scale structure.[^sunayama-2020][^fu-2024]

## Measurement & Model Evolution
- **2024 (`fu-2024`):** Axis-aligned stacked weak-lensing ($\widetilde{\Delta\Sigma}$) and excess galaxy density ($\Delta n$) profiles around 4,300 nearly relaxed **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters ($\max\{\texttt{P\_CEN}\} \ge 0.8$) measured using **DES Year 3** (`entities/des-y3`, candidate)/DR2 and DECaLS DR9 reveal a $\gtrsim 2\text{--}3\sigma$ ($\sim \pm 10\text{--}20\%$) triaxiality split from $\sim 0.4\text{ Mpc}$ to $\sim 10\text{--}20\text{ Mpc}$, displaying a characteristic "necking" feature near the effective splashback radius ($\sim 2\text{--}4\text{ Mpc}$).[^fu-2024]
- **2020 (`sunayama-2020`):** Mock red-sequence $N$-body catalogs at $z \approx 0.25$ show that `redMaPPer`-like cylindrical selection agrees with isotropic **Dark Emulator** (`entities/dark-emulator`, candidate) expectations at $R \lesssim 1\text{--}2\,h^{-1}\mathrm{Mpc}$ but produces anisotropic 2-halo boosts up to $\sim 1.2\times$ in $\Delta\Sigma(R)$ and $\sim 1.4\times$ in $w_{\rm p}(R)$ from a $\sim 30\%$ filament-aligned subsample, further clarifying projection biases on outer cluster profiles.[^sunayama-2020]
- **2019 (`shin-2019`):** Cross-correlating 256 **SPT-SZ** (`entities/spt-sz`, candidate) clusters ($0.25 < z < 0.7$, $\langle M_{\rm 500c} \rangle = 3.0 \times 10^{14}\,h^{-1}M_\odot$) and 89 **ACTPol** (`entities/actpol`, candidate) clusters with **DES Year 3** (`entities/des-y3`, candidate) galaxies using a truncated Einasto plus power-law infall model yields $r_{\rm sp, SPT} = 2.37^{+0.51}_{-0.48}\,h^{-1}\mathrm{Mpc}$ and ACTPol constraints in statistical agreement with $\Lambda$CDM $N$-body predictions ($r_{\rm sp, sim} \approx 2.30\text{--}2.40\,h^{-1}\mathrm{Mpc}$, $r_{\rm sp}/r_{\rm 200m} = 1.07 \pm 0.02$), while a mass- and redshift-matched **DES Year 3** (`entities/des-y3`, candidate) **redMaPPer** (`entities/redmapper`, candidate) sample gives a $\sim 2\sigma$ smaller $r_{\rm sp}$ and a steeper, narrower slope dip.[^shin-2019]
- **2019 (`varga-2019`):** Validates the $P(z)$ decomposition boost factor $\mathcal{B} = (1 - f_{\rm cl})^{-1}$ on **Buzzard** (`entities/buzzard`, candidate) mocks and **DES Year 1** (`entities/des-y1`, candidate) data, establishing $\sim 2\%$ global systematic uncertainty for outer-profile weak-lensing calibration.[^varga-2019]
- **2018 (`chang-2018`):** Measures the splashback feature around 3,684 **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters ($0.2 < z < 0.55$, $20 < \lambda < 100$) in both galaxy density ($r_{\rm sp} = 1.13 \pm 0.07\,h^{-1}\mathrm{Mpc}$) and, for the first time, weak-lensing mass profiles ($r_{\rm sp} = 1.34 \pm 0.21\,h^{-1}\mathrm{Mpc}$), confirming scaling with $R_{\rm 200m}$ and no redshift evolution over $0.3 < z < 0.6$, while cautioning that **redMaPPer** (`entities/redmapper`, candidate) aperture cuts $R_0$ bias galaxy-inferred $r_{\rm sp}$ low *(later confirmed against mass-matched SZ clusters in [shin-2019](../sources/shin-2019.md))*.[^chang-2018][^shin-2019]
- **2017 (`busch-2017`):** Using the $z = 0.24$ **Millennium Simulation** (`entities/millennium-simulation`, candidate) and a simplified `redMaPPer`-like cluster finder across depth offsets $\Delta z_m = 60, 120, 250\,h^{-1}\mathrm{Mpc}$, demonstrates that the large 2D assembly bias ($b_{\rm lo}/b_{\rm hi} \sim 1.5$) and inverted concentration-split splashback locations in **SDSS** (`entities/sdss`, candidate) are driven by line-of-sight projection contamination of low-$c_{\rm gal}$ clusters and cluster-identification radius ($R_c$) artifacts rather than strong 3D assembly bias ($b \sim 1.15$) *(partially supersedes the purely physical accretion-rate interpretation of the $c_{\rm gal}$-split splashback shift in [more-2016](../sources/more-2016.md))*.[^busch-2017][^more-2016]
- **2016 (`more-2016`):** Reports the first high-significance observational detection of $R_{\rm sp}$ around 8,648 **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters ($20 < \lambda < 100$, $0.1 \le z_\lambda \le 0.33$), measuring $R_{\rm sp}^{\rm 2d} = 0.778_{-0.014}^{+0.015}\,h^{-1}\mathrm{Mpc}$ ($R_{\rm sp}^{\rm 3d} = 0.971_{-0.021}^{+0.025}\,h^{-1}\mathrm{Mpc}$) for high-$c_{\rm gal}$ clusters and $R_{\rm sp}^{\rm 2d} = 1.153_{-0.021}^{+0.029}\,h^{-1}\mathrm{Mpc}$ ($R_{\rm sp}^{\rm 3d} = 1.378_{-0.026}^{+0.026}\,h^{-1}\mathrm{Mpc}$) for low-$c_{\rm gal}$ clusters alongside a $6.6\sigma$ assembly bias detection, noting tension with MultiDark Planck II $\Lambda$CDM predictions *(tension and $c_{\rm gal}$ split later shown to arise from projection and optical aperture selection systematics in [busch-2017](../sources/busch-2017.md) and [shin-2019](../sources/shin-2019.md))*.[^more-2016][^busch-2017][^shin-2019]
- **2015 (`more-2015`):** Proposes and calibrates $R_{\rm sp}$ and $M_{\rm sp} \equiv M(<R_{\rm sp})$ against spherical overdensity definitions using secondary infall theory and Diemer & Kravtsov (2014) $\Lambda$CDM simulations.[^more-2015]

## Applications
- **Physical halo mass growth and galaxy evolution:** Separates true mass accretion in cluster outskirts from pseudo-evolution of spherical overdensity radii and reconciles central versus satellite stellar-to-halo mass relations.[^more-2015]
- **Mass-accretion-rate and assembly bias diagnostics:** Links outer density profile steepening to halo mass accretion rate $\Gamma$ and tests **halo assembly bias** (`concepts/assembly-bias`, candidate) via splits in projected member concentration $c_{\rm gal}$, though optical projection and aperture biases must be modeled.[^more-2016][^busch-2017]
- **Independent tests of dark matter physics and optical systematics:** Comparing $r_{\rm sp}$ measured around SZ-selected clusters (**SPT-SZ** (`entities/spt-sz`, candidate), **ACTPol** (`entities/actpol`, candidate)) against mass-matched optical **redMaPPer** (`entities/redmapper`, candidate) samples isolates optical cluster-finding systematics from potential non-standard dark matter interactions and quantifies galaxy infall timescales by rest-frame color.[^chang-2018][^shin-2019]
- **Weak-lensing and triaxiality modeling across the 1-halo-to-2-halo transition:** Guides outer-profile **weak lensing excess surface mass density** (`concepts/weak-lensing-deltasigma`, candidate) modeling, **optical selection bias** (`concepts/optical-selection-bias`, candidate) mitigation, and axis-aligned triaxiality measurements extending from cluster cores past the $\sim 2\text{--}4\text{ Mpc}$ splashback transition into large-scale structure.[^chang-2018][^varga-2019][^sunayama-2020][^fu-2024]

## Related Concepts
- **Halo Assembly Bias** (`concepts/assembly-bias`, candidate) — Large-scale halo clustering dependence on formation/accretion history probed via $c_{\rm gal}$-split splashback measurements; see [Splashback Radius Cross-Correlates Halo Assembly Bias](../relationships/splashback-radius-cross-correlates-assembly-bias.md).[^more-2016][^busch-2017]
- **Weak Lensing Excess Surface Mass Density** (`concepts/weak-lensing-deltasigma`, candidate) — Stacked gravitational lensing observable $\Delta\Sigma(R)$ used to detect the splashback steepening directly in dark matter mass profiles and measure triaxiality near $R_{\rm sp}$.[^chang-2018][^varga-2019][^fu-2024]
- **Projection Effects** (`concepts/projection-effects`, candidate) — Line-of-sight interlopers and filament alignment that contaminate optical richness, bias $c_{\rm gal}$-split assembly bias high, and boost 2-halo lensing and clustering profiles; see [Projection Effects Biases Weak Lensing Excess Surface Mass Density](../relationships/projection-effects-biases-weak-lensing-deltasigma.md).[^busch-2017][^sunayama-2020]
- **Optical Selection Bias** (`concepts/optical-selection-bias`, candidate) — Aperture-induced ($R_0$, $R_c$) and filament-orientation selection biases in **redMaPPer** (`entities/redmapper`, candidate) that shift optical $r_{\rm sp}$ estimates relative to SZ-selected clusters and $\Lambda$CDM simulations.[^busch-2017][^chang-2018][^shin-2019][^sunayama-2020]
- **Cluster Richness** (`concepts/cluster-richness`, candidate) — Optical richness estimator $\lambda$ whose radial cutoff and projection contamination directly couple to inferred splashback radii in optical cluster catalogs.[^more-2016][^busch-2017][^chang-2018]

## Source History
- [more-2015](../sources/more-2015.md) — Introduced and calibrated $R_{\rm sp}$ and $M_{\rm sp}$ as physical halo boundaries in $\Lambda$CDM simulations as functions of accretion rate $\Gamma$, $\nu_{\rm 200m}$, and $z$, contrasting them with spherical overdensity pseudo-evolution and $M_{\rm 4r_s}$.[^more-2015]
- [more-2016](../sources/more-2016.md) — Reported the first high-significance observational detection of $R_{\rm sp}$ in **SDSS** (`entities/sdss`, candidate) DR8 **redMaPPer** (`entities/redmapper`, candidate) clusters alongside a $6.6\sigma$ assembly bias detection across $c_{\rm gal}$ subsamples.[^more-2016]
- [busch-2017](../sources/busch-2017.md) — Demonstrated with **Millennium Simulation** (`entities/millennium-simulation`, candidate) mocks that **SDSS** (`entities/sdss`, candidate) $c_{\rm gal}$-split assembly bias and anomalous splashback trends arise largely from line-of-sight projection effects and cluster-identification radius artifacts.[^busch-2017]
- [chang-2018](../sources/chang-2018.md) — Detected the splashback feature in **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) galaxy density profiles and achieved the first detection in stacked weak-lensing matter profiles, highlighting aperture selection effects.[^chang-2018]
- [shin-2019](../sources/shin-2019.md) — Measured $r_{\rm sp}$ around SZ-selected **SPT-SZ** (`entities/spt-sz`, candidate) and **ACTPol** (`entities/actpol`, candidate) clusters using **DES Year 3** (`entities/des-y3`, candidate) galaxies, confirming agreement with $\Lambda$CDM simulations, isolating optical `redMaPPer` bias at $\sim 2\sigma$, and separating red/green splashback tracers from infalling blue galaxies.[^shin-2019]
- [varga-2019](../sources/varga-2019.md) — Validated the $P(z)$ decomposition boost-factor correction $\mathcal{B} = (1 - f_{\rm cl})^{-1}$ to $\sim 2\%$ systematic uncertainty for **DES Year 1** (`entities/des-y1`, candidate) weak-lensing radial profiles $\Delta\Sigma(R)$.[^varga-2019]
- [sunayama-2020](../sources/sunayama-2020.md) — Quantified anisotropic 2-halo boosts in stacked lensing and clustering from optical projection effects and line-of-sight filament alignment in mock red-sequence catalogs.[^sunayama-2020]
- [fu-2024](../sources/fu-2024.md) — Detected $\sim \pm 10\text{--}20\%$ halo triaxiality splits in **DES Year 3** (`entities/des-y3`, candidate) and DECaLS DR9 weak lensing and galaxy density around **DES Year 1** (`entities/des-y1`, candidate) **redMaPPer** (`entities/redmapper`, candidate) clusters, identifying a "necking" feature near the effective splashback radius ($\sim 2\text{--}4\text{ Mpc}$).[^fu-2024]

[^busch-2017]: Assembly bias and splashback in galaxy clusters. Busch, Philipp. 2017.
[^chang-2018]: The Splashback Feature around DES Galaxy Clusters: Galaxy Density and Weak Lensing Profiles. Chang, C. 2018.
[^fu-2024]: Towards quantifying the impact of triaxiality on optical signatures of galaxy clusters: weak lensing and galaxy distributions. Fu, Shenming. 2024.
[^more-2015]: The Splashback Radius as a Physical Halo Boundary and the Growth of Halo Mass. More, Surhud. 2015.
[^more-2016]: Detection of the Splashback Radius and Halo Assembly Bias of Massive Galaxy Clusters. More, Surhud. 2016.
[^shin-2019]: Measurement of the splashback feature around SZ-selected Galaxy clusters with DES, SPT, and ACT. Shin, T. 2019.
[^sunayama-2020]: The impact of projection effects on cluster observables: stacked lensing and projected clustering. Sunayama, Tomomi. 2020.
[^varga-2019]: Dark Energy Survey Year 1 results: validation of weak lensing cluster member contamination estimates from P(z) decomposition. Varga, T. N. 2019.
