import os
import json
import time
import threading
from fastapi import FastAPI, Request, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlmodel import Session, select
from fpdf import FPDF
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Sovereign Architecture Imports
from .database import engine, init_db
from .models import OperationalMetric
from .processor.ocr_engine import extract_text_from_pdf
from .processor.llm_logic import get_vendor_risk_score

app = FastAPI(title="OpenOperations-AI")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/static")

# --- DATA SOVEREIGNTY PERSISTENCE ---

def save_to_db(analysis_raw: str, file_path: str):
    """
    Parses raw LLM output and commits to the local SQLite/ZFS-backed DB.
    Includes aggressive scrubbing for local LLM noise.
    """
    try:
        # 1. Aggressive JSON Scrubbing
        scrubbed = analysis_raw.strip()
        if "```" in scrubbed:
            # Extracts content between ```json and ``` or just ```
            scrubbed = scrubbed.split("```")[-2].split("json")[-1].strip()
        
        data = json.loads(scrubbed)
        filename = os.path.basename(file_path)
        
        with Session(engine) as session:
            # Map LLM keys to Database Fields
            # Using .get() with defaults matches the 'Resilience is Mandatory' principle
            metric = OperationalMetric(
                site_id=data.get("Site_ID", "Site_Unknown"),
                vendor=data.get("Vendor", "Unknown"),
                amount=float(data.get("Total", 0.0)),
                category=data.get("Category", "General"),
                risk_score=int(data.get("Risk Score", 5)),
                risk_summary=data.get("Reasoning", "Processed via Mistral-Nemo"),
                processed_file=filename
            )
            session.add(metric)
            session.commit()
            print(f"[!] Sovereign DB Committed: {data.get('Vendor')} | ${data.get('Total')}")
            
    except Exception as e:
        print(f"[X] Parsing Failure: {e}")
        print(f"[DEBUG] Raw LLM Output: {analysis_raw}")

# --- AUTOMATED INGESTION ---

class InvoiceHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith(".pdf"):
            print(f"[*] Processing: {event.src_path}")
            text = extract_text_from_pdf(event.src_path)
            context = "HIPAA/NIST Hardened Site; BAA Active."
            analysis = get_vendor_risk_score(text, context)
            save_to_db(analysis, event.src_path)

def run_watcher():
    path = "./data/ingestion_zone"
    os.makedirs(path, exist_ok=True)
    observer = Observer()
    observer.schedule(InvoiceHandler(), path, recursive=False)
    observer.start()
    try:
        while True: time.sleep(1)
    except:
        observer.stop()
    observer.join()

# --- LIFECYCLE & API ---

@app.on_event("startup")
def on_startup():
    init_db()
    threading.Thread(target=run_watcher, daemon=True).start()

@app.get("/")
async def serve_dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/metrics")
async def get_metrics():
    with Session(engine) as session:
        return session.exec(select(OperationalMetric).order_by(OperationalMetric.timestamp.desc())).all()

@app.get("/api/report")
async def generate_pdf_report():
    """Generates a Sovereign Operational Report as a PDF safely."""
    try:
        with Session(engine) as session:
            statement = select(OperationalMetric).order_by(OperationalMetric.timestamp.desc())
            results = session.exec(statement).all()

        pdf = FPDF()
        pdf.add_page()
        
        # Header - Sovereign Architecture Branding
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(0, 10, "OpenOperations-AI: Sovereign Risk Report", ln=True, align='C')
        pdf.set_font("helvetica", "", 10)
        pdf.cell(0, 10, f"Generated: {time.ctime()} | Precision 7780 Node", ln=True, align='C')
        pdf.ln(10)

        # Table Headers
        pdf.set_fill_color(30, 41, 59) # Dark Slate to match UI
        pdf.set_text_color(255, 255, 255)
        pdf.cell(50, 10, "Vendor", 1, 0, 'C', True)
        pdf.cell(30, 10, "Site_ID", 1, 0, 'C', True)
        pdf.cell(30, 10, "Amount", 1, 0, 'C', True)
        pdf.cell(20, 10, "Risk", 1, 0, 'C', True)
        pdf.cell(60, 10, "Category", 1, 1, 'C', True)

        # Data Rows
        pdf.set_text_color(0, 0, 0)
        for m in results:
            pdf.cell(50, 8, str(m.vendor)[:25], 1)
            pdf.cell(30, 8, str(m.site_id), 1)
            pdf.cell(30, 8, f"${m.amount:.2f}", 1)
            pdf.cell(20, 8, f"{m.risk_score}/10", 1)
            pdf.cell(60, 8, str(m.category)[:30], 1, 1)

        # Convert PDF to bytes for FastAPI Response
        pdf_bytes = pdf.output()
        
        return Response(
            content=bytes(pdf_bytes), 
            media_type="application/pdf", 
            headers={"Content-Disposition": "attachment; filename=Sovereign_Report.pdf"}
        )
    except Exception as e:
        print(f"[X] PDF Export Failed: {e}")
        return Response(content="Error generating report", status_code=500)