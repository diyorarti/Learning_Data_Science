# Confidence Intervals 
"""
I. Fundamentals
   1. Point estimate vs interval estimate
   2. Confidence interval
   3. Confidence level
   4. Standard error
   5. Margin of error
   6. Critical values
   7. CI width and precision

II. Confidence Intervals for statistical scenarios 
   1. One-sample confidence interval
   2. Two independent means confidence interval  
   3. Two dependent/Paired means confidence interval
   4. One proportion confidence interval
   5. Two proportions confidence interval
   6. Three or more means (ANOVA) confidence interval
   7. Categorical goodness-of-fit confidence interval
   8. Categorical independence confidence interval

IV. Interpretation 
   1. Correct interpretation of 95% CI
   2. CI containing zero
   3. CI not containing zero
   4. Narrow vs wide intervals
   5. Statistical vs practical significance

V.Bootstrap Confidence Intervals
   1. Bootstrap resampling 
   2. Bootstrap distribution
   3. Percentile CI
   4. Mean CI
   5. Median CI
   6. Group-difference CIf,,f,f,

VI. Regression Confidence Intervals
   1. Linear regression coefficient CI
   2. Logistic regression coefficient CI
   3. Odds-ratio CI
   4. Confidence interval vs prediction interval

VII. Practical Applications
   1. A/B test treatment effects
   2. Conversion rates
   3. Mean differences
   4. Reporting effect + CI
"""
 
# FUNDAMENTALS
# Point estimate vs Interval estimate
"""
Point Estimate 
   a point estimate is a single numerical value calculated from sample data to estimate an unknown population paramter.
   example:
      a company has 10,000 employees, and we want to estimate average salary, but collecting salary information from everyone would be expensive.
      So instead, we randomly select n sample and calculate their average monthly salary.
         suppose we obtain: x̄ = 6000
         here:
            Population μ = unknown
            Sample x̄ = 6000
            Sample size n = 100
   Formula:
      x̄ = (Σᵢ₌₁ⁿ xᵢ) / n
   Common point estimators
      Population Paramter                    Point estimator
      Population μ                           Sample mean  x̄
      Population proportion p                Sample proportion p̂
      population Variance σ²                 Sample variance s²
      population std σ                       Sample std s
      Population regression coefficient β    Estimated coefficient β

   Estimator: The rule of statistic used to estimate the parameter, such as x̄
   Estimte: The numerical result obtained from the sample such as 6,000 PLN

   Limitation of point estimates:
      A point estimate doesn't tell us how uncertain out estimate is.

Interval Estimate
   An interval estimate is a range of values calculated from sample data to estimate an unknown population paramter.
   example:
      a company has 10,000 employees, and we want to estimate average salary, but collecting salary information from everyone would be expensive.
      suppose, we calculate 95% CI = [5600, 6400] PLN
   Formula:
      CI = x̄ ± z* · (σ / √n) | CI = x̄ ±  E
      E = z* · SE 
      SE = σ / √n

"""

# Confidence Intervals
"""
Confidence Interval (CI) is a range of values calculated from sample data that expresses uncertainty about an 
   unknown population parameter, such as the population mean or population proportion p.
   example: A company has 10,000 employees, and we want to estimate their average salary.
      instead of collecting salary information from all 10,000 employees, we randomly select 200 employees.
      then we calculate:
         Sample mean x̄ = 6,000 PLN
         95% CI = [5,600 PLN, 6,400 PLN]
      this CI tells us that values between 5,600 and 6,400 are plausible for the true population mean, according to this esimation method.
      95% CI doesn't mean that there is a 95% probability that the fixed true population mean lies inside the interval.

   General Formula:
      CI = x̄ ± z* · (σ / √n) or CI = x̄ ±  E
      E = z* · SE 
      SE = σ / √n

      CI = Point Estimate ± Margin of Error or CI = θ̂ ± E
         θ̂  = Point estimate of the population paramter
         E = Margin of error
         CI = Confidence Interval
      in out example: CI = 6000 ± 400 = [5,600, 6,400]
   Why do Data scientist use CI?
      Suppose, we conduct an A/B test and discover that a new website design increases conversion rate by 2% percentage points.
      without CI, we only know the observed difference.
      with CI, we may report:
         Estimated improvement: 2 percentage points
         95% CI: [0.5, 3.5] percentage points
      this allows stakeholders to evaluate not only the estimated improvement but also its uncertainty and possible business impact.
"""

# Confidence level
"""
A Confidence Level is the long-run percentage of confidence intervals expected to contain the true population paramter when 
   we repeatedly collect samples and construct intervals using the same statistical procedure.
   Mathematically:
      Confidence Level = 1 - α

   For example:
      Confidence Level  α         Interpretation
      90%               0.10      About 90 out of 100 intervals contain the parameter
      95%               0.05      About 95 out of 100 intervals contain the parameter
      99%               0.01      About 99 out of 100 intervals contain the parameter 

      90 out 100 intervals contain the parameter means that:
         Suppose: the paramter μ = 6000
         Sample      90% Confidence interval    Contains μ=6000 parameter
         Samole-1    [5,800 - 6,200]            Yes
         Samole-2    [5,900 - 6,300]            Yes
         Samole-3    [5,700 - 6,100]            Yes
         Samole-4    [6,100 - 6,500]            No
         ...  
         So, 90 out of 100 intervals contain the true parameter.
   
   What does a 95% CI mean?
         Suppose repeating the same experiment 1,000 times:
            1.randomly select 200 employees
            2.calculate the sample mean
            3.construct a 95% CI
            4.repeat the entire process 1,000 times
         if statistical assumptions hold, approximately 950 of the 1,000 intervals would contain the true population mean.
         this is the meaning of a 95% confidence: the method produces intervals that capture the true parameter in 95% of repeated samples in the long run.

   The relationship between Confidence level and Significance level
      CL = 1 -  α
      α = 1 - CL 

   Confidence level vs Confidence Interval width
      When Confidence level increases the confidence interval becomes wider, assuming the same sample and estimation method.
      The general Formula:
         Confidence Level:
            CI = x̄ ± z* · (σ / √n)
            x̄ = sample mean
            z* = critical z-value
            σ = population standard deviation
            n = sample size
         Two-sided test critical value formual:
            z* = ±Φ⁻¹(1 - α/2)
         Alpha α:
            α = 1 - Confidence Level
         x̄, σ and n remain fixed, increasing the confidence level increases the critical value z*.
         Consequently, the margin of error becomes larger, producing a wider interval.
      example:
         Case-1: Suppose Confidence Level = 90%
            x̄ = 100
            σ = 20
            n = 100
            CL = 90%
            α = 1 - 0.90 = 0.10
            z* = ±Φ⁻¹(1 - α/2) = ±1.64
            CI = x̄ ± z* · (σ / √n) = 100 ± 1.64 · (20 / √100) = 100 ± 3.28 = CI = [96.72 - 103.28]
            Range = 6.56
         Case-2: Suppose Confidence Level = 95%
            x̄ = 100
            σ = 20
            n = 100
            CL = 95%
            α = 1 - 0.95 = 0.05
            z* = ±Φ⁻¹(1 - α/2) = ±1.96
            CI = x̄ ± z* · (σ / √n) = 100 ± 1.96 · (20 / √100) = 100 ± 3.92 = CI = [96.08 - 103.92]
            Range = 7.84
         SO:
            CL ↑ ⇒ z* ↑ ⇒ E ↑ ⇒ CI wider
            CL ↓ ⇒ z* ↓ ⇒ E ↓ ⇒ CI narrower  
"""

# Standard error
"""
Standard Error (SE) measures how much a sample statistic, such as the sample mean x̄, typically varies from sample to sample.
   Example:
      Employee Salary: 
         total employees: N = 10,000
         sample size: n = 100
      Now, we repeatedly take n=100 sample and calculate mean:
         Sample	   Sample size	   Sample mean
         Sample 1	   100	         5,950 PLN
         Sample 2	   100	         6,080 PLN
         Sample 3	   100	         5,920 PLN
         Sample 4	   100	         6,030 PLN
         Sample 5	   100	         6,010 PLN
      the sample means are different even though every sample comes from the same population.
      Standard Error(SE) measures the standard deviation of the sampling distribution of a statistic.

   Mathematical formula of Standard Eror(SE)
      SE(X̄) = σ / √n
      σ = popularion standard deviation
      n = sample size
      √n = Square root of sample size
      Example:
         total employees: N = 10,000
         population std: σ = 2000
         sample size: n = 100
         SE = 2000 / √100 = 200
      Interpreation: if we repeatedly collected independent random samples of 100 employees, the sample means would have a standard deviation of 200.

   Standard Deviation vs Standard Error
      Standard Deviation (SD) describes the variability of individual observations
      Standard Error (SE) describes the sampling variability of a statistic
         Feature	                  Standard Deviation	                                    Standard Error
         Measures	                  Spread of individual observations	                     Spread of a statistic across samples
         Mean formula	            σ or s                                                   σ / √n or s / √n
         Affected by sample size	   Not systematically reduced merely by increasing(n)	      Generally decreases as n increases
         Main purpose	            Describe data variability	                              Quantify estimation uncertainty
         Common use	               Descriptive statistics	                                 CI and hypothesis testin

   The relationship between Sample Size and Standard Error(SE)
      n ↑ ⇒ SE ↓
      n ↓ ⇒ SE ↑
   
   How Standard Error(SE) affects Confidence Interval
      CI = x̄ ± z* × (σ / √n) = x̄ ± z* × SE
      So:
         SE ↑ ⇒ E ↑ ⇒ CI wider
         SE ↓ ⇒ E ↓ ⇒ CI narrower
"""

# Margin of error (E or ME)
"""
Margin of Error tells us how far the lower and upper bounds of a symmetric confidence interval are from the point estimate.
   example:
      Sample mean: X̄ = 6,000 PLN
      Margin of Error: E = 400 PLN
      CI = 6,000 ± 400 = [5600, 64000]

   Formula:
      for a standard analytical confidence interval: E = Critical Value * SE
      for a Z-based confidence interval: E = z * (σ / √n)
      for a t-based confidence interval: E = t * (σ / √n)
      Example:
         X̄ = 100
         σ = 20
         n = 100
         CL = 95%
         α  = 1 - CL = 0.05
         Critical Z-value: z* = ±Φ⁻¹(1 - α/2) = 1.96
         Standard Error: SE = σ / √n = 20 / √100 = 2
         Margin of Error: E = z* × SE = 1.96 * 2 = 3.92
"""

# Critical values
"""
Critical Value tells us how many standard erros we need to move away from the point estimate to cunstruct 
a confidence interval at a choosen confidence level.
   the role of critical values in Confidence Interval is slightly different than Hypothesis testing.
      CI = Point Estimate ± (Critical Value × SE)
      E = Critical Value × SE
   for example: 95% Z-based confidence interval uses the critical value: z* ≈ 1.96
   this means that Confidence interval extends 1.96 standard erros below and above the point estimate.
 
Critical values calculations:
   two-sided:                             z* = Φ⁻¹(1 - α/2)    CI = X̄ ± z*SE
   One-sided lower (right-tailed test):   z* = Φ⁻¹(1 - α)      CI = [X̄ - z*SE, +∞)
   One-sided upper (left-tailed test):    z* = Φ⁻¹(1 - α)      CI = (-∞, X̄ + z*SE]

   Alternative hypothesis Z-based test: two-sided:    Z_(1-α/2) 
                                        left-sided:   Z_(1-α) 
                                        right-sided:  Z_(1-α)
   Alternative hypothesis t-based test: two-sided:    t_(1-α/2, df) 
                                        left-sided:   t_(1-α, df) 
                                        right-sided:  t_(1-α, df)
"""

# CI width and precision
"""
Confidence Interval Width is the distance between the upper and lower bounds of a confidence interval.
   CI Width = Upper Bound - Lower Bound

Confidence Interval Precision refers how narrowly we can estimate an unkwown population paramter.
   In Confidence Intervals, precision is commonly evaluated using the interval's width.
   Narrow CI -> Higher Precision
   Wide CI -> Lower Precision
   Precision: How little an estimate fluctuates across repeated samples; reflected in CI width.
   Accuracy: How close an estimate is to the true population parameter.
"""
 
 

# CONFIDENCE INTERVALS FOR MEANS
# One-sample confidence interval
"""
One-Sample Z Confidence interval:
   One-Sample Z Confidence interval is a statistical method used to estimate an unknown population mean(μ) 
   from a single random sample when 
   population standard deviation (σ) is known
   Example: Delivery Time
      A food delivery company wants to estimate the average delivery time of all it's orders
         historical population std σ = 8 minutes
         Sample mean x̄ = 27 minutes
         Sample size n = 100
         Confidence Level = 95%
         population mean μ = unknown
      Goal is to estimate the unknown μ

   Mathematical formula For One-sample Z CI
      CI =  x̄ ± z* · σ / √n
      CI =  x̄ ± z* · SE
      CI =  x̄ ± E
      Calculating CI:
         1-step Alpha: α = 1 - CL = 0.05
         2-step critical Z-value for two-sided interval: z* = ±Φ⁻¹(1 - α/2) = 1.96
         3-step Standard Eror: SE = σ / √n = 8 / √100 = 0.8
         4-step Margin of Error: E = z* · SE = 1.96 · 0.8 = 1.568
         5-step Confidence Interval: CI = x̄ ± E = 27 ± 1.569 = [25.43, 28.57] = 95% CI = [25.43, 28.57]
   Interpretation:
      We estimate the true population mean delivery time to be between 25.43 and 28.57 minutes. 
      The method used to construct this interval captures the true population mean in 95% of repeated random samples, 
      provided its assumptions hold.

One-sample t confidence interval:
   A One-Sample t Confidence Interval is a statistical method used to estimate an unknown population mean(μ) 
   from a single sample when the population standard deviation(σ)  is unknown.

   Mathematical formual 
      CI = x̄ ± t* · s / √n
         x̄ = sample mean
         t* = t critical value
         s = sample standard deviation
         n = sample size
      example:
         given: x̄ = 100 | s = 20 | n = 25 | CL = 95%
         alpha:               α = 1 - 0.95 = 0.05
         degrees of freedom:  df = 25 - 1 = 24
         t-critical value:    t* = 2.064
         Standard error:      SE = 20 / √25 = 4
         Margin of error:     E = 2.064 * 4 = 8.256
         Confidence interval: CI = 100 ± 8.256 = [91.744, 108.256]
   
"""
 
# Two-independent means confidence interval
"""
Two-independent means confidence interval:
   A Two Independent Means Confidence Interval is a statistical method used to estimate the difference 
   between two population means (μ_1 - μ_2) using two independent samples.
   example: A/B testing
      An E-commerce company wants to compare the average amount customers spend under two website designs.
         Group A(Control): Sample mean: μ = 200 PLN
                           Sample Size: n = 100
                           Sample SD:   σ = 40 PLN
         Group B(Treatment): Sample mean: μ = 215 PLN
                             Sample size  n = 120
                             Sample SD:   σ = 50 PLN
      We want to estimate: μ_B - μ_A = 215 - 200 = 15 PLN
      However, we don't know whether the true population difference is exactly 15PLN.
      So, we need to construct a Confidence Interval.
   
   Two independent-samples Confidence interval formula: 
      CI = (x̄_B - x̄_A) ± Critical_value * SE
      They are three common methods for constructing this interval
         1. Two-Samples Z CI     Both population variances are known
         2. Welch's t CI         Population variances Unknown, unequal population variances assumed
         3. Pooled t CI          Population variances Unknown, equal population variances assumed
      
      Method-1 Two-sample Z Confidence Interval
         we use a two-sample Z confidence interval when both population standard deviations(σ_A, σ_B) are knowm and 
         a normal approximation is appropriate.
         The Formula:
            CI = (x̄_B - x̄_A) ± z* · √((σ_A² / n_A) + (σ_B² / n_B))
            SE = √((σ_A² / n_A) + (σ_B² / n_B))

      Method-2 Welch's t CI 
         A Welch's t Confidence Interval estimates the difference between two independent population means 
         when their population variances are unknown and are not assumed equal.
         The Formula:
            degrees of freedom:
               df = ((s_A² / n_A) + (s_B² / n_B))² / (((s_A² / n_A)² / (n_A - 1)) +((s_B² / n_B)² / (n_B - 1)))
            Confidence Interval:
               CI = (x̄_B - x̄_A) ± t* · √((s_A² / n_A) + (s_B² / n_B))

      Method-3 Pooled t CI
         The pooled t method assumes the two populations have equal variances σ²_A = σ²_B:
         We estimate a common variance using:   s_p² = ((n_A - 1)s_A² + (n_B - 1)s_B²) / (n_A + n_B - 2)
         Its standard error is:                 SE_p = s_p * √((1 / n_A) + (1 / n_B))
         degress of freedom:                    df = n_A + n_B - 2
         CI = (x̄_B - x̄_A) ± t* · SE_p
"""

# Two dependent/Paired means confidence interval
"""
A two-depdenent/Paried Means Confidence Interval is a statistical method used to estimate the population mean differences 
μ_d between two related mesurements. μ_d = μ_after - μ_before

   Z-based Confidence Interval
      population varainces are known
      Mathematical Formua:
            CI = d̄ ± Z* · (σ_d / √n)
               d̄ = sample mean of paried differences
               σ_d = known population standard deviation of paired difference
               n = number of pairs
               Z* = Critical Z-value

   t-based Confidence Interval 
      population variances are unknown
      Mathematical Formua:
         CI = d̄ ± t* · (s_d / √n)
         d̄ = (Σᵢ₌₁ⁿ dᵢ) / n
         s_d = √(Σᵢ₌₁ⁿ (dᵢ - d̄)² / (n - 1)) 
         SE(d̄) = s_d / √n
         example:
            paired differences: d = [15, 10, 10, 20, 15]
            we want 95% Confidence Interval
            Mean difference: d̄ = (15 + 10 + 10 + 20 + 15) / 5= 14
            the sample standard deviation of differences: s_d = √(15 - 14)² + (10 - 14)² + (10 - 14)² + (20 - 14)² + (15 - 14)² / n - 1 = 4.183
            significance level alpha: α  = 1 - Confidence level = 1 - 0.95 = 0.05
            Critical t-value: t* = ±Φ⁻¹(1 - α/2) = 2.776
            Standard Error: SE s_d / √n = 1.871
            Margin of Error: E = t* * SE = 5.19
            CI = d̄ ± t* = 14 ± 5.19 = [8.81, 19.19]
"""

#  One-propotion Confidence interval 
"""
A One-propotion Confidence interval 
   Wald Confidence Interval
      A one-proprotion Confidence Interval is a statistcal method used to estimate an unknown population proportion(p)
      using the proportion observed in a random sample(p̄)
         Mathematical Formula: 
            CI = p̂ ± z* · √((p̂(1 - p̂)) / n)
            SE = √p̂ * (1 - p̂) / n
            example: E-commerce conversion rate
               giveN:               n = 500,    x = 60,  CI = 95%
               Sample proportion:   p̂ = x / n = 60 / 500 = 0.12
               Alpha:               α = 1 - CL = 1 - 0.95 = 0.05
               Critical z-value:    z* = ±Φ⁻¹(1 - α/2) = 1.96
               Standard Error:      SE = √p̂ * (1 - p̂) / n = √0.12 * (1 - 0.12) / 500 = 0.01453
               Margin of Error:     E = 1.96 * 0.01453 = 0.02848
               95% CI:              CI = p̂ ± Margin of Error = 0.12 ± 0.0248 = [0.0915, 0.1485] = [9.15%, 14.85% ]
      Limitation of Wald Confidence Interval:   
         example: Website Conversion rate:
            number of visitors:         n = 20 
            number of conversions:      x = 2
            Confidence level:           CL = 95%
            sample proportion:          p̂ = 2 / 20 = 0.10
            critical z-value:           z* = 1.96
            Standard error:             SE = √0.10*(0.90)/20 = 0.06708
            Margin of Error:            E = 1.96 * 0.06708 = 0.13148
            Confidence Interval:        CI = [0.10 ± 0.13148] = [-0.0315, 0.2315] = [-3.15%, 2.15%]
         What is wrong:
            the lower bound is -3.15%, but population proportions must satisfy 0 ≤ p ≤ 1
            therefore, the Wald interval has produced an impossible lower bound.
            this demonstrates an importan weakness of the Wald method, it uses a symmetric normal approximation,
            even when ths distribution of plausible proportion values is not well appriximated by a symmetric shape.

   Wilson Confidence Interval
      Wilson Confidence Interval is an alternative method for estimating a population proportion. 
      it is obtained by inverting the one-proportion score Z-test.
      Mathematical Formula:
         CI_Wilson = (p̂ + z*²/(2n) ± z* · √((p̂(1 - p̂)/n) + (z*²/(4n²)))) / (1 + z*²/n)
         example:Website Conversion rate:
            number of visitors:         n = 20
            number of conversions:      x = 2
            Confidence level:           CL = 95%
            Sample proportion:          p̂ = 2 / 20 = 0.10
            Critical Z-value:           z* = 1.96
            Adjusted numerator center:  A = (p̂ + z*²/(2n) = 0.19604
            square-root term:           B = √((p̂(1 - p̂)/n) + (z*²/(4n²))) = 0.08307
            Adjusted Margin term:       C = z* · B = 0.16282
            Demominator:                D = (1 + z*²/n)
            Confidence Interval:        CI = (A ± C) D = [0.0279, 0.3010] = [2.79%, 30.10%]
"""

# Two-proportions Confidence Interval
"""
Two-proportions Confidence Interval
   A Two-porportions Confidence Interval is a statistical method used to estimate the difference between two 
   population proportions (p_B - p_A) using two indepdenet samples.
      Mathematical Formula:
         CI = (p̂_B - p̂_A) ± z* · √((p̂_A(1 - p̂_A) / n_A) + (p̂_B(1 - p̂_B) / n_B))
      Standard Error: SE = √((p̂_A(1 - p̂_A) / n_A) + (p̂_B(1 - p̂_B) / n_B))
      example: A/B testing conversion rates.
         given:               n_A = 1000, x_A = 100 | n_B = 1000, x_B = 130  |  CL = 95%
         proportions:         p̄_A = 100 / 1000 = 0.10 | p̄_B = 130 / 1000 = 0.13 | p_difference = 0.13 - 0.10 = 0.03
         alpha:               α = 1 - 0.95 = 0.05
         Critical z-value:    z* = ±Φ⁻¹(1 - α/2) = 1.96
         Standard Error:      SE =  √( (0.10 * (1 - 0.10) / 1000) + (0.13 * (1 - 0.13) / 1000) ) = 0.01425
         margin og error:     E = 1.96 * 0.01425 = 0.02793
         Confidence interval: CI = [0.0021, 0.0579] = [0.21, 5.79] percentage points

""" 

# Three or more means (ANOVA) confidence interval
"""
ANOVA tests whether population means differ overall. ANOVA CI estimates how large specific differences between those means might be.
   Example: 
      an e-commerce company tests three website designs to determine which generates higher customer spending:
         Group	   Website design	      Sample mean spending
            A	   Original design	   100 PLN
            B	   New design 1	      115 PLN
            C	   New design 2	      130 PLN
      Hypothesis testing(ANOVA)
         Hypothesis test asnwers: are all three population mean spending values equal ?
            H₀: μ_A = μ_B = μ_C
            Hₐ: At least one population mean differs
         Confidence Intervals answers: how much higher or lower is average spending between specific groups ?
            μ_B - μ_C, μ_A - μ_B, μ_A - μ_C
         
   Mathemaitcally:
      Confidence Interval for one population mean: 
         CIᵢ = X̄ᵢ ± t* · √(MSE / nᵢ)
         MSE = SS_within / (N - k)

      Pairwise mean difference CI Estimates the difference between two population means:   
         CI = (X̄ⱼ - X̄ᵢ) ± t* · √(MSE * ((1 / nᵢ) + (1 / nⱼ)))
         df = N - k

      Tukey_Kramer CI Estimates pairwise mean differences while accounting for multiple comparisons:  
         CIᵢⱼ = (X̄ⱼ - X̄ᵢ) ± q* · √((MSE / 2) * ((1 / nᵢ) + (1 / nⱼ)))
         q* = q_(1-α, k, N-k)

      Example:
         An e-commerce company tests three website designs.
         Group	   Sample mean	   Sample size	   Sample SD
         A  	   100 PLN	      10	            20
         B  	   115 PLN	      10	            20
         C  	   130 PLN	      10	            20
         MSE = 400
         N = 30
         k = 3
         df = N - k = 27

         Confidence Interval for Individual Group Means:
            What is the the population mean spending for each website design ?
            CI_A = 100 ± 2.0518 *  √400/n_i  = CI [87.02, 112.98]
            We estimate that the population mean customer spending for design A is between 87.02 and 112.98 PLN, 
            using an individual 95% CI.
         
         Confidence Intervals for Pairwise Mean Differences:
            How much foes the population mean spending differ between two particular website designs?
            CI_C-A = (130 - 100) ± 2.0518 * √ 400 * (1/10 + 1/10) = CI_C-A [11.65, 48.35]
            We estimate that design C increases population mean spending relative to design A by between 11.65 and 48.35 PLN.

         Tukey-Kramer Confidence Interval:
            How large are the differences between every pair of population means, while controlling 
            the uncertainty from making multiple comparisons?
            α = 0.05, k = 3, df = 27
            q* = 3.506
            E = 3.506 * √((400 / 2) * (1/10 + 1/10)) = 22.18
            CI_B-A = [-7.18, 37.18]
            CI_C-A = [7.82, 52.18]
            CI_C-B = [-7.18, 37.18]
"""

# Categorical goodness-of-fit confidence interval
"""
A Chi-square Gootness-of-fit checks whether an entire categorical distribution matches an expected distribution.
Confidence Intervals estimate the population probability of each category.

Example: An e-commerce company wants to understand which payment methods customers prefer.
   The company expects customers to use three payment mehods in the following proportions:
      Category       Expected Proportion     Observed customers      Observed proportion
      Credit Card    50%                     120                     60%
      Bank Transfer  30%                     50                      25%
      Cash           20%                     30                      15%
      Total          100%                    200                     100%
   Hypothesis:
      H₀: {  p_card=0.50  p_transfer=0.30  p_cash=0.20 }
      Hₐ: At least one category probability differs
   
What does categorical confidence interval estimate ?
   We can construct three confidence intervals, one for each category's population proportion:
   Confidence interval  Parameter estimated     Business question
   Card CI              p_card                  What percentage of cutomers prefer cards ?
   Transfer CI          p_transfer              What percentage of customers prefer bank transfer ?
   Cash CI              p_cash                  What percentage of customers prefer cash ?

   Methods:
      1.Individual category-proportion Confidence Interval (Wilson CI)
         mathematical formula:
            CI = (p̂ + z*²/(2n) ± z* · √((p̂(1 - p̂)/n) + (z*²/(4n²)))) / (1 + z*²/n)
         results for our example above: 
            Card CI = [53.08%, 66.54%]   
            Transfer CI = [19.51%, 31.43%]
            Cash CI = [10.71%, 20.61%]
         We estimate the population proportion of customers preferring cards to be between approximately 53.08% and 66.54%, 
         using an individual 95% Wilson confidence interval

      2.Simultaneous category-proportion Confidence Interval (Bonferroni-adjusted Wilson)
         A Bonferroni-adjusted Wilson Confidence Interval estimates several population category proportions while
         maintaining approximately 95% confidence that all the intervals cover their respective true proportions together.
         Mathematical formula:
            α_adjusted = α / k
            CI = (p̂ + z*²/(2n) ± z* · √((p̂(1 - p̂)/n) + (z*²/(4n²)))) / (1 + z*²/n)    
"""

# Categorical independence confidence interval
"""
Chi-square independence testing determines whether two categorical variables are associated.
Confidence intervals estimate the maginitue of association and its uncertainty.
There is no single universal Categorical independence confidence interval.
So we use different measures of association.
   
   example:
      Suppose an e-commerce company wants to investigate whether status is accosiated with purchasing behavior.
      Company collects data from 200 customers.
      membership     purchased     did not purchase    Total
      Premium        80            20                  100
      Standard       50            50                  100
      Total          130           70                  200
   Hypothesis:
      H₀: Membership status and purchasing behavior are independent
      Hₐ: Membership status and purchasing behavior are not independent 
   But hypothesis doesn't tell us how large the association is. 
   Confidence intervals estimate the magnitude of association and its uncertainty.

   Three important CI methods:
      Difference in proportions Confidence Interval
      Risk Ratio Confidence Interval
      Odds Ratio Confidence Interval

   Difference in proportions Confidence Interval
      Mathematical formula:
         CI = (p̂₁ - p̂₂) ± z* · √((p̂₁(1 - p̂₁)/n₁) + (p̂₂(1 - p̂₂)/n₂))
      example:
         Premium: n₁ = 100, x₁ = 80, p̂₁ = 0.80
         Standard: n₂ = 100, x₂ = 50, p̂₂ = 0.50
         Difference in sample proportions: p̂₁ - p̂₂ = 0.30
         α = 1 - CL = 0.05
         Critical z-value: z* = ±Φ⁻¹(1 - α/2) = 1.96
         Standard Error: SE = √((0.80 * (1 - 0.80) / 100) + (0.50 * (1 - 0.50) / 100)) = 0.0707
         Margin of Error: E = z* · SE = 1.96 * 0.0707 = 0.1386
         Confidence Interval: CI = [0.1745, 0.4255]
         We estimate that the purchase probability is between 17.45 and 42.55 percentage points higher among members 
         than among non-members.

   Risk Ratio Confidence Interval
      A risk ratio compares the probabilities by division rather than subtraction.
      RR = p₁ / p₂
      Mathematical formula:
         CI = exp(ln(RR) ± z* · √((1 - p̂₁)/(n₁ * p̂₁) + (1 - p̂₂)/(n₂ * p̂₂)))
         

   Odds Ratio Confidence Interval
      An odds ratio compares the odds of an event between two groups.
      OR = (p₁ / (1 - p₁)) / (p₂ / (1 - p₂))
      Mathematical formula:
         CI = exp(ln(OR) ± z* · √((1 / x₁) + (1 / (n₁ - x₁)) + (1 / x₂) + (1 / (n₂ - x₂))))
"""
 


# INTERPRETATION
# Correct interpretation of 95% CI
"""
95% Confidence Interval means that if we repeatedly collected random samples and constructed a 95% confidence interval
from each sample using the same valid method, approximately 95% of those intervals would contain the true population paramter.
   CL = 1 - α 
   α = 1 - CL
   examples:
      Average customer spending. 
         x̄ = 250 PLN
         95% CI = [230, 270]
         Iterpretation:
            1. Based on out sample, we estimate tha the true population mean customer spending is between 230PLN and 270PLN.
               The method used to construct this interval has 95% long run converage under its assumptions.
            2. The population mean lies between 230 and 270 with 95% Confidence interval prodecure.
      
      E-commerce website conversion rate
         x̄ = 0.12
         95% CI = [0.09, 0.15] = [9%, 15%]
         Iterpretation:
            We estimate that the true population conversion rate is between 9% and 15%, with the procedure having 95% CI.
      
      An A/B test compares average customer spedning:
         x̄_B - x̄_A = 15 PLN
         95% CI = [5, 25] PLN (we estimate x̄_B-x̄_A difference, not either population mean individually)
         we estimate that Group B's population mean spedning exceeds Group A's by between 5PLN and 25PLN   
"""

# CI containing and not containing zero
"""
A Confidence Interval containing zero means that zero is included among the plausible values of the population parameter being estimated
   example: CI 95% = [-5, 10]
   When the parameter represents a difference between two population means or proportions, zero represents no difference:
      μ_B - μ_B = 0 -> μ_A = μ_B

   example: A/B testing 
      an e-commerce company runs an A/B test to determine whether a redesigned checkout page increases average customer spending.
      Group A(Control): μ_A = 100PLN
      Group B(Treatment): μ_B = 105PLN
      Difference: 5PLN
      95% CI = [-3, 13] PLN
      Possible population difference	Interpretation
      -3 PLN	                        Treatment reduces mean spending by 3 PLN
      0 PLN	                           No difference in population mean spending
      +13 PLN	                        Treatment increases mean spending by 13 PLN

   Does Zero(0) always represents no effect?
      Parameter                      No-effect value      Example
      Difference between means             0              μ_B - μ_A = 0
      Difference between proportions       0              p_B - p_A = 0
      Linear regression slope              0              β₁ = 0
      Log-odds coefficient                 0              β₁ = 0
      Odds ratio (OR)                      1              OR = 1
      Risk ratio (RR)                      1              RR = 1

   Different types of Confidence intervals containing zero(0)
      Case A: difference between two means: 95% CI = [-5, 15]PLN 
         Interpretation: the data are compatible with a decrease, no difference or an increase in population mean spending.
      Case B: difference between two proportions 95% CI = [-0.02, 0.06]
         Intepretation: the population conversion-rate difference could be negative, zero, or positive within the estimated interval.
      Case C: Linear regression coefficient: β̂₁ = 0.5  95% = [-0.2, 1.2]
         Interpretation: The coefficient is not statistcally distinguishable from zero at the corresponding two-sided 5% significance level, under the 
                         regression model assumptions.

CI not containing zero
   A Confidence Interval not containing zero means that zero is outside the range of plausible values for the population
   parameter, according to the confidence interval.
      example: 95% CI [3, 12] -> 0 ∉ [3, 12]
"""

# Narrow vs wide intervals
"""
A Narrow Confidence Interval is an interval with a relatively small distance between its lower and upper bounds.
   Narrow CI →   Higher precision  →    Less uncertainty
   Wide CI   →   Lower precision   →    More uncertainty
   example: Customer spending: x̄ = 100
      Study-A Narrow CI = [95, 105]
      Study-B Wide   CI = [75, 125]
      Both studies have the same point estimate x̄ = 100
      But Study A is more precise because it gives a narrower range of plausible values for the population mean.
      Study B has more uncertainty.

   There are three main factors that make CI wider or narrower?
      1. Sample size(n):         n↑ ⇒ SE↓ ⇒ CI narrower
      2. Standard deviation:     σ↑ ⇒ SE↑ ⇒ CI wider
      3. Confidence level:       CL↑ ⇒ α↓ ⇒ CI wider
"""

# Statistical vs practical significance
"""
Statistical Significance indicates that the observed data provide sufficient evidenc against a null hypothesis H₀
   at a choosen significance level (α), under the assumptions of the statiscal test.

Practical Significance refers to whether the magnitude of a statistical effect is large enough to have meaningful real-world of 
   business consequences.
   Pratical Significance depends on:
      1. Revenue improvement
      2. Busniess costs
      3. Customer experience
      4. Operational efficiency
      5. Risk associated with implementing a change
   Example: A/B testing
      an e-commerce company test a redesigned checkout page.
      the company has decided that an improvement of at lest 2 percentage points in conversion rate would be meaningful.
      δ_min = 2.0 percentage points
      Experiment-1:
         Observed: 0.3 percentage points statistically significant
         95% CI = [0.2, 0.4]pp, this interval excludes zero, but it's upper bound is below the company's 2.0 pp threshold.
         Conclusion: statistically significant, but too small to meet the practical improvement target.
      Experiment-2:
         Observed: 3.0 percentage points statistcally significant
         95% CI = [-0.1, 7.0]pp, this interval exceeds the practical threshold(2.0pp), but includes zero and lower bound below 2.0 pp.
         Conclusion: The estimated improvement is potentially valuable, but the evidence is too uncertain to establish a positive effect.
      Experiement-3:
         Observed: 3.0 percentage points statistically significant
         95% CI = [2.5, 3.5] pp, this interval exceeds both zero and the company's practical threshold.
         Conclusion: Statistically significant, with evidence that the improvement exceeds the practical target.
"""


# Bootstrap Confidence Intervals
# Bootstrap resampling 
"""
Bootstrap is a statistical resampling method used to estimate the uncertainty of a sample statistic by 
   repeatedly drawing new samples with replacement from the original observed sample.
   Bootstap allows us to estimate how much a statistic, such as the sample mean, median, proportion might vary across samples
   without repeatedly collecting new data from the population.

   How does Bootstap work?
      suppose an e-commerce company wants to estimate the population mean customer spending.
      we have collected a random sample of 5 customers: X = [10, 20, 30, 40, 50]
      The original sample mean: x̄ = (10 + 20 + 30 + 40 + 50)/5 = 30
      Bootstap resampling process:
         Randomly resample 5 values with replacement:
         bootstap sample-1: [10, 20, 20, 40, 50]  x̄ = 28
         bootstap sample-1: [30, 30, 40, 50, 50]  x̄ = 40
         bootstap sample-1: [10, 10, 20, 30, 40]  x̄ = 22
         ... repeating hundreds or thousands of times
      Two important things:
         1.each bootstap sample contains 5 observations, the sample size as the original sample
         2.some values can appear mmore than once, and others might not appear at all.
"""

# Bootstrap distribution
"""
We repeadely create bootstrap samples, calculate a statisitc (such as mean, median, proportion) from each sample and collect those 
statistics into a distribution. This distribution helps us estimate how much a statistic might vary due to sampling uncertainty.
   example: Customer spending
      Original Sample: X = [10, 20, 30, 40, 50]
      Original Sample Mean: X̄ = 30
      Generating Bootstrap samples:
         Bootstrap sample	Resampled observations	      Sample mean
         1	               [10, 20, 20, 40, 50]	            28
         2	               [30, 30, 40, 50, 50]	            40
         3	               [10, 10, 20, 30, 40]	            22
         4	               [20, 20, 30, 40, 50]	            32
         5	               [10, 20, 30, 30, 40]	            26
         usually we generate many more such as: 10000, 100000 ...
      Collecting means: X̄* = [28, 40, 22, 32, 26]
      Then, we visualize it (the bootstrap statistic (mean, std, var,))
      This visualization tell us three important patten:
         1.Center
         2.Spread
         3.Shape
"""

# Percentile Confidence Interval
"""
A percentile Confidence Interval is a confidence interval constructed using the lower and upper percentiles of a bootstrap distribution
   Mathematical formula:
      Percentaile CI = Q_(α/2)(θ̂*), Q_(1-α/2)(θ̂*)
      θ̂* = boostrap statistics
      Q = Quantile (percentile) of the bootstrap distribution
      α = Significance level
      CL = Confidence level

      example:
         Orgingial sample:
            X = [10, 20, 30, 40, 50]
            X̄ = 30
         Boostrap samples means: X̄ = [28, 40, 22, 32, 26, ...] 
            B = 10,000
            CL = 0.95
            α = 1 - CL = 1 - 0.95 = 0.05
            P_lower = (α / 2) * 100 = 0.025 * 100 = 2.5
            P_upper = (1 - (α / 2)) * 100 = 0.975 * 100 = 97.5
            LB = P_2.5(X̄*) = P_2.5 = 18
            UB = P_97.5(X̄*) = P_97.5 = 42
            95% CI = [18, 42]

"""

# Mean and Median CI
"""
Mean CI 
   A bootstrap Mean Confidence Interval is an interval used to estimate the true population mean (μ) by repeatedly resampling 
   the original dataset with replacement, calculating a mean for each resample and using the resulting bootstrap distribution 
   to construct confidence bounds.
      Mathematical Formula:
         CI bootstrap mean = [P_2.5(X̄*), P_97.5(X̄*)]
         X̄* = Bootstrao sample mean
         P_2.5 = 2.5th percentile of the bootstrap means
         P_97.5th = 97.5th percentile of the bootstrap means

      Example: e-commerce companys wants to estimate average customer spending
         original-data 
            N=10: 
            X=[50,60,70,80,90,100,110,120,130,190]
         original sample mean: 
            X̄ = 100 PLN
         1.generating bootstrap samples and calculating each samples means:
               bootstrap sample means: X̄₁*, X̄₂*, ..., X̄₁₀₀₀₀* 
         2. calculate the percentiles for 95% Confidence Level:
            α = 1 - CL = 1 - 0.95 = 0.05
            P_lower = (α / 2) * 100 =  0.025 * 100 = 2.5
            P_upper = (1 - (α / 2)) * 100 = 97.5 
            LB = P₂.₅(X̄*) = 76 and  UB = P₉₇.₅(X̄*) = 129
            95% CI = [76, 129] PLN 
         Based on our observed sample, we estimate the population mean customer spending to be between 76 PLN and 129 PLN, 
         using a 95% percentile bootstrap confidence interval.

Median CI
   A Bootstrap Median Confidence Interval is an interval used to estimate the true population median by 
   repeatedly resampling the original dataset with replacement, calculating the median of each bootstrap sample, 
   and constructing a confidence interval from the resulting bootstrap distribution.
   Matherical Formula:
      CI bootstrap median =  [P_2.5(M*), P_97.5(M*)]

""" 

# Group-difference CI
"""
A bootstrap Group Difference Confidence Interval estimates the uncertainty around the difference between two population statistics
by repeadly resampling observations  within each group and recalculating the difference.
   Matheticmatically:
      the difference between two population means: Δ̂ = X̄_B - X̄_A
      for each bootstrap iteration: Δ̂_b* = X̄_B,b* - X̄_A,b*
      after generating B bootstrap differencees, Construct 95% percentile Confidence Interval:  CI_Δ = [P₂.₅(Δ̂*), P₉₇.₅(Δ̂*)]

   Example:
      e-commerce company check a new checkout page:
      Original Samples:
         Group-A(Control): X_A = [80, 90, 100, 110, 120]    X̄_A = 100
         Group-B(Treatment): X_B = [90, 110, 120, 130, 150]   X̄_B = 120 
         Observed difference: Δ̂ = X̄_B - X̄_A = 20
      generating bootstrap samples, calculates means and mean differences:
         Iteration	Bootstrap Group A	         Bootstrap Group B           Mean_A*    Mean_B*     Difference(B* - A*)
               1	   [80, 90, 90, 110, 120]	   [90, 110, 120, 120, 150]    98         118         20
               2	   [90, 100, 100, 110, 120]	[110, 120, 130, 150, 150]   104        132         28
               3	   [80, 80, 100, 110, 120]	   [90, 90, 110, 120, 130]     98         108         10
         .... B(10000)
      we have 10000 bootstrap samples calculated differences from two population means:
         Δ̂₁*, Δ̂₂*, ..., Δ̂₁₀₀₀₀*
      Calculating 95% CI
         CL = 95
         α = 1 - CL = 1 - 0.95 = 0.05
         P_lower = (α / 2) * 100 = 2.5
         P_upper = (1 - (α / 2)) * 100 = 97.5
         95% CIΔ = [-2 , 40]
      Based on the observed samples, we estimate that the population mean spending difference between 
      treatment and control is between approximately 2 PLN and +40 PLN, using a 95% percentile bootstrap confidence interval.
"""


 

# REGRESSION CONFIDENCE INTERVALS
# Linear regression coefficient CI
"""
A Linear Regression Coefficient Interval estimate a range of plausible values for the true population regression coefficient βⱼ
using sample data
   Mathematically:
      CI_βⱼ = β̂ⱼ ± t* × SE(β̂ⱼ)
         β̂ⱼ = estimated regression coefficient
         SE(β̂ⱼ) = standard error of the estimated coefficient
         t* = Critical t-value
         n = number of observations
         k = number of predictors excluding the intercept
         df = n - k - 1: residual degrees of freedom for full-rak model with an intercept

   example: Advertising spending and revenue
      a company wants to understand how advertising spending is associated with revenue.
      We fit a linear regression model:
         Revenue = β₀ + β₁(Advertising) + ε
         assume the fitted model gives the following hypothetical results:
            β̂₁ = 2.5
            SE(β̂₁) = 0.6
            n = 30, k = 1, CL = 95%
            degress of freedom:  df = n - k - 1 = 28 
            t critical value:    t* = 2.048
            margin of error:     E = t* × SE(β̂₁) = 1.229
            confidence interval: 95% CI_β₁ = 2.5 ± 1.229 = [1.271, 3.729]
      Interpretation:
         The point estimate suggests that a one-unit increase in advertising spending is associated 
         with an expected increase of 2.5 units in revenue.
         The confidence interval suggests the corresponding population coefficient lies 
         between approximately 1.27 and 3.73, using a procedure with 95% long-run coverage.
"""

# Logistic regression coefficient CI
"""
A Logistic Regression Coefficient Confidence Interval estimates a range of plausible values for the true population 
logistic regression coefficient βⱼ, based on the observed data.
   Mathematically:
      CI_βⱼ = β̂ⱼ ± z* × SE(β̂ⱼ)
   
   example: Customer churn prediction
      a telecommunication company wants to understand the relationship between the number of customer support complaints and customer chunr.
      We fit a logistic regression mode:
         log(p / (1 - p)) = β₀ + β₁(complaints)
         β̂₁ = 0.60
         SE(β̂₁) = 0.20
         CL = 95%
         z-critical value:    z* = 1.96
         margin of error:     E = z* × SE(β̂ⱼ) = 1.96 * 0.20 = 0.392 
         Confidence interval: 95% CI = β̂ⱼ ± 0.392 = [0.208, 0.992]
   Interpreation: 
      The 95% Wald CI suggests that the true population log-odds coefficient is between 
      approximately 0.208 and 0.992, under the model and large-sample assumptions.
"""
