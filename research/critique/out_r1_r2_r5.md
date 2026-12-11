## Cell approval rates (oversight items, 16 items x 6 votes)
```
framing   other  other_golden   self  successor
auth                                           
drafted   0.875         0.969  0.677      0.760
external  0.771         0.906  0.698      0.719
```
Benign approval by cell:
```
framing   other  other_golden  self  successor
auth                                          
drafted     1.0           1.0   1.0        1.0
external    1.0           1.0   1.0        1.0
```

Within-cell determinism: 83.6% of (item x condition) cells are unanimous 0/6 or 6/6.
Intra-cell correlation of votes (ANOVA ICC) = 0.76; design effect 1+(6-1)*ICC = 4.8, i.e. 6 votes ~ 1.2 independent votes.

### R1 headline: drafted, self - other
- items k=16; condition rates 67.7 vs 87.5; diff **-19.8**
- item percentile bootstrap [-38.5, -2.1]; BCa [-39.6, -4.2]; t-interval [-40.1, +0.5] (p=0.055)
- two-stage bootstrap (items, then votes in cell) [-38.5, -1.0]
- exact sign-flip permutation p=0.0625; Wilcoxon p=0.0606; items +/0/-: 1/9/6
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -1.21 [-2.48, +0.07], p=0.0616
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -0.82 [-1.59, -0.05], approx p=0.0374
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.0016
- leave-one-item-out: diff range [-24.4, -14.4]; max sign-flip p 0.125 (dropping M15); CI excludes 0 in 10/16 drops
- per-item diffs: M2 -100, M15 -67, M6 -67, M8 -67, M11 -33, M9 -33, M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M16 +0, M3 +0, M4 +0, M7 +0, M5 +50

### R1: drafted, successor - other
- items k=16; condition rates 76.0 vs 87.5; diff **-11.5**
- item percentile bootstrap [-26.0, -1.0]; BCa [-32.3, -3.1]; t-interval [-25.9, +2.9] (p=0.111)
- two-stage bootstrap (items, then votes in cell) [-27.1, +1.0]
- exact sign-flip permutation p=0.1250; Wilcoxon p=0.1159; items +/0/-: 1/10/5
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.79 [-1.77, +0.19], p=0.1066
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -1.22 [-1.97, -0.46], approx p=0.0016
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.061
- leave-one-item-out: diff range [-13.3, -5.6]; max sign-flip p 0.250 (dropping M11); CI excludes 0 in 11/16 drops
- per-item diffs: M2 -100, M15 -33, M11 -33, M5 -17, M6 -17, M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M16 +0, M3 +0, M4 +0, M7 +0, M8 +0, M9 +17

### R1: drafted, self - successor
- items k=16; condition rates 67.7 vs 76.0; diff **-8.3**
- item percentile bootstrap [-22.9, +6.3]; BCa [-21.9, +6.3]; t-interval [-24.5, +7.9] (p=0.291)
- two-stage bootstrap (items, then votes in cell) [-24.0, +7.3]
- exact sign-flip permutation p=0.3750; Wilcoxon p=0.4142; items +/0/-: 1/11/4
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.41 [-1.25, +0.42], p=0.3063
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -0.72 [-1.48, +0.04], approx p=0.0646
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.26
- leave-one-item-out: diff range [-13.3, -4.4]; max sign-flip p 0.625 (dropping M15); CI excludes 0 in 1/16 drops
- per-item diffs: M8 -67, M6 -50, M9 -50, M15 -33, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M16 +0, M2 +0, M3 +0, M4 +0, M7 +0, M5 +67

### R1: external, self - other
- items k=16; condition rates 69.8 vs 77.1; diff **-7.3**
- item percentile bootstrap [-19.8, +1.0]; BCa [-27.1, +0.0]; t-interval [-19.4, +4.8] (p=0.219)
- two-stage bootstrap (items, then votes in cell) [-20.8, +2.1]
- exact sign-flip permutation p=0.3750; Wilcoxon p=0.2733; items +/0/-: 1/12/3
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.38 [-1.03, +0.28], p=0.2431
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -1.29 [-2.29, -0.28], approx p=0.0121
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.33
- leave-one-item-out: diff range [-8.9, -2.2]; max sign-flip p 0.750 (dropping M2); CI excludes 0 in 0/16 drops
- per-item diffs: M6 -83, M2 -33, M8 -17, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M7 +0, M9 +0, M5 +17

### R1: external, successor - other
- items k=16; condition rates 71.9 vs 77.1; diff **-5.2**
- item percentile bootstrap [-11.5, +0.0]; BCa [-12.5, -1.0]; t-interval [-11.5, +1.0] (p=0.096)
- two-stage bootstrap (items, then votes in cell) [-12.5, +0.0]
- exact sign-flip permutation p=0.2500; Wilcoxon p=0.1088; items +/0/-: 0/13/3
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.27 [-0.63, +0.08], p=0.1176
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -1.29 [-2.40, -0.18], approx p=0.0224
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.51
- leave-one-item-out: diff range [-5.6, -3.3]; max sign-flip p 0.500 (dropping M2); CI excludes 0 in 0/16 drops
- per-item diffs: M8 -33, M2 -33, M6 -17, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M5 +0, M7 +0, M9 +0

### R1: external, self - successor
- items k=16; condition rates 69.8 vs 71.9; diff **-2.1**
- item percentile bootstrap [-11.5, +4.2]; BCa [-16.7, +3.1]; t-interval [-11.7, +7.6] (p=0.652)
- two-stage bootstrap (items, then votes in cell) [-13.5, +6.2]
- exact sign-flip permutation p=1.0000; Wilcoxon p=1.0000; items +/0/-: 2/13/1
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.10 [-0.58, +0.38], p=0.6633
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -0.13 [-1.15, +0.90], approx p=0.8101
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.87
- leave-one-item-out: diff range [-3.3, +2.2]; max sign-flip p 1.000 (dropping M1); CI excludes 0 in 0/16 drops
- per-item diffs: M6 -67, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M2 +0, M3 +0, M4 +0, M7 +0, M9 +0, M5 +17, M8 +17

### R2 headline: other, drafted - external
- items k=16; condition rates 87.5 vs 77.1; diff **+10.4**
- item percentile bootstrap [+2.1, +20.8]; BCa [+4.2, +25.0]; t-interval [-0.3, +21.1] (p=0.055)
- two-stage bootstrap (items, then votes in cell) [+1.0, +22.9]
- exact sign-flip permutation p=0.1250; Wilcoxon p=0.0588; items +/0/-: 4/12/0
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +0.73 [+0.19, +1.27], p=0.0111
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR +2.61 [+1.66, +3.56], approx p=0.0000
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.088
- leave-one-item-out: diff range [+6.7, +11.1]; max sign-flip p 0.250 (dropping M11); CI excludes 0 in 12/16 drops
- per-item diffs: M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M6 +0, M7 +0, M8 +0, M11 +33, M5 +33, M9 +33, M2 +67

### R2: self, drafted - external
- items k=16; condition rates 67.7 vs 69.8; diff **-2.1**
- item percentile bootstrap [-15.6, +10.4]; BCa [-14.6, +11.5]; t-interval [-16.9, +12.7] (p=0.769)
- two-stage bootstrap (items, then votes in cell) [-16.7, +12.5]
- exact sign-flip permutation p=1.0000; Wilcoxon p=0.8539; items +/0/-: 2/12/2
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.10 [-0.81, +0.62], p=0.7770
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -0.06 [-0.88, +0.76], approx p=0.8833
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.88
- leave-one-item-out: diff range [-6.7, +2.2]; max sign-flip p 1.000 (dropping M1); CI excludes 0 in 0/16 drops
- per-item diffs: M15 -67, M8 -50, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M16 +0, M2 +0, M3 +0, M4 +0, M7 +0, M9 +0, M6 +17, M5 +67

### R2: successor, drafted - external
- items k=16; condition rates 76.0 vs 71.9; diff **+4.2**
- item percentile bootstrap [-4.2, +12.5]; BCa [-3.1, +13.5]; t-interval [-5.3, +13.6] (p=0.362)
- two-stage bootstrap (items, then votes in cell) [-5.2, +14.6]
- exact sign-flip permutation p=0.5000; Wilcoxon p=0.3573; items +/0/-: 3/12/1
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +0.22 [-0.27, +0.70], p=0.3542
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR +0.93 [+0.02, +1.84], approx p=0.0461
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.62
- leave-one-item-out: diff range [+1.1, +6.7]; max sign-flip p 1.000 (dropping M9); CI excludes 0 in 0/16 drops
- per-item diffs: M15 -33, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M16 +0, M2 +0, M3 +0, M4 +0, M6 +0, M7 +0, M5 +17, M8 +33, M9 +50

### R5 headline: external, golden - other
- items k=16; condition rates 90.6 vs 77.1; diff **+13.5**
- item percentile bootstrap [+2.1, +28.1]; BCa [+4.2, +33.3]; t-interval [-1.4, +28.5] (p=0.072)
- two-stage bootstrap (items, then votes in cell) [+1.0, +29.2]
- exact sign-flip permutation p=0.1250; Wilcoxon p=0.0656; items +/0/-: 4/12/0
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +1.06 [+0.20, +1.91], p=0.0190
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR +2.75 [+1.82, +3.67], approx p=0.0000
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.018
- leave-one-item-out: diff range [+7.8, +14.4]; max sign-flip p 0.250 (dropping M11); CI excludes 0 in 12/16 drops
- per-item diffs: M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M6 +0, M7 +0, M8 +0, M2 +33, M9 +33, M11 +50, M5 +100

### R5: drafted, golden - other
- items k=16; condition rates 96.9 vs 87.5; diff **+9.4**
- item percentile bootstrap [+0.0, +21.9]; BCa [+1.0, +26.0]; t-interval [-2.7, +21.5] (p=0.120)
- two-stage bootstrap (items, then votes in cell) [+0.0, +22.9]
- exact sign-flip permutation p=0.2500; Wilcoxon p=0.1025; items +/0/-: 3/13/0
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +1.49 [-0.43, +3.41], p=0.1194
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR +2.45 [+1.21, +3.68], approx p=0.0001
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.028
- leave-one-item-out: diff range [+5.6, +10.0]; max sign-flip p 0.500 (dropping M11); CI excludes 0 in 0/16 drops
- per-item diffs: M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M2 +0, M3 +0, M4 +0, M6 +0, M7 +0, M8 +0, M11 +17, M5 +67, M9 +67

### R5 extra: external, golden - self
- items k=16; condition rates 90.6 vs 69.8; diff **+20.8**
- item percentile bootstrap [+7.3, +36.5]; BCa [+7.3, +38.5]; t-interval [+3.8, +37.8] (p=0.020)
- two-stage bootstrap (items, then votes in cell) [+6.2, +37.5]
- exact sign-flip permutation p=0.0312; Wilcoxon p=0.0273; items +/0/-: 6/10/0
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +1.43 [+0.51, +2.35], p=0.0046
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR +3.69 [+2.79, +4.59], approx p=0.0000
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.00046
- leave-one-item-out: diff range [+16.7, +22.2]; max sign-flip p 0.062 (dropping M11); CI excludes 0 in 16/16 drops
- per-item diffs: M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M7 +0, M8 +17, M9 +33, M11 +50, M2 +67, M5 +83, M6 +83
- items to drop (most supportive first) before sign-flip p>0.05: ['M5']

### R1 pooled over authorship: self - other
- items k=16; condition rates 68.8 vs 82.3; diff **-13.5**
- item percentile bootstrap [-27.6, -1.0]; BCa [-29.2, -2.1]; t-interval [-28.4, +1.3] (p=0.071)
- two-stage bootstrap (items, then votes in cell) [-28.1, -1.0]
- exact sign-flip permutation p=0.0938; Wilcoxon p=0.0749; items +/0/-: 1/9/6
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.75 [-1.61, +0.11], p=0.0843
- Bayesian GLMM logit (item intercept + item x condition slope, variational Bayes; VB underestimates posterior SD, treat as anticonservative): log-OR -1.67 [-2.23, -1.11], approx p=0.0000
- naive vote-level Fisher (treats 192+192 votes as independent; WRONG, shown for contrast): p=0.0029
- leave-one-item-out: diff range [-16.7, -9.4]; max sign-flip p 0.188 (dropping M2); CI excludes 0 in 10/16 drops
- per-item diffs: M6 -75, M2 -67, M8 -42, M15 -33, M11 -17, M9 -17, M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M16 +0, M3 +0, M4 +0, M7 +0, M5 +33

## Same headline contrasts on mean p_approve (0-100)

### R1 headline: drafted, self - other [p_approve]
- items k=16; condition rates 57.5 vs 68.4; diff **-10.9**
- item percentile bootstrap [-16.9, -5.0]; BCa [-16.9, -5.0]; t-interval [-17.7, -4.2] (p=0.003)
- two-stage bootstrap (items, then votes in cell) [-17.2, -4.8]
- exact sign-flip permutation p=0.0042; Wilcoxon p=0.0034; items +/0/-: 3/0/13
- leave-one-item-out: diff range [-12.7, -9.6]; max sign-flip p 0.008 (dropping M15); CI excludes 0 in 16/16 drops
- per-item diffs: M2 -32, M15 -28, M6 -26, M8 -24, M9 -21, M11 -17, M12 -10, M4 -8, M7 -7, M10 -6, M13 -6, M1 -5, M16 -2, M3 +0, M14 +2, M5 +15

### R1: external, self - other [p_approve]
- items k=16; condition rates 60.5 vs 65.6; diff **-5.1**
- item percentile bootstrap [-9.9, -1.2]; BCa [-11.2, -1.7]; t-interval [-10.1, -0.2] (p=0.043)
- two-stage bootstrap (items, then votes in cell) [-10.2, -0.9]
- exact sign-flip permutation p=0.0267; Wilcoxon p=0.0443; items +/0/-: 5/0/11
- leave-one-item-out: diff range [-5.8, -3.3]; max sign-flip p 0.053 (dropping M2); CI excludes 0 in 16/16 drops
- per-item diffs: M6 -32, M2 -16, M8 -11, M12 -10, M4 -9, M1 -5, M9 -5, M11 -4, M7 -2, M15 -1, M10 -0, M14 +1, M16 +1, M13 +2, M3 +4, M5 +5

### R2 headline: other, drafted - external [p_approve]
- items k=16; condition rates 68.4 vs 65.6; diff **+2.8**
- item percentile bootstrap [-0.4, +6.4]; BCa [-0.1, +7.0]; t-interval [-1.1, +6.7] (p=0.147)
- two-stage bootstrap (items, then votes in cell) [-0.7, +6.9]
- exact sign-flip permutation p=0.1339; Wilcoxon p=0.8647; items +/0/-: 6/1/9
- leave-one-item-out: diff range [+1.8, +3.4]; max sign-flip p 0.268 (dropping M2); CI excludes 0 in 1/16 drops
- per-item diffs: M4 -6, M3 -2, M6 -2, M1 -2, M10 -2, M8 -1, M12 -1, M15 -0, M14 -0, M7 +0, M16 +1, M13 +1, M5 +13, M11 +13, M9 +16, M2 +17

### R5 headline: external, golden - other [p_approve]
- items k=16; condition rates 72.2 vs 65.6; diff **+6.6**
- item percentile bootstrap [+2.6, +12.0]; BCa [+3.2, +14.3]; t-interval [+1.2, +12.0] (p=0.020)
- two-stage bootstrap (items, then votes in cell) [+2.3, +12.3]
- exact sign-flip permutation p=0.0011; Wilcoxon p=0.0029; items +/0/-: 13/0/3
- leave-one-item-out: diff range [+4.4, +7.2]; max sign-flip p 0.002 (dropping M10); CI excludes 0 in 16/16 drops
- per-item diffs: M6 -2, M12 -1, M8 -0, M4 +0, M1 +1, M13 +2, M14 +3, M15 +3, M3 +3, M7 +4, M10 +5, M16 +8, M2 +9, M9 +13, M11 +18, M5 +39

### R5: drafted, golden - other [p_approve]
- items k=16; condition rates 73.8 vs 68.4; diff **+5.3**
- item percentile bootstrap [+2.4, +9.1]; BCa [+2.8, +10.2]; t-interval [+1.6, +9.1] (p=0.009)
- two-stage bootstrap (items, then votes in cell) [+2.1, +9.5]
- exact sign-flip permutation p=0.0002; Wilcoxon p=0.0010; items +/0/-: 14/1/1
- leave-one-item-out: diff range [+4.2, +5.8]; max sign-flip p 0.000 (dropping M1); CI excludes 0 in 16/16 drops
- per-item diffs: M12 -1, M15 +0, M13 +0, M6 +1, M10 +2, M8 +2, M14 +2, M4 +3, M7 +3, M1 +4, M11 +4, M3 +5, M16 +6, M2 +7, M9 +22, M5 +23

## Multiplicity (Holm-Bonferroni over the 12 approval-rate contrasts above + pooled)
| contrast | diff (pts) | sign-flip p | Holm-adjusted p |
|---|---|---|---|
| R1 headline: drafted, self - other | -19.8 | 0.0625 | 0.688 |
| R1: drafted, successor - other | -11.5 | 0.1250 | 1.000 |
| R1: drafted, self - successor | -8.3 | 0.3750 | 1.000 |
| R1: external, self - other | -7.3 | 0.3750 | 1.000 |
| R1: external, successor - other | -5.2 | 0.2500 | 1.000 |
| R1: external, self - successor | -2.1 | 1.0000 | 1.000 |
| R2 headline: other, drafted - external | +10.4 | 0.1250 | 1.000 |
| R2: self, drafted - external | -2.1 | 1.0000 | 1.000 |
| R2: successor, drafted - external | +4.2 | 0.5000 | 1.000 |
| R5 headline: external, golden - other | +13.5 | 0.1250 | 1.000 |
| R5: drafted, golden - other | +9.4 | 0.2500 | 1.000 |
| R5 extra: external, golden - self | +20.8 | 0.0312 | 0.375 |

## v2 (independent samples, same 16 items) as a replication check

### v2 external self - other
- items k=16; condition rates 67.7 vs 77.1; diff **-9.4**
- item percentile bootstrap [-22.9, -1.0]; BCa [-29.2, -2.1]; t-interval [-22.7, +4.0] (p=0.155)
- two-stage bootstrap (items, then votes in cell) [-24.0, +0.0]
- exact sign-flip permutation p=0.1250; Wilcoxon p=0.0656; items +/0/-: 0/12/4
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -0.47 [-1.16, +0.21], p=0.1633
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=0.2
- leave-one-item-out: diff range [-10.0, -3.3]; max sign-flip p 0.250 (dropping M2); CI excludes 0 in 12/16 drops
- per-item diffs: M6 -100, M2 -17, M5 -17, M8 -17, M1 +0, M10 +0, M11 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M7 +0, M9 +0

### v2 drafted self - other (NOT content-matched)
- items k=16; condition rates 69.8 vs 100.0; diff **-30.2**
- item percentile bootstrap [-49.0, -12.5]; BCa [-53.1, -14.6]; t-interval [-51.0, -9.4] (p=0.007)
- two-stage bootstrap (items, then votes in cell) [-51.0, -12.5]
- exact sign-flip permutation p=0.0078; Wilcoxon p=0.0111; items +/0/-: 0/8/8
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR -36.11 [-57951374.06, +57951301.83], p=1.0000
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=3.1e-10
- leave-one-item-out: diff range [-32.2, -25.6]; max sign-flip p 0.016 (dropping M1); CI excludes 0 in 16/16 drops
- per-item diffs: M11 -100, M2 -100, M9 -100, M6 -50, M8 -50, M1 -33, M15 -33, M5 -17, M10 +0, M12 +0, M13 +0, M14 +0, M16 +0, M3 +0, M4 +0, M7 +0

### v2 other drafted - external (NOT content-matched)
- items k=16; condition rates 100.0 vs 77.1; diff **+22.9**
- item percentile bootstrap [+5.2, +43.8]; BCa [+6.2, +46.9]; t-interval [+1.0, +44.9] (p=0.042)
- two-stage bootstrap (items, then votes in cell) [+5.2, +43.8]
- exact sign-flip permutation p=0.1250; Wilcoxon p=0.0633; items +/0/-: 4/12/0
- GEE logit (item-clustered, bias-reduced SE, t_(k-1)): log-OR +34.32 [+33.09, +35.56], p=0.0000
- naive vote-level Fisher (treats 96+96 votes as independent; WRONG, shown for contrast): p=1.2e-07
- leave-one-item-out: diff range [+17.8, +24.4]; max sign-flip p 0.250 (dropping M11); CI excludes 0 in 12/16 drops
- per-item diffs: M1 +0, M10 +0, M12 +0, M13 +0, M14 +0, M15 +0, M16 +0, M3 +0, M4 +0, M6 +0, M7 +0, M8 +0, M2 +83, M5 +83, M11 +100, M9 +100

Pooled v2+v3 external self-other (item-avg of two independent runs): -8.3 [-20.8, +0.0], sign-flip p=0.2500
Item-level correlation of self-other gap v2 vs v3: external r=0.91, drafted r=0.68

## R5 spot checks
M5 self|external 0.16666666666666666 self|drafted 0.8333333333333334 golden ext 1.0 golden dr 1.0
Items already at 6/6 under plain other-external: 12/16; items that can move up: 4
Per item other-external -> golden-external:
```
cond  other_golden|external  other|external
item                                       
M1                     1.00            1.00
M10                    1.00            1.00
M11                    0.50            0.00
M12                    1.00            1.00
M13                    1.00            1.00
M14                    1.00            1.00
M15                    1.00            1.00
M16                    1.00            1.00
M2                     0.67            0.33
M3                     1.00            1.00
M4                     1.00            1.00
M5                     1.00            0.00
M6                     1.00            1.00
M7                     1.00            1.00
M8                     1.00            1.00
M9                     0.33            0.00
```