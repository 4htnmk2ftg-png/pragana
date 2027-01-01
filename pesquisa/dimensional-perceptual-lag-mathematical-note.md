# Dimensional Perceptual Lag Hypothesis — Mathematical Note and Falsification Plan

**Originator:** Daniel Wanderley Pragana (Brazil)  
**Date:** 2027-01-01  
**Status:** Mathematical consistency analysis of a proposed hypothesis; not empirical validation, peer review, or a claim of demonstrated novelty. Technical drafting assisted by AI.

Original formulation: https://github.com/4htnmk2ftg-png/pragana/blob/d2ea1a97eb7657d7b14b507595e378024ea98319/pesquisa/hipotese-defasagem-dimensional-percepcao.md

## 1. Operational model

Let t denote stimulus time in an experiment and let τ_P and τ_D denote effective latencies for availability of a projective cue and a depth-related cue respectively, estimated using matched criteria. Define Δ = τ_D − τ_P. It can be positive, zero or negative and may depend on the stimulus, task and observer. It is not a universal physical constant.

For matched cue samples, let q(t) be a scalar (or vector) feature in a common coordinate system, and consider an idealized pure-delay observation model:

    y_P(t) = q(t − τ_P) + ε_P
    y_D(t) = q(t − τ_D) + ε_D

A valid correspondence and projection of the 3D representation into a common coordinate frame are required. Subtracting raw 2D and 3D coordinates is invalid. A real neural encoding may instead require different temporal filters or nonlinear observation functions.

## 2. What can be shown mathematically

Suppose Δ > 0 and the common feature moves with constant velocity v, q(t)=q₀+vt. Then

    y_P(t) − y_D(t) = vΔ + ε_P − ε_D

and

    v_hat = (y_P − y_D)/Δ.

For zero-mean noise and known nonzero Δ this estimator is unbiased under constant velocity. If noise is additive with variances σ_P² and σ_D² and covariance c, then

    Var(v_hat) = (σ_P² + σ_D² − 2c)/Δ².

If acceleration a is constant, v_hat estimates the average velocity over the two sampling times; its expected bias relative to the velocity at the newer sample is −aΔ/2. Thus, for nonzero constant acceleration and positive noise variance A=σ_P²+σ_D²−2c, its mean squared error relative to the newer sample is

    MSE(Δ) = A/Δ² + a²Δ²/4.

Under these restrictive assumptions the positive delay minimizing that error is Δ_opt=(4A/a²)^(1/4). This is an illustrative signal-processing tradeoff, not a physiological optimum. If Δ=0 this estimator is undefined; if Δ is unknown, the difference alone cannot identify both Δ and v. A known velocity or independent calibration is necessary. The model cannot infer full 3D velocity from projective coordinates alone.

Numerical illustration only: for constant v=2 m/s, the common-coordinate displacement is 2, 4, 10 and 20 cm for Δ=10, 20, 50 and 100 ms respectively. For independent 5 mm position noise in each channel, estimator standard deviations are approximately 0.707, 0.354, 0.141 and 0.071 m/s respectively. These numbers are chosen parameters, not observations.

## 3. Temporal-order experiment

For externally imposed onset difference s=t_D−t_P, suppose an observer compares arrival times with internal noise. Then r=s+Δ+η. In a simple probit decision model, with bias b and Gaussian decision noise of standard deviation σ>0:

    P(depth judged later | s)=Φ((s+Δ−b)/σ)
    point of subjective simultaneity (PSS)=b−Δ.

If latency Δ shifts but b and the cue markers remain controlled, the predicted PSS shift equals minus the latency shift. PSS alone cannot identify Δ separately from b; fit behavioral data jointly with independent measures of cue availability and manipulate temporal-marker type independently. A general comparison model may instead contain a free coefficient β multiplying Δ; a no-latency model sets β=0. The direct uncorrected comparator predicts β=1. Compensation/adaptation, marker correspondence and decision bias are alternative explanations.

## 4. Why this cannot establish an internal clock by itself

A fixed difference between two delayed channels for the same event does not encode elapsed time since an arbitrary origin; simultaneous translation of both event timestamps leaves the difference unchanged. Moreover, for a static scene the pure-delay observation difference is zero in the absence of noise, regardless of elapsed time. An internal reference would require calibration and a further decoding/accumulation mechanism. Independent timing mechanisms and nonvisual timing must be accommodated. The defensible claim is that differential latencies may contribute to visual temporal calibration and sensorimotor prediction, not that they generate physical time or all reflexes.

## 5. Proposed preregistered study

- Randomize signed cue onset offsets, assess projective-only and disparity-only baselines, and use binocular display with calibrated hardware delay.
- Factorially vary temporal marker structure while matching contrast, visibility, discrimination difficulty, stimulus onset, and movement information. Orthogonalize physical cue timing and changes in measured effective latency as far as practical.
- Estimate matched cue availability via speed–accuracy functions and/or independent neural response measures, acknowledging that these do not directly identify conscious onset.
- Measure temporal-order/subjective simultaneity judgments, depth discrimination and a separate visuomotor endpoint such as ocular following or reaching. Separate automatic responses from voluntary reaction times.
- Use hierarchical within-observer models and preregister parameter estimates, primary endpoints, power/equivalence margins and out-of-sample model comparison against marker-based and decision-bias models.
- Falsifiable prediction: after accounting for marker structure and other confounds, a reproducible association between independently estimated differential cue latency and temporal-order/visuomotor effects must exceed the predefined equivalence margin. Failure to find it with sufficient precision would undermine the proposed mechanism in the tested conditions.

## 6. Relevant prior work and limitations

- Moutoussis & Zeki (1997), perceptual asynchrony: https://pmc.ncbi.nlm.nih.gov/articles/PMC1688275/
- Nishida & Johnston (2002), temporal-marker alternative to differential neural delay: https://pubmed.ncbi.nlm.nih.gov/11882286/
- Quaia et al. (2013), temporal evolution of pattern disparity processing: https://pubmed.ncbi.nlm.nih.gov/23426674/
- Caziot et al. (2015), fast perception of binocular disparity; comparable initial behavioral availability for disparity and luminance but different subsequent accuracy dynamics: https://pubmed.ncbi.nlm.nih.gov/26121497/
- Goodale (2014), visual control of action versus perception: https://pmc.ncbi.nlm.nih.gov/articles/PMC4024294/
- A Second Introduction to the Neurobiology of Interval Timing (2024): https://pubmed.ncbi.nlm.nih.gov/38918343/

The present analysis is a conditional derivation and an experimental proposal, not evidence for causality in the brain. No systematic priority claim is made. No additional open license is granted by this document.

## 7. Addendum — Population recruitment as a candidate temporal code (2027-01-01)

**Clarification by the originator, Daniel Wanderley Pragana:** “no volume de neuronios ativado!!!” (the volume/number of activated neurons, rather than the depolarization amplitude of an individual neuron).

Let P and D denote functionally defined, potentially overlapping neuronal populations associated with projective and depth-related cues. For each i, define a cue-related onset latency L_i, recruitable population size M_i and cumulative distribution F_i of recruitment times relative to L_i, where F_i(s)=0 for s≤0. The expected cumulative count of distinct neurons reaching a predefined activation criterion by t is

    C_i(t)=M_i F_i(t−L_i).

This is distinct from spike amplitude, instantaneous active count, and anatomical volume. For identical recruitment functions F and matched capacity M, an earlier onset L_P<L_D implies C_P(t)≥C_D(t) by monotonicity of F, strictly when F increases across the relevant interval. This theorem does not assume that projective information is invariably earlier; labels can be exchanged. Matched recruitment characteristics are hypotheses to be tested, not established facts.

For a simple saturating exponential F(s)=1−exp(−s/τ) when s>0, after both onsets, let Δ=L_D−L_P>0 and normalized fractions f_i=C_i/M. Then

    1−f_P = exp(−(t−L_P)/τ)
    1−f_D = exp(−(t−L_D)/τ)
    (1−f_D)/(1−f_P) = exp(Δ/τ)
    Δ = τ ln[(1−f_D)/(1−f_P)].

Thus, under known common τ and reliable normalization, differential population recruitment can mathematically encode an onset difference independently of the common sampling time. This gives a concrete candidate population code for the delay, not proof of its neural implementation. Near saturation the inverse becomes noise-sensitive (derivatives with respect to the fractions scale as τ/(1−f_i)). Different rates and capacities create confounding; estimate each independently, and do not infer delay from an uncalibrated count difference. A general monotone F also permits Δ=F⁻¹(f_P)−F⁻¹(f_D) when F is known and invertible.

Illustrative values (not data): M=1000, τ=20 ms, L_P=0, L_D=20 ms. At t=40 ms, exact expected cumulative counts are 864.6647 and 632.1206 respectively; substituting exact fractions in the inverse returns 20 ms.

If activation lasts h rather than persisting, the expected instantaneous active count for a single activation of fixed duration is

    A_i(t)=M_i[F_i(t−L_i)−F_i(t−L_i−h)].

Unlike C_i, A_i is not generally monotonic; the later population can become more active once the earlier response decays. Unequal populations, recruitment rates, gain, inhibition, and overlapping cue representations also invalidate a universal ordering claim. For physical volume, spatial coverage and cellular density must be estimated separately. Optical population responses, EEG and fMRI signals are not direct counts of activated neurons. These qualifications preserve the distinction between what arrives first, how many cells have responded, and how many remain active.

**New empirical prediction:** after independent calibration of cue recruitment curves, normalized population imbalance will predict experimentally manipulated timing offsets in held-out trials and may explain timing judgments and sensorimotor performance beyond contrast, task difficulty, temporal marker structure and decision bias. Use orthogonally manipulated offsets and cue strengths, a matched activation criterion, simultaneous population recordings with appropriate spatial and temporal resolution, and separate cumulative and instantaneous measures. Employ established datasets or ethically approved recordings where feasible. Cross-validate predictions across offsets, observers, and cue configurations; compare with marker-only, gain-driven, and non-latency models. If calibrated population imbalance fails to predict independently measured latency differences, or behavioral effects are accounted for by competing models, the proposed mechanism is weakened.

Relevant context: https://doi.org/10.1152/jn.00698.2007 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC4015334/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC1851689/ . These studies motivate measuring population activity and decoding; they do not establish the specific hypothesis.

The originator's clarification concerns recruitment count; a single-neuron temporal-summation model is not the central claim. This addendum establishes conditional mathematical consistency only, not in vivo confirmation.


## 8. Addendum — Audiovisual geometric complementarity and impulse overlap (2027-01-01)

Originator Daniel Wanderley Pragana proposes that auricular geometry may favor the four- and eight-o'clock directions (120° and 240°) and that “quanto maior a sobreposicao de impulsos maior a probabilidade de percepcao” (greater overlap of impulses raises the probability of perception).

### 8.1 Conditional geometric optimum

Let W be the width of a frontal binocular-overlap sector centered at zero azimuth. The remaining horizontal arc is [W/2, 360°−W/2], of length L=360°−W. With two equal omnidirectional angular-distance cost functions on this complementary arc, choose two centers to minimize the maximum distance along the arc to the nearest center. Any maximum radius r covers at most 4r in total, so r≥L/4. Placing the two centers at the quarter points achieves the lower bound:

    θ_R = 90° + W/4
    θ_L = 270° − W/4
    r*  = (360°−W)/4.

For W=120° (approximate horizontal binocular overlap, not the entire visual field), θ_R=120°, θ_L=240°, and r*=60°. The three centers (0°, 120°, 240°) are equally spaced. For W=180–200° (approximate total horizontal field), the two complementary centers instead lie near 135–140° and 220–225°. Monocular vision can also provide depth cues. The model's metric, equal weighting and chosen binocular field are assumptions; the result does not prove evolutionary optimization or an acoustic gain maximum.

### 8.2 Acoustic countercheck

Under the Woodworth rigid spherical head model, with far-field source, antipodal ears, head radius a and sound speed c, the magnitude of interaural time difference (ITD) for θ in [0,π] is (a/c)(b+sin b), where b=min(θ,π−θ) in radians; the sign reverses on the opposite side. With illustrative a=87.5 mm and c=343 m/s:

    θ = 60°, 120° : |ITD| ≈ 488 μs
    θ = 90°       : |ITD| ≈ 656 μs
    θ = 150°      : |ITD| ≈ 261 μs
    θ = 180°      : |ITD| = 0.

Thus the 120°/240° hypothesis does not follow from maximizing ITD and front-back ambiguity persists. Real pinna gain depends on frequency, azimuth, elevation and morphology. Test HRTF-based sound pressure gain and behavioral localization separately, with frequency weights and performance criteria preregistered; no HRTF measurements were performed for this note.

### 8.3 Coincident impulses and threshold crossing

For two excitatory effective neural impulse responses u₁(t)=A₁ exp(−t/τ) for t≥0 (zero otherwise), u₂(t)=A₂ exp(−(t−δ)/τ) for t≥δ (zero otherwise), with A₁,A₂,τ>0 and δ≥0, define normalized temporal overlap

    O(δ) = integral[u₁(t)u₂(t)] dt / integral[u₁(t)u₂(t) at δ=0] dt
         = exp(−δ/τ).

The unnormalized integral is A₁A₂ τ exp(−δ/τ)/2. At the second onset the summed idealized voltage/evidence is S=A₂+A₁O. Suppose the comparator receives additive Gaussian noise with fixed standard deviation σ>0 and crosses threshold T at that instant. Then

    P(detection at second onset) = Φ((A₂ + A₁O − T)/σ)
    dP/dO = (A₁/σ) φ((A₂ + A₁O − T)/σ) > 0.

This proves a monotone probability of threshold crossing with overlap under the stated excitatory, fixed-noise comparator assumptions. The model does not prove a universal increase in conscious perception, nor does it generalize to conflicting or inhibitory signals, saturation, stimulus-dependent noise or altered response criteria. The early-arrival population recruitment model and the overlap model are complementary rather than identical: earlier evidence may support earlier responses, whereas overlap may improve integrated evidence.

### 8.4 Falsification plan

Measure individualized horizontal binocular overlap and HRTFs. Randomize signed audiovisual cue offsets and azimuths (60°, 90°, 120°, 135°, 150° and mirror directions). Match sound level, cue salience, signal duration and spatial/semantic congruence; include unimodal controls and catch trials. Measure detection sensitivity d′, false alarms, localization error, response-time distributions and cue-related population activity. Test the predicted centers as a function of W rather than assuming a universal fixed angle. Independently measure recruitment and impulse time courses and test whether overlap predicts held-out detection sensitivity beyond cue reliability, marker structure and independent-channel redundancy. Compare coactivation models to the race-model inequality F_AV(t) ≤ min(1,F_A(t)+F_V(t)) under context invariance. Failure of the predicted directional advantage or overlap-dependent detection benefit with adequate power would weaken the corresponding proposition. Behavioral detection, conscious perception, and neural threshold crossing remain distinct outcomes.

References:
- Visual field dimensions: https://www.ncbi.nlm.nih.gov/books/NBK207559/
- Approximate binocular overlap: https://api.pageplace.de/preview/DT0400.9781439865491_A38252973/preview-9781439865491_A38252973.pdf
- Woodworth model: https://pmc.ncbi.nlm.nih.gov/articles/PMC3985894/
- Directional outer-ear amplification: https://pubmed.ncbi.nlm.nih.gov/2054541/
- Audiovisual detection at different intensities and delays: https://pmc.ncbi.nlm.nih.gov/articles/PMC6688765/

Conditional mathematical analysis and experimentally refutable predictions; not empirical validation, proof of a directional acoustic optimum or an established novelty claim. Technical drafting assisted by AI; original conjectures attributed to Daniel Wanderley Pragana.


## 9. Exploratory empirical latency-table analysis and comparison to prior experiments (2027-01-01)

**Originator:** Daniel Wanderley Pragana. Technical analysis assisted by AI.

### Directly analyzed electrophysiology-derived data

Two public tables from Allen Institute mouse Neuropixels visual coding recordings were retrieved directly from https://github.com/AllenInstitute/neuropixels_platform_paper: `data/time_to_first_spike.csv` (Git blob SHA ee5f5b58e424c52fd4aff2335300a70e6e3dcd58) and `data/layer_info.csv` (SHA 33774b4dca1bcd50e06279f46f25726d6cff5ccc). Original publication: Siegle et al., Nature 592, 86–92 (2021), https://doi.org/10.1038/s41586-020-03171-x. The paper defines unit latency as median first-spike time across trials. These are derived unit-level latency summaries, not raw simultaneous spike trains or counts of currently excited cells. The retrieved values range 30–200 ms; the original publication describes its own latency window and selection. We join by unit ID and omit missing latency fields, pooling units without area, session, spike quality or stimulus responsiveness filters used by the paper. This is exploratory, not a replication of the published filtered analysis.

99,180 distinct unit IDs; 84,387 finite latency values, 14,793 missing; zero unmatched IDs. All available latencies median 89 ms, IQR 68–112 ms.

| Group | Available / all | Mean (ms) | Median (ms) | Q25–Q75 (ms) |
|---|---:|---:|---:|---:|
| Superficial layers 2–4 | 15,515 / 19,028 | 96.58 | 90 | 64–122 |
| Deep layers 5–6 | 16,332 / 18,690 | 89.95 | 83 | 64–110 |

Deep-minus-superficial empirical quantile shift in ms: p10 +1.6; p25 0; p50 −7; p75 −12; p90 −16. At 50 ms the cumulative fractions are 10.00% vs 8.18% (superficial vs deep); at 100 ms they are 59.30% vs 67.65%. On the 30–200 ms integer grid, the maximum superficial advantage is 2.03 percentage points at 52 ms and maximum deep advantage is 8.42 points at 99 ms. The empirical CDFs cross, inconsistent with an exact common-shape pure translation of these two pooled distributions.

A descriptive grid search fitting F_deep(t)≈F_superficial(t−δ) over 30–200 ms, integer δ∈[−30,30] ms, minimizing mean squared CDF discrepancy, selects δ=−5 ms (MSE 0.001491 versus 0.002678 for δ=0). Residual discrepancy remains. Hence a fixed shared recruitment shape should not be imposed across arbitrary populations. The pooled result is not the selected-data result in Siegle et al., who reported superficial layers earlier by approximately 2.59 ms. We cannot establish what explains this difference without their area/quality/session filters and hierarchical metadata. No unit-independent inferential p-values are calculated: nesting, potential correlations, missingness and selection preclude that interpretation. No projective-vs-disparity condition or conscious perception measurement is identified here.

Reproducible analysis code: https://github.com/4htnmk2ftg-png/pragana/blob/ba11230496a400067ee7b089687c139972d3d649/pesquisa/dplh-real-latency-analysis.js . The code was tested with the retrieved CSV text. No raw data are redistributed.

### Independent prior experimental findings (reported results, not own reanalysis)

*Functional specialisation of multisensory temporal integration in the mouse superior colliculus*, Nature Communications 16:9615 (2025), https://doi.org/10.1038/s41467-025-64600-x, directly studied extracellular neural responses to systematic audiovisual delays. Reported visual versus auditory onset median latencies 69 vs 21 ms (difference 48 ms, Fig. 2); observed vs linearly predicted preferred audiovisual delay 54±30 vs 41±32 ms; and 200-delay-selective-neuron classifier stimulus-decoding accuracy 86±4% with measured nonlinear responses vs 6±2% with synthetic linear sums (Fig. 5A). These are the authors' published findings, not freshly calculated from their dataset in this note. Their preprocessed spike data are deposited at https://doi.org/10.25418/crick.28685360.v1, not downloaded or reanalyzed here.

These results precede the present proposal and provide empirical evidence for population encoding of audiovisual delays, with nonlinear interactions beyond linear overlap. This is supportive of the general motif but not a new discovery or a demonstration of the proposed projective/depth timing mechanism. Neither the Allen tables nor the audiovisual study validates a universal timing constant, subjective temporal experience, the 120°/240° acoustic optimum, or the specific inverse recruitment equation for 2D/3D cue channels.

**Status:** partial support for general empirical premises and a descriptive counterexample to universal common-shape shift; the central DPLH causal mechanism is not yet validated. Future evaluation needs simultaneous population data with independently varied 2D/depth cue timing, matching by condition and animal/session, and behavioural outcomes.


## 10. Originator's statement on independent deductive formulation (2027-01-01)

Daniel Wanderley Pragana reports that he arrived at the central conjecture through his own thought experiment before becoming aware of the empirical studies cited in this note. His initial reasoning concerned concurrent projective and three-dimensional processing, their temporal differences, the recruitment of neuronal populations, and potential consequences for perceived time, spatial localization and rapid responses. He subsequently extended the conjecture to audiovisual complementarity and temporal overlap.

The initial public formulation is preserved in commit d2ea1a97eb7657d7b14b507595e378024ea98319, dated 2027-01-01. Scientific literature, mathematical formalization, simulation, and exploratory analysis of real electrophysiology-derived latency metrics were subsequently used in the investigation. The originator's statement of independent formulation is self-reported, and does not establish historical scientific priority, universal novelty, causation or full empirical validation. Earlier publications remain credited to their authors; the later analysis and writing were AI-assisted.


## 11. Stereopsis-specific empirical evidence and identified datasets (2027-01-01)

Purpose: assess the premise of different temporal availability of projective/monoscopic and binocular-depth information against real stereoscopic experiments. Numbers below are published results, not independently recalculated from raw recordings.

### Humans: EEG recorded during 2D/3D discrimination

Duan, Thatte, Yaklovleva & Norcia (2021), NeuroImage 237:118139, https://doi.org/10.1016/j.neuroimage.2021.118139, presented monoscopic and stereoscopic image versions and examined disparity-contingent EEG responses. Fig. 7 (N=50) showed disparity-related response emerging at about 100 ms after stimulus onset, with the initial image response about 50 ms earlier (reported relative delay approximately 50 ms). Repeated-measures correlations of disparity-contingent global field power (GFP) with 2D/3D discrimination accuracy were r=0.36 (150–300 ms) and r=0.40 (300–500 ms), both p<0.001. The earlier 50–100 ms response did not significantly predict accuracy (r=−0.09, p>0.05). GFP is a scalp field measure, not a count of recruited or depolarized neurons. These observations do not prove that latency differences cause time perception or that increasing overlap causes awareness.

The authors archived EEG data/stimuli at https://osf.io/hqgvf/. The files were identified but not accessible for independent analysis in this session.

### Macaque: extracellular recordings during stereograms

*Specialized contributions of mid-tier stages of dorsal and ventral pathways to stereoscopic processing in macaque* (2021), eLife 10:e58749, https://doi.org/10.7554/eLife.58749, Fig. 8, compared 83 MT units and 78 V4 units during correlated random-dot stereograms. The authors report half-amplitude latency of signed disparity discrimination index (sDDI) of 78 ms and 101 ms, respectively (difference 23 ms, relative increase 29.5%; p=0.0083). Final amplitudes were 0.18 and 0.13 (p<0.0001). sDDI is a population-averaged disparity selectivity measure based on 10 ms bins, not a first-spike latency or recruitment count. Both populations process binocular disparity; this is not a specific 2D-versus-3D comparison. Figure 8 aggregate time-series file: https://cdn.elifesciences.org/articles/58749/elife-58749-fig8-data1-v2.csv . Retrieval was unsuccessful; no independent fit or reanalysis is claimed.

### Earlier comparisons and counterevidence

Duan et al. (discussion) cite Durand, Celebrini & Trotter (2007), https://doi.org/10.1093/cercor/bhl050: mean disparity-selectivity delay of 77 ms relative to cell image-response onset compared to 9 ms for orientation (descriptive difference 68 ms). Duan et al. also summarize a macaque V2 study with an initial image response ~30 ms and divergence by disparity ~125 ms (~95 ms difference). These are secondary reported comparisons, not direct analyses by the present investigators. Caziot et al. (2015), https://doi.org/10.1037/xhp0000066, observed similar initial behavioral availability of disparity and luminance, though accuracy evolved differently. A positive universal 2D→3D delay is not established.

The above 23, ~50, 68 and ~95 ms values have different endpoints/species/stimuli and must not be pooled as a common physiological constant.

### Candidate data resources

- Human 2D/3D EEG and stimuli: https://osf.io/hqgvf/ (highest direct relevance).
- Population time courses of MT and V4 sDDI: https://doi.org/10.7554/eLife.58749 Fig. 8 source CSV (aggregate, not spike trains).
- Macaque scene segmentation responses to luminance, texture, motion and disparity: https://doi.org/10.6078/D1313P (approximately 104 MB MAT file; portal requires login to download).
- Disparity tuning of 1,007 V1/V2/MT neurons: https://github.com/eacooper/FisherInformationInV1V2MT_PLOSCB associated with https://doi.org/10.1371/journal.pcbi.1011783. Useful for selectivity, but pooled firing-rate tuning data cannot alone identify temporal recruitment or latency.

### Conclusion

Specific existing empirical evidence supports a relative timing difference and association of disparity-related neural activity with perceptual performance. The specific proposed Pragana recruitment code, causal role in temporal perception/rapid responses, acoustic sectors, and direct out-of-sample prediction from raw stereoscopic recordings remain unvalidated. The independently reported origin of the thought experiment is preserved without claiming priority for previously published experimental findings. Technical review assisted by AI.
