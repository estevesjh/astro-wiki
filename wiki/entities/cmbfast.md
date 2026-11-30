---
type: Entity
title: "CMBFAST"
description: "A fast line-of-sight numerical Boltzmann code for computing cosmic microwave background anisotropies and linear matter transfer functions."
tags: ["code", "cosmology"]
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-high", at: 2026-11-30T19:25:46Z }
sources:
  - id: "croton-2006"
    resource: "../sources/croton-2006.md"
    title: "The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies"
    author: "human:croton-darren-j"
    last_modified: 2006-01-01T00:00:00Z
  - id: "cunha-2009a"
    resource: "../sources/cunha-2009a.md"
    title: "Cross-calibration of cluster mass observables"
    author: "human:cunha-carlos"
    last_modified: 2009-01-01T00:00:00Z
  - id: "duffy-2008"
    resource: "../sources/duffy-2008.md"
    title: "Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology"
    author: "human:duffy-alan-r"
    last_modified: 2008-01-01T00:00:00Z
  - id: "eisenstein-1998"
    resource: "../sources/eisenstein-1998.md"
    title: "Baryonic Features in the Matter Transfer Function"
    author: "human:eisenstein-daniel-j"
    last_modified: 1998-01-01T00:00:00Z
  - id: "erickson-2011"
    resource: "../sources/erickson-2011.md"
    title: "Influence of Projection in Cluster Cosmology Studies"
    author: "human:brandon-m-s-erickson"
    last_modified: 2011-01-01T00:00:00Z
  - id: "hinshaw-2013"
    resource: "../sources/hinshaw-2013.md"
    title: "Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results"
    author: "human:hinshaw-g"
    last_modified: 2013-01-01T00:00:00Z
  - id: "jenkins-2001"
    resource: "../sources/jenkins-2001.md"
    title: "The mass function of dark matter haloes"
    author: "human:jenkins-a"
    last_modified: 2001-01-01T00:00:00Z
  - id: "lewis-2000"
    resource: "../sources/lewis-2000.md"
    title: "Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models"
    author: "human:lewis-antony"
    last_modified: 2000-01-01T00:00:00Z
  - id: "lewis-2002b"
    resource: "../sources/lewis-2002b.md"
    title: "Cosmological parameters from CMB and other data: A Monte Carlo approach"
    author: "human:lewis-antony"
    last_modified: 2002-01-01T00:00:00Z
  - id: "mccarthy-2011"
    resource: "../sources/mccarthy-2011.md"
    title: "Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters"
    author: "human:mccarthy-i-g"
    last_modified: 2011-01-01T00:00:00Z
  - id: "mcgee-2009"
    resource: "../sources/mcgee-2009.md"
    title: "The accretion of galaxies into groups and clusters"
    author: "human:mcgee-sean-l"
    last_modified: 2009-01-01T00:00:00Z
  - id: "springel-2005b"
    resource: "../sources/springel-2005b.md"
    title: "Simulations of the formation, evolution and clustering of galaxies and quasars"
    author: "human:springel-volker"
    last_modified: 2005-01-01T00:00:00Z
  - id: "van-daalen-2011"
    resource: "../sources/van-daalen-2011.md"
    title: "The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology"
    author: "human:van-daalen-marcel-p"
    last_modified: 2011-01-01T00:00:00Z
---

# CMBFAST

## Overview
CMBFAST is a numerical Boltzmann solver that uses a line-of-sight integration algorithm to compute cosmic microwave background (CMB) anisotropy spectra as well as linear matter transfer functions and power spectra.[^eisenstein-1998][^lewis-2000] Version 2.4.1 served as the codebase foundation and open/flat validation benchmark for a Fortran 90 1+3 covariant radiative-transfer code extended to closed Friedmann-Robertson-Walker (FRW) models, and CMBFAST is the predecessor Boltzmann code upon which [CAMB](../entities/camb.md) is based.[^lewis-2000][^lewis-2002b]

Across cosmological forecasting and simulation pipelines, CMBFAST (including versions 4.1 and 4.5.1) has been used to calibrate analytic CDM-plus-baryon transfer-function fitting formulae, compute linear transfer functions for [Cluster Cosmology](../concepts/cluster-cosmology.md) Fisher forecasts, and generate linear $\Lambda$CDM input matter power spectra and transfer functions (frequently at $z = 127$) for $N$-body and cosmological hydrodynamical simulations.[^eisenstein-1998][^duffy-2008][^cunha-2009a][^van-daalen-2011]

## Key Facts
- **Subtype:** code[^lewis-2000]
- **Domain:** Cosmology, CMB anisotropies, and linear matter perturbations[^eisenstein-1998][^lewis-2000]
- **Key Specifications:** Line-of-sight numerical Boltzmann code (cited across versions 2.4.1, 4.1, and 4.5.1) for CMB temperature/polarization spectra and linear matter transfer functions; version 2.4.1 operated in open and flat FRW geometries prior to closed-model extensions and directly preceded [CAMB](../entities/camb.md).[^lewis-2000][^lewis-2002b][^duffy-2008][^cunha-2009a]

## Relevance
CMBFAST anchors three major pillars of the studies in this wiki:

1. **Analytic Transfer Functions & Cosmological Forecasts:** Numerical Boltzmann integrations from CMBFAST provided the benchmark linear matter transfer functions $T(k)$ used to calibrate and validate analytic CDM-plus-baryon fitting formulae isolating [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) and Silk damping.[^eisenstein-1998] Later, version 4.5.1 supplied linear matter transfer functions under [WMAP](../entities/wmap.md) fiducial cosmologies for Fisher matrix forecasts of [Multiwavelength Calibration](../concepts/multiwavelength-calibration.md) between [DES](../entities/des.md) and [SPT-SZ](../entities/spt-sz.md) and of [Projection Effects](../concepts/projection-effects.md) in optical-IR cluster surveys.[^cunha-2009a][^erickson-2011]
2. **Initial Conditions for Cosmological Simulations:** CMBFAST computed the linear transfer functions and initial $\Lambda$CDM power spectra for the **Virgo Consortium** (`entities/virgo-consortium`, candidate) **Hubble Volume Simulations** (`entities/hubble-volume`, candidate) ($\Lambda$CDM-hub and $\Lambda$CDM-512), the $2160^3$-particle [Millennium Simulation](../entities/millennium.md) evolved with [GADGET-2](../entities/gadget-2.md), the WMAP5 *L025*/*L100*/*L400* dark-matter-only suite (version 4.1 at $z=127$), and the [OWLS](../entities/owls.md) hydrodynamical simulation suite evolved from $z=127$ with [GADGET-3](../entities/gadget-3.md).[^jenkins-2001][^springel-2005b][^duffy-2008][^mccarthy-2011][^van-daalen-2011]
3. **Boltzmann Solver Lineage:** CMBFAST's line-of-sight integration framework was extended to closed FRW scalar and tensor CMB polarization calculations and formed the basis for [CAMB](../entities/camb.md), alongside which it continued to be acknowledged in nine-year [WMAP](../entities/wmap.md) cosmological parameter analyses.[^lewis-2000][^lewis-2002b][^hinshaw-2013]

## Related
- [CAMB](../entities/camb.md) — Parallelized Fortran 90 Boltzmann solver based on CMBFAST and incorporating closed-FRW extensions.[^lewis-2000][^lewis-2002b]
- [Millennium Simulation](../entities/millennium.md) — $\Lambda$CDM $N$-body simulation whose $z = 127$ initial linear matter power spectrum was generated with CMBFAST.[^springel-2005b][^croton-2006][^mcgee-2009]
- [OWLS](../entities/owls.md) — Cosmological hydrodynamical simulation suite initialized at $z = 127$ using CMBFAST linear power spectra.[^mccarthy-2011][^van-daalen-2011]
- [GADGET-2](../entities/gadget-2.md) — TreePM $N$-body code used to evolve simulations initialized from CMBFAST transfer functions and power spectra.[^springel-2005b][^duffy-2008]
- [GADGET-3](../entities/gadget-3.md) — TreePM-SPH hydrodynamical code used to evolve the [OWLS](../entities/owls.md) runs initialized with CMBFAST.[^mccarthy-2011][^van-daalen-2011]
- [WMAP](../entities/wmap.md) — CMB mission supplying cosmological parameter sets for CMBFAST runs and acknowledging CMBFAST alongside [CAMB](../entities/camb.md).[^duffy-2008][^cunha-2009a][^hinshaw-2013]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Oscillatory features in the linear matter transfer function calibrated against CMBFAST.[^eisenstein-1998]
- [Halo Mass Function](../concepts/halo-mass-function.md) — Universal dark matter halo abundance measured in $\Lambda$CDM runs using CMBFAST linear transfer functions.[^jenkins-2001]
- [Concentration-Mass Relation](../concepts/concentration-mass-relation.md) — Halo concentration-mass-redshift relation measured in WMAP5 simulations initialized with CMBFAST v4.1.[^duffy-2008]
- [Baryonic Feedback](../concepts/baryonic-feedback.md) — AGN and supernova feedback physics studied in [OWLS](../entities/owls.md) simulations initialized from CMBFAST.[^mccarthy-2011][^van-daalen-2011]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Fisher forecasts of multiwavelength cross-calibration and projection bias using CMBFAST v4.5.1 transfer functions.[^cunha-2009a][^erickson-2011]

## Source History
- [hinshaw-2013](../sources/hinshaw-2013.md) — Acknowledges CMBFAST alongside [CAMB](../entities/camb.md) in the nine-year [WMAP](../entities/wmap.md) cosmological parameter analysis.[^hinshaw-2013]
- [erickson-2011](../sources/erickson-2011.md) — Uses CMBFAST v4.5.1 to compute linear matter transfer functions for Fisher forecasts of cluster line-of-sight projection biases.[^erickson-2011]
- [mccarthy-2011](../sources/mccarthy-2011.md) — Uses CMBFAST to compute the WMAP3 $\Lambda$CDM initial power spectrum for six [OWLS](../entities/owls.md) hydrodynamical simulations.[^mccarthy-2011]
- [van-daalen-2011](../sources/van-daalen-2011.md) — Uses CMBFAST v4.1 to generate the linear input matter power spectrum at $z = 127$ for the [OWLS](../entities/owls.md) simulation suite.[^van-daalen-2011]
- [cunha-2009a](../sources/cunha-2009a.md) — Uses CMBFAST v4.5.1 to compute linear matter transfer functions for WMAP1 and WMAP3 cosmologies in optical-SZ cross-calibration forecasts.[^cunha-2009a]
- [mcgee-2009](../sources/mcgee-2009.md) — Notes CMBFAST as the Boltzmann code that computed the initial power spectrum for the [Millennium Simulation](../entities/millennium.md).[^mcgee-2009]
- [duffy-2008](../sources/duffy-2008.md) — Uses CMBFAST v4.1 to generate the linear transfer function at $z = 127$ for WMAP5 *L025*, *L100*, and *L400* $N$-body simulations.[^duffy-2008]
- [croton-2006](../sources/croton-2006.md) — Uses CMBFAST to compute the linear $\Lambda$CDM power spectrum for the $z = 127$ initial conditions of the [Millennium Simulation](../entities/millennium.md).[^croton-2006]
- [springel-2005b](../sources/springel-2005b.md) — Uses CMBFAST to compute the input $\Lambda$CDM linear matter power spectrum for the [Millennium Simulation](../entities/millennium.md) initial conditions.[^springel-2005b]
- [lewis-2002b](../sources/lewis-2002b.md) — Identifies CMBFAST as the predecessor Boltzmann code upon which [CAMB](../entities/camb.md) is based.[^lewis-2002b]
- [jenkins-2001](../sources/jenkins-2001.md) — Uses CMBFAST to compute linear transfer functions for the $\Lambda$CDM-hub and $\Lambda$CDM-512 simulations assuming $h=0.7$ and $\Omega_{\rm baryon}h^2 = 0.0196$.[^jenkins-2001]
- [lewis-2000](../sources/lewis-2000.md) — Uses CMBFAST v2.4.1 as the codebase foundation and open/flat validation benchmark (alongside a pre-release closed-model version) when extending line-of-sight integration to closed FRW models.[^lewis-2000]
- [eisenstein-1998](../sources/eisenstein-1998.md) — Uses CMBFAST to compute exact linear matter transfer functions for calibrating and validating analytic CDM-plus-baryon fitting formulae.[^eisenstein-1998]

[^croton-2006]: The many lives of active galactic nuclei: cooling flows, black holes and the luminosities and colours of galaxies. human:croton-darren-j. 2006.
[^cunha-2009a]: Cross-calibration of cluster mass observables. human:cunha-carlos. 2009.
[^duffy-2008]: Dark matter halo concentrations in the Wilkinson Microwave Anisotropy Probe year 5 cosmology. human:duffy-alan-r. 2008.
[^eisenstein-1998]: Baryonic Features in the Matter Transfer Function. human:eisenstein-daniel-j. 1998.
[^erickson-2011]: Influence of Projection in Cluster Cosmology Studies. human:brandon-m-s-erickson. 2011.
[^hinshaw-2013]: Nine-year Wilkinson Microwave Anisotropy Probe (WMAP) Observations: Cosmological Parameter Results. human:hinshaw-g. 2013.
[^jenkins-2001]: The mass function of dark matter haloes. human:jenkins-a. 2001.
[^lewis-2000]: Efficient Computation of Cosmic Microwave Background Anisotropies in Closed Friedmann-Robertson-Walker Models. human:lewis-antony. 2000.
[^lewis-2002b]: Cosmological parameters from CMB and other data: A Monte Carlo approach. human:lewis-antony. 2002.
[^mccarthy-2011]: Gas expulsion by quasar-driven winds as a solution to the overcooling problem in galaxy groups and clusters. human:mccarthy-i-g. 2011.
[^mcgee-2009]: The accretion of galaxies into groups and clusters. human:mcgee-sean-l. 2009.
[^springel-2005b]: Simulations of the formation, evolution and clustering of galaxies and quasars. human:springel-volker. 2005.
[^van-daalen-2011]: The effects of galaxy formation on the matter power spectrum: a challenge for precision cosmology. human:van-daalen-marcel-p. 2011.
