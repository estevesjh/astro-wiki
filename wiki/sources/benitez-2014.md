---
type: Source
title: "J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey"
description: "Overview and scientific case for J-PAS, an 8500 deg^2 narrow-band imaging survey from Javalambre using 54 contiguous 145 A filters to achieve 0.003(1+z) photometric redshifts for radial BAO, galaxy clusters, weak lensing, and transients."
tags: ["cosmology", "photometric-redshifts", "baryon-acoustic-oscillations"]
aliases: ["2014arXiv1403.5237B", "1403.5237"]
bibcode: "2014arXiv1403.5237B"
arxiv: "1403.5237"
doi: "10.48550/arXiv.1403.5237"
year: 2014
first_author: "Benitez, N."
journal: "arXiv"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T18:56:31Z }
resource: "https://ui.adsabs.harvard.edu/abs/2014arXiv1403.5237B"
sources:
  - id: "raw"
    resource: "../../raw/2014arXiv1403.5237B"
    title: "J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey"
    author: "human:benitez"
    last_modified: "2014-01-01T00:00:00Z"
---

# Benitez (2014): J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey

## Summary

The Javalambre-Physics of the Accelerated Universe Astrophysical Survey (**J-PAS**) is a wide-field cosmological survey designed to observe $8500\,\mathrm{deg}^2$ of the Northern Sky from the Javalambre Observatory (OAJ) in Teruel, Spain, starting in late 2015.[^raw] Operated by a Spanish-Brazilian collaboration, J-PAS uses a dedicated $2.5\,\mathrm{m}$ telescope (**JST/T250**) equipped with **JPCam**, a $1.2\,\mathrm{Gpix}$ camera with a $4.7\,\mathrm{deg}^2$ field of view (FOV) and a mosaic of 14 e2v science CCDs.[^raw] By imaging the sky through $54$ contiguous narrow-band ($145\,\mathrm{\AA}$ width, spaced $100\,\mathrm{\AA}$ apart) filters, J-PAS acts as a wide-field "IFU" and "redshift machine" capable of measuring $0.003(1+z)$ precision photometric redshifts.[^raw]

This quasi-spectroscopic approach bridges traditional broad-band imaging ($\delta z/(1+z) \gtrsim 3\%$) and high-multiplex spectroscopy ($\delta z/(1+z) \sim 0.0005\text{--}0.001$).[^raw] Although narrow-band imaging requires $\sim 13.5$ times longer than spectroscopy to reach the same $S/N$ on a single object in the background-dominated limit, combining it with a $4.7\,\mathrm{deg}^2$ FOV yields an effective multiplexing of $N_I = 52{,}000$ galaxies per pointing, making J-PAS $\sim 4$ times faster in survey speed than a $1000$-fiber spectrograph and comparable to a $4000$-fiber spectrograph.[^raw] Furthermore, imaging avoids spectroscopic pre-selection biases, fiber aperture losses, and differential atmospheric refraction issues.[^raw]

The resulting dataset will sample an effective volume of $\sim 14\,\mathrm{Gpc}^3$ up to $z = 1.3$, enabling Stage IV radial Baryon Acoustic Oscillation (BAO) measurements using $9 \times 10^7$ Luminous Red Galaxies (LRGs) and Emission Line Galaxies (ELGs) plus several million QSOs.[^raw] Beyond BAO, J-PAS will detect and measure masses for $7 \times 10^5$ galaxy clusters and groups, leverage Javalambre's $\sim 0.7\arcsec$ median seeing for cosmological weak lensing, and conduct a self-contained transient survey yielding $\sim 4000$ SNe Ia and $\sim 900$ core-collapse SNe with $\sigma_z \sim 0.5\%$ without external spectroscopic follow-up.[^raw]

## Key Claims & Measurements

- **Survey footprint and redshift yield:** J-PAS will cover $8500\,\mathrm{deg}^2$ of the Northern Sky and measure $\delta z/(1+z) = 0.003$ photometric redshifts for $9 \times 10^7$ LRG and ELG galaxies plus several million QSOs (roughly $50\times$ larger than the largest contemporary spectroscopic survey), sampling an effective volume of $\sim 14\,\mathrm{Gpc}^3$ up to $z = 1.3$ (LRGs to $z < 1.1$, blue galaxies to $z < 1.35$, QSOs to $z < 3$).[^raw]
- **Galaxy cluster and lensing yield:** J-PAS will detect and measure masses for $7 \times 10^5$ galaxy clusters and groups, providing Dark Energy constraints rivaling BAO, and will utilize Javalambre's $\sim 0.7\arcsec$ seeing for sub-arcsecond cosmological lensing.[^raw]
- **Supernova yield:** Time-domain spectral observations will detect, classify, and measure $\sigma_z \sim 0.5\%$ redshifts for $\sim 4000$ SNe Ia and $\sim 900$ core-collapse SNe without external spectroscopy.[^raw]
- **Filter system and instrument specs:** The survey uses $54$ narrow-band filters of width $\Delta_\lambda = 145\,\mathrm{\AA}$ placed $100\,\mathrm{\AA}$ apart over $L = 9100 - 3600 = 5500\,\mathrm{\AA}$, paired with a $2.5\,\mathrm{m}$ telescope (**JST/T250**) and a $1.2\,\mathrm{Gpix}$, $4.7\,\mathrm{deg}^2$ FOV camera (**JPCam**) containing 14 e2v science CCDs ($9728 \times 9265$ pixels each, $8.4\,\mathrm{s}$ readout transfer time, operating at $-100^\circ\mathrm{C}$ to $-110^\circ\mathrm{C}$ and $10^{-6}\,\mathrm{Torr}$).[^raw]
- **Single-object vs. survey efficiency:** For fiducial parameters ($\eta_I = 0.7$, $\eta_S = 0.25$, $L = 5500\,\mathrm{\AA}$, $\Delta_\lambda = 145\,\mathrm{\AA}$), spectroscopy achieves $q_{SB}/q_{IB} \approx 3.7$ higher $S/N$ ($13.5\times$ shorter exposure) on a single object, and including readout noise ($\sigma_{\rm ron} \approx 6\,e^-$ conservative, $4\,e^-$ goal; $r_I \approx 0.5$) modifies this ratio by only $1.10\text{--}0.85$ for $R_S = 250\text{--}4000$.[^raw] However, at $n_g \approx 11{,}000\,\mathrm{gals\,deg}^{-2}$ over $4.7\,\mathrm{deg}^2$ ($N_I = 52{,}000$), J-PAS achieves $\sim 4\times$ the survey speed of a $1000$-fiber spectrograph.[^raw]

## Key Equations & Formalism

- **Spectroscopic signal-to-noise ratio** for total exposure time $t$ and $n_r$ readouts:
  $$q_S = \frac{\bar{F}L\eta_S t}{\sqrt{\bar{B}L\eta_S t + A_S n_r \sigma_{\rm ron}^2}}$$
  where $\bar{F}$ and $\bar{B}$ are the average source and background fluxes over wavelength range $L$, $\eta_S$ is the spectrograph throughput, $A_S \approx 2RD/p_s$ is the number of CCD pixels covered by the spectrum, and $\sigma_{\rm ron}$ is the readout noise.[^raw]
- **Narrow-band imaging signal-to-noise ratio** for $n_f$ filters of width $\Delta_\lambda$:
  $$q_I = \frac{\bar{F}\Delta_\lambda\eta_I t}{\sqrt{\bar{B}\Delta_\lambda\eta_I t + A_I n_r \sigma_{\rm ron}^2}}$$
  where $\eta_I$ is the average imaging throughput and $A_I = n_f \pi (D / 2p_s)^2$ is the total number of pixels across $n_f$ apertures of diameter $D$ and pixel scale $p_s$.[^raw]
- **Background-dominated $S/N$ ratio** comparing single-object spectroscopy to narrow-band imaging:
  $$\frac{q_{SB}}{q_{IB}} \approx \sqrt{\frac{L\eta_S}{\Delta_\lambda\eta_I}}$$
  which evaluates to $\approx 3.7$ for J-PAS fiducial values.[^raw]
- **Survey speed ratio** comparing wide-field narrow-band imaging to multi-object spectroscopy:
  $$\frac{v_I}{v_S} \approx 4\left(\frac{n_g}{11000\,\mathrm{gals\,deg}^{-2}}\right)\left(\frac{\mathrm{FOV}}{4.7\,\mathrm{deg}^2}\right)\left(\frac{1000}{N_s}\right)$$
  where $n_g$ is the target galaxy surface density, $\mathrm{FOV}$ is the camera field of view, and $N_s$ is the spectrograph multiplexing.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $R_\lambda$ | Imaging wavelength resolution ($\lambda/\Delta_\lambda$) | dimensionless |
| $R_z$ | Redshift resolution ($(1+z)/\delta_z$) | dimensionless |
| $F_\lambda$, $\bar{F}$ | Source SED flux and average flux over $L$ | flux units |
| $B_\lambda$, $\bar{B}$ | Background flux and average flux over $L$ | flux units |
| $\eta_I$, $\eta_S$ | Average throughput of imaging system and spectrograph | dimensionless |
| $\Delta_\lambda$ | Narrow-band filter width ($145\,\mathrm{\AA}$ fiducial) | $\mathrm{\AA}$ |
| $n_f$ | Number of narrow-band filters ($54$ for J-PAS) | dimensionless |
| $L$ | Total spectral wavelength range ($\lambda_{\max} - \lambda_{\min} = 5500\,\mathrm{\AA}$) | $\mathrm{\AA}$ |
| $q_I$, $q_S$ | Signal-to-noise ratio in time $t$ for imaging and spectroscopy | dimensionless |
| $\sigma_{\rm ron}$ | Detector readout noise ($6\,e^-$ conservative, $4\,e^-$ goal) | $e^-$ |
| $r_I$, $r_S$ | Ratio of total readout noise to background noise | dimensionless |
| $v_I$, $v_S$ | Survey speed ($N/t_q$) for imaging and spectroscopy | $\mathrm{objects\,s}^{-1}$ |
| $n_g$ | Surface density of target galaxies ($11{,}000\,\mathrm{deg}^{-2}$ fiducial) | $\mathrm{deg}^{-2}$ |
| $N_s$ | Spectrograph multiplexing ($1000$ fiducial) | dimensionless |

## Data, Mocks & Tools Used

- **J-PAS** (`entities/j-pas`, candidate) — $8500\,\mathrm{deg}^2$ Northern Sky narrow-band imaging survey from the Javalambre Observatory (OAJ).[^raw]
- **JST/T250** (`entities/jst-t250`, candidate) — Dedicated $2.5\,\mathrm{m}$ wide-field telescope at OAJ.[^raw]
- **JPCam** (`entities/jpcam`, candidate) — $1.2\,\mathrm{Gpix}$, $4.7\,\mathrm{deg}^2$ FOV cryogenic camera with 14 e2v science CCDs, 4 guide CCDs, and 4 pairs of wavefront sensors.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Benchmark wide-field spectroscopic and imaging survey referenced for comparison.[^raw]
- [Pan-STARRS](../entities/pan-starrs.md) — Contemporary wide-field broad-band imaging survey.[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Contemporary wide-field broad-band Dark Energy imaging survey.[^raw]
- [BOSS](../entities/boss.md) — Benchmark $N_s \sim 1000$ multiplexing spectroscopic BAO survey.[^raw]
- [Vera C. Rubin Observatory / LSST](../entities/rubin-lsst.md) — Future large extragalactic survey planned for the next decade.[^raw]
- [Euclid Mission](../entities/euclid.md) — Future space-based cosmological lensing and BAO survey.[^raw]
- [Dark Energy Spectroscopic Instrument (DESI)](../entities/desi.md) — Future high-multiplexing spectroscopic survey.[^raw]
- [COMBO-17](../entities/combo-17.md) — Earlier medium-band imaging survey demonstrating $\sim 0.8\%$ photo-$z$ precision.[^raw]
- **ALHAMBRA** (`entities/alhambra`, candidate) — Earlier medium-band survey demonstrating $\sim 0.6\text{--}0.8\%$ photo-$z$ precision.[^raw]
- [COSMOS](../entities/cosmos.md) — Deep field survey with medium-band imaging.[^raw]
- **PAU Survey** (`entities/pau-survey`, candidate) — Sister $100\text{--}200\,\mathrm{deg}^2$ narrow-band survey on the William Herschel Telescope following the 2009 PAU split.[^raw]

## Concepts Covered

- [Photometric Redshifts](../concepts/photometric-redshifts.md) — Core survey capability achieving $\delta z/(1+z) = 0.003$ via $54$ contiguous $145\,\mathrm{\AA}$ narrow-band filters.[^raw]
- [Baryon Acoustic Oscillations (BAO)](../concepts/baryon-acoustic-oscillations.md) — Primary Stage IV cosmological probe using radial and angular BAO in LRGs, ELGs, and QSOs.[^raw]
- [Dark Energy](../concepts/dark-energy.md) — Main scientific driver constrained via BAO, galaxy clusters, weak lensing, and SNe Ia.[^raw]
- [Cluster Cosmology](../concepts/cluster-cosmology.md) — Detection and mass measurement of $7 \times 10^5$ galaxy clusters and groups.[^raw]
- [Cosmic Shear](../concepts/cosmic-shear.md) — Sub-arcsecond cosmological weak lensing enabled by $0.7\arcsec$ seeing and $0.003(1+z)$ photo-$z$ precision.[^raw]
- [PSF and Sensor Effects](../concepts/psf-and-sensor-effects.md) — Detector readout noise ($\sigma_{\rm ron} = 4\text{--}6\,e^-$), JPCam focal-plane mosaic, and baffling design.[^raw]

## Limitations & Caveats

- Single-object $S/N$ efficiency in narrow-band imaging is $\sim 3.7\times$ lower ($13.5\times$ longer exposure) than spectroscopy in the background-dominated limit, making the technique competitive only when paired with a multi-degree FOV.[^raw]
- The $S/N$ and survey-speed comparison assumes uniform average filter/background properties ($\bar{F}\eta_I \approx \sum F_i\eta_i / n_f$), neglects fiber aperture losses (which would further favor imaging by $\sim 2\times$), and adopts a conservative $\sigma_{\rm ron} = 6\,e^-$ rather than the $4\,e^-$ camera goal.[^raw]
- At the time of writing (2014), JPCam commissioning and acceptance were still planned for mid-2015 with survey start in late 2015, so all yields and performance figures are survey forecasts.[^raw]

## Key Figures

- `JST250_telescope.jpg`, `JST250_building.jpg` — JST/T250 $2.5\,\mathrm{m}$ telescope and observatory building (present in raw directory; captions in truncated middle sections).[^raw]
- `JAST80_telescope.jpg`, `JAST80_building.jpg` — JAST/T80 auxiliary telescope and building at OAJ (present in raw directory).[^raw]
- `BD292091.pdf`, `DLA_fig.pdf`, `El_W_6563_BMX2.pdf`, `JC102_challenge_new.pdf`, `JC107_challenge_new.pdf`, `LAB_FIGURE.pdf`, `LBGs_Fig1.pdf`, `LBGs_Fig3.pdf`, `LBGs_Fig4.pdf`, `LBGs_Fig5.pdf`, `M32_JPAS_new.pdf` — Additional science and instrument figures present in the raw directory (captions in truncated middle sections).[^raw]

[^raw]: Benitez, N. (2014). "J-PAS: The Javalambre-Physics of the Accelerated Universe Astrophysical Survey." 2014arXiv1403.5237B.
