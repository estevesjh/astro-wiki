---
type: Relationship
title: "Multiwavelength Calibration of eROSITA Clusters"
description: "Optical identification, spectroscopic follow-up, and Stage-III weak-lensing shear measurements calibrate the SRG/eROSITA eRASS1 cluster sample's purity, redshifts, and X-ray count rate-to-mass scaling relation for cosmological inference."
tags: ["cluster-cosmology", "x-ray-clusters", "weak-lensing", "optical-identification"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T13:57:50Z }
relation: "calibrates"
between: ["concepts/multiwavelength-calibration", "entities/erosita"]
sources:
  - id: "ghirardini-2024"
    resource: "../sources/ghirardini-2024.md"
    title: "The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere"
    author: "human:ghirardini-v"
    last_modified: 2024-01-01T00:00:00Z
  - id: "kleinebreil-2025"
    resource: "../sources/kleinebreil-2025.md"
    title: "The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3"
    author: "human:kleinebreil-f"
    last_modified: 2025-01-01T00:00:00Z
  - id: "kluge-2024"
    resource: "../sources/kluge-2024.md"
    title: "The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere"
    author: "human:kluge-m"
    last_modified: 2024-01-01T00:00:00Z
---

# Multiwavelength Calibration of eROSITA Clusters

## Summary

[Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) provides the optical confirmation, redshift characterization, contamination control, and gravitational mass scale required to turn X-ray extended sources detected by [SRG/eROSITA (eRASS1)](../entities/erosita.md) into a precision cosmological dataset.[^ghirardini-2024][^kluge-2024] Because X-ray selection in eRASS1 yields extended source candidates without direct redshifts or absolute total masses, the eRASS1 pipeline couples X-ray detection in the $0.2\text{–}2.3\ \mathrm{keV}$ band with optical red-sequence identification via **eROMaPPer** (`entities/erompper`, candidate) on **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) data, spectroscopic follow-up, and weak gravitational lensing measurements from overlapping Stage-III surveys ([DES Y3](../entities/des-y3.md), **KiDS-1000** (`entities/kids-1000`, candidate), and [HSC-Y3](../entities/hsc-y3.md)).[^ghirardini-2024][^kleinebreil-2025][^kluge-2024]

Across the western Galactic hemisphere ($179.9442^\circ < l < 359.9442^\circ$), this multiwavelength chain transforms $14,818$ cleaned extended X-ray candidates into $12,247$ optically confirmed clusters and groups over $13,116\ \mathrm{deg}^2$, and subsequently into a $\approx 94\%$-pure cosmology sample of $5,259$ clusters over $12,791\ \mathrm{deg}^2$ ($0.1 < z_\lambda < 0.8$).[^ghirardini-2024][^kluge-2024] Anchoring the X-ray count rate–to–halo mass ($M_{500}$) scaling relation with weak lensing across $2,588$ clusters in $4,968\ \mathrm{deg}^2$ of Stage-III survey overlap enables eRASS1 cluster abundances to achieve flat $\Lambda$CDM precision comparable to [Planck](../entities/planck.md) cosmic microwave background (CMB) constraints.[^ghirardini-2024]

## Key Differences

Rather than comparing independent probes, this calibration pipeline links optical, spectroscopic, and weak-lensing observables sequentially to X-ray observables within a forward-modeled Bayesian population framework:[^ghirardini-2024][^kleinebreil-2025][^kluge-2024]

- **Optical confirmation and redshift assignment:** Running **eROMaPPer** (`entities/erompper`, candidate) on **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate) DR9 North and DR10 South images identifies red-sequence counterparts for X-ray candidates, supplying photometric redshifts ($z_\lambda$), optical [Cluster Richness](../concepts/cluster-richness.md) ($\lambda$), optical centers, and brightest cluster galaxy (BCG) positions while filtering non-cluster contaminants.[^kluge-2024]
- **Spectroscopic anchoring:** Compiling $4,882,137$ literature and follow-up galaxy redshifts provides spectroscopic cluster redshifts ($z_{\mathrm{spec}}$) and velocity dispersions ($\sigma$) to validate photometric redshifts and dynamical properties.[^kluge-2024]
- **Weak-lensing mass calibration:** Tangential reduced shear profiles measured around eRASS1 clusters in [DES Y3](../entities/des-y3.md), **KiDS-1000** (`entities/kids-1000`, candidate), and [HSC-Y3](../entities/hsc-y3.md) calibrate the relation between observed X-ray photon count rate and total cluster mass $M_{500}$, with cross-survey overlap tests verifying consistency across the three lensing datasets.[^ghirardini-2024][^kleinebreil-2025]

## Evidence

- **Optical identification, purity, and completeness:** Out of $14,818$ cleaned extended X-ray sources (`SPLIT_CLEANED`) across $13,116\ \mathrm{deg}^2$ (after masking $62\ \mathrm{deg}^2$ of known non-cluster extended sources), $12,247$ eRASS1 clusters and groups are identified ($12,000$ via **eROMaPPer** (`entities/erompper`, candidate) and $247$ via cross-matching with known literature clusters) with a median redshift $z = 0.31$ ($10\%$ at $z > 0.72$, extending to $z = 1.32$).[^kluge-2024] Photometric redshifts reach $\delta z / (1+z) \lesssim 0.005$ over $0.05 < z < 0.9$, while mixture modeling indicates an inferred purity of $86\%$ and optical completeness $>95\%$ for $z > 0.05$ (recovering consistent redshifts over $0.05 \lesssim z \lesssim 1.1$ for $>95\%$ of known SZ- and optically selected clusters).[^kluge-2024]
- **Spectroscopic validation:** Spectroscopic cluster redshifts are measured for $3,210$ eRASS1 clusters ($1,759$ with $\ge 3$ spectroscopic members), and velocity dispersions are measured for $1,906$ clusters ($1,499$ robust).[^kluge-2024]
- **Cosmology subsample and weak-lensing overlap:** Restricting to extent likelihood $> 6$ in the $0.2\text{–}2.3\ \mathrm{keV}$ band and DESI Legacy Survey DR10-South ($g$, $r$, $z$ bands) yields $5,259$ clusters over $12,791\ \mathrm{deg}^2$ ($0.1 < z_\lambda < 0.8$, selected from $8,129$ extended X-ray candidates) with $\approx 94\%$ purity.[^ghirardini-2024] Within this sample, $2,588$ clusters fall in a $4,968\ \mathrm{deg}^2$ weak-lensing calibration footprint shared with [DES Y3](../entities/des-y3.md), **KiDS-1000** (`entities/kids-1000`, candidate), and [HSC-Y3](../entities/hsc-y3.md).[^ghirardini-2024]
- **KiDS-1000 lensing and cross-survey consistency:** Out of $5,263$ clusters and groups in the eRASS1 cosmology sample ($0.1 < z_{\mathrm{cl}} < 0.8$), $237$ clusters overlap **KiDS-1000** (`entities/kids-1000`, candidate) after excluding systems with $>50\%$ masked area ($101$ in KiDS-North and $136$ in KiDS-South), with tangential reduced shear measured in $8$ geometric radial bins of width $250\ \mathrm{kpc}$ spanning $500\ \mathrm{kpc}$ to $2.5\ \mathrm{Mpc}$.[^kleinebreil-2025] Using overlaps between KiDS-1000 South and [DES Y3](../entities/des-y3.md) and between KiDS-1000 North and [HSC-Y3](../entities/hsc-y3.md), comparisons of contamination-corrected density contrast profiles, scaled Einstein radii, and individual X-ray count rate–mass scaling relation posteriors show statistical agreement across all three surveys.[^kleinebreil-2025]
- **Resulting cosmological constraints:** Using this multiwavelength mass calibration, eRASS1 cluster abundances alone yield $\Omega_{\mathrm{m}} = 0.29^{+0.01}_{-0.02}$, $\sigma_8 = 0.88 \pm 0.02$, and $S_8 = \sigma_8 (\Omega_{\mathrm{m}}/0.3)^{0.5} = 0.86 \pm 0.01$ in flat $\Lambda$CDM—a factor of $5$ to $9$ improvement over prior cluster abundance surveys and consistent with [Planck](../entities/planck.md) CMB results—along with $\sum m_\nu < 0.43\ \mathrm{eV}$ ($95\%$ confidence level) alone and $\sum m_\nu < 0.11\ \mathrm{eV}$ when combined with [Planck](../entities/planck.md) 2020 chains.[^ghirardini-2024]

## Tradeoffs / Physical Mechanism

- **Core truncation vs. statistical power in weak lensing:** Measuring tangential reduced shear across $500\ \mathrm{kpc}$ to $2.5\ \mathrm{Mpc}$ balances signal-to-noise against cluster core [Miscentering](../concepts/miscentering.md) and deviations from NFW profiles, while the Bayesian population model explicitly accounts for weak-lensing biases from miscentering, baryonic feedback, correlated large-scale structure, and a simulation-calibrated weak-lensing mass bias $b_{\mathrm{WL}}$.[^ghirardini-2024][^kleinebreil-2025]
- **Tomographic shear retention vs. cluster member contamination:** Rather than applying aggressive color or photo-$z$ cuts that would invalidate cosmic-shear redshift calibrations in **KiDS-1000** (`entities/kids-1000`, candidate), all five tomographic bins are retained and cluster member contamination is modeled directly from radial background galaxy number density profiles; contamination has a major impact whenever the separation between $z_{\mathrm{cl}}$ and the lower photo-$z$ bin edge satisfies $\Delta z \lesssim 0.2$.[^kleinebreil-2025]
- **Optical obscuration bias:** *GalSim* source injections into **KiDS-1000** (`entities/kids-1000`, candidate) $r$-band mosaics demonstrate that cluster and foreground galaxies obscure background sources, reducing the weighted background source detection probability by $5\text{–}12\%$ at $R = 1\ \mathrm{Mpc}$ as a function of tomographic bin, $z_{\mathrm{cl}}$, and optical [Cluster Richness](../concepts/cluster-richness.md) $\lambda$.[^kleinebreil-2025]
- **Residual contamination and selection modeling:** Even after optical filtering with **eROMaPPer** (`entities/erompper`, candidate), the cosmology sample retains $\sim 6\%$ residual contamination, requiring joint statistical treatment via a mixture model alongside end-to-end eROSITA sky simulations to forward-model X-ray selection.[^ghirardini-2024]

## Related

- [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) — General framework combining optical, X-ray, and weak-lensing observables for cluster mass calibration.
- [SRG/eROSITA (eRASS1)](../entities/erosita.md) — Target X-ray cluster survey calibrated by optical, spectroscopic, and weak-lensing datasets.
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Cosmological parameter inference enabled by the calibrated eRASS1 mass scale and selection function.
- **eROMaPPer** (`entities/erompper`, candidate) — Optical red-sequence cluster finder used to confirm eRASS1 X-ray detections and measure $z_\lambda$ and $\lambda$.
- [DES Y3](../entities/des-y3.md) — Stage-III weak-lensing survey providing shear profiles and cross-survey consistency checks for eRASS1.
- [HSC-Y3](../entities/hsc-y3.md) — Stage-III weak-lensing survey providing shear profiles and cross-survey consistency checks for eRASS1.
- [Weak Lensing Excess Surface Mass Density](../concepts/weak-lensing-deltasigma.md) — Related gravitational lensing density contrast observable compared across overlapping surveys.
- [Miscentering](../concepts/miscentering.md) — Core systematic mitigated by the $500\ \mathrm{kpc}$ inner shear cutoff and forward-modeled in the eRASS1 likelihood.

## Source History

- [kluge-2024](../sources/kluge-2024.md) — Established the optical identification, photometric/spectroscopic redshift calibration, richness catalog, and purity/completeness baseline for $12,247$ eRASS1 clusters using **eROMaPPer** (`entities/erompper`, candidate) and **DESI Legacy Imaging Surveys** (`entities/desi-legacy-surveys`, candidate).
- [ghirardini-2024](../sources/ghirardini-2024.md) — Constructed the $5,259$-cluster cosmology subsample and combined eRASS1 X-ray counts with Stage-III weak-lensing mass calibration across $2,588$ clusters to constrain $\Lambda$CDM and $\sum m_\nu$.
- [kleinebreil-2025](../sources/kleinebreil-2025.md) — Detailed the **KiDS-1000** (`entities/kids-1000`, candidate) weak-lensing shear, contamination, and *GalSim* optical-obscuration modeling for eRASS1 clusters and verified cross-survey agreement with [DES Y3](../entities/des-y3.md) and [HSC-Y3](../entities/hsc-y3.md).

[^ghirardini-2024]: The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. Ghirardini, V. 2024.
[^kleinebreil-2025]: The SRG/eROSITA All-Sky Survey: Weak lensing of eRASS1 galaxy clusters in KiDS-1000 and consistency checks with DES Y3 and HSC-Y3. Kleinebreil, F. 2025.
[^kluge-2024]: The SRG/eROSITA All-Sky Survey. Optical identification and properties of galaxy clusters and groups in the western galactic hemisphere. Kluge, M. 2024.
