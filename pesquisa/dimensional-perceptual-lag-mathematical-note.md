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
