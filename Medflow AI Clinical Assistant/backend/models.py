"""Data models and schemas for MedFlow AI Clinical Documentation Assistant."""

from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class MedicalSpecialty(str, Enum):
    GENERAL_MEDICINE = "General Medicine"
    CARDIOLOGY = "Cardiology"
    PEDIATRICS = "Pediatrics"
    ORTHOPEDICS = "Orthopedics"
    PSYCHIATRY = "Psychiatry"
    DERMATOLOGY = "Dermatology"
    PULMONOLOGY = "Pulmonology"
    NEUROLOGY = "Neurology"
    EMERGENCY = "Emergency Medicine"


class SpeakerRole(str, Enum):
    DOCTOR = "Doctor"
    PATIENT = "Patient"
    NURSE = "Nurse"
    COMPANION = "Companion/Family"
    SYSTEM = "System"


class EncounterStatus(str, Enum):
    WAITING_TRIAGE = "Waiting Triage"
    IN_PROGRESS = "In Progress"
    AI_GENERATED = "AI Generated"
    PENDING_REVIEW = "Pending Doctor Review"
    SIGNED = "Signed & Finalized"
    ARCHIVED = "Archived"


class Vitals(BaseModel):
    bp_systolic: Optional[int] = Field(None, description="Systolic Blood Pressure (mmHg)", ge=50, le=260)
    bp_diastolic: Optional[int] = Field(None, description="Diastolic Blood Pressure (mmHg)", ge=30, le=160)
    heart_rate: Optional[int] = Field(None, description="Heart Rate (BPM)", ge=30, le=240)
    respiratory_rate: Optional[int] = Field(None, description="Respiratory Rate (Breaths/min)", ge=8, le=60)
    spo2: Optional[float] = Field(None, description="Oxygen Saturation (%)", ge=50.0, le=100.0)
    temperature_c: Optional[float] = Field(None, description="Temperature (°C)", ge=34.0, le=43.0)
    bmi: Optional[float] = Field(None, description="Body Mass Index", ge=10.0, le=70.0)
    pain_score: Optional[int] = Field(0, description="Pain Score (0-10)", ge=0, le=10)
    triage_notes: Optional[str] = Field(None, description="Nurse triage intake notes")
    recorded_at: datetime = Field(default_factory=datetime.utcnow)
    recorded_by: Optional[str] = Field("Nurse Sarah Jenkins, RN", description="Nurse name")


class AllergySeverity(str, Enum):
    MILD = "Mild"
    MODERATE = "Moderate"
    SEVERE = "Severe"
    ANAPHYLAXIS = "Life-Threatening / Anaphylaxis"


class AllergyRecord(BaseModel):
    id: str = Field(default_factory=lambda: f"alg-{datetime.utcnow().timestamp()}")
    allergen: str
    reaction: str
    severity: AllergySeverity = AllergySeverity.MODERATE
    verified_date: str = "2024-01-15"
    status: str = "Active"


class ProblemListEntry(BaseModel):
    id: str = Field(default_factory=lambda: f"prb-{datetime.utcnow().timestamp()}")
    condition: str
    icd10_code: Optional[str] = None
    diagnosed_date: str = "2022-05-10"
    status: str = "Active"  # Active, Well-Controlled, Monitoring, In Remission
    clinical_notes: Optional[str] = None


class HistoricalMedication(BaseModel):
    id: str = Field(default_factory=lambda: f"rxhist-{datetime.utcnow().timestamp()}")
    drug_name: str
    dosage: str
    frequency: str = "Daily"
    route: str = "Oral"
    start_date: str = "2023-01-01"
    end_date: Optional[str] = None
    prescribed_by: str = "Dr. Elena Rostova, MD"
    status: str = "Active"  # Active, Discontinued, Completed


class VitalsHistoryRecord(BaseModel):
    timestamp: str
    bp_systolic: int
    bp_diastolic: int
    heart_rate: int
    spo2: float
    temperature_c: float
    bmi: float
    recorded_by: str = "Nurse Sarah Jenkins, RN"
    encounter_type: str = "Follow-up Visit"


class SurgicalHistoryEntry(BaseModel):
    procedure: str
    year: str
    facility: Optional[str] = "MedFlow Premier Health Center"
    notes: Optional[str] = None


class FamilyHistoryEntry(BaseModel):
    relation: str  # Father, Mother, Sibling, etc.
    condition: str
    notes: Optional[str] = None


class PastEncounterSummary(BaseModel):
    id: str
    encounter_date: str
    specialty: str
    doctor_name: str = "Dr. Elena Rostova, MD"
    encounter_type: str = "In-Person Consultation"
    chief_complaint: str
    primary_diagnosis: str
    icd10_codes: List[str] = Field(default_factory=list)
    soap_summary: Optional[Dict[str, str]] = None
    prescriptions_summary: List[str] = Field(default_factory=list)
    status: str = "Signed & Finalized"


class Patient(BaseModel):
    id: str
    mrn: str = Field(..., description="Medical Record Number")
    name: str
    age: int
    gender: str
    dob: str
    phone: Optional[str] = None
    email: Optional[str] = None
    blood_group: Optional[str] = "O+"
    known_allergies: List[str] = Field(default_factory=list)
    chronic_conditions: List[str] = Field(default_factory=list)
    current_medications: List[str] = Field(default_factory=list)
    emergency_contact: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)


class PatientDetailedHistory(BaseModel):
    patient: Patient
    problem_list: List[ProblemListEntry] = Field(default_factory=list)
    allergies: List[AllergyRecord] = Field(default_factory=list)
    medications: List[HistoricalMedication] = Field(default_factory=list)
    vitals_history: List[VitalsHistoryRecord] = Field(default_factory=list)
    surgical_history: List[SurgicalHistoryEntry] = Field(default_factory=list)
    family_history: List[FamilyHistoryEntry] = Field(default_factory=list)
    past_encounters: List[PastEncounterSummary] = Field(default_factory=list)
    social_history: Optional[str] = None
    immunization_status: Optional[str] = "Up to date"



class ClinicalEntity(BaseModel):
    text: str
    category: str  # Symptom, Medication, Anatomy, Vital, Procedure, Condition
    confidence: float = 0.95


class DialogueTurn(BaseModel):
    turn_id: int
    speaker: SpeakerRole
    timestamp: str
    text: str
    entities: List[ClinicalEntity] = Field(default_factory=list)


class Transcript(BaseModel):
    encounter_id: str
    raw_text: str
    turns: List[DialogueTurn] = Field(default_factory=list)
    duration_seconds: int = 0
    word_count: int = 0
    diarization_confidence: float = 0.98


class ICD10Code(BaseModel):
    code: str
    description: str
    category: str
    confidence: float = Field(0.95, ge=0.0, le=1.0)
    clinical_rationale: str


class PrescriptionItem(BaseModel):
    id: Optional[str] = None
    drug_name: str
    generic_name: Optional[str] = None
    dosage: str
    route: str = "Oral"
    frequency: str = "Once daily"
    duration: str = "7 days"
    quantity: Optional[str] = "30 tablets"
    indication: Optional[str] = None
    instructions: str = "Take with water after meals."
    warnings: Optional[str] = None
    is_controlled: bool = False


class Prescription(BaseModel):
    id: str
    encounter_id: str
    patient_id: str
    patient_name: str
    doctor_name: str
    doctor_license: str = "MD-948210-CA"
    clinic_name: str = "MedFlow Premier Health Center"
    issued_at: datetime = Field(default_factory=datetime.utcnow)
    items: List[PrescriptionItem] = Field(default_factory=list)
    allergies_checked: bool = True
    allergy_warning: Optional[str] = None
    general_instructions: Optional[str] = "Follow dosage instructions carefully. Contact clinic immediately if adverse reactions occur."
    is_signed: bool = False
    signed_at: Optional[datetime] = None
    signature_hash: Optional[str] = None


class SubjectiveSection(BaseModel):
    chief_complaint: str
    history_of_present_illness: str
    review_of_systems: Dict[str, str] = Field(default_factory=dict)
    past_medical_history: List[str] = Field(default_factory=list)
    medications_reviewed: List[str] = Field(default_factory=list)
    allergies_verified: List[str] = Field(default_factory=list)
    social_and_family_history: Optional[str] = None


class ObjectiveSection(BaseModel):
    vitals_summary: str
    physical_exam: Dict[str, str] = Field(default_factory=dict)
    diagnostic_results: List[str] = Field(default_factory=list)
    clinical_observations: Optional[str] = None


class AssessmentSection(BaseModel):
    primary_diagnosis: str
    secondary_diagnoses: List[str] = Field(default_factory=list)
    differential_diagnoses: List[str] = Field(default_factory=list)
    clinical_reasoning: str
    risk_stratification: Optional[str] = "Low to Moderate Risk"


class PlanSection(BaseModel):
    diagnostic_workup: List[str] = Field(default_factory=list)
    pharmacological_management: List[str] = Field(default_factory=list)
    non_pharmacological_therapy: List[str] = Field(default_factory=list)
    patient_education_and_counseling: List[str] = Field(default_factory=list)
    red_flag_warnings: List[str] = Field(default_factory=list)
    follow_up_instructions: str


class SOAPNote(BaseModel):
    id: str
    encounter_id: str
    specialty: MedicalSpecialty
    generated_at: datetime = Field(default_factory=datetime.utcnow)
    subjective: SubjectiveSection
    objective: ObjectiveSection
    assessment: AssessmentSection
    plan: PlanSection
    specialty_specific_metrics: Dict[str, Any] = Field(default_factory=dict)


class ClinicalEncounter(BaseModel):
    id: str
    patient_id: str
    patient_name: str
    doctor_name: str = "Dr. Elena Rostova, MD"
    specialty: MedicalSpecialty = MedicalSpecialty.GENERAL_MEDICINE
    encounter_date: datetime = Field(default_factory=datetime.utcnow)
    encounter_type: str = "In-Person Consultation"
    status: EncounterStatus = EncounterStatus.IN_PROGRESS
    vitals: Optional[Vitals] = None
    transcript: Optional[Transcript] = None
    soap_note: Optional[SOAPNote] = None
    icd10_codes: List[ICD10Code] = Field(default_factory=list)
    prescription: Optional[Prescription] = None
    ai_model_used: str = "gemini-2.5-flash-lite"
    processing_time_seconds: float = 1.42
    clinical_confidence: float = 0.98
    documentation_completeness: int = 96
    time_saved_minutes: int = 18


class GenerateDocumentationRequest(BaseModel):
    encounter_id: Optional[str] = None
    patient_id: str
    specialty: MedicalSpecialty
    conversation_text: str
    vitals: Optional[Vitals] = None
    doctor_notes: Optional[str] = None
    api_key_override: Optional[str] = None
    model_override: Optional[str] = "gemini-2.5-flash-lite"


class UpdateSOAPRequest(BaseModel):
    subjective: Optional[SubjectiveSection] = None
    objective: Optional[ObjectiveSection] = None
    assessment: Optional[AssessmentSection] = None
    plan: Optional[PlanSection] = None


class SignPrescriptionRequest(BaseModel):
    doctor_name: str
    doctor_license: str
    pin_or_signature: str


class VitalsSubmissionRequest(BaseModel):
    patient_id: str
    vitals: Vitals


class AddConditionRequest(BaseModel):
    condition: str
    icd10_code: Optional[str] = None
    diagnosed_date: Optional[str] = None
    status: str = "Active"
    clinical_notes: Optional[str] = None


class AddAllergyRequest(BaseModel):
    allergen: str
    reaction: str
    severity: AllergySeverity = AllergySeverity.MODERATE
    verified_date: Optional[str] = None


class AddMedicationRequest(BaseModel):
    drug_name: str
    dosage: str
    frequency: str = "Once daily"
    route: str = "Oral"
    start_date: Optional[str] = None
    prescribed_by: Optional[str] = "Dr. Elena Rostova, MD"
    status: str = "Active"


class AnalyticsSummary(BaseModel):
    total_encounters: int
    total_patients: int
    total_time_saved_hours: float
    avg_encounter_documentation_time_mins: float
    documentation_accuracy_rate: float
    coding_compliance_score: float
    specialty_breakdown: Dict[str, int]
    status_distribution: Dict[str, int]
    daily_volume: List[Dict[str, Any]]

