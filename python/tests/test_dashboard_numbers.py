import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import dashboard_numbers as dn  # noqa: E402


def walmart_sample():
    return pd.DataFrame({
        "Profit": [10.0, -20.0, 30.0, 40.0],
        "Sales": [100.0, 200.0, 300.0, 400.0],
        "Discount": [0.1, 0.0, 0.2, 0.1],
        "Customer Age": [22, 30, None, 31],
        "State": ["Texas", "Ohio", "Texas", "Ohio"],
        "Region": ["Central", "East", "Central", "East"],
        "Order Date": ["2012-01-05", "2012-03-01", "2013-02-02", "2013-07-07"],
    })


def covid_sample():
    dates = pd.date_range("2021-01-01", periods=14, freq="D")
    a = pd.DataFrame({"Date_reported": dates, "Country": "A", "New_cases": 1, "New_deaths": 0})
    b = pd.DataFrame({"Date_reported": dates, "Country": "B", "New_cases": 5, "New_deaths": 1})
    return pd.concat([a, b], ignore_index=True)


class WalmartTests(unittest.TestCase):
    def test_averages(self):
        self.assertEqual(dn.walmart_averages(walmart_sample()),
                         {"avg_profit": 15.0, "avg_sales": 250.0, "avg_discount": 0.1})

    def test_age_groups_skip_missing(self):
        result = dn.profit_by_age_group(walmart_sample())
        self.assertEqual(result["<25"], 10.0)
        self.assertEqual(result["25-34"], 10.0)  # (-20 + 40) / 2
        self.assertEqual(len(result), 2)

    def test_state_and_region(self):
        self.assertEqual(dn.profit_by_state(walmart_sample()).to_dict(), {"Ohio": 10.0, "Texas": 20.0})
        table = dn.yearly_profit_by_region(walmart_sample())
        self.assertEqual(table.loc["East", 2013], 40.0)


class CovidTests(unittest.TestCase):
    def test_weekly_counts(self):
        weeks = dn.weekly_counts(covid_sample(), "B", 2021)
        self.assertEqual(weeks["New_cases"].sum(), 70)
        self.assertEqual(weeks["New_deaths"].sum(), 14)

    def test_unknown_country(self):
        with self.assertRaises(ValueError):
            dn.weekly_counts(covid_sample(), "Nowhere", 2021)

    def test_top_countries(self):
        top = dn.top_countries(covid_sample(), [2021], n=1)
        self.assertEqual(top.index.tolist(), ["B"])


if __name__ == "__main__":
    unittest.main()
