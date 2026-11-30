---
type: Source
title: "Improving galaxy morphologies for SDSS with Deep Learning"
description: "Convolutional neural networks trained on robust Galaxy Zoo 2 and Nair et al. (2010) visual classifications produce a morphological catalog of 670,722 SDSS DR7 galaxies with T-Types, E/S0 separation, and GZ2-style probabilities."
tags: ["galaxies", "galaxy-morphology", "deep-learning"]
aliases: ["2018MNRAS.476.3661D", "1711.05744"]
bibcode: "2018MNRAS.476.3661D"
arxiv: "1711.05744"
doi: "10.48550/arXiv.1711.05744"
year: 2018
first_author: "Domínguez Sánchez, H."
journal: "MNRAS"
data_tier: "full-tex"
generated: { by: "llm-wiki-agy/gemini-4-hydrogen-medium", at: 2026-11-30T17:06:08Z }
resource: "https://ui.adsabs.harvard.edu/abs/2018MNRAS.476.3661D"
sources:
  - id: "raw"
    resource: "../../raw/2018MNRAS.476.3661D"
    title: "Improving galaxy morphologies for SDSS with Deep Learning"
    author: "human:dominguez-sanchez"
    last_modified: "2018-01-01T00:00:00Z"
---

# Domínguez Sánchez (2018): Improving galaxy morphologies for SDSS with Deep Learning

## Summary

This paper presents a deep-learning morphological catalog for $\sim 670{,}722$ galaxies in the [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) Data Release 7 (DR7) Main Galaxy Sample ($14 \le m_r \le 17.77$ mag) from Meert et al. (2015, 2016), using Convolutional Neural Networks (CNNs) implemented in Keras.[^raw] The catalog provides two complementary morphological schemes: (1) binary probabilities for six Galaxy Zoo 2 (GZ2) third-tier classification questions (disk/features, edge-on disk, bar signature, bulge prominence, cigar shape, and merger signature), and (2) continuous Hubble T-Type values alongside an E/S0 separation probability ($P_{\rm S0}$) and an alternative bar indicator trained on the expert visual catalog of Nair & Abraham (2010; N10).[^raw]

Unlike previous CNN approaches such as Dieleman et al. (2015), which regressed all GZ2 vote fractions simultaneously including uncertain classifications, each GZ2 question is trained independently in binary classification mode using only galaxies with high classifier agreement ($a(p) \ge 0.3$) and at least five votes.[^raw] The CNNs take raw SDSS DR7 RGB JPEG cutouts ($424 \times 424$ pixels at $0.02 \times R_{90}$ arcsec per pixel, down-sampled to $69 \times 69 \times 3$ matrices) through four convolutional layers with dropout and max-pooling, plus data augmentation (zoom, rotation, flips, and shifts) over 50 training epochs.[^raw]

By training on robust examples with a sigmoid output, the resulting probability distributions are strongly bimodal and reduce uncertain intermediate classifications, increasing the fraction of galaxies with certain disk/feature classifications ($a(p) > 0.3$) from 56% in GZ2 to 86% in the CNN catalog.[^raw] The catalog is roughly three times larger than GZ2 and $\sim 50$ times larger than N10, while achieving smaller offset and scatter in T-Type than prior support vector machine (SVM) classifications by Huertas-Company et al. (2011).[^raw]

## Key Claims & Measurements

- **Sample size:** Morphological classifications are released for $670{,}722$ galaxies from the SDSS DR7 Main Galaxy Sample ($14 \le m_r \le 17.77$ mag) analyzed by Meert et al. (2015, 2016), with $233{,}472$ galaxies in common with GZ2.[^raw]
- **GZ2 model accuracy, completeness, and purity:** When evaluated on a test sample with robust GZ2 classifications ($a(p) \ge 0.3$), the binary CNN models achieve accuracies $> 97\%$, with threshold $P_{\rm thr}$ values yielding both true positive rate (TPR) and precision $> 90\%$ for all tasks except bar signature (where TPR and precision reach $\sim 80\%$).[^raw]
- **Reduction of uncertain classifications:** For Q1 (disk/features), the fraction of galaxies with $a(p) > 0.3$ increases from $56\%$ in GZ2 to $86\%$ in the CNN catalog.[^raw]
- **Catastrophic error rate:** The fraction of galaxies where the CNN predicts $P > 0.8$ while GZ2 has $P < 0.4$ (or vice versa) is $2.5\%$ for Q1 (disk/features), $1.7\%$ for Q2 (edge-on), $1.9\%$ for Q3 (bar), and $7.2\%$ for Q6 (mergers).[^raw]
- **T-Type accuracy vs. N10 and M15:** Compared against N10 expert visual T-Types (range $-3$ to $10$), the CNN regression model achieves mean offset $b = 0.03$ and scatter $\sigma = 1.1$, outperforming the SVM-based transformation of Huertas-Company et al. (2011) / Meert et al. (2015) ($b = 1.7$, $\sigma = 1.4$).[^raw]
- **E vs. S0 and N10 bar separation:** The dedicated E/S0 model achieves $94\%$ true positive pure E galaxies compared to N10 (and is also tested against Cheng et al. 2011), while the N10-trained bar model achieves $> 80\%$ true positive and true negative rates.[^raw]
- **Physical correlation:** CNN $P_{\rm bulge}$ correlates strongly with bulge-to-total ratio ($B/T$) and bulge Sérsic index ($n$) from Meert et al. (2015), even for the subset of galaxies with uncertain GZ2 classifications; $P_{\rm cigar}$ and $P_{\rm edge}$ correlate strongly with ellipticity ($a/b$).[^raw]

## Key Equations & Formalism

- **Input image cutout scale and down-sampling:** Each SDSS DR7 RGB JPEG cutout has native dimensions $424 \times 424$ pixels with pixel scale
  $$\Delta\theta_{\rm pix} = 0.02 \times R_{90}\ \mathrm{arcsec},$$
  where $R_{90}$ is the Petrosian radius of the galaxy, down-sampled to a $(69, 69, 3)$ flux-normalized matrix before entering the four convolutional layers.[^raw]
- **GZ2 binary classification output:** Each GZ2 question $Q_1$–$Q_6$ is trained independently with a sigmoid activation function, producing a probability
  $$P_{\rm task} \in [0, 1]$$
  representing the likelihood of a positive example, trained on galaxies with $N_{\rm votes} > 5$ and classifier agreement $a(p) \ge 0.3$.[^raw]
- **T-Type regression output:** The N10-trained T-Type model operates in regression mode with output
  $$\mathrm{T\text{-}Type} \in [-3, 10],$$
  spanning pure ellipticals ($\mathrm{T\text{-}Type} = -3$) through irregular galaxies ($\mathrm{T\text{-}Type} = 10$), with $P_{\rm S0} \in [0, 1]$ separating E from S0 galaxies for $\mathrm{T\text{-}Type} \le 0$.[^raw]

## Table of Notations

| Symbol | Meaning | Units / Convention |
|---|---|---|
| $m_r$ | SDSS $r$-band Petrosian apparent magnitude | mag ($14 \le m_r \le 17.77$) |
| $m_g$ | Extinction-corrected $g$-band apparent magnitude (N10) | mag ($m_g < 16$) |
| $z$ | Galaxy spectroscopic redshift | dimensionless |
| $R_{90}$ | Petrosian 90% light radius setting cutout pixel scale | arcsec |
| $P_{\rm task}$ | Weighted vote fraction or CNN binary probability for a task | dimensionless ($[0, 1]$) |
| $a(p)$ | Classifier agreement metric used to select robust GZ2 galaxies | dimensionless ($a(p) \ge 0.3$) |
| $P_{\rm thr}$ | Probability threshold balancing completeness (TPR) and precision | dimensionless |
| $\mathrm{T\text{-}Type}$ | Hubble-sequence morphological index | dimensionless ($[-3, 10]$) |
| $P_{\rm S0}$ | Probability of being S0 vs. pure elliptical E | dimensionless ($\mathrm{T\text{-}Type} \le 0$) |
| $B/T$ | Bulge-to-total luminosity ratio (Meert et al. 2015) | dimensionless |
| $n$ | Bulge Sérsic index (Meert et al. 2015) | dimensionless |
| $a/b$ | Galaxy axis ratio / ellipticity (Meert et al. 2015) | dimensionless |
| $b$ | Mean offset between CNN and N10 T-Types | dimensionless ($b = 0.03$) |
| $\sigma$ | Scatter between CNN and N10 T-Types | dimensionless ($\sigma = 1.1$) |

## Data, Mocks & Tools Used

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — DR7 Main Galaxy Sample RGB cutouts and Meert et al. (2015, 2016) $g, r, i$ photometric decompositions ($670{,}722$ galaxies).[^raw]
- **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate) — Citizen-science visual classification catalog ($\sim 240{,}000$ SDSS DR7 galaxies, $m_r < 17$ mag, $z < 0.25$) from Willett et al. (2013) used to train $Q_1$–$Q_6$.[^raw]
- **Nair & Abraham (2010) Catalog (N10)** (`entities/nair-2010`, candidate) — Expert visual classification catalog ($14{,}034$ SDSS DR4 galaxies, $0.01 < z < 0.1$, $m_g < 16$ mag) used to train T-Type, E/S0 separation, and complementary bar models.[^raw]
- **Huertas-Company et al. (2011) Catalog** (`entities/huertas-company-2011`, candidate) — SVM-based morphological catalog ($\sim 670{,}000$ galaxies) used as an external benchmark for T-Type comparison.[^raw]
- **Cheng et al. (2011) Catalog** (`entities/cheng-2011`, candidate) — Visual and automated bulge-shape catalog ($984$ non-star-forming SDSS galaxies $> 14$ arcsec) used to test E vs. S0/Sa separation.[^raw]
- **Keras** (`entities/keras`, candidate) — Python deep-learning library used to build and train the CNN models.[^raw]

## Entities Mentioned

- [Sloan Digital Sky Survey (SDSS)](../entities/sdss.md) — Primary imaging and spectroscopic survey (DR7 Main Galaxy Sample, DR4 N10 subset, and future MaNGA application).[^raw]
- [Dark Energy Survey (DES)](../entities/des.md) — Cited as an example of large imaging surveys where visual classification is infeasible.[^raw]
- [Euclid Mission](../entities/euclid.md) — Cited as an upcoming big-data imaging survey requiring automated morphology.[^raw]
- **CANDELS** (`entities/candels`, candidate) — Cited for prior CNN galaxy morphology classification of $\sim 50{,}000$ galaxies (Huertas-Company et al. 2015).[^raw]
- **Galaxy Zoo 2 (GZ2)** (`entities/galaxy-zoo-2`, candidate) — Training and comparison catalog for decision-tree morphology tasks.[^raw]

## Concepts Covered

- **Galaxy Morphology Classification** (`concepts/galaxy-morphology`, candidate) — Automated Hubble T-Type regression and GZ2-style structural feature probabilities.[^raw]
- **Convolutional Neural Networks (CNNs)** (`concepts/convolutional-neural-networks`, candidate) — Supervised deep learning directly from raw RGB pixel cutouts using dropout, max-pooling, and data augmentation.[^raw]
- **Hubble T-Type** (`concepts/hubble-t-type`, candidate) — Continuous morphological index ($-3$ to $10$) encoding bulge-to-disk prominence along the Hubble sequence.[^raw]
- **Early-Type / S0 Separation** (`concepts/etg-s0-separation`, candidate) — Dedicated binary probability $P_{\rm S0}$ distinguishing pure ellipticals (E) from lenticulars (S0) at $\mathrm{T\text{-}Type} \le 0$.[^raw]

## Limitations & Caveats

- **Inherited decision-tree selection effects:** Because GZ2 training samples require at least five votes per task, lower-tier models (e.g., bar or edge-on) inherit upstream selection effects and should only be trusted for galaxies that are positive examples of parent questions (e.g., disk/features).[^raw]
- **Conditional validity of $P_{\rm S0}$:** The E vs. S0 probability $P_{\rm S0}$ is only meaningful for galaxies with $\mathrm{T\text{-}Type} \le 0$.[^raw]
- **Merger model limitations:** Due to limited training examples ($N_{\rm pos} = 1{,}399$, $1\%$ of certain galaxies), $P_{\rm merger}$ tends to select clustered galaxies or projected pairs rather than genuine ongoing interacting mergers, and shows a higher catastrophic discrepancy ($7.2\%$) with GZ2.[^raw]
- **Omitted fine-grained GZ2 tasks:** Spiral arm signature and bulge shape (Q4 and Q9 in Willett et al. 2013) were excluded because the down-sampled $69 \times 69$ input images lack sufficient resolution.[^raw]
- **Lack of ground truth for uncertain GZ2 galaxies:** For galaxies with low $a(p_{\rm GZ2})$, there is no absolute reference catalog, so improved performance is supported via correlation with $B/T$ and $n$ and visual inspection rather than a true-label benchmark.[^raw]

## Key Figures

- `Disk_agree_in_lt_025_zoom.jpg` — Examples of galaxies assigned $P_{\rm disk} > 0.9$ by the CNN model despite uncertain GZ2 classifications ($a(p_{\rm GZ2}) < 0.25$).[^raw]
- `Edge_on_agree_in_lt_025_zoom.jpg` — Examples of galaxies assigned $P_{\rm edge\text{-}on} > 0.9$ by the CNN model despite uncertain GZ2 classifications ($a(p_{\rm GZ2}) < 0.25$).[^raw]
- `Bars_agree_in_lt_025_zoom.jpg` — Examples of galaxies assigned $P_{\rm bar} > 0.9$ by the CNN model despite uncertain GZ2 classifications ($a(p_{\rm GZ2}) < 0.25$).[^raw]
- `Agree_vs_Prob.png`, `Prob_distr_GZ2_HDS.png`, `P_bulge_distribution.png`, `P_cigar_distribution.png`, `P_S0_ETGs.png`, `P_bar_Nair.png`, `FP_bar_Nair_zoom.jpg`, `P_bar_gt_95_P_disk_gt_08_Pedege_lt_05_zoom.jpg`, `P_disk_gt_95_zoom.jpg`, `P_edge_gt_95_Pdisk_gt_8_zoom.jpg`, `P_merg_gt_95_zoom.jpg`, `P_smooth_gt_95_zoom.jpg` — Additional extracted probability-distribution, E/S0, N10 bar, and high-probability cutout figures in the raw directory.[^raw]

[^raw]: Domínguez Sánchez, H. (2018). "Improving galaxy morphologies for SDSS with Deep Learning." 2018MNRAS.476.3661D.
