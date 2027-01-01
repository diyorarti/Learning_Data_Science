# Bias
"""
Fundamentals
    Bias Definition
    Sample Representativeness
    Sources of Bias

Exponent Bias section given bias types:
    Selection Bias
    Sampling Bias
    Response Bias
    Confirmation Bias
    Survivorship Bias
    Omitted variable Bias

Detecting and Evaluating Bias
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
        The true population contains: Population size 10,000,  60% regular customers and 40% premium customers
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

    example: E-commerce company wants to estimate customer satisfaction rate
        Compnay has total 10,000 customers 
        the population contains two groups:
            Customer group	            Customers	    Satisfied	        Satisfaction rate
            Successful deliveries	    8,000	        7,200	            90%
            Delayed deliveries	        2,000	        400	                20%
            Total population	        10,000	        7,600	            76%
        True P_Satisfied = 7600 / 10,000 = 0.76 = 76%   here successful and delayed delivery customers are choosen 
        Biased P_Satisfied = 7,200 / 8000 = 0.9 = 90%   here only successful delivery customers are chosen

    Selection Bias Detection
        Examine the selection process       Understanf how observations entered the dataset
        Compare sample and population       Compare distributions of relevant characteristics
        Check inclusion probailities        Identify groups with different chances of selection 
        Analyze missing groups              Determine whether inportant subpopulations were excluded 
        Statistical comparisons             Use standardized differences, chi-square tests, or other appropriate methods
"""

# Sampling Bias
"""
Sampling Bias occurs the method used to select observations systematically favors certain individuals or groups, resulting in 
a sample that does not adequately represent the target population

    Key characteristics:
        It occurs during the sampling process.
        Some population groups may have a higer or lower chance of being selected.
        It can lead to inaccurate estimates of population characteristics.
        Increasing the sample size doesn't automatically eliminate sampling bias.
        It is generally considered a type of selection bias.

    The population contains two customers groups:
        Customer group              Population              Average spending
        Regular                     8,000 (80%)             $100
        Premium                     2,000 (20%)             $300
        Total                       10,000 (100%)           $140

        The True population mean μ = 0.80 * 100 + 0.20 * 300 = $140

        Sample-1:
            1,000 customers          40% regular customers and 60% premium customers
            μ = 0.40 * $100 + 0.60 * $300 = $220
        Sample-2:
            1,000 customers         50% regular customers and 50% premium customers
            μ = 0.50 * $100 + 0.50 * $300 = $200
        Sample-3:
            1,000 customer          80% regular customers and 20% premium customers
            μ = 0.80 * $100 + 0.20 * $300 = $140

    Sapling Bias Detection
        Step-1: Define the target population
                Example: all customers who purchased at least once in the last 12 months
        Step-2: Examine the sampling method
                Ask how customers were selected and whether any groups were excluded or favored
        Step-3: Compare sample and population characteristics
                example:
                    Variable	        Population	    Sample-1        Sample-2
                    Premium customers	20%     	    60%             50%
                    Regular customers	80%	            40%             50%
        Step-4:Apply statistical methods and appropriate
            - Compare proportions and distributions.
            - Use standardized differences.
            - Consider a chi-square goodness-of-fit test.
            - Examine whether important outcomes differ between groups.
"""

# Undercoverage Bias
"""
Underconverage Bias occurs when certain indivduals or groups in the target population are exluded or insufficiently represented 
because the sampling frame does not adequately cover the entire population.

    Key characteristics:
        It occurs when the sampling frame does not adequately covers the target population
        Certain groups may be systematically excluded or underrepresented
        It can lead to biased population estimates if exluded groups differ in the characteristics being studied
        Increasing the sample size within an incomplete sampling frame doesn't automatically solve the problem
        It is a specific source of sampling bias

    example: e-commerce company wants to estimate customer satisfaction:
        Company has 10,000 customers
        THe population contains two groups:
                Customer group	        Population	        Satisfaction rate
                Mobile app users	    7,000 (70%)	        90%
                   Website-only users	    3,000 (30%)	        50%
                Total	                10,000	            78%
            True population satisfaction rate P_satisfied = 0.70 * 0.90 + 0.30 * 0.50 = 0.78 = 78%
        Sample-1: 
            1000 customsr       only Mobile app users
            P_satisfied = 90%
        Sample-2: 
            1000 cusotmers      50% Mobile app users        50% Website users
            P_satisfied = 0.50 * 0.90 + 0.50 * 0.50 = 0.70 = 70%

    Detecting undercoverage bias:
        Step-1 Define the target population 
            Example: all customers who purchased at least once during the past year
        Step-2 Examine the sampling frame
            Determine which customers are included in the sampling list and which may be missing
        Step-3: Compare coverage across population groups
            example:
            Customer group	    Population	    Sampling frame	    Coverage rate
            App users	        7,000	        7,000	            100%
            Website-only users	3,000	        0	                0%
        Step-4: Calculate the coverage rate:
            Coverage Rate = Eligible population members in frame / Total target population * 100%
            in our example: Coverage rate = 7000 / 10000 * 100% = 70%

"""

# Self-Selection Bias
"""
Sel-Selection occurs when individuals voluntarily decide whether to participate in a study, survey or experiment 
and their decision to participate is related to the characteristics or outcomes being studied.
    Key characteristics:
        Individuals decide whether to participate
        Participation is not determined solely by random selection 
        People with certain characteristics, experiences or opinions may be more likely to volunteer
        The resulting sample may not represent the target population
        It is a specific mechanism of selection

    Example: E-commerce company wants to estimate customer satisfaction
        The company has 10,000 customers 
        The company sends an optional survey invintation to all customers
        However, customers who are dissatisfied are more motivated to express their opinions
        Here Hypothetical data:
            Customer group	    Population	    Survey participants	    Participation rate
            Satisfied	        8,000	        800	                    10%
            Dissatisfied	    2,000	        1,000	                50%
            Total	            10,000	        1,800	                18%
        the actual satisfaction rate: P_satisfied = 8000 / 10000 = 80%
        survey participants result:   P_satisfied = 800 / 1800 = 44.4%
"""



# DETECTING AND EVALUATING BIAS
# Sample vs Population Comparision
"""
Sample vs Population Comparision is a statistical approach used to evaluate how well a sample repsents its target population 
by comparing their relevant characteristics, distributions, and summary statistcs.
In simple terms, we compare the sample with the population to identify whether certain groups are overrepresented, underrepresented
or systematically different.

    Example:
        E-commerce compansy wants to estimate customer average spending
        The company has 10,000 customers 
        Selected 2,000 custmers for experiment
            Customer characteristic	            Population	    Sample
            Regular customers	                70%	            40%
            Premium customers	                30%	            60%
            Average age	                        35 years	    42 years
            Average spending	                $150	        $210
        Two immediate potential problems:
            Premium customers are overrepresented by 30 percentage points
            Sampled customers are older on averahe than the population
    
    How to compare a sample with its population
        Define the Target population
        Identify Relevant Variables
        Compare Distributions
        Quantify Differences
        Investigate and Address differences

    If Population data is Unavailable
        Instead data scientists map compare the sample with:
            - Known population totals or proportions
            - Census or adminstrative data
            - Reliable historical data
            - External bechmarks
            - A probability-based reference sample

    Limitions:
        - Matching the population on observed variables does not guarantee representativeness on unobserved variables
        - Differences may arise from random sampling variability rather than systematic bias
        - Some differences may be intential such as disproportionate stratified sampling 
        - Statistical adjustments may reduce known imbalances but can not automatically elimate all sources of bias
"""

# Missingness and Nonresponse Analysis
"""
Missingness and Nonresponse Analysis is the process of investigating why observations or values are missing from a dataset,
determining whether the missing information is systematicallt related to certain characteristics or outcomes,
and evaluating how it may affect statistical conclusions.

    Missingness Analysis: Examines missing values in variables or observations within a dataset
    Nonresponse Analysis: Examines why selected or invited individuals fail to provide responses 
                          potentially making the responding sample unrepresentative.
    
    The types of missingness
        1. Missing Completely at Random
        2. Missing at Random
        3. Missing Not at Random
    
        How to Detect and Evaluate missingness
            Step-1: Identify Missing values
                    Missing rate = Missing Values / Total observations * 100

            Step-2: Examine Missingness Patterns
                    investigate whether values are missing together
                    For example, customers who don't provide income may also be less likely to provide employment information
                
            Step-3: Compare missing and non-missing groups:
                    Create a missingness indicators:
                        R_i = { 1 if the value is observed
                            { 0 if the value is missing 
            
            Step-4: Evaluate Potential Bias
                    Ask whether exluding missing observations changes the estimates.

    Nonresponse Analysis:
        Nonresponse analysis focuses on people who were selected or invited but did not respond
        there are two common forms:
            Unit Nonresponse: A selected individual provides no survey response at all
            Item Nonresponse: A participating individual answers some questions but skips others

    Statistical Methods for Missingness and Nonresponse Analysis:
        Missing-value proportions       Identify variavles with substantial missingness
        Cross-tabulations               Compare response pattrns across categorical groups 
        Chi-square test                 Test associations between missiness and observed categorical variables
        T-test                          Compare observed numerical variables between response groups
        Logistic regression             Model the probability that a value is missing or a person responds
        Litte's MCAR test               Access whether data are compatible with MCAR assumptions
        Sensitivity analysis            Examine how conclusions change under alternative missing-data assumptions
"""

# Descriptive Statistics and Visualization
"""
Descriptive Statistics and Visualization are techniques used to summarize, compare and visualize data to identify 
patterns, differences and potential sources of bias.
    
    Descriptive statistics for detecting bias
        Mean                    Sample vs population average        systematic differences in age, income, spending
        Median                  Typical values                      differences in central tendency
        Std                     variability between groups          one group may contain a narrower range of observations
        Proportions             category representation             Overrepresented or underrepresented groups
        Quantiles               distribution tails                  Exclusion of low or high values
        Missing-value rate      Missingness across groups           systematic missing-date patterns

    Visualization techniques for detecting bias
        1. Bar charts - comparing categorical distributions
           Bar charts are useful for comparing proportions of groups between a sample and its population.

        2. Histograms - comparing numerical distributions
           Histograms help detect differences in the distributions of numerical variables.

        3. Boxplots - comparing distribution summaries
                Boxplots are useful for comparing:
                    - Medians
                    - Quartiles
                    - Interquartile ranges
                    - Distribution spread
                    - Potential outliers
""" 

# Standardized Mean Difference
"""
Standardized Mean Difference (SMD) is a statistical measure used to quantify the difference between the 
means of two groups relative to their variability.

    Why do we need SMD?
        E-commerce company wants to determine whether its servey respondents adequately represents its customers
        THe data scientist compares two characteristics:
            Variable	        Population Mean     Sample Mean     Difference
            Age	                35 years	        40 years	    +5 years
            Monthly spending	$150	            $200	        +$50
        here:
            Which difference is more important? Age or spending?
            We can not determine that from the raw differences alone
            A five-year age difference and a$50 spending difference use different units
            Even if both differences were expressed in the same units, their importance would depend partly on how
            much the variable natually varies.
            SMD solves this problem bu dividing the mean difference by a measure of standard deviation

    Mathematical Formula:
        SMD = (X̄_1 - X̄_2) / s_pooled
        s_pooled = √((n1 - 1) s₁² + (n2 - 1) s₂²) / (n1 + n2 - 2)
        s1, s2 = standard deviations of groups 1 and 2

    Practical Example:
        E-commerce company wants to evaluate whether a sample represents its target population in terms of customer age.
            Statistic	        Population	    Sample
            Mean age	        35	            40
            Standard deviation	10	            10
        SMD = (40 - 35) / 10 = 0.5
        Interpretation:
            the sample's average age is 0.5 standard deviation higher than population average age
"""

# Chi-Square Test
"""
The Chi-square text (X²) is statistical hypothesis test used to evaluate whether onserved frequencies
of categorical variables differ from expected frequencies or whether two categorical variables are associated.

"""
