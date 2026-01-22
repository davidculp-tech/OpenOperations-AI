import ollama

def get_vendor_risk_score(invoice_text, security_posture):
    """
    Forces Mistral-Nemo to act as a pure data extraction engine.
    Ensures 1:1 mapping between PDF text and the Sovereign DB.
    """
    # Stripped-down prompt to focus only on key entities
    prompt = f"""
    TASK: Extract invoice data into JSON.
    FORMAT: {{ "Vendor": "name", "Site_ID": "id", "Total": 0.0, "Category": "type", "Risk Score": 0, "Reasoning": "text" }}
    
    TEXT:
    {invoice_text}

    CONTEXT:
    {security_posture}
    
    Return ONLY JSON. No preamble. No markdown blocks.
    """
    
    try:
        response = ollama.generate(model='mistral-nemo', prompt=prompt)
        # Return raw string; we handle the cleaning in main.py
        return response['response']
    except Exception as e:
        print(f"[X] Ollama Communication Error: {e}")
        return "{}"