---
type: Source
title: "Filaments, Bubbles, and Weak Shocks in the Gaseous Atmosphere of M87"
description: "Deep 500 ks Chandra ACIS-I and Spitzer IRAC observations of M87 reveal resolved ~300 pc soft X-ray filaments from rising buoyant bubbles and the first joint density and temperature jump detection of an AGN-driven weak shock (M ~ 1.2) at 13 kpc."
tags: ["galaxy-clusters", "agn-feedback", "x-ray-astronomy"]
aliases: ["2007ApJ...665.1057F", "astro-ph/0604583"]
bibcode: "2007ApJ...665.1057F"
arxiv: "astro-ph/0604583"
doi: "10.1086/519480"
year: 2007
first_author: "Forman, W."
journal: "ApJ"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:52:06Z }
resource: "https://ui.adsabs.harvard.edu/abs/2007ApJ...665.1057F"
sources:
  - id: "raw"
    resource: "../../raw/2007ApJ...665.1057F"
    title: "Filaments, Bubbles, and Weak Shocks in the Gaseous Atmosphere of M87"
    author: "human:forman"
    last_modified: "2007-01-01T00:00:00Z"
---

# Forman (2007): Filaments, Bubbles, and Weak Shocks in the Gaseous Atmosphere of M87

## Summary

This paper presents first results from a deep 500 ksec [Chandra X-ray Observatory](../entities/chandra.md) ACIS-I observation of M87 (NGC 4486), the central dominant galaxy of the Virgo cluster, complemented by [Spitzer Space Telescope](../entities/spitzer.md) IRAC imaging at $4.5\,\mu\mathrm{m}$.[^raw] By dividing the X-ray emission into three physically diagnostic energy bands—soft thermal emission ($0.5\text{--}1.0\text{ keV}$), a temperature-insensitive density proxy ($1.2\text{--}2.5\text{ keV}$), and a pressure-squared proxy ($3.5\text{--}7.5\text{ keV}$)—the authors map the interplay between the central $3.2 \times 10^9\,M_\odot$ supermassive black hole (SMBH) and its $\sim 2\text{--}2.5\text{ keV}$ gaseous atmosphere.[^raw]

In the soft band ($0.5\text{--}1.0\text{ keV}$), the eastern and southwestern X-ray and radio arms resolve into a web of fine filamentary structures with widths of $\sim 300\text{ pc}$.[^raw] The eastern arm morphology is interpreted as a series of plasma-filled, rising buoyant bubbles at different evolutionary stages separated in age by $\sim 6 \times 10^6\text{ yr}$, potentially shaped by magnetic filamentation.[^raw] In the hard band ($3.5\text{--}7.5\text{ keV}$), the authors detect a nearly circular ring of enhanced pressure at a radius of $\sim 2.8'$ ($\sim 13\text{ kpc}$), providing an unambiguous signature of a weak shock driven by an earlier SMBH outburst.[^raw]

## Key Claims & Measurements

- **13 kpc weak shock:** The $3.5\text{--}7.5\text{ keV}$ pressure map reveals a nearly circular shock ring with outer radius $2.5'\text{--}2.85'$ ($11.6\text{--}13.3\text{ kpc}$; $\sim 2.8'$ or $13\text{ kpc}$).[^raw]
- **Consistent shock Mach number from density and temperature:** At the 13 kpc shock, the deprojected gas density jump is $\rho_{\mathrm{shock}}/\rho_0 \approx 1.33 \pm 0.02$ ($M \approx 1.22$) and the temperature rises from $\sim 2.0\text{ keV}$ to $\sim 2.4\text{ keV}$ ($T_{\mathrm{shock}}/T_0 \approx 1.18 \pm 0.03$, $M \approx 1.2$ for $\gamma = 5/3$), marking the first joint detection of density and temperature jumps in a classical shock around a SMBH.[^raw]
- **Shock kinematics and outburst age:** For a $2\text{ keV}$ thermal gas, $M \sim 1.2$ corresponds to a shock velocity of $v_{\mathrm{shock}} = 880\text{ km s}^{-1}$, implying an outburst age of $t_{\mathrm{outburst}} \lesssim R_{\mathrm{shock}}/v_{\mathrm{shock}} = 14\text{ Myr}$.[^raw]
- **Resolved soft X-ray filaments and buoyant bubbles:** Soft ($0.5\text{--}1.0\text{ keV}$) filaments in the eastern and southwestern arms are spatially resolved with widths of $\sim 300\text{ pc}$, with the eastern arm traced by a sequence of buoyant bubbles differing in age by $\sim 6 \times 10^6\text{ yr}$.[^raw]
- **Inner AGN "piston" and secondary pressure ring:** An egg-shaped over-pressurized thermal gas region at radius $\sim 0.6'$ surrounds the relativistic radio cocoon ("piston") and is encircled by a cool soft-X-ray rim, while a second weaker pressure ring appears at radius $\sim 1'$.[^raw]
- **Outer X-ray cavity:** A large X-ray cavity at radius $4.8'\text{--}6.2'$ (azimuth $\theta = 145^\circ$, J2000 $12^{\mathrm{h}}31^{\mathrm{m}}07.0^{\mathrm{s}}, +12^\circ 27'0.0''$) coincident with 90 cm radio emission requires a minimum inflation energy of $\sim 10^{57}\text{ erg}$ and has a buoyant rise time of $\sim 7 \times 10^7\text{ yr}$.[^raw]
- **Point sources and counterjet knots:** The deep exposure detects $\sim 500$ point sources (mostly low-mass X-ray binaries and $\sim 100$ background AGNs), and Spitzer $4.5\,\mu\mathrm{m}$ IRAC imaging matches 6 cm radio counterjet structures with synchrotron spectral indices $\alpha \in [0.7, 0.9]$.[^raw]

## Key Equations & Formalism

- **Line-of-sight count rate and $1.2\text{--}2.5\text{ keV}$ density proxy:** Because the convolved volume emissivity $\epsilon(T)$ in the $1.2\text{--}2.5\text{ keV}$ band is nearly independent of temperature above $\sim 0.75\text{--}1\text{ keV}$, the observed count rate $C$ traces the squared electron density integrated along the line of sight $l$:
  $$C \propto \int n_e^2 \epsilon(T)\, dl$$
  where $n_e$ is the electron density and $\epsilon(T)$ is the gas volume emissivity convolved with the Chandra response.[^raw]

- **Hard-band ($3.5\text{--}7.5\text{ keV}$) pressure proxy:** Substituting the ideal gas law ($p \propto n_e T$) into the count-rate integral eliminates $n_e$:
  $$C \propto \int p^2 \frac{\epsilon(T)}{T^2}\, dl$$
  where $\epsilon(T)/T^2$ varies only weakly with $T$ across $1\text{--}3\text{ keV}$ in the $3.5\text{--}7.5\text{ keV}$ band, making hard-band surface brightness a direct map of $\int p^2\, dl$.[^raw]

- **Outburst age upper limit:**
  $$t_{\mathrm{outburst}} \lesssim \frac{R_{\mathrm{shock}}}{v_{\mathrm{shock}}}$$
  yielding $t_{\mathrm{outburst}} \lesssim 14\text{ Myr}$ for $R_{\mathrm{shock}} \approx 13\text{ kpc}$ and $v_{\mathrm{shock}} = 880\text{ km s}^{-1}$.[^raw]

- **IRAC/radio knot synchrotron spectrum:**
  $$f_\nu \propto \nu^{-\alpha}$$
  with $\alpha$ between $0.7$ and $0.9$ for counterjet knots.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $C$ | Band-integrated X-ray count rate | $\mathrm{counts\ s^{-1}}$ |
| $n_e$ | Thermal electron number density | $\mathrm{cm^{-3}}$ |
| $\epsilon(T)$ | Convolved optically thin plasma volume emissivity | $\mathrm{counts\ cm^3\ s^{-1}}$ |
| $l$ | Path length along the line of sight | $\mathrm{kpc}$ or $\mathrm{cm}$ |
| $p$ | Thermal gas pressure ($p \propto n_e T$) | $\mathrm{dyn\ cm^{-2}}$ |
| $T$ | Gas temperature | $\mathrm{keV}$ |
| $M$ | Shock Mach number | dimensionless |
| $v_{\mathrm{shock}}$ | Shock propagation velocity | $\mathrm{km\ s^{-1}}$ |
| $R_{\mathrm{shock}}$ | Outer radius of the weak shock | $\mathrm{arcmin}$ or $\mathrm{kpc}$ |
| $\rho_{\mathrm{shock}}/\rho_0$ | Post-shock to pre-shock gas density jump | dimensionless |
| $T_{\mathrm{shock}}/T_0$ | Post-shock to pre-shock gas temperature jump | dimensionless |
| $\gamma$ | Adiabatic index of the thermal gas ($\gamma = 5/3$) | dimensionless |
| $\alpha$ | Synchrotron spectral index ($f_\nu \propto \nu^{-\alpha}$) | dimensionless |

## Data, Mocks & Tools Used

- [Chandra X-ray Observatory](../entities/chandra.md) — 500 ksec ACIS-I Very Faint mode observations (OBSIDS 5826, 5827, 5828, 6186, 7210, 7211, 7212; $\sim 525\text{ ksec}$ typical effective exposure) and reprocessed ACIS-S Faint mode observations (OBSIDS 3717, 2707).[^raw]
- [Spitzer Space Telescope](../entities/spitzer.md) — IRAC $4.5\,\mu\mathrm{m}$ imaging (Program ID 3228; datasets `#0012673792` and `#0010483200`) mosaiced with **MOPEX** (`entities/mopex`, candidate) at $0.86''$ subpixel scale.[^raw]

## Entities Mentioned

- [Chandra X-ray Observatory](../entities/chandra.md) — Primary X-ray observatory providing the 500 ksec ACIS-I and archival ACIS-S imaging and spectral data.
- [Spitzer Space Telescope](../entities/spitzer.md) — Infrared observatory providing IRAC $4.5\,\mu\mathrm{m}$ counterjet and jet synchrotron imaging.
- [XMM-Newton](../entities/xmm-newton.md) — Referenced for earlier X-ray spectroscopy and cooling-flow constraints on M87 and cluster cores.

## Concepts Covered

- [Baryonic Feedback](../concepts/baryonic-feedback.md) — Mechanical heating of cooling-flow cluster atmospheres via AGN-driven weak shocks and buoyant bubbles.
- [Brightest Cluster Galaxies](../concepts/brightest-cluster-galaxy.md) — M87 (NGC 4486) as the dominant central galaxy of the Virgo cluster hosting a $3.2 \times 10^9\,M_\odot$ SMBH.
- **AGN-Driven Weak Shocks** (`concepts/agn-weak-shocks`, candidate) — Classical $M \approx 1.2$ shock detected via joint density and temperature jumps in the $3.5\text{--}7.5\text{ keV}$ pressure proxy.
- **Buoyant Bubbles** (`concepts/buoyant-bubbles`, candidate) — Rising relativistic plasma cavities and soft X-ray filamentary rims in the eastern and southwestern arms.

## Limitations & Caveats

- **Projection and asphericity:** Line-of-sight projection reduces the apparent shock temperature peak, while any rarefaction region behind the shock can increase it; azimuthal temperature variations (with the northern sector hotter) reflect departures from spherical symmetry.[^raw]
- **Abundance gradient sensitivity:** Heavy-element abundance variations from $0\%$ to $100\%$ solar across $1\text{--}3\text{ keV}$ alter derived temperatures by at most $\pm 0.1\text{ keV}$ and gas densities across $2'\text{--}3'$ by less than $5\%$, though detailed spectral fits confirm these systematic effects are modest.[^raw]
- **Complex inner core ($r < 1'$):** Temperatures are not computed inside $r < 1'$ because of the complex multi-phase structures around the jet, cocoon, and cool rim.[^raw]
- **Unresolved substructure and magnetic fields:** While Chandra resolves $\sim 300\text{ pc}$ soft filaments, finer unresolved structures likely exist, and the role of magnetic fields in maintaining filament topology requires further modeling.[^raw]

## Key Figures

- `f1.eps` — Chandra ACIS-I plasma emissivity vs. temperature curves for the $0.5\text{--}1.0\text{ keV}$, $1.2\text{--}2.5\text{ keV}$, and $3.5\text{--}7.5\text{ keV}$ bands (assuming $0.75$ solar abundance).[^raw]
- `f2a.jpg.eps`, `f2b.jpg.eps` — Merged $0.5\text{--}1.0\text{ keV}$ ACIS-I images at two spatial scales showing the eastern and southwestern arms, intertwined filaments, and rising bubbles.[^raw]
- `f3a.jpg.eps`, `f3b.jpg.eps` — Central $0.5\text{--}1.0\text{ keV}$ view outlining a series of four rising bubbles (left) and the southwestern arm projection regions with a comparison point source (right).[^raw]
- `f4a.eps`, `f4b.eps`, `f4c.eps`, `f4d.eps` — $0.5\text{--}1.0\text{ keV}$ surface-brightness projections across regions R1–R3 of the southwestern arm and across the outer eastern-arm bubble boundary compared to a scaled point-source profile.[^raw]
- `f5.jpg.eps`, `f6.jpg.eps`, `f7.jpg.eps`, `f8a.jpg.eps`, `f8b.jpg.eps`, `f10.eps` — Additional figures present in the raw archive (captions located in the truncated middle section of the source text).[^raw]

[^raw]: Forman, W. (2007). "Filaments, Bubbles, and Weak Shocks in the Gaseous Atmosphere of M87." 2007ApJ...665.1057F.
