select * from "DA_sheet1" ;

select * from "DA_sheet2" ;



SELECT "Department", 
       COUNT(*) AS attrition_count
FROM "DA_sheet2" 
WHERE "Attrition" = 'Yes'
GROUP BY "Department"
ORDER BY attrition_count DESC;



SELECT 
    e."Marital Status",
    COUNT(*) FILTER (WHERE j."Attrition" = 'Yes') AS attrited,
    COUNT(*) AS total,
    ROUND(COUNT(*) FILTER (WHERE j."Attrition" = 'Yes') * 1.0 	/ COUNT(*), 2) AS attrition_rate
FROM 
    "DA_sheet1" e
JOIN 
    "DA_sheet2" j ON e."Emp ID" = j."Emp ID"
GROUP BY 
    e."Marital Status"
ORDER BY 
    attrition_rate DESC;



SELECT 
    "Business Travel", 
    COUNT(*) AS attrition_count
FROM 
    "DA_sheet2"
WHERE 
    "Attrition" = 'Yes'
GROUP BY 
    "Business Travel"
ORDER BY 
    attrition_count DESC;




SELECT 
    "Experience", 
    COUNT(*) AS attrition_count
FROM 
    "DA_sheet2"
WHERE 
    "Attrition" = 'Yes'
GROUP BY 
    "Experience"
ORDER BY 
    attrition_count DESC;




-- Insert record for ID = 3
INSERT INTO "DA_sheet1" (
    "Emp ID", "Age", "Gender", "Commute Distance", 
    "Education", "Education Field", "Marital Status", 
    "Previous Employer", "Total  Working Years" 
) VALUES (
    3, 28.0, 'Female', 12.5, 
    'Bachelor', 'Medical', 'Single', 
    1, 5.5
);


-- Insert record for ID = 9
INSERT INTO "DA_sheet1" (
    "Emp ID", "Age", "Gender", "Commute Distance", 
    "Education", "Education Field", "Marital Status", 
    "Previous Employer", "Total  Working Years" -- Updated with double space
) VALUES (
    9, 42.0, 'Male', 2.0, 
    'Master', 'Technical', 'Married', 
    3, 15.0
);


-- Insert record for ID = 3
INSERT INTO "DA_sheet2" (
    "Emp ID", "Attrition", "Business Travel", "Department", 
    "Experience", "Designation", "Job Satisfaction", "Monthly Income", 
    "Performance Rating", "Trainig session", "Work Life Balance", 
    "Tenure", "Overtime Per Month", "Year"
) VALUES (
    3, 'No', 'Travel_Rarely', 'Research', 
    'Mid-Level', 'Analyst', 'High', 5500, 
    'Excellent', 2.0, 'Good', 
    3.5, 10.0, 2026
);



-- Insert record for ID = 9
INSERT INTO "DA_sheet2" (
    "Emp ID", "Attrition", "Business Travel", "Department", 
    "Experience", "Designation", "Job Satisfaction", "Monthly Income", 
    "Performance Rating", "Trainig session", "Work Life Balance", 
    "Tenure", "Overtime Per Month", "Year"
) VALUES (
    9, 'Yes', 'Travel_Frequently', 'Sales', 
    'Senior', 'Manager', 'Low', 9200, 
    'Outstanding', 1.0, 'Poor', 
    8.0, 25.5, 2026
);


DELETE FROM "DA_sheet1" 
WHERE "Emp ID" IN (3, 9);



DELETE FROM "DA_sheet2" 
WHERE "Emp ID" IN (3, 9);


