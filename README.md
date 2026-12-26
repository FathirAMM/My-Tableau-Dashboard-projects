# My Tableau dashboard projects

Three business intelligence dashboards I built in Tableau, each from a set of requirements.
You can open them all on my [Tableau Public profile](https://public.tableau.com/app/profile/abdul.majeed.mohammed.fathir).

| Dashboard | Data | Folder |
| --- | --- | --- |
| Walmart retail sales analysis | 8,399 orders, 2012–2015 | [Walmart Retail sales Analysis Dashboard](Walmart%20Retail%20sales%20Analysis%20Dashboard) |
| Superstore sales analysis | Sales for FY 2020–21 | [superstore sales analysis dashboard](superstore%20sales%20analysis%20dashboard) |
| COVID-19 dashboard | WHO daily cases and deaths | [covid19 dashboard](covid19%20dashboard) |

## 1. Walmart retail sales analysis

Built for a client brief. The dashboard shows:

1. Average profit
2. Average sales
3. Average discount
4. Which customer age group brings the most average profit
5. Average profit and loss by state, on a map
6. Average yearly profit by region

![Walmart retail sales dashboard](Walmart%20Retail%20sales%20Analysis%20Dashboard/Dashboaed%20updated.png)

## 2. Superstore sales analysis

The dashboard shows total sales by state, by month, by age and by region, and product category by gender.
Data source: [sales_06_FY2020-21.csv](https://github.com/stanley-george-joseph/Customer-Analysis-Tableau/blob/main/sales_06_FY2020-21.csv.zip).

![Superstore sales dashboard](superstore%20sales%20analysis%20dashboard/Screenshot%20%2862%29.png)

## 3. COVID-19 dashboard

1. Pick a country and year from the filters.
2. The dashboard then shows weekly confirmed cases and deaths for that country.
3. Pick one or more years to see the top 10 countries by cases and by deaths.

![COVID-19 dashboard](covid19%20dashboard/Screenshotupdated.png)

## Open the workbooks

The `.twbx` files open in the free [Tableau Public](https://www.tableau.com/products/public/download) or [Tableau Reader](https://www.tableau.com/products/reader) apps. Each folder also has an `.html` page that embeds the live dashboard from Tableau Public.

## Check the numbers in Python

`python/dashboard_numbers.py` rebuilds the main numbers from the same data with pandas, so you can check a dashboard without Tableau.

```bash
pip install -r python/requirements.txt
python python/dashboard_numbers.py walmart
python python/dashboard_numbers.py covid --country "Sri Lanka" --year 2021
python -m unittest discover -s python/tests
```

From the Walmart data: average profit is $181.18, average sales $1,775.88 and average discount 5%.
