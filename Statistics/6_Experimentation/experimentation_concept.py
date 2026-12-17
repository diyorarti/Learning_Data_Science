# Experimentation
"""
Experimentation Fundamentals
    1. What is Experimentation?
    2. Correlation vs Causation
    3. Randomized Controlled Experiments
    4. A/B Testing
    5. Experimental vs Observational Studies

Define Business Problems and Metrics
    1. Define the Problem and Business Objectives
    2. Understand the User Journey
    3. Identify the Target Population and User Segments
    4. Define the Experiment's Success Criteria
    5. Identify Key Performance Indicators (KPIs)
        - North Star Metrics
        - Primary Success Metrics
        - Guardrail Metrics
        - Secondary Metrics
    6. Establish Baseline Metrics

"""

# 
"""
C. Experimental Design and Randomization
    1. Define Control and Treatment Variations
    2. Select the Unit of Randomization
        - User-level
        - Session-level
        - Device-level
        - Cluster-level
    3. Random Assignment and Traffic Allocation
    4. Define Triggering and Eligibility Criteria
    5. Unit of Randomization vs Unit of Analysis
    6. Independence and SUTVA
    7. Experiment Design Bias
        - Selection Bias
        - Contamination Between Groups
        - Confounding Variables

D. Statistical Planning
    1. Formulate Hypotheses
        - Null Hypothesis (H₀)
        - Alternative Hypothesis (H₁)
    2. Choose the Appropriate Statistical Test
        - Z-test
        - T-test
        - Chi-square Test
        - ANOVA
    3. Determine Significance Level (α)
    4. Determine Statistical Power (1 - β)
    5. Define Minimum Detectable Effect (MDE)
    6. Calculate Required Sample Size
    7. Estimate Experiment Duration
    8. Plan Traffic Ramp-up Strategy

E. Running and Monitoring Experiments
    1. Implement Random Assignment
    2. Define Event Tracking and Data Collection
    3. Validate Experiment Setup with A/A Testing
    4. Launch the Experiment
    5. Monitor Experiment Health
        - Sample Ratio Mismatch (SRM)
        - Missing or Inconsistent Data
        - Assignment and Exposure Errors
    6. Monitor Guardrail Metrics
    7. Apply Predefined Stopping Rules
    
F. Analyzing Experiment Results
    1. Prepare and Validate Experiment Data
    2. Calculate Metrics for Control and Treatment
    3. Calculate Treatment Effect
        - Absolute Difference
        - Relative Lift
    4. Perform Hypothesis Testing
        - Test Statistic
        - P-value
        - Statistical Significance
    5. Calculate Confidence Intervals
    6. Statistical vs. Practical Significance
    7. Analyze Secondary and Guardrail Metrics
    8. Segment Analysis and Heterogeneous Effects
    9. Intention-to-Treat vs. Triggered Analysis (Basic Understanding)

G. Common Pitfalls in A/B Testing
    1. Peeking and Early Stopping
    2. Multiple Comparisons Problem
        - Bonferroni Correction
        - False Discovery Rate (FDR)
    3. Sample Ratio Mismatch (SRM)
    4. Novelty Effects
    5. Seasonality and External Factors
    6. Selection Bias and Confounding
    7. Network Effects and Interference
    8. Incorrect Metric Interpretation

H. Decision-Making and Recommendations
    1. Evaluate Experiment Results
    2. Estimate Business Impact
        - Incremental Conversions
        - Incremental Revenue
        - Return on Investment (ROI)
    3. Evaluate Trade-offs and Guardrail Metrics
    4. Account for Risk and Uncertainty
    5. Make the Launch Decision
        - Launch
        - Do Not Launch
        - Iterate and Retest
        - Collect More Evidence
    6. Communicate Results to Stakeholders
    7. Document Experiment Findings

I. Alternatives to A/B Testing
    1. When A/B Testing Is Not Appropriate
        - Low Traffic
        - Technical Limitations
        - Complex User Behavior
        - Ethical Constraints
    2. Introduction to Observational Causal Inference
    3. Propensity Score Matching
    4. Difference-in-Differences (DiD)
    5. Instrumental Variables (IV)
    6. Synthetic Control Methods
    7. Choosing an Appropriate Alternative

J. Practical Projects and Interview Cases
    1. End-to-End A/B Testing with Python
    2. Experiment Data Analysis with SQL
    3. E-commerce Checkout Conversion Experiment
    4. Subscription Pricing or Promotion Experiment
    5. Product Engagement Experiment
    6. Communicating Findings in an Experiment Report
    7. Solving Experimentation Interview Questions Using the 8-Step Framework
"""

# EXPERIMENTATION FUNDAMENTALS
# What is Experimentation 
"""
Experimentation 
    Experimentationis a systematic prodess of deliberately changing one or more variables under controlled conditions and 
    observing their effects on an outcome to determine whether a couse-and-effect relationship exits.
In data science, 
    experimentation helps companies evaluate whether a new feature, product, strategy or 
    business decision acually causes an improvement in a particular metric.
The main purpoase
    purpose is to answer the question: Does chaning X cause a change in Y ?
        X (Independent Variable): The variable we deliberately change.
        Y (Dependent Variable): The outcome we measure.

    Example:
        An E-commerce company currenly has a checkout page with a five-step checkout process. The product manager believes that
        reducing the checkout process from five to two steps will increase the purchase conversion rate.
        Business Question: Does simplifying the checkout process increase the purchase conversion rate ?
        Independent Varianle (X)            Checkout page design
        Dependent variable (Y)              Purchase conversion rate
        Control Group (A)                   Existing five-step checkout
        Treatment Group (B)                 New two-step checkout
        Business objective                  Increase the number of purchases
        
        Conducting an Experiment:
            Eligible population             20,000
            Control Group (A)               10,000
            Treatment Group (B)             10,000

        Results:
            Metric	            Control (A)	    Treatment (B)
            Customers	        10,000	        10,000
            Purchases	        1,000	        1,200
            Conversion rate	    10%	            12%
            Absolute Difference: Δ CR_B - CR_A = 2 pp
            Relative Improvemnt: Relative_Lift = (CR_B - CR_A) / CR_A = (0.12 - 0.10) / 0.10 = 20%

    As a Data scientist, we must determin:
        Was the experiment designed and conducted correctly ?
        is the improvement statistically significant ?
        What is the confidence interval of the treatment effect ?
        is the improvement practically significant ?
        What is the expected financial impact ?
        Does the new checkout process negatively affect other important metrics ?
"""

# Correlation vs Causation
"""
Correlation is a statistical relationship between two variables, indicating how they tend to change together.
    when two variables are correlated, changes in one variable are associated with changes in another variable.
    However, this doesn't necessarily mean that one variable causes the other to change.
    There are three common types of linear correlation:
        Positive correlation        as X increases, Y tends to increase             Advertising expenditure and sales
        Negative correlation        as X inncreases, Y tends to decrease            Product price and demand
        Zero correlation            no linear relationship between X and Y          Customer ID and product amount

Causation is a cause-and-effect relationship in which a change in one variable directly or 
    indirectly causes a change in another variable.
    In causation, manipulating the independent variable produces a change in the dependent variable.
    example:
        an e-commerce company simplifies its checkout process from five steps to two steps
        if this change causes more customers to complete their purchases, there is a causal relationship between checkout design 
        and purchase conversion rate.
        Variable	                Description
        Independent variable (X)	Checkout design
        Dependent variable (Y)	    Purchase conversion rate
        Cause	                    Simplifying the checkout process
        Effect	                    Increasing the conversion rate

Why correlation doesn't imply causation
    there are several reasons whhy two variables may be correlated without having the assumed causal relationship
        1. Confounding variables
            a confouding variable is third variable that influences both the treatment or explanatory variable and the outcome 
            potentially distorting their estimated causal relationship.
            example:
                correlated variables: ice-cream sales and swimming accidents
                confouding variavle:  high temperature        
"""

# Randomized Controlled Experiments
"""
A randomized Controlled Experiment (RCT) is an experiment method in which participants are randomly assigned to different groups
to evaluate the causal effect of a treatent or intervention on an outcome.
    Typically, participants are assigned to two groups:
        Control Group:      receives the existing condition, standard treatment, or no intervention
        Treatment Group:    receives the new condition, feature or intervention

    Example: An e-commerce company wants to determine whether offering a 10% discount increase the purchase conversion rate
        Business objective          Increase purchase
        Experimental Unit           Individual customer 
        Independent variable (X)    Whether a coupon is offered
        Dependent variable (Y)      Whether a customer makes a purchase
        Control group (A)           Customers without a coupon
        Treatment group (B)         Customers receiving a coupon
        Primary Metric              Purchase conversion rate

        We randomly assign 20,000 eligible customers to two groups: Control Group and Treatment Group
        after runnning the experiment, we obtain the following hypothetical results:
        Metric	                Control (A)	        Treatment (B)
        Total customers	        10,000	            10,000
        Customers purchasing	1,000	            1,200
        Conversion rate	        10%	                12%
        The coupon increased the estimated conversion rate by 2 percentage points, equivalent to a relative lift of 20%.
    
    Randomization is important:
        suppose our customer population consists of two types of customers:
            - Loyal customers who frequently purchase products.
            - Regular customers who purchase products less frequently.
        Scenario 1: Without randomization :
            Customer type	    Control group	Treatment group
            Loyal customers	    20%	            80%
            Regular customers	80%	            20%
            The treatment group already contains more customers who are likely to purchase products.
            If the treatment group achieves a higher conversion rate, we cannot easily determine 
            whether this improvement was caused by the discount coupon or customer loyalty.
            Problem: Confounding Bias
        Scenario 2: With randomization :
            Customer type	    Control group	Treatment group
            Loyal customers	    50%	            50%
            Regular customers	50%	            50%
            Randomization helps balance both observed and unobserved customer characteristics, including age, 
            income, purchasing history, customer loyalty, purchasing intent, and previous spending.
"""

# A/B Testing
"""
A/B testing is a randomized controlled experimental method in which two versions of a product, feature or business 
strategy are compared to determine whether one performs better than the other based on predefined metrics.
Participants are randomly assigned to two groups:
    Control Group (A):   Receives the existing version
    Treatment Group (B): Receives the new or modified version

    example:
        An E-commerce company believes that simplifying its checkout process from five steps to two steps will increase 
        purchase conversion rate.
        Instead of immediately replacing the existing checkout process, the company conducts an A/B test
            Eligible customers      20,000 
            Control Group           10,000      5-steps chechout        conversion rate 10%
            Treatment Group         10,000      2-steps checkout        conversion rate 12%
        Experiment component	        Description
        Business objective	            Increase purchases
        Business hypothesis	            Simplifying checkout increases conversion
        Experimental unit	            Individual customer
        Independent variable (X)	    Checkout page design
        Dependent variable (Y)	        Whether a customer completes a purchase
        Control group (A)	            Existing five-step checkout
        Treatment group (B)	            New two-step checkout
        Primary metric	                Purchase conversion rate
        A/B test results:
            Metric	                    Control (A)	            Treatment (B)
            Total customers	            10,000	                10,000
            Customers purchasing	    1,000	                1,200
            Customers not purchasing	9,000	                8,800
            Conversion rate	            10%	                    12%

    Examples for Control Group and Treatment Group
        Experiment	                Control (A)	                Treatment (B)
        Checkout redesign	        Five-step checkout	        Two-step checkout
        Discount campaign	        No coupon	                10% discount coupon
        Email marketing	            Generic email	            Personalized email
        Pricing experiment	        $100	                    $90
        Recommendation system	    Existing model	            New ML model
        Website optimization	    Existing page	            Optimized page
"""

# Experimental vs Observational Studies
"""
In Data Science, there are two fundamental approaches to studying relationships between variables:
    Experimental Studies
    Observational Studies

    Experimental Studies
        An Experimental study is a research method in which the researcher deliberately manipulates one or more 
        independent variables and measures their effects on a dependent variable
        Example:
            An E-commerce company wants to determine whether offersing discount coupons increase the purchase 
            conversion rate
            Data scientists randomly assign N(example 20,000) customers to two groups
                Control Group A:   10,000    No discount coupon     Conversion rate 10%
                Treatment Group B: 10,000    Yes discount coupon    Conversion rate 12%
        
        Types of Experimental Studies:
            Randomized Controlled Experiments (RCTs)
            Non-Randomized Controlled Experiments 

    Observational Studies
        An Observational study is a research method in which the resesearcher observes and analyzes the existing data
        behaviors, and outcomes without deliberately manipulating variables or assigning treatments.
        Example:
            An e-commerce company has collected historical customer data over the previous six months.
            Some customers received coupons, while others didn't
            Data scientists analyze the historical data
                Group A:   10,000    No discount coupon     Conversion rate 10%
                Group B:   10,000    Yes discount coupon    Conversion rate 15%

        Types of Observational Studies:
            1.Cross-sectional Study
                Cross-Sectional Study observes and analyzes data from a population at a particular point in time 
                or over a short defined period
            2.Cohort Study 
                Cohort Study observes a group of individuals over time to investigate the relationship between
                an exposure and on outcome
            3.Case Control Study
                Case Control Study starts by identifying individuals with and without a particular outcome and then 
                examines their previous exposures or characteristics
"""


# DEFINE BUSINESS PROBLEMS AND METRICS
# Define Business Problems and Metrics
"""

"""