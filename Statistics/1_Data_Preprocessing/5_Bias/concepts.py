# Bias
"""
1. Fundamentals
    Bias Definition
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
    Sample vs Population Comparison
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

# Sample Representativeness
"""
Sample representativeness refers to how well a sample reflects the relevant characteristics of the population from
which it was selected.
    Representative Sample:      A sample that adequately reflects the relevant characteristics of the target population
    Non-Representative Sample:  A sample that differs systematically from the target population in ways that may discort statistical estimates

    Pratical Example:
        The true populatiin contains: Population size 10,000,  60% regular customers and 40% premium customers
        Sample-1: Representative Sample:
            sample size = 1000      60% regular customers      40% premium customers
        Sample-2: Non-Representative Sample:
            sample size = 1000      30% regular customers      70% premium customers

    How to evaluate Sample Representativeness
        1. Define the target population: 
            Identify the group you want to make conclusions about, such as all active customers in Poland.
        2. Identify important characteristics: 
            For example: age, customer type, region, spending level, subscription duraction
        3. Compare sample and population distribution: 
            Check proportions for categorical variables and means, medians, or distributions for numerical variables.
        4. Investigate significant differences.
            Use descriptive statistics, visualizations, standardized differences, and appropriate statistical tests.
        5. Assess possible sources of bias. 
            Look for undercoverage, self-selection, nonresponse, and other selection mechanisms.

    A common misconception is that increasing sample size automatically makes the sample representative.
"""

# Sources of Bias
"""
Source of bias are the stages, processes or decisions in a data science project that can introduce systematic errors, leading to 
inaccurate or misleading statistical conclusions
Bias can arise at different stages of a data sicence workflow:
    1. Data collection 
    2. Data preprocessing
    3. Data analysis and modeling
    4. Interpretation and reporting

    Data Collection Bias
        Data collection bias occurs when the way observations are selected, measured or recorded systematically distorts the data
        Common sources:
            Selection Bias | Sampling Bias | Nonresponse Bias | Measurement Bias | Response Bias
        
    Data Preprocessing Bias:
        Data preprocessing bias occurs when data cleaning, filtering, missing-value handling, or transformation 
        introduces systematic distortions.
        Common sources:
            Removing valid observations as outliers
            Filtering certain customer groups disproportionately
            Inappropriate missing-value imputation
            Using inconsistent preprocessing methods across groups

    Data Analysis and Modeling Bias:
        Analysis and modeling bias can occur when model assumptions, variable selection or statistical methods systematically 
        distort estimated relationships
        Common sources:
            Omitted Variable Bias
            Confounding 
            Incorrect Model Specification
            Data Leakage
            Inappropriate Feature Selection

    Interpreation and Reporting Bias
        Interpreation and reporting bias occurs when results arre selectively interpreted, presented or cummunicated 
        in ways that favor particular conclusions.
        Common sources:
            Confirmation Bias
            Selective Reporting
            Pulication Bias
            P-Hacking 
            Misleading Data Visualization
"""



# TYPES OF BIAS
# Selection Bias
"""
Selection Bias occurs when the process of selecting observations for a study systematically favors certain individuals
of groups, causing the selected sample to differ from the target population in ways that can distort statical conclusions.

    Key characteristics:
        It occurs during the selection of observations
        Certain individuals or groups may be overpresented or underpresented 
        it can lead to biased statistical estimates and misleading conclusions
        Increasing the sample size doesn't automatically elimiate selection bias
    
"""