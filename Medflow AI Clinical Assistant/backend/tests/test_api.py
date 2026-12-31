"""Automated test cases for MedFlow AI Clinical Documentation Assistant."""

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.models import MedicalSpecialty

client = TestClient(app)


def test_health_check():
    """Verify health check endpoint returns 200 and expected fields."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "MedFlow AI Clinical Assistant"
    assert "active_model" in data


def test_get_specialties():
    """Verify specialties endpoint returns list of supported medical domains."""
    response = client.get("/api/specialties")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 6
    specialty_names = [s["name"] for s in data]
    assert "Cardiology" in specialty_names
    assert "Pediatrics" in specialty_names
    assert "Orthopedics" in specialty_names


def test_get_patients():
    """Verify patient registry endpoint returns pre-seeded sample patients."""
    response = client.get("/api/patients")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 5
    assert data[0]["mrn"].startswith("MRN-")


def test_generate_documentation_cardiology():
    """Verify AI documentation generation workflow for a Cardiology encounter."""
    payload = {
        "patient_id": "pat-001",
        "specialty": "Cardiology",
        "conversation_text": """[00:00] Doctor: Hello Robert. How are you feeling today?
[00:10] Patient: Doctor, I have been getting chest pressure when climbing stairs.
[00:25] Doctor: Does it radiate to your left shoulder?
[00:30] Patient: Yes, exactly.
[00:45] Doctor: We will increase your Lisinopril to 20mg daily and add Nitroglycerin spray.""",
        "vitals": {
            "bp_systolic": 146,
            "bp_diastolic": 92,
            "heart_rate": 82,
            "spo2": 98.0,
            "temperature_c": 36.7,
            "bmi": 28.4,
            "pain_score": 2
        }
    }

    response = client.post("/api/generate-documentation", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["patient_name"] == "Robert Vance"
    assert data["specialty"] == "Cardiology"

    # Check SOAP Note
    soap = data["soap_note"]
    assert "subjective" in soap
    assert "objective" in soap
    assert "assessment" in soap
    assert "plan" in soap
    assert len(soap["plan"]["pharmacological_management"]) > 0

    # Check ICD-10 codes
    assert len(data["icd10_codes"]) > 0
    assert any("I10" in icd["code"] or "I20" in icd["code"] for icd in data["icd10_codes"])

    # Check Prescription
    assert data["prescription"] is not None
    assert len(data["prescription"]["items"]) > 0
    assert data["prescription"]["is_signed"] is False

    # Test digital prescription signing
    encounter_id = data["id"]
    sign_payload = {
        "doctor_name": "Dr. Elena Rostova, MD",
        "doctor_license": "MD-948210-CA",
        "pin_or_signature": "SIG-TEST-1234"
    }
    sign_res = client.post(f"/api/encounters/{encounter_id}/prescriptions/sign", json=sign_payload)
    assert sign_res.status_code == 200
    signed_data = sign_res.json()
    assert signed_data["prescription"]["is_signed"] is True
    assert signed_data["prescription"]["signature_hash"].startswith("SHA256:")

    # Test FHIR R4 export
    fhir_res = client.get(f"/api/encounters/{encounter_id}/fhir")
    assert fhir_res.status_code == 200
    fhir_data = fhir_res.json()
    assert fhir_data["resourceType"] == "Bundle"
    assert fhir_data["type"] == "document"
    assert len(fhir_data["entry"]) >= 3


def test_nurse_vitals_logging():
    """Verify nurse triage vitals logging."""
    vitals_payload = {
        "patient_id": "pat-002",
        "vitals": {
            "bp_systolic": 102,
            "bp_diastolic": 64,
            "heart_rate": 110,
            "respiratory_rate": 26,
            "spo2": 96.0,
            "temperature_c": 37.5,
            "bmi": 16.0,
            "pain_score": 1,
            "triage_notes": "Mild pediatric wheeze."
        }
    }
    res = client.post("/api/vitals", json=vitals_payload)
    assert res.status_code == 200
    data = res.json()
    assert data["success"] is True


def test_analytics_metrics():
    """Verify analytics endpoint returns aggregated clinical KPIs."""
    response = client.get("/api/analytics")
    assert response.status_code == 200
    data = response.json()
    assert data["total_encounters"] >= 1
    assert data["total_time_saved_hours"] > 0
    assert data["coding_compliance_score"] >= 95.0
    assert "specialty_breakdown" in data


def test_patient_detailed_history():
    """Verify full longitudinal patient history retrieval."""
    response = client.get("/api/patients/pat-001/history")
    assert response.status_code == 200
    data = response.json()
    assert "patient" in data
    assert data["patient"]["id"] == "pat-001"
    assert data["patient"]["name"] == "Robert Vance"
    assert len(data["problem_list"]) >= 2
    assert len(data["allergies"]) >= 1
    assert len(data["medications"]) >= 2
    assert len(data["vitals_history"]) >= 2
    assert len(data["past_encounters"]) >= 1
    assert "surgical_history" in data
    assert "family_history" in data


def test_add_patient_history_items():
    """Verify dynamically adding conditions, allergies, and medications to a patient."""
    # 1. Add Condition
    cond_payload = {
        "condition": "Chronic Kidney Disease Stage 2",
        "icd10_code": "N18.2",
        "status": "Monitoring",
        "clinical_notes": "eGFR 72 mL/min."
    }
    res_cond = client.post("/api/patients/pat-001/history/conditions", json=cond_payload)
    assert res_cond.status_code == 200
    cond_data = res_cond.json()
    assert cond_data["condition"] == "Chronic Kidney Disease Stage 2"
    assert cond_data["icd10_code"] == "N18.2"

    # 2. Add Allergy
    alg_payload = {
        "allergen": "Ciprofloxacin",
        "reaction": "Tendon pain / Achilles tightness",
        "severity": "Moderate"
    }
    res_alg = client.post("/api/patients/pat-001/history/allergies", json=alg_payload)
    assert res_alg.status_code == 200
    alg_data = res_alg.json()
    assert alg_data["allergen"] == "Ciprofloxacin"

    # 3. Add Medication
    med_payload = {
        "drug_name": "CoQ10 (Ubiquinol)",
        "dosage": "100mg",
        "frequency": "Once daily with breakfast",
        "route": "Oral"
    }
    res_med = client.post("/api/patients/pat-001/history/medications", json=med_payload)
    assert res_med.status_code == 200
    med_data = res_med.json()
    assert med_data["drug_name"] == "CoQ10 (Ubiquinol)"

    # Verify all are present in updated history
    updated_res = client.get("/api/patients/pat-001/history")
    assert updated_res.status_code == 200
    updated_hist = updated_res.json()
    assert any(c["condition"] == "Chronic Kidney Disease Stage 2" for c in updated_hist["problem_list"])
    assert any("Ciprofloxacin" in a["allergen"] for a in updated_hist["allergies"])
    assert any("CoQ10" in m["drug_name"] for m in updated_hist["medications"])

