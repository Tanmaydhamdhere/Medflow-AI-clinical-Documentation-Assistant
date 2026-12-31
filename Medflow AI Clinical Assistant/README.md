# 🏥 MedFlow – AI Clinical Documentation Assistant

**MedFlow** is an enterprise-grade, AI-powered clinical documentation and ambient listening assistant designed to eliminate administrative burden for healthcare providers. MedFlow transcribes doctor-patient conversations and automatically synthesizes them into structured transcripts, specialization-tailored SOAP notes, ICD-10 diagnostic codes, comprehensive treatment plans, and digitally-signed prescriptions.

---

## 🌟 Key Highlights & Capabilities

- **⚡ Gemini 2.5 Flash Lite Integration**: Powered by Google's latest high-throughput, low-latency clinical model (`gemini-2.5-flash-lite`) via the official `google-genai` Python SDK.
- **🩺 Specialization-Tailored Prompt Engineering**:
  - **Cardiology**: NYHA functional class, CCS angina grading, hemodynamics, ECG/Echo parameters, GDMT protocols.
  - **Pediatrics**: Developmental milestones, AAP immunization schedules, weight-adjusted dosing ($mg/kg/day$), caregiver guidance.
  - **General Internal Medicine**: Multi-system Review of Systems (ROS), chronic disease co-management (T2D, HTN, CKD), preventive screenings.
  - **Orthopedics**: Musculoskeletal physical exams, Range of Motion (ROM), joint stability tests (Lachman, McMurray), RICE protocols.
  - **Psychiatry**: Comprehensive Mental Status Examination (MSE), PHQ-9 & GAD-7 quantification, suicide risk assessment, psychotropics titration.
  - **Dermatology**: Lesion morphology (ABCDE criteria), body distribution mapping, topical vs systemic therapies, barrier repair regimens.
- **🏷️ Automated ICD-10-CM Codification**: Extracts official diagnostic codes with clinical justifications and confidence scores.
- **💊 Digital Prescription & Drug-Allergy Safety**: Structured medication schedules with generic drug names, route, frequency, duration, contraindication alerts, and **1-Click Cryptographic Digital Sign-Off** ($SHA-256$ verification stamp).
- **🌐 HL7 / FHIR R4 Interoperability**: Exports full encounter bundles containing `Patient`, `Encounter`, `Condition`, and `MedicationRequest` resources.
- **👥 Role-Based Clinical Dashboards**:
  - **Doctor Console**: Ambient audio recording, live waveform visualizer, side-by-side diarized dialogue turns with tagged clinical entities, editable SOAP tabs, and PDF export.
  - **Nurse Triage Station**: Pre-consultation intake, biometric vitals logging (BP, HR, SpO2, Temp, BMI), visual 0-10 pain scale rating, allergy alerts, and queue dispatch.
  - **Clinic Administrator**: Operational metrics on physician hours saved, documentation speedup, specialty distribution charts, and HIPAA audit trails.
- **📮 Postman Collection Ready**: Includes `MedFlow_API.postman_collection.json` with pre-configured requests, environment variables, and test assertions.

---

## 🏗️ Architecture & Technology Stack

```
MedFlow System Architecture
├── Frontend (Vanilla CSS3 + HTML5 + JS + Lucide Icons + Chart.js)
│   ├── Doctor Console (Ambient listening, SOAP tabs, ICD-10, Prescriptions)
│   ├── Nurse Triage Station (Biometrics, Pain Scale, Queue)
│   └── Administrator Dashboard (Throughput analytics, compliance audits)
│
├── REST API Backend (FastAPI + Uvicorn)
│   ├── /api/generate-documentation (Gemini 2.5 Flash Lite Prompt Orchestrator)
│   ├── /api/specialties (Specialty-specific clinical prompts & cases)
│   ├── /api/encounters (Encounter lifecycle & SOAP editing)
│   ├── /api/encounters/{id}/prescriptions/sign (Digital signing)
│   ├── /api/encounters/{id}/fhir (FHIR R4 Bundle Export)
│   ├── /api/vitals (Nurse Triage intake)
│   └── /api/analytics (Clinic performance & time-savings KPIs)
│
└── AI & Clinical Engine
    ├── google-genai SDK (gemini-2.5-flash-lite, gemini-2.5-flash, gemini-3.7-flash)
    ├── Specialization Prompt Engineering Layer
    └── High-Fidelity Clinical NLP Fallback & Rule Engine
```

---

## 🚀 Quick Start & Installation

### 1. Prerequisites
- Python 3.10+
- (Optional) Google Gemini API Key from [Google AI Studio](https://aistudio.google.com/)

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. (Optional) Set Environment Variables
Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
> *Note: MedFlow works immediately out-of-the-box even without an API key thanks to its built-in clinical NLP simulation engine.*

### 4. Run the Application
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

Open your browser and navigate to:
- **Clinical Web Application**: `http://127.0.0.1:8000`
- **Interactive OpenAPI / Swagger Docs**: `http://127.0.0.1:8000/docs`
- **Postman Collection Download**: `http://127.0.0.1:8000/api/postman-collection`

---

## 🧪 Automated Testing

Run the automated test suite with pytest:
```bash
python -m pytest backend/tests/test_api.py -v
```

---

## 📮 Postman Collection

Import `MedFlow_API.postman_collection.json` directly into Postman to test all endpoints:
1. **Health Check & AI Status** (`GET /api/health`)
2. **List Specialties & Templates** (`GET /api/specialties`)
3. **Nurse Logs Triage Vitals** (`POST /api/vitals`)
4. **Generate Clinical Documentation** (`POST /api/generate-documentation`)
5. **Update SOAP Note** (`PUT /api/encounters/{id}/soap`)
6. **Digitally Sign Prescription** (`POST /api/encounters/{id}/prescriptions/sign`)
7. **Export FHIR R4 Bundle** (`GET /api/encounters/{id}/fhir`)
8. **Clinic Analytics & Metrics** (`GET /api/analytics`)

---

## 📄 License
MIT License - MedFlow AI Clinical Assistant Team
