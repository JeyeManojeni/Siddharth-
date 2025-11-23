CREATE DATABASE trade_analysis;

-- Connect to trade_analysis
CREATE TABLE shipments (
    id SERIAL PRIMARY KEY,
    date_of_shipment DATE,
    year INTEGER,
    month INTEGER,
    quarter INTEGER,
    goods_description TEXT,
    unit_standardized TEXT,
    hsn_code TEXT,
    hsn_description TEXT,
    quantity NUMERIC,
    total_value_inr NUMERIC,
    duty_paid_inr NUMERIC,
    supplier_name TEXT,
    unit_price_usd NUMERIC,
    model_number TEXT,
    capacity_spec TEXT,
    material_type TEXT,
    grand_total_inr NUMERIC,
    category TEXT,
    sub_category TEXT,
    landed_cost_per_unit NUMERIC
);