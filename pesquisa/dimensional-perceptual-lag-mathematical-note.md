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