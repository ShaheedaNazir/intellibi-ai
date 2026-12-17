import pytest

from src.kpi_engine import (calculate_revenue, calculate_profit, calculate_profit_margin, calculate_revenue_growth, determine_business_status)  

def test_calculate_revenue():
    result = calculate_revenue(500, 45.00)
    assert result == 22500.0, f"Expected 22500.0, but got {result}" 

def test_calculate_profit():
    result = calculate_profit(22500.00, 15000.00)
    assert result == 7500.0, f"Expected 7500.0, but got {result}"

def test_calculate_profit_margin():
    result = calculate_profit_margin(7500.0, 22500.0)
    assert round(result, 2) == 33.33, f"Expected 33.33, but got {result}"

def test_calculate_revenue_growth():
    result = calculate_revenue_growth(22500.0, 20000.0)
    assert round(result, 2) == 12.5, f"Expected 12.5, but got {result}"

    # Test for previous revenue being zero
    try:
        calculate_revenue_growth(22500.0, 0)
    except ValueError as e:
        assert str(e) == "Previous revenue cannot be zero for growth calculation.", f"Unexpected error message: {e}"

def test_determine_business_status():
    result = determine_business_status(7500.0)
    assert result == "Profitable", f"Expected 'Profitable', but got {result}"

def test_loss_making_business():
    result = determine_business_status(-500.0)
    assert result == "Loss-making", f"Expected 'Loss-making', but got {result}"

def test_break_even_business():
    result = determine_business_status(0.0)
    assert result == "Break-even", f"Expected 'Break-even', but got {result}"

def test_negative_units_sold():
    with pytest.raises(ValueError) as excinfo:
        calculate_revenue(-100, 45.00)
    assert "Units sold cannot be negative." in str(excinfo.value), f"Unexpected error message: {excinfo.value}"

def test_negative_selling_price():
    with pytest.raises(ValueError) as excinfo:
        calculate_revenue(100,-45.00)
    assert "Selling price cannot be negative." in str(excinfo.value), f"Unexpected error message: {excinfo.value}"  

def test_zero_revenue():
    with pytest.raises(ValueError) as excinfo:
        calculate_profit_margin(7500.0, 0.0)    
    assert "Revenue cannot be zero for profit margin calculation." in str(excinfo.value), f"Unexpected error message: {excinfo.value}"

def test_zero_previous_revenue():
    with pytest.raises(ValueError) as excinfo:
        calculate_revenue_growth(22500.0, 0.0)
    assert "Previous revenue cannot be zero for growth calculation." in str(excinfo.value), f"Unexpected error message: {excinfo.value}"    

    