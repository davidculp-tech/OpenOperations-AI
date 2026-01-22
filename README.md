# **OpenOperations-AI: Sovereign Resource Orchestrator**

## **1\. Introduction: The Operational Pillar**

**OpenOperations-AI** is a local-first, privacy-protected Business Intelligence (BI) engine designed for high-growth, multi-site organizations. In an industry where operational data is often siloed in the cloud, this tool provides a **"Sovereign"** alternative—automating document ingestion and vendor risk scoring entirely on-premise.

This project serves as **Exhibit VII** of my technical portfolio, bridging the gap between clinical data sovereignty and enterprise resource optimization.

## **2\. Core Philosophy**

* **Resilience by Design:** Integrated with ZFS replication and High-Availability clusters to ensure zero data loss during ingestion.  
* **Data Sovereignty:** Adheres to the moral obligation of keeping sensitive financial and security metadata out of the cloud.  
* **Resourceful Engineering:** Repurposes existing high-performance local compute (Dell Precision 7780 / Proxmox HA) to replace five-figure SaaS subscriptions.

## **3\. The 6-Layer Architecture**

Following the **Sovereign Architect** model, this tool operates across the interlocking layers of the autonomous datacenter:

* **Layer 1 (Ingestion):** A Python-based `FileSystemWatcher` provides zero-touch document detection.  
* **Layer 5 (Intelligence):** Local OCR via Tesseract and LLM analysis via **Ollama (Mistral-Nemo)**.  
* **Layer 6 (Governance):** Deterministic risk scoring based on **NIST 800-53** and internal security postures.

## **4\. Tech Stack**

* **Language:** Python 3.11+ (FastAPI, SQLModel)  
* **AI/ML:** Ollama, Tesseract OCR, PyMuPDF  
* **Database:** SQLite (ZFS-Protected)  
* **UI:** Tailwind CSS / Vanilla JS

## **5\. Installation & Sovereign Deployment**

### **Prerequisites**

* **Ollama:** Running `mistral-nemo` locally.  
* **Tesseract-OCR:** Installed and mapped to the system `PATH`.

### **Setup**

Bash

```
# Clone the repository
git clone https://github.com/davidculp-tech/OpenOperations-AI.git
cd OpenOperations-AI

# Install local-first dependencies
pip install -r requirements.txt

# Initialize the Sovereign Watcher and API
python -m uvicorn app.main:app --reload
```

## **6\. Business Impact & ROI**

* **Deployment Velocity:** Reduces operational audit time by 80% through automated ingestion.  
* **Hardened Compliance:** Provides a real-time "Pass/Fail" report for vendor security maturity.  
* **Sustainability:** Diverts operational overhead into automated pipelines, maximizing hardware ROI.

---

**Contact:** david.culp@davidculp.tech | [LinkedIn](https://www.google.com/search?q=https://linkedin.com/in/david-c-13682186/)

