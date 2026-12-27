"""Rebuild the key numbers behind the Tableau dashboards with pandas.

Useful for checking a dashboard, or for anyone without Tableau.

    python python/dashboard_numbers.py walmart
    python python/dashboard_numbers.py covid --country "Sri Lanka" --year 2021
"""
import argparse
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
WALMART_XLSX = ROOT / "Walmart Retail sales Analysis Dashboard" / "walmart Retail Data.xlsx"
COVID_CSV = ROOT / "covid19 dashboard" / "WHO-COVID-19-global-data.csv"
AGE_BINS = [0, 25, 35, 45, 55, 65, 200]
AGE_LABELS = ["<25", "25-34", "35-44", "45-54", "55-64", "65+"]


# ---------- Walmart retail sales (dashboard 1) ----------

def walmart_averages(df):
    """Requirements 1-3: average profit, sales and discount."""
    return {
        "avg_profit": round(float(df["Profit"].mean()), 2),
        "avg_sales": round(float(df["Sales"].mean()), 2),
        "avg_discount": round(float(df["Discount"].mean()), 4),
    }


def profit_by_age_group(df):
    """Requirement 4: average profit per customer age group (rows without an age are skipped)."""
    ages = pd.cut(df["Customer Age"], bins=AGE_BINS, labels=AGE_LABELS, right=False)
    return df.groupby(ages, observed=True)["Profit"].mean().round(2)


def profit_by_state(df):
    """Requirement 5: average profit per state, lowest first."""
    return df.groupby("State")["Profit"].mean().round(2).sort_values()


def yearly_profit_by_region(df):
    """Requirement 6: average profit per year and region (years as columns)."""
    years = pd.to_datetime(df["Order Date"]).dt.year
    return df.groupby([df["Region"], years])["Profit"].mean().round(2).unstack()


# ---------- WHO COVID-19 data (dashboard 3) ----------

def load_covid(path=COVID_CSV):
    df = pd.read_csv(path, encoding="utf-8-sig", keep_default_na=False, na_values=[""])
    df["Date_reported"] = pd.to_datetime(df["Date_reported"])
    return df


def weekly_counts(df, country, year):
    """Requirement 2: weekly new cases and deaths for one country and year."""
    rows = df[(df["Country"] == country) & (df["Date_reported"].dt.year == year)]
    if rows.empty:
        raise ValueError(f"No rows for {country!r} in {year}")
    return (rows.set_index("Date_reported")[["New_cases", "New_deaths"]]
            .resample("W").sum())


def top_countries(df, years, column="New_cases", n=10):
    """Requirement 3: top countries by total cases (or deaths) in the chosen years."""
    rows = df[df["Date_reported"].dt.year.isin(list(years))]
    return rows.groupby("Country")[column].sum().nlargest(n)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="dashboard", required=True)
    sub.add_parser("walmart")
    covid = sub.add_parser("covid")
    covid.add_argument("--country", default="Sri Lanka")
    covid.add_argument("--year", type=int, default=2021)
    args = parser.parse_args(argv)

    pd.set_option("display.width", 120)
    if args.dashboard == "walmart":
        df = pd.read_excel(WALMART_XLSX)
        print("Averages:", walmart_averages(df))
        print("\nAverage profit by age group:\n", profit_by_age_group(df))
        print("\nFive states with the lowest average profit:\n", profit_by_state(df).head())
        print("\nAverage yearly profit by region:\n", yearly_profit_by_region(df))
    else:
        df = load_covid()
        print(f"Weekly counts for {args.country}, {args.year}:\n",
              weekly_counts(df, args.country, args.year).head(10), "...")
        print(f"\nTop 10 countries by cases in {args.year}:\n", top_countries(df, [args.year]))


if __name__ == "__main__":
    main()
