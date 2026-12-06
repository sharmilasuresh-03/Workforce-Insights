USE workforce_insights;


-- =====================================================
-- PROJECT: WORKFORCE INSIGHTS
-- ANALYSIS: HR ANALYTICS AND EMPLOYEE ATTRITION
-- DATASET: IBM HR ANALYTICS (1470 EMPLOYEES)
-- =====================================================


-- =====================================================
-- 1. OVERALL HR METRICS
-- =====================================================

-- Total Employees
SELECT
    COUNT(*) AS Total_Employees
FROM hr_employee_attrition;


-- Employees Who Left
SELECT
    COUNT(*) AS Employees_Left
FROM hr_employee_attrition
WHERE Attrition = 'Yes';


-- Employees Who Stayed
SELECT
    COUNT(*) AS Employees_Stayed
FROM hr_employee_attrition
WHERE Attrition = 'No';


-- Overall Attrition Rate
SELECT
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate_Percentage
FROM hr_employee_attrition;


-- Average Monthly Income
SELECT
    ROUND(AVG(MonthlyIncome), 2) AS Average_Monthly_Income
FROM hr_employee_attrition;



-- =====================================================
-- 2. DEPARTMENT-WISE ATTRITION
-- =====================================================

SELECT
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_employee_attrition
GROUP BY Department
ORDER BY Attrition_Rate DESC;



-- =====================================================
-- 3. JOB ROLE-WISE ATTRITION
-- =====================================================

SELECT
    JobRole,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_employee_attrition
GROUP BY JobRole
ORDER BY Employees_Left DESC;



-- =====================================================
-- 4. GENDER-WISE ATTRITION
-- =====================================================

SELECT
    Gender,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_employee_attrition
GROUP BY Gender;



-- =====================================================
-- 5. OVERTIME ANALYSIS
-- =====================================================

SELECT
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_employee_attrition
GROUP BY OverTime;



-- =====================================================
-- 6. AGE GROUP ANALYSIS
-- =====================================================

SELECT
    CASE
        WHEN Age < 25 THEN 'Under 25'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55 and Above'
    END AS Age_Group,

    COUNT(*) AS Total_Employees,

    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate

FROM hr_employee_attrition
GROUP BY Age_Group
ORDER BY MIN(Age);



-- =====================================================
-- 7. JOB SATISFACTION ANALYSIS
-- =====================================================

SELECT
    JobSatisfaction,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,
    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate
FROM hr_employee_attrition
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;



-- =====================================================
-- 8. EXPERIENCE AND TENURE ANALYSIS
-- =====================================================

SELECT
    ROUND(AVG(TotalWorkingYears), 2)
        AS Average_Working_Years,

    ROUND(AVG(YearsAtCompany), 2)
        AS Average_Company_Tenure,

    ROUND(AVG(YearsInCurrentRole), 2)
        AS Average_Years_In_Current_Role,

    ROUND(AVG(YearsSinceLastPromotion), 2)
        AS Average_Years_Since_Last_Promotion

FROM hr_employee_attrition;



-- =====================================================
-- 9. MONTHLY INCOME ANALYSIS
-- =====================================================

SELECT
    Attrition,
    COUNT(*) AS Total_Employees,
    ROUND(AVG(MonthlyIncome), 2)
        AS Average_Monthly_Income,
    ROUND(MIN(MonthlyIncome), 2)
        AS Minimum_Monthly_Income,
    ROUND(MAX(MonthlyIncome), 2)
        AS Maximum_Monthly_Income
FROM hr_employee_attrition
GROUP BY Attrition;



-- =====================================================
-- 10. BUSINESS TRAVEL ANALYSIS
-- =====================================================

SELECT
    BusinessTravel,
    COUNT(*) AS Total_Employees,

    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        AS Employees_Left,

    ROUND(
        SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Attrition_Rate

FROM hr_employee_attrition
GROUP BY BusinessTravel
ORDER BY Attrition_Rate DESC;


-- =====================================================
-- END OF HR ANALYTICS SQL ANALYSIS
-- =====================================================