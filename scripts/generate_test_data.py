from faker import Faker
from fpdf import FPDF
import random

fake = Faker()

def create_synthetic_invoice(filename, site_id):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", 'B', 16)
    
    # Header - Synthetic Vendor
    pdf.cell(40, 10, f"Vendor: {fake.company()}")
    pdf.ln(10)
    pdf.set_font("Arial", size=12)
    pdf.cell(40, 10, f"Site ID: {site_id}")
    pdf.ln(20)
    
    # Line Items
    total = 0
    for _ in range(random.randint(1, 5)):
        item_cost = random.uniform(10.0, 500.0)
        total += item_cost
        pdf.cell(40, 10, f"Item: {fake.word()} - ${item_cost:.2f}")
        pdf.ln(10)
    
    pdf.ln(10)
    pdf.cell(40, 10, f"TOTAL DUE: ${total:.2f}")
    pdf.output(filename)

# Generate 50 test invoices for your 32 sites
for i in range(50):
    site = f"Site_{random.randint(1, 32)}"
    create_synthetic_invoice(f"data/ingestion_zone/invoice_{i}.pdf", site)