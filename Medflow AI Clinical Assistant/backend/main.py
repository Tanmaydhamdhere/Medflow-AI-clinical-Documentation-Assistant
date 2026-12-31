"""FastAPI Application Entry Point for MedFlow AI Clinical Assistant."""

import os
import uuid
import hashlib
from datetime import datetime
from typing import Dict, Any, List, Optional

from fastapi import FastAPI, HTTPException, Depends, Header, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse

from backend.models import (
    MedicalSpecialty,
    Patient,
    ClinicalEncounter,
    Vitals,
    SOAPNote,
    Prescription,
    PrescriptionItem,
    ICD10Code,
    Transcript,
    DialogueTurn,
    SpeakerRole,
    EncounterStatus,
    GenerateDocumentationRequest,
    UpdateSOAPRequest,
    SignPrescriptionRequest,
    VitalsSubmissionRequest,
    AnalyticsSummary,
    PatientDetailedHistory,
    ProblemListEntry,
    AllergyRecord,
    HistoricalMedication,
    AddConditionRequest,
    AddAllergyRequest,
    AddMedicationRequest
)
from backend.database import db
from backend.ai_service import ai_service
from backend.sample_data import SAMPLE_CONVERSATIONS


app = FastAPI(
    title="MedFlow AI Clinical Assistant API",
    description="Enterprise-grade AI clinical documentation assistant powered by Google Gemini 2.5 Flash Lite.",
    version="2.5.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Enable CORS for local development and web clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", tags=["System"])
def get_health():
    """Health check and AI service status."""
    has_env_key = bool(os.getenv("GEMINI_API_KEY"))
    return {
        "status": "healthy",
        "service": "MedFlow AI Clinical Assistant",
        "version": "2.5.0",
        "gemini_api_configured": has_env_key,
        "active_model": "gemini-2.5-flash-lite",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/api/verify-gemini-key", tags=["System"])
def verify_gemini_key(payload: Dict[str, str]):
    """Verify a Gemini API key by making a test call."""
    key = payload.get("api_key", "").strip()
    if not key:
        raise HTTPException(status_code=400, detail="API key is required.")
    
    try:
        from google import genai
        client = genai.Client(api_key=key)
        res = client.models.generate_content(
            model="gemini-2.5-flash-lite",
            contents="Return exactly the word: ACTIVE"
        )
        return {
            "valid": True,
            "message": "Gemini API key is valid and connected to gemini-2.5-flash-lite.",
            "response_snippet": res.text.strip() if res.text else "OK"
        }
    except Exception as e:
        return {
            "valid": False,
            "message": f"Gemini API verification failed: {str(e)}"
        }


@app.get("/api/specialties", tags=["Clinical Reference"])
def get_specialties():
    """Get list of supported medical specialties and sample cases."""
    specialties_list = []
    for spec in MedicalSpecialty:
        sample = SAMPLE_CONVERSATIONS.get(spec)
        specialties_list.append({
            "id": spec.name,
            "name": spec.value,
            "has_sample": sample is not None,
            "sample_title": sample["title"] if sample else None,
            "sample_patient_id": sample["patient_id"] if sample else None,
            "sample_dialogue": sample["dialogue"] if sample else None,
            "sample_vitals": sample["vitals"] if sample else None
        })
    return specialties_list


@app.get("/api/patients", response_model=List[Patient], tags=["Patients"])
def get_patients():
    """List all registered patients."""
    return db.get_all_patients()


@app.get("/api/patients/{patient_id}", response_model=Patient, tags=["Patients"])
def get_patient(patient_id: str):
    """Retrieve details for a specific patient."""
    patient = db.get_patient(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")
    return patient


@app.get("/api/patients/{patient_id}/history", response_model=PatientDetailedHistory, tags=["Patient History"])
def get_patient_history(patient_id: str):
    """Retrieve full longitudinal clinical history, problem list, past visits, and vitals for a patient."""
    history = db.get_patient_history(patient_id)
    if not history:
        raise HTTPException(status_code=404, detail="Patient history not found.")
    return history


@app.post("/api/patients/{patient_id}/history/conditions", response_model=ProblemListEntry, tags=["Patient History"])
def add_patient_condition(patient_id: str, req: AddConditionRequest):
    """Add a condition or diagnostic entry to patient problem list."""
    entry = db.add_patient_condition(patient_id, req.model_dump())
    if not entry:
        raise HTTPException(status_code=404, detail="Patient not found.")
    return entry


@app.post("/api/patients/{patient_id}/history/allergies", response_model=AllergyRecord, tags=["Patient History"])
def add_patient_allergy(patient_id: str, req: AddAllergyRequest):
    """Add an allergy / drug intolerance record to patient chart."""
    entry = db.add_patient_allergy(patient_id, req.model_dump())
    if not entry:
        raise HTTPException(status_code=404, detail="Patient not found.")
    return entry


@app.post("/api/patients/{patient_id}/history/medications", response_model=HistoricalMedication, tags=["Patient History"])
def add_patient_medication(patient_id: str, req: AddMedicationRequest):
    """Add a medication to patient clinical medication ledger."""
    entry = db.add_patient_medication(patient_id, req.model_dump())
    if not entry:
        raise HTTPException(status_code=404, detail="Patient not found.")
    return entry


@app.post("/api/patients", response_model=Patient, tags=["Patients"])
def create_patient(patient_data: Dict[str, Any]):
    """Register a new patient."""
    return db.create_patient(patient_data)



@app.get("/api/encounters", response_model=List[ClinicalEncounter], tags=["Encounters"])
def get_encounters():
    """List all clinical encounters."""
    return db.get_all_encounters()


@app.get("/api/encounters/{encounter_id}", response_model=ClinicalEncounter, tags=["Encounters"])
def get_encounter(encounter_id: str):
    """Retrieve a single clinical encounter."""
    encounter = db.get_encounter(encounter_id)
    if not encounter:
        raise HTTPException(status_code=404, detail="Encounter not found.")
    return encounter


@app.post("/api/generate-documentation", response_model=ClinicalEncounter, tags=["AI Clinical Engine"])
def generate_documentation(req: GenerateDocumentationRequest):
    """Orchestrates Gemini 2.5 Flash Lite to process clinical conversation dialogue."""
    patient = db.get_patient(req.patient_id)
    if not patient:
        # Create a default fallback patient if not found
        patient = db.create_patient({
            "id": req.patient_id,
            "mrn": f"MRN-{uuid.uuid4().hex[:6].upper()}",
            "name": "Alex Morgan",
            "age": 45,
            "gender": "Non-binary",
            "dob": "1981-05-15",
            "known_allergies": ["NKDA"],
            "chronic_conditions": ["Hypertension"]
        })

    encounter_id = req.encounter_id or f"enc-{uuid.uuid4().hex[:8]}"

    # Extract or use provided vitals
    vitals_dict = req.vitals.model_dump() if req.vitals else None

    # Call AI Clinical Service
    ai_output = ai_service.generate_clinical_documentation(
        encounter_id=encounter_id,
        patient_context=patient.model_dump(),
        specialty=req.specialty,
        raw_conversation=req.conversation_text,
        vitals_context=vitals_dict,
        doctor_notes=req.doctor_notes,
        api_key_override=req.api_key_override,
        model_name=req.model_override
    )

    # Convert AI output to structured models
    raw_turns = ai_output.get("transcript_diarized", [])
    transcript = Transcript(
        encounter_id=encounter_id,
        raw_text=req.conversation_text,
        turns=[DialogueTurn(**t) for t in raw_turns],
        duration_seconds=int(len(req.conversation_text.split()) * 0.4),
        word_count=len(req.conversation_text.split())
    )

    soap_data = ai_output.get("soap_note", {})
    soap_note = SOAPNote(
        id=soap_data.get("id", f"soap-{uuid.uuid4().hex[:8]}"),
        encounter_id=encounter_id,
        specialty=req.specialty,
        subjective=soap_data.get("subjective", {}),
        objective=soap_data.get("objective", {}),
        assessment=soap_data.get("assessment", {}),
        plan=soap_data.get("plan", {}),
        specialty_specific_metrics=soap_data.get("specialty_specific_metrics", {})
    )

    icd10_list = [ICD10Code(**code) for code in ai_output.get("icd10_codes", [])]

    rx_data = ai_output.get("prescription", {})
    rx_items = [PrescriptionItem(**item) for item in rx_data.get("items", [])]
    prescription = Prescription(
        id=rx_data.get("id", f"rx-{uuid.uuid4().hex[:8]}"),
        encounter_id=encounter_id,
        patient_id=patient.id,
        patient_name=patient.name,
        doctor_name=rx_data.get("doctor_name", "Dr. Elena Rostova, MD"),
        doctor_license=rx_data.get("doctor_license", "MD-948210-CA"),
        clinic_name=rx_data.get("clinic_name", "MedFlow Premier Health Center"),
        items=rx_items,
        allergies_checked=rx_data.get("allergies_checked", True),
        allergy_warning=rx_data.get("allergy_warning"),
        general_instructions=rx_data.get("general_instructions", "Take medications as directed.")
    )

    encounter = ClinicalEncounter(
        id=encounter_id,
        patient_id=patient.id,
        patient_name=patient.name,
        doctor_name="Dr. Elena Rostova, MD",
        specialty=req.specialty,
        status=EncounterStatus.PENDING_REVIEW,
        vitals=req.vitals,
        transcript=transcript,
        soap_note=soap_note,
        icd10_codes=icd10_list,
        prescription=prescription,
        ai_model_used=ai_output.get("ai_model_used", "gemini-2.5-flash-lite"),
        processing_time_seconds=ai_output.get("processing_time_seconds", 1.45),
        clinical_confidence=ai_output.get("clinical_confidence", 0.98),
        documentation_completeness=ai_output.get("documentation_completeness", 96),
        time_saved_minutes=ai_output.get("time_saved_minutes", 18)
    )

    db.create_encounter(encounter)
    return encounter


@app.put("/api/encounters/{encounter_id}/soap", response_model=ClinicalEncounter, tags=["Encounters"])
def update_soap_note(encounter_id: str, updates: UpdateSOAPRequest):
    """Allows doctor to edit and update sections of the generated SOAP note."""
    encounter = db.get_encounter(encounter_id)
    if not encounter or not encounter.soap_note:
        raise HTTPException(status_code=404, detail="Encounter or SOAP note not found.")

    current_soap = encounter.soap_note
    if updates.subjective:
        current_soap.subjective = updates.subjective
    if updates.objective:
        current_soap.objective = updates.objective
    if updates.assessment:
        current_soap.assessment = updates.assessment
    if updates.plan:
        current_soap.plan = updates.plan

    encounter.soap_note = current_soap
    db.update_encounter(encounter_id, {"soap_note": current_soap})
    return encounter


@app.post("/api/encounters/{encounter_id}/prescriptions/sign", response_model=ClinicalEncounter, tags=["Prescriptions"])
def sign_prescription(encounter_id: str, req: SignPrescriptionRequest):
    """Doctor digitally signs and finalizes the prescription."""
    encounter = db.get_encounter(encounter_id)
    if not encounter or not encounter.prescription:
        raise HTTPException(status_code=404, detail="Encounter or prescription not found.")

    sig_timestamp = datetime.utcnow()
    sig_raw = f"{encounter_id}|{req.doctor_name}|{req.doctor_license}|{req.pin_or_signature}|{sig_timestamp.isoformat()}"
    sig_hash = f"SHA256:{hashlib.sha256(sig_raw.encode()).hexdigest()[:24].upper()}"

    encounter.prescription.is_signed = True
    encounter.prescription.signed_at = sig_timestamp
    encounter.prescription.signature_hash = sig_hash
    encounter.status = EncounterStatus.SIGNED

    db.update_encounter(encounter_id, {
        "prescription": encounter.prescription,
        "status": EncounterStatus.SIGNED
    })
    db.log_audit("SIGN_PRESCRIPTION", f"Prescription signed by {req.doctor_name} for encounter {encounter_id}")
    return encounter


@app.post("/api/vitals", tags=["Nurse Triage"])
def submit_nurse_vitals(req: VitalsSubmissionRequest):
    """Nurse records patient vitals during pre-consultation triage."""
    patient = db.get_patient(req.patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found.")

    db.log_audit("LOG_VITALS", f"Vitals logged for {patient.name}: BP {req.vitals.bp_systolic}/{req.vitals.bp_diastolic}, HR {req.vitals.heart_rate}")
    return {
        "success": True,
        "message": f"Vitals recorded successfully for {patient.name}",
        "vitals": req.vitals
    }


@app.get("/api/encounters/{encounter_id}/fhir", tags=["Interoperability & FHIR"])
def export_fhir_bundle(encounter_id: str):
    """Exports clinical encounter as a standardized HL7 / FHIR R4 Bundle JSON."""
    encounter = db.get_encounter(encounter_id)
    if not encounter:
        raise HTTPException(status_code=404, detail="Encounter not found.")

    patient = db.get_patient(encounter.patient_id)
    patient_name = patient.name if patient else encounter.patient_name

    bundle_id = f"bundle-{uuid.uuid4().hex[:12]}"
    now_iso = datetime.utcnow().isoformat() + "Z"

    entries = [
        # FHIR Patient Resource
        {
            "fullUrl": f"urn:uuid:patient-{encounter.patient_id}",
            "resource": {
                "resourceType": "Patient",
                "id": encounter.patient_id,
                "identifier": [{"system": "http://medflow.health/mrn", "value": patient.mrn if patient else "MRN-000"}],
                "active": True,
                "name": [{"use": "official", "text": patient_name}],
                "gender": (patient.gender.lower() if patient else "unknown"),
                "birthDate": patient.dob if patient else "1980-01-01"
            }
        },
        # FHIR Encounter Resource
        {
            "fullUrl": f"urn:uuid:encounter-{encounter.id}",
            "resource": {
                "resourceType": "Encounter",
                "id": encounter.id,
                "status": "finished" if encounter.status == EncounterStatus.SIGNED else "in-progress",
                "class": {"system": "http://terminology.hl7.org/CodeSystem/v3-ActCode", "code": "AMB", "display": "Ambulatory"},
                "subject": {"reference": f"urn:uuid:patient-{encounter.patient_id}", "display": patient_name},
                "period": {"start": encounter.encounter_date.isoformat() + "Z"},
                "serviceType": {"coding": [{"system": "http://snomed.info/sct", "code": "408443003", "display": encounter.specialty.value if hasattr(encounter.specialty, 'value') else str(encounter.specialty)}]}
            }
        }
    ]

    # FHIR Condition Resources (from ICD-10 codes)
    for idx, icd in enumerate(encounter.icd10_codes):
        entries.append({
            "fullUrl": f"urn:uuid:condition-{idx+1}",
            "resource": {
                "resourceType": "Condition",
                "id": f"cond-{idx+1}",
                "clinicalStatus": {"coding": [{"system": "http://terminology.hl7.org/CodeSystem/condition-clinical", "code": "active"}]},
                "code": {
                    "coding": [
                        {"system": "http://hl7.org/fhir/sid/icd-10-cm", "code": icd.code, "display": icd.description}
                    ],
                    "text": icd.description
                },
                "subject": {"reference": f"urn:uuid:patient-{encounter.patient_id}"}
            }
        })

    # FHIR MedicationRequest Resources (from Prescription)
    if encounter.prescription and encounter.prescription.items:
        for idx, item in enumerate(encounter.prescription.items):
            entries.append({
                "fullUrl": f"urn:uuid:med-req-{idx+1}",
                "resource": {
                    "resourceType": "MedicationRequest",
                    "id": f"medreq-{idx+1}",
                    "status": "active",
                    "intent": "order",
                    "medicationCodeableConcept": {"text": f"{item.drug_name} {item.dosage}"},
                    "subject": {"reference": f"urn:uuid:patient-{encounter.patient_id}"},
                    "dosageInstruction": [
                        {
                            "text": f"{item.route} - {item.frequency} for {item.duration}. {item.instructions}",
                            "timing": {"code": {"text": item.frequency}}
                        }
                    ]
                }
            })

    fhir_bundle = {
        "resourceType": "Bundle",
        "id": bundle_id,
        "type": "document",
        "timestamp": now_iso,
        "total": len(entries),
        "entry": entries
    }

    return fhir_bundle


@app.get("/api/analytics", response_model=AnalyticsSummary, tags=["Analytics"])
def get_analytics():
    """Clinic-wide analytics on time saved, documentation speedup, and specialty distribution."""
    return db.get_analytics()


@app.get("/api/postman-collection", tags=["Developer Tools"])
def download_postman_collection():
    """Download the Postman Collection JSON file for direct API testing."""
    file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "MedFlow_API.postman_collection.json")
    if os.path.exists(file_path):
        return FileResponse(
            file_path,
            media_type="application/json",
            filename="MedFlow_API.postman_collection.json"
        )
    raise HTTPException(status_code=404, detail="Postman collection file not found.")


# Mount frontend static assets
frontend_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/static", StaticFiles(directory=frontend_dir), name="static")

    @app.get("/", include_in_schema=False)
    def serve_frontend_root():
        index_file = os.path.join(frontend_dir, "index.html")
        if os.path.exists(index_file):
            return FileResponse(index_file)
        return {"message": "MedFlow Backend is running. Frontend index.html not yet built."}
