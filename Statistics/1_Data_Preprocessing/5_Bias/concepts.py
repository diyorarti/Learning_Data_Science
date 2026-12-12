# Bias
"""
1. Fundamentals
    Bias Definition
    Bias vs Random Error
    Bias vs Variance
    Sample Representativeness
    Sources of Bias

2. Types of Bias
    Selection Bias
    Sampling Bias
    Undercoverage Bias
    Self-Selection Bias
    Nonresponse Bias
    Attrition Bias
    Survivorship Bias
    Measurement Bias
    Response Bias
    Social Desirability Bias
    Recall Bias
    Interviewer Bias
    Confirmation Bias
    Omitted Variable Bias
    Confounding
    Data Leakage
    Publication and Reporting Bias
    Multiple Testing and P-Hacking

3. Detecting and Evaluating Bias
    Sample vs. Population Comparison
    Missingness and Nonresponse Analysis
    Descriptive Statistics and Visualization
    Standardized Mean Difference
    Chi-Square Test
    Two-Sample T-Test
    Regression Diagnostics
    Hypothesis Testing
    Sensitivity Analysis

4. Preventing and Mitigating Bias
    Sampling Design
    Survey Design
    Missing Data Handling
    Outlier Investigation
    Stratification and Sample Weighting
    Data Leakage Prevention
    Confounder Adjustment
    Reporting Limitations

5. Python Practice
    Sampling Bias Exercise
    Nonresponse Bias Exercise
    Survivorship Bias Exercise
    Omitted Variable Bias Exercise
    Complete Bias Case Study
"""

# FUNDAMENTALS
# Bias Definition
"""
Bias Definition
    Bias is systematic error in data collection, sampling, measurement, analysis, or interpretatin that can lead to 
    inaccurate or misleading conclusions about a population or a relationship.
    Example: Customer Sactisfaction Survey
        An E-commerce company has 10,000 customers and wants to estimate customer satifaction:
        Customer satisfaction survey:
            Actual population satisfaction: 60%  6000/10,000
            Survey estimate:                85%  850/1000 respondents
        What went wrong ?
            Suppose the company sends its survey only to customers who recently left positive reviews.
            These customers are more likely to be satisfied than the overall customer population.
            Therefore, the survey systematically overrepresents satisfied customers. This is an example of selection bias.
            The company might incorrectly conclude that 85% of all customers are satisfied, 
            even though the actual population satisfaction rate is 60%.

    Mathematical Defination of Bias:
        Bias(θ̂) = E[θ̂] - θ
            θ̂  = estimator of the population parameter 
            E[θ̂] = expected value of the estimator across repeated samples
            θ = true population parameter
        Interpretation:
            Bias(θ̂) = 0     Unbiased estimator
            Bias(θ̂) > 0     Overestimates the parameter on average
            Bias(θ̂) = 0     Underestimates the parameter on average
"""

# Bias vs Random Error
"""
Random Error(Sampling Variability) is the unpredictable variation an statistical estimates that occurs due to chance, 
even when data collect and analysis are unbiased.
    It causes estimates to fluctuate around their expected value.
    It can arise because different random samples contain different observations
    Increasing the sample size generally reduces random sampling error.
    
    Mathematical Comparisation:
        θ̂ - θ = (E[θ̂] - θ) + (θ̂ - E[θ̂]) 
            Bias:           E[θ̂] - θ)
            Random Error:   θ̂ - E[θ̂]
            Estimator:      θ̂ 
            Expected value of estimator: E[θ̂]
            true population parameter:   θ    

    Practical example:
        e-commerce company's actual average customer speding is $100.
        A data scientist collects a sample of 100 customers to estimate average spending.
            Scenario A: Random Error:
                Sample-1    $97
                Sample-2    $103
                Sample-3    $98
            Scenario B: Bias:
                Sample-1    $145
                Sample-2    $155
                Sample-3    $135
"""

# Bias vs Variance
"""

"""