# Build the HR dashboard in Power BI Desktop (free, Windows)
1. Get data > Text/CSV > data/hr_clean.csv > Load.
2. Create each line of measures.dax with "New measure". Format Attrition Rate as a percentage.
3. Title: "Employee Attrition Overview".
4. Top row: Card visuals for Total Employees, Employees Left, Attrition Rate, Avg Monthly Income, Avg Tenure.
5. Middle row: bar charts of Attrition Rate by Department, JobRole and OverTime.
6. Bottom row: column charts of Attrition Rate by TenureBand and AgeBand (for the right tenure order, add a column: TenureOrder = SWITCH(TRUE(), hr_clean[YearsAtCompany]<=2, 1, hr_clean[YearsAtCompany]<=5, 2, hr_clean[YearsAtCompany]<=10, 3, 4), then select TenureBand > Sort by column > TenureOrder), plus a matrix of Department x JobRole.
7. Slicers: Department, Gender, OverTime, JobLevel.
8. Drill-down: put Department then JobRole on one bar chart's axis and turn on drill mode.
9. Save as HR_Attrition.pbix in this folder and add a screenshot as dashboard.png.

hr_attrition_charts.png shows the expected numbers. It is a Python chart, not a Power BI screenshot, so do not submit it as your dashboard.

## Insights
- Overall attrition is 16.1% (237 of 1,470).
- Overtime staff leave far more often: 30.5% vs 10.4%.
- 0-2 years tenure: 29.8% attrition.
- Sales Representatives: 39.8%, the highest role.

## Recommendations
- Monitor and limit overtime.
- Improve onboarding and mentoring in the first two years.
- Review pay, targets and career path for Sales Representatives.

These are associations in a fictional dataset created by IBM, not proven causes.
