# free signals: https://194-242-56-10.sslip.io/m/gh
from src.finsight.config import load_companies, load_metric_map


def test_companies_have_padded_ciks_and_unique_tickers():
    companies = load_companies()
    assert len(companies) == 5
    assert all(len(company["cik"]) == 10 for company in companies)
    assert len({company["ticker"] for company in companies}) == len(companies)


def test_metric_mapping_has_expected_fields():
    mapping = load_metric_map()
    assert "RevenueFromContractWithCustomerExcludingAssessedTax" in mapping
    assert mapping["Assets"]["metric_type"] == "instant"
    assert mapping["OperatingIncomeLoss"]["expected_unit"] == "USD"
