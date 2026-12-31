"""Specialization-Specific Prompt Engineering Templates for MedFlow AI Clinical Documentation Assistant."""

from typing import Dict, Any
from backend.models import MedicalSpecialty


BASE_SYSTEM_INSTRUCTION = """You are MedFlow Clinical AI, an expert board-certified clinical summarization and medical documentation intelligence system.
Your mission is to analyze clinical dialogues between healthcare providers, patients, nurses, and caregivers, and synthesize them into precise, professional, EMR-ready clinical documentation.

CRITICAL CLINICAL RULES:
1. Adhere strictly to the standard SOAP (Subjective, Objective, Assessment, Plan) format.
2. Extract all clinical facts accurately without hallucinating unmentioned lab values or symptoms.
3. Automatically map clinical findings to official ICD-10-CM diagnostic codes with rationale and confidence.
4. Generate structured pharmacological prescription orders with generic name, exact dosage, route, frequency, duration, and safety warnings.
5. Identify any potential drug-drug interactions or known patient allergies.
6. Provide clear, empathetic, and actionable patient discharge instructions.
7. Return strictly valid JSON adhering to the specified schema.
"""


SPECIALTY_SPECIFIC_INSTRUCTIONS: Dict[MedicalSpecialty, str] = {
    MedicalSpecialty.CARDIOLOGY: """
SPECIALTY FOCUS - CARDIOLOGY:
- Assess Cardiovascular Risk Factors, NYHA Functional Class (I-IV), and Canadian Cardiovascular Society Angina Grade.
- Capture details on chest pain characteristics (OPQRST: Onset, Provocation, Quality, Radiation, Severity, Timing).
- Document hemodynamics, auscultation findings (S1, S2, murmurs, rubs, gallops S3/S4, JVD, peripheral edema grading).
- Analyze ECG rhythm/intervals, Echocardiogram parameters (LVEF %, diastolic function, valvular lesions).
- Ensure guideline-directed medical therapy (GDMT) for heart failure, hypertension, CAD, or arrhythmias.
""",
    MedicalSpecialty.PEDIATRICS: """
SPECIALTY FOCUS - PEDIATRICS:
- Document developmental milestones (gross motor, fine motor, language, social-emotional).
- Note birth history, gestational age, feeding history (breast milk, formula, solids), and hydration status.
- Assess immunization status against CDC/AAP schedules.
- Calculate weight-adjusted pediatric medication dosages (mg/kg/day or mg/kg/dose) and verify safe ranges.
- Include explicit parent/caregiver guidance, fever management instructions, and return-to-care precautions.
""",
    MedicalSpecialty.GENERAL_MEDICINE: """
SPECIALTY FOCUS - GENERAL INTERNAL MEDICINE:
- Conduct thorough multi-system Review of Systems (ROS) and holistic chronic disease management.
- Evaluate metabolic control (HbA1c, fasting glucose, lipid panel, eGFR/Cr).
- Perform comprehensive medication reconciliation to prevent polypharmacy and adverse drug reactions.
- Provide preventive health screening status (colonoscopy, mammogram, vaccinations, bone density).
- Detail diet, exercise, smoking cessation, and stress management counseling.
""",
    MedicalSpecialty.ORTHOPEDICS: """
SPECIALTY FOCUS - ORTHOPEDIC SURGERY & SPORTS MEDICINE:
- Document exact mechanism of injury, high vs low energy trauma, onset, and sports/work ergonomics.
- Record detailed Musculoskeletal Examination: Inspection, Palpation, Active & Passive Range of Motion (ROM in degrees).
- Perform special orthopedic provocative tests (e.g., Lachman, McMurray, Anterior Drawer, Hawkins-Kennedy, Phalen's).
- Assess neurovascular status distal to the injury and weight-bearing capability.
- Formulate rehabilitation protocol, physical therapy milestones, bracing/orthotics, and surgical indications if relevant.
""",
    MedicalSpecialty.PSYCHIATRY: """
SPECIALTY FOCUS - PSYCHIATRY & BEHAVIORAL HEALTH:
- Document comprehensive Mental Status Examination (MSE): Appearance, Behavior, Speech, Mood & Affect, Thought Process, Thought Content, Perceptual Disturbances, Cognition, Insight, and Judgment.
- Explicitly document Suicide and Homicide Risk Assessment with protective factors and safety planning.
- Capture psychiatric symptom scales (PHQ-9 for Depression, GAD-7 for Anxiety, PCL-5 for PTSD).
- Record psychotropic medication response, titration schedule, metabolic monitoring, and psychotherapy modalities.
""",
    MedicalSpecialty.DERMATOLOGY: """
SPECIALTY FOCUS - DERMATOLOGY:
- Describe primary and secondary lesion morphology (macule, papule, plaque, patch, vesicle, pustule, wheal, scale, crust).
- Characterize anatomical distribution, symmetry, configuration (annular, linear, grouped), and Fitzpatrick skin phototype.
- For pigmented lesions, apply the ABCDE criteria (Asymmetry, Border irregularity, Color variegation, Diameter >6mm, Evolution).
- Specify dermatoscopic findings, biopsy recommendations, and topical vehicle selection (ointment vs cream vs lotion).
- Include strict sun protection SPF advice and barrier repair instructions.
""",
    MedicalSpecialty.PULMONOLOGY: """
SPECIALTY FOCUS - PULMONOLOGY:
- Detail respiratory symptoms (dyspnea mMRC scale, cough nature, sputum volume/color, hemoptysis, wheezing).
- Document lung auscultation (vesicular, crackles/rales, wheezes, rhonchi, pleural friction rub, stridor).
- Interpret Spirometry/PFTs (FEV1, FVC, FEV1/FVC ratio, post-bronchodilator reversibility, DLCO).
- Review inhaler adherence, spacer usage, smoking pack-years, and trigger avoidance.
- Formulate personalized Asthma/COPD action plan with green/yellow/red zone instructions.
""",
    MedicalSpecialty.NEUROLOGY: """
SPECIALTY FOCUS - NEUROLOGY:
- Document detailed neurological examination: Mental status, Cranial Nerves II-XII, Motor strength (0-5 MRC scale), Sensation, Coordination (finger-to-nose, rapid alternating movements), Gait & Romberg test, and Deep Tendon Reflexes (0-4+).
- Characterize headache or seizure phenotypes (aura, duration, post-ictal state, triggers).
- Calculate relevant clinical risk scores (NIHSS, ABCD2, EDSS).
- Specify neuroimaging requests (Brain MRI/MRA, CT Angio, EEG, EMG/NCS) and follow-up monitoring.
""",
    MedicalSpecialty.EMERGENCY: """
SPECIALTY FOCUS - EMERGENCY MEDICINE:
- Rapid triage assessment, acuity level (ESI 1-5), and primary ABC (Airway, Breathing, Circulation) survey.
- High-risk 'cannot-miss' differential diagnoses rule-out strategy.
- Acute bedside interventions, point-of-care ultrasound (POCUS), serial lactate/cardiac enzyme tracking.
- Immediate disposition plan (Admission to ICU/Step-down/Floor, Observation, or Safe Discharge with strict precautions).
"""
}


JSON_OUTPUT_SCHEMA_INSTRUCTION = """
You MUST produce your response in strictly valid JSON format matching this exact schema:

```json
{
  "transcript_diarized": [
    {
      "turn_id": 1,
      "speaker": "Doctor" | "Patient" | "Nurse" | "Companion/Family",
      "timestamp": "00:05",
      "text": "Dialogue line here...",
      "entities": [
        {"text": "chest tightness", "category": "Symptom", "confidence": 0.98}
      ]
    }
  ],
  "soap_note": {
    "subjective": {
      "chief_complaint": "Clear, concise primary complaint",
      "history_of_present_illness": "Narrative paragraph detailing onset, duration, severity, modifying factors, associated symptoms",
      "review_of_systems": {
        "Constitutional": "Negative for fever, chills, weight loss",
        "Cardiovascular": "Positive for exertional dyspnea; denies syncope",
        "Respiratory": "Negative for chronic cough"
      },
      "past_medical_history": ["Hypertension (5 yrs)", "Hyperlipidemia"],
      "medications_reviewed": ["Lisinopril 10mg daily", "Atorvastatin 20mg nightly"],
      "allergies_verified": ["Penicillin (Rash)", "NKDA if none"],
      "social_and_family_history": "Non-smoker, drinks socially. Father had MI at age 62."
    },
    "objective": {
      "vitals_summary": "BP 138/86 mmHg, HR 74 bpm regular, SpO2 98% room air, Temp 36.8°C, BMI 27.4",
      "physical_exam": {
        "General": "Alert, oriented x3, in no acute distress",
        "Cardiovascular": "Regular rate and rhythm, S1/S2 present, no murmurs, no JVD, peripheral pulses intact 2+",
        "Lungs": "Clear to auscultation bilaterally, no wheezes or crackles"
      },
      "diagnostic_results": ["ECG: Normal sinus rhythm at 72 bpm, no ST-elevation", "Echo: Normal LVEF 55-60%"],
      "clinical_observations": "Patient appears comfortable during conversation, calm affect."
    },
    "assessment": {
      "primary_diagnosis": "Primary clinical diagnosis",
      "secondary_diagnoses": ["Secondary condition 1", "Secondary condition 2"],
      "differential_diagnoses": ["Differential 1", "Differential 2"],
      "clinical_reasoning": "Detailed clinical synthesis justifying the diagnosis based on subjective presentation and objective findings.",
      "risk_stratification": "Moderate Cardiovascular Risk"
    },
    "plan": {
      "diagnostic_workup": ["Lipid panel in 3 months", "Exercise treadmill stress test"],
      "pharmacological_management": ["Increase Lisinopril to 20mg daily", "Continue Atorvastatin 20mg nightly"],
      "non_pharmacological_therapy": ["DASH diet low in sodium (<2g/day)", "30 mins moderate aerobic exercise 5x/week"],
      "patient_education_and_counseling": ["Explained importance of medication compliance and daily BP monitoring"],
      "red_flag_warnings": ["Seek emergency medical care immediately if experiencing severe crushing chest pain, pain radiating to left arm/jaw, or sudden shortness of breath"],
      "follow_up_instructions": "Follow up in clinic in 6 weeks with home blood pressure log."
    },
    "specialty_specific_metrics": {
      "NYHA_Class": "Class II",
      "ASCVD_10yr_Risk": "12.4%"
    }
  },
  "icd10_codes": [
    {
      "code": "I10",
      "description": "Essential (primary) hypertension",
      "category": "Circulatory System",
      "confidence": 0.99,
      "clinical_rationale": "Patient has confirmed history of elevated BP and on antihypertensive therapy."
    }
  ],
  "prescription": {
    "doctor_name": "Dr. Elena Rostova, MD",
    "doctor_license": "MD-948210-CA",
    "clinic_name": "MedFlow Premier Health Center",
    "items": [
      {
        "drug_name": "Lisinopril",
        "generic_name": "Lisinopril",
        "dosage": "20 mg",
        "route": "Oral",
        "frequency": "Once daily in the morning",
        "duration": "90 days",
        "quantity": "90 tablets",
        "indication": "Essential Hypertension",
        "instructions": "Take 1 tablet by mouth daily in the morning with water.",
        "warnings": "Avoid potassium supplements. May cause dry cough or dizziness.",
        "is_controlled": false
      }
    ],
    "allergies_checked": true,
    "allergy_warning": null,
    "general_instructions": "Take all medications as prescribed. Do not stop without consulting your doctor."
  },
  "treatment_plan_summary": "Comprehensive summary of the visit, actions taken, and next clinical steps.",
  "documentation_completeness": 98,
  "clinical_confidence": 0.96,
  "time_saved_minutes": 22
}
```
"""


def build_clinical_prompt(
    specialty: MedicalSpecialty,
    raw_conversation: str,
    patient_context: Dict[str, Any],
    vitals_context: Dict[str, Any] = None,
    doctor_notes: str = None
) -> str:
    """Build a complete, specialization-engineered clinical prompt for Gemini."""
    specialty_instructions = SPECIALTY_SPECIFIC_INSTRUCTIONS.get(
        specialty, SPECIALTY_SPECIFIC_INSTRUCTIONS[MedicalSpecialty.GENERAL_MEDICINE]
    )

    prompt = f"""{BASE_SYSTEM_INSTRUCTION}

{specialty_instructions}

PATIENT CLINICAL CONTEXT:
- Name: {patient_context.get('name', 'Unknown')}
- Age: {patient_context.get('age', 'Unknown')} | Gender: {patient_context.get('gender', 'Unknown')} | MRN: {patient_context.get('mrn', 'Unknown')}
- Known Allergies: {", ".join(patient_context.get('known_allergies', [])) or 'NKDA (No Known Drug Allergies)'}
- Chronic Conditions: {", ".join(patient_context.get('chronic_conditions', [])) or 'None reported'}
- Current Medications: {", ".join(patient_context.get('current_medications', [])) or 'None reported'}

TRIAGE & VITALS CONTEXT:
{vitals_context or 'Recorded at intake by nursing staff: Standard clinical range.'}

ADDITIONAL PHYSICIAN OBSERVATION NOTES:
{doctor_notes or 'None provided.'}

RECORDED CLINICAL CONVERSATION / TRANSCRIPT:
\"\"\"
{raw_conversation}
\"\"\"

{JSON_OUTPUT_SCHEMA_INSTRUCTION}

Respond ONLY with the JSON object. Do not include markdown code block ticks unless raw JSON, do not include preamble or conversational filler.
"""
    return prompt
