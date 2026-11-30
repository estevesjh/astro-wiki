---
type: Source
title: "Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei"
description: "Compares nuclear and outer HST/ACS optical colours and integrated UV-optical colours of z ~ 1 X-ray-selected AGN host galaxies in AEGIS against a mass- and redshift-matched control sample to quantify AGN light contamination and its correlation with X-ray obscuration."
tags: ["agn", "galaxy-evolution", "x-ray-astronomy"]
aliases: ["2010MNRAS.408..139P", "1006.3571"]
bibcode: "2010MNRAS.408..139P"
arxiv: "1006.3571"
doi: "10.48550/arXiv.1006.3571"
year: 2010
first_author: "Pierce, C. M."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:53:59Z }
resource: "https://ui.adsabs.harvard.edu/abs/2010MNRAS.408..139P"
sources:
  - id: "raw"
    resource: "../../raw/2010MNRAS.408..139P"
    title: "Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei"
    author: "human:pierce"
    last_modified: "2010-01-01T00:00:00Z"
---

# Pierce (2010): Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei

## Summary
This paper investigates the extent to which optical and UV-optical colours of $z \sim 1$ X-ray-selected active galactic nuclei (AGN) host galaxies are biased by blue continuum emission from the AGN accretion disc.[^raw] Using high-resolution [HST](../entities/hst.md)/ACS $V$- and $I$-band imaging in the Extended Groth Strip (EGS) from **AEGIS** (`entities/aegis`, candidate), the authors measure K-corrected rest-frame $(U-B)$ colours separately in a central nuclear aperture ($r < 0.15\ {\rm arcsec}$) and an outer annulus ($0.2 < r < 1.5\ {\rm arcsec}$) for 56 X-ray-selected AGNs at $0.2 < z < 1.2$, comparing them against a control sample of galaxies matched in redshift and stellar mass and against integrated rest-frame $\mathrm{NUV}-R$ colours.[^raw]

The authors find that AGN host galaxies typically exhibit nuclear colours that are *bluer* than their outer colours, whereas control galaxies generally exhibit *redder* nuclei.[^raw] Outer optical colours and integrated $\mathrm{NUV}-R$ colours of AGN hosts broadly agree with those of the matched control galaxies, demonstrating that integrated colours remain reliable indicators of the host stellar population except in rare cases ($<10$ per cent) where the AGN is very X-ray luminous, unobscured, and/or visible as an optical point source.[^raw]

Furthermore, X-ray obscuration (measured via the hardness ratio $\mathrm{HR}$) anti-correlates with blue host colour: AGNs in blue-cloud hosts experience less X-ray obscuration, while AGNs in red-sequence hosts are more X-ray obscured—the opposite of naive expectations from interstellar medium content and feedback-driven gas blowout scenarios.[^raw] Red AGN hosts are also slightly bluer than red-sequence control galaxies, pointing to somewhat younger stellar populations, and the authors conclude that multiple AGN fuelling mechanisms (including radiative instabilities in hot gas alongside minor/major mergers) are needed to explain the observed host properties.[^raw]

## Key Claims & Measurements
- X-ray-selected AGNs constitute $8.7^{+4}_{-3}$ per cent of red-sequence control galaxies, $9.8 \pm 3$ per cent of blue-cloud control galaxies, and $14.7^{+4}_{-3}$ per cent of green-valley control galaxies in the redshift- and stellar-mass-matched samples.[^raw]
- Nuclear $(U-B)_{\rm nuc}$ colours of AGN hosts are generally bluer than their outer $(U-B)_{\rm out}$ colours ($\Delta(U-B) < 0$), whereas control galaxies exhibit redder nuclei.[^raw]
- Integrated optical and UV-optical ($\mathrm{NUV}-R$) colours are not strongly biased by AGN light except in $<10$ per cent of cases where the AGN is very luminous ($L_{\rm 2-10\ keV} > 2 \times 10^{43}\ {\rm erg\ s^{-1}}$), unobscured, and/or exhibits a visible central point source.[^raw]
- Point-source visibility in *HST*/ACS images correlates strongly with low X-ray hardness ratios ($\mathrm{HR} < -0.25$) and large negative colour gradients, indicating that optical and X-ray obscuration arise from the same region or from regions with tightly correlated column densities.[^raw]
- AGNs in the reddest host galaxies tend to be X-ray luminous and obscured, whereas AGNs in the bluest host galaxies span a wide range of X-ray luminosities and obscuration levels.[^raw]
- Red AGN host galaxies are slightly bluer in their outer/integrated colours than red-sequence control galaxies, implying younger stellar populations.[^raw]
- The full sample comprises 56 X-ray-selected AGNs ($0.2 < z < 1.2$, including 8 with $L_{\rm 2-10\ keV} > 10^{44}\ {\rm erg\ s^{-1}}$ and no spectroscopically identified broad-line QSOs), of which 54 have SED-fitted stellar masses and 51 have measurable rest-frame $\mathrm{NUV}-R$ colours.[^raw]

## Key Equations & Formalism
- X-ray hardness ratio used to quantify soft X-ray attenuation:
  $$\mathrm{HR} \equiv \frac{H - S}{H + S}$$
  where $H$ is the $2\text{--}7\ {\rm keV}$ hard-band X-ray counts and $S$ is the $0.5\text{--}2\ {\rm keV}$ soft-band counts; at $z = 0$, $\mathrm{HR} > -0.25$ ($< -0.25$) indicates high (low) attenuation.[^raw]
- Adopted flat $\Lambda$CDM cosmology:
  $$\{h,\ \Omega_{\Lambda},\ \Omega_{M}\} = \{0.7,\ 0.7,\ 1 - \Omega_{\Lambda}\}$$
  with all magnitudes in the AB system unless otherwise noted.[^raw]
- On-axis [Chandra](../entities/chandra.md) hard-band ($2\text{--}7\ {\rm keV}$) flux limit at $z = 1$:
  $$f = 3.8 \times 10^{-16}\ {\rm erg\ cm^{-2}\ s^{-1}} \implies L_{\rm 2-10\ keV} = 2.4 \times 10^{42}\ {\rm erg\ s^{-1}}$$
  making the sample complete to $L_{\rm 2-10\ keV} = 10^{42}\ {\rm erg\ s^{-1}}$ at $z < 0.7$ while potentially missing $L_{\rm 2-10\ keV} < 4 \times 10^{42}\ {\rm erg\ s^{-1}}$ at $z = 1.2$.[^raw]
- Compton-thick column density threshold for heavily obscured AGNs missed by soft/moderate X-ray selection:
  $$N_{H} > 10^{24}\ {\rm cm^{-2}}$$
  where X-rays are absorbed by intervening gas and dust and re-emitted in the infrared.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $z$ | Spectroscopic redshift | dimensionless ($0.2 < z < 1.2$) |
| $V, I$ | *HST*/ACS F606W and F814W apparent magnitudes | AB mag |
| $(U-B)_{\rm nuc}$ | K-corrected rest-frame $U-B$ colour within $r < 0.15\ {\rm arcsec}$ | AB mag |
| $(U-B)_{\rm out}$ | K-corrected rest-frame $U-B$ colour in $0.2 < r < 1.5\ {\rm arcsec}$ annulus | AB mag |
| $\Delta(U-B)$ | Nuclear-minus-outer optical colour gradient | AB mag ($\Delta(U-B) < 0$ is bluer nucleus) |
| $\mathrm{NUV}-R$ | Integrated rest-frame UV-optical colour | AB mag |
| $\mathrm{HR}$ | X-ray hardness ratio $(H-S)/(H+S)$ | dimensionless |
| $H, S$ | *Chandra* hard ($2\text{--}7\ {\rm keV}$) and soft ($0.5\text{--}2\ {\rm keV}$) counts | counts |
| $L_{\rm 2-10\ keV}$ | Rest-frame $2\text{--}10\ {\rm keV}$ X-ray luminosity | $\mathrm{erg\ s^{-1}}$ |
| $N_{H}$ | Neutral hydrogen obscuring column density | $\mathrm{cm^{-2}}$ |
| $M_*$ | Host galaxy stellar mass | $M_\odot$ |

## Data, Mocks & Tools Used
- [HST](../entities/hst.md) — ACS F606W ($V$) and F814W ($I$) imaging over $0.197\ {\rm deg}^2$ of the EGS ($\mathrm{FWHM} \sim 0.1\ {\rm arcsec}$; $5\sigma$ point-source limits $V = 28.14\ {\rm mag}$, $I = 27.52\ {\rm mag}$) used for nuclear/outer aperture photometry and visual point-source classification.[^raw]
- [Chandra](../entities/chandra.md) — ACIS $200\ {\rm ks}$/pointing X-ray observations over $0.67\ {\rm deg}^2$ (AEGIS-X catalog of 1325 sources at $\ge 5\sigma$) used to select AGNs and measure $L_{\rm 2-10\ keV}$ and $\mathrm{HR}$.[^raw]
- [DEEP2](../entities/deep2.md) — Optical spectroscopic survey providing $\sim 3700$ high-quality ($\ge 95$ per cent confidence) redshifts in the *HST*/ACS EGS region.[^raw]
- **MMT Observatory AGN Survey** (`entities/mmt`, candidate) — Optical spectroscopy providing 82 high-quality redshifts for X-ray-selected AGN hosts (80 overlapping with DEEP2).[^raw]
- [GALEX](../entities/galex.md) — UV imaging incorporated into AEGIS multiwavelength SEDs and $\mathrm{NUV}-R$ comparisons.[^raw]
- [Subaru](../entities/subaru.md), [Spitzer](../entities/spitzer.md), and [SDSS](../entities/sdss.md) — Multiwavelength AEGIS ancillary imaging and low-$z$ comparison context.[^raw]

## Entities Mentioned
- **AEGIS** (`entities/aegis`, candidate) — All-wavelength Extended Groth Strip International Survey providing the multiwavelength dataset.
- [HST](../entities/hst.md) — Space telescope providing high-resolution $V$ and $I$ optical imaging.
- [Chandra](../entities/chandra.md) — X-ray observatory providing AEGIS-X detections, luminosities, and hardness ratios.
- [DEEP2](../entities/deep2.md) — Spectroscopic redshift survey in the EGS.
- [GALEX](../entities/galex.md) — UV space telescope used for $\mathrm{NUV}-R$ host galaxy studies.
- [SDSS](../entities/sdss.md) — Optical survey used in prior low-redshift AGN host colour comparisons.
- [Subaru](../entities/subaru.md) — Ground-based optical telescope contributing to AEGIS imaging.
- [Spitzer](../entities/spitzer.md) — Infrared space telescope contributing to AEGIS multiwavelength coverage.

## Concepts Covered
- [Galaxy Quenching](../concepts/galaxy-quenching.md) — Tests whether AGN feedback shuts down star formation and drives host galaxies across the colour-magnitude diagram.
- **Galaxy Colour Gradients** (`concepts/galaxy-colour-gradients`, candidate) — Compares nuclear ($r < 0.15\ {\rm arcsec}$) and outer ($0.2 < r < 1.5\ {\rm arcsec}$) rest-frame $(U-B)$ colours to isolate central AGN light.
- **X-Ray Obscuration** (`concepts/x-ray-obscuration`, candidate) — Uses hardness ratios $\mathrm{HR}$ to probe line-of-sight attenuation and its correlation with optical point-source visibility and host colour.
- [AGN Feedback](../concepts/agn-feedback.md) — Evaluates merger-driven blowout, hot-gas radiative instability, and low-luminosity heating models against observed host colours and obscuration.
- **Green Valley** (`concepts/green-valley`, candidate) — Examines the transitional UV-optical colour population, which hosts the highest X-ray AGN fraction ($14.7^{+4}_{-3}$ per cent).

## Limitations & Caveats
- The AEGIS-X survey is complete to $L_{\rm 2-10\ keV} = 10^{42}\ {\rm erg\ s^{-1}}$ only at $z < 0.7$ and may miss lower-luminosity AGNs ($L_{\rm 2-10\ keV} < 4 \times 10^{42}\ {\rm erg\ s^{-1}}$) at $z = 1.2$.[^raw]
- X-ray selection misses heavily obscured Compton-thick AGNs ($N_{H} > 10^{24}\ {\rm cm^{-2}}$), though stacking and radio/mid-IR comparisons suggest the missing population has similar host colour distributions.[^raw]
- Requiring reliable DEEP2/MMT spectroscopic redshifts selects against blue, point-like broad-line QSOs, so no spectroscopically identified QSOs are present in the sample.[^raw]
- Fixed angular apertures ($0.15\ {\rm arcsec}$ and $0.2\text{--}1.5\ {\rm arcsec}$) probe slightly different physical radii across $0.2 < z < 1.2$, although redshift evolution of the colour gradients is found to be minimal.[^raw]
- Five AGN hosts are excluded from the $\mathrm{NUV}-R$ analysis because their spectra prevent reliable UV-optical colour determination, though their X-ray properties show no distinct bias.[^raw]

## Key Figures
- `spectra.eps` — Comparison of QSO and Sb galaxy spectral templates from Kinney et al. (1996) with NUV, $U$, $B$, and $r$ bandpasses overlaid, illustrating why AGN light appears much bluer than normal stellar populations.[^raw]
- `lx_zspec.eps` — Hard X-ray luminosity $L_{\rm 2-10\ keV}$ versus spectroscopic redshift $z$ for the AGN sample.[^raw]
- `mstar_z.eps` — Host galaxy stellar mass $M_*$ versus redshift $z$ for the AGN and control samples.[^raw]
- `ub_mb_hr.eps`, `ub_mb_hr_all.eps` — Rest-frame $(U-B)$ colour-magnitude diagrams coded by X-ray hardness ratio.[^raw]
- `nuvr_mr_hr.eps` — Integrated rest-frame $\mathrm{NUV}-R$ versus $M_R$ colour-magnitude diagram coded by X-ray hardness ratio.[^raw]
- `ub_mstar.eps`, `ub_mstar_all.eps` — Rest-frame $(U-B)$ colour versus stellar mass $M_*$.[^raw]
- `hist_ub_nuc_bw.eps`, `hist_ub_out_bw.eps` — Distributions of nuclear $(U-B)_{\rm nuc}$ and outer $(U-B)_{\rm out}$ colours for AGN hosts and control galaxies.[^raw]
- `delta_ub_mb_all.eps` — Nuclear-minus-outer colour gradient $\Delta(U-B)$ versus absolute magnitude $M_B$ across AGN subsamples.[^raw]
- `ub_out_ub_hr.eps`, `ub_out_ub_nuc_hr.eps` — Comparisons of outer $(U-B)_{\rm out}$ against integrated $(U-B)$ and nuclear $(U-B)_{\rm nuc}$ coded by hardness ratio.[^raw]
- `ub_out_nuvr_hr.eps`, `ub_nuc_nuvr_hr.eps` — Comparisons of outer $(U-B)_{\rm out}$ and nuclear $(U-B)_{\rm nuc}$ against integrated $\mathrm{NUV}-R$ coded by hardness ratio and X-ray luminosity.[^raw]

[^raw]: Pierce, C. M. (2010). "Host galaxy colour gradients and accretion disc obscuration in AEGIS z ~ 1 X-ray-selected active galactic nuclei." 2010MNRAS.408..139P.
