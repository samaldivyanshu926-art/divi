import math

import pandas as pd

from src.data import (
    aqi_category,
    estimate_aqi_from_pm25,
    filter_data,
    load_aqi_data,
    load_sample_data,
    normalize_dataframe,
)


def test_normalize_drops_invalid_rows():
    raw = pd.DataFrame(
        {
            "datetime": ["2026-01-01T00:00:00Z", "not a date", "2026-01-01T01:00:00Z",
                         "2026-01-01T02:00:00Z", "2026-01-01T03:00:00Z"],
            "city": ["Delhi"] * 5,
            "parameter": ["PM2.5", "pm25", "pm25", None, "pm10"],
            "value": [80, 90, "n/a", 50, -5],
        }
    )
    out = normalize_dataframe(raw)
    # Only the first row is valid: bad date, non-numeric value, missing pollutant
    # and negative concentration are all removed.
    assert len(out) == 1
    assert out.iloc[0]["parameter"] == "pm25"
    assert out.iloc[0]["value"] == 80


def test_sample_data_covers_cities_and_pollutants():
    df = load_sample_data()
    assert not df.empty
    assert df["city"].nunique() == 8
    assert set(df["parameter"].unique()) == {"pm25", "pm10", "o3", "no2", "co", "so2"}
    assert (df["value"] >= 0).all()


def test_offline_mode_uses_sample_csv():
    df, source = load_aqi_data(prefer_live=False)
    assert not df.empty
    assert source.startswith("Sample CSV")


def test_filter_by_city_and_pollutant():
    df = load_sample_data()
    out = filter_data(df, cities=["Delhi"], parameters=["PM2.5"])
    assert not out.empty
    assert set(out["city"]) == {"Delhi"}
    assert set(out["parameter"]) == {"pm25"}


def test_aqi_estimate_and_category():
    assert math.isnan(estimate_aqi_from_pm25(-1))
    low, high = estimate_aqi_from_pm25(10), estimate_aqi_from_pm25(150)
    assert low < high
    assert aqi_category(low) == "Good"
    assert aqi_category(float("nan")) == "Unknown"
    assert aqi_category(450) == "Severe"
