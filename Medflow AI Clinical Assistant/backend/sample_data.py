"""Pre-loaded sample medical dialogue datasets, patients, and clinical cases for MedFlow demo."""

from typing import List, Dict, Any
from backend.models import MedicalSpecialty

SAMPLE_PATIENTS: List[Dict[str, Any]] = [
    {
        "id": "pat-001",
        "mrn": "MRN-849201",
        "name": "Robert Vance",
        "age": 58,
        "gender": "Male",
        "dob": "1968-04-12",
        "phone": "+1 (555) 234-8901",
        "email": "robert.vance@example.com",
        "blood_group": "A+",
        "known_allergies": ["Sulfa Drugs (Hives)", "Codeine (Nausea)"],
        "chronic_conditions": ["Essential Hypertension (6 yrs)", "Hyperlipidemia", "Mild Sleep Apnea"],
        "current_medications": ["Lisinopril 10mg PO Daily", "Atorvastatin 20mg PO Nightly", "Aspirin 81mg Daily"],
        "emergency_contact": "Phyllis Vance (Wife) - +1 (555) 234-8902"
    },
    {
        "id": "pat-002",
        "mrn": "MRN-312984",
        "name": "Maya Lin (Pediatric)",
        "age": 7,
        "gender": "Female",
        "dob": "2019-08-25",
        "phone": "+1 (555) 876-1234",
        "email": "sarah.lin.parent@example.com",
        "blood_group": "O+",
        "known_allergies": ["Peanuts (Anaphylaxis)", "Amoxicillin (Skin rash)"],
        "chronic_conditions": ["Moderate Persistent Asthma", "Allergic Rhinitis"],
        "current_medications": ["Fluticasone Propionate Inhaler 44mcg 2 puffs BID", "Albuterol HFA MDI PRN"],
        "emergency_contact": "Sarah Lin (Mother) - +1 (555) 876-1234"
    },
    {
        "id": "pat-003",
        "mrn": "MRN-572019",
        "name": "David Miller",
        "age": 29,
        "gender": "Male",
        "dob": "1997-11-03",
        "phone": "+1 (555) 432-6789",
        "email": "david.miller97@example.com",
        "blood_group": "B+",
        "known_allergies": ["No Known Drug Allergies (NKDA)"],
        "chronic_conditions": ["None"],
        "current_medications": ["Ibuprofen 400mg PRN for pain"],
        "emergency_contact": "Jessica Miller (Sister) - +1 (555) 432-6780"
    },
    {
        "id": "pat-004",
        "mrn": "MRN-621804",
        "name": "Eleanor Thorne",
        "age": 64,
        "gender": "Female",
        "dob": "1962-02-18",
        "phone": "+1 (555) 789-3456",
        "email": "e.thorne62@example.com",
        "blood_group": "AB+",
        "known_allergies": ["Penicillin (Severe rash/angioedema)"],
        "chronic_conditions": ["Type 2 Diabetes Mellitus (12 yrs)", "Diabetic Peripheral Neuropathy", "Hypertension"],
        "current_medications": ["Metformin 1000mg BID", "Empagliflozin 10mg Daily", "Losartan 50mg Daily", "Gabapentin 300mg TID"],
        "emergency_contact": "Thomas Thorne (Son) - +1 (555) 789-3457"
    },
    {
        "id": "pat-005",
        "mrn": "MRN-902341",
        "name": "Sophia Bennett",
        "age": 34,
        "gender": "Female",
        "dob": "1992-06-14",
        "phone": "+1 (555) 654-9870",
        "email": "sophia.bennett@example.com",
        "blood_group": "O-",
        "known_allergies": ["NKDA"],
        "chronic_conditions": ["Generalized Anxiety Disorder", "Recurrent Major Depressive Episodes"],
        "current_medications": ["Sertraline 50mg PO Daily", "Clonazepam 0.5mg PRN acute panic"],
        "emergency_contact": "Mark Bennett (Spouse) - +1 (555) 654-9871"
    },
    {
        "id": "pat-006",
        "mrn": "MRN-419823",
        "name": "Marcus Aurelius Diaz",
        "age": 42,
        "gender": "Male",
        "dob": "1984-09-30",
        "phone": "+1 (555) 321-4567",
        "email": "marcus.diaz@example.com",
        "blood_group": "A-",
        "known_allergies": ["Latex"],
        "chronic_conditions": ["Atopic Dermatitis / Chronic Eczema", "Seasonal Allergies"],
        "current_medications": ["Cetirizine 10mg Daily", "Hydrocortisone 1% cream PRN"],
        "emergency_contact": "Elena Diaz (Wife) - +1 (555) 321-4568"
    },
    {
        "id": "pat-007",
        "mrn": "MRN-781042",
        "name": "George Henderson",
        "age": 72,
        "gender": "Male",
        "dob": "1954-03-14",
        "phone": "+1 (555) 678-1234",
        "email": "george.henderson@example.com",
        "blood_group": "O+",
        "known_allergies": ["Aspirin (Bronchospasm)", "ACE Inhibitors (Angioedema)"],
        "chronic_conditions": ["COPD (GOLD Stage II)", "Atrial Fibrillation", "Chronic Kidney Disease (Stage 3a)"],
        "current_medications": ["Tiotropium 18mcg Inhalation Daily", "Apixaban 5mg PO BID", "Metoprolol Succinate 50mg Daily"],
        "emergency_contact": "Margaret Henderson (Wife) - +1 (555) 678-1235"
    },
    {
        "id": "pat-008",
        "mrn": "MRN-519230",
        "name": "Chloe Vance",
        "age": 16,
        "gender": "Female",
        "dob": "2010-11-22",
        "phone": "+1 (555) 234-8905",
        "email": "chloe.vance.parent@example.com",
        "blood_group": "A+",
        "known_allergies": ["NKDA"],
        "chronic_conditions": ["Adolescent Idiopathic Scoliosis", "Migraine with Aura"],
        "current_medications": ["Sumatriptan 50mg PO PRN at onset", "Magnesium Glycinate 400mg Daily"],
        "emergency_contact": "Phyllis Vance (Mother) - +1 (555) 234-8902"
    },
    {
        "id": "pat-009",
        "mrn": "MRN-893120",
        "name": "Priya Sharma",
        "age": 38,
        "gender": "Female",
        "dob": "1988-07-09",
        "phone": "+1 (555) 890-4567",
        "email": "priya.sharma@example.com",
        "blood_group": "B+",
        "known_allergies": ["Sulfa Drugs (Stevens-Johnson Risk)"],
        "chronic_conditions": ["Systemic Lupus Erythematosus (SLE)", "Raynaud's Phenomenon"],
        "current_medications": ["Hydroxychloroquine 200mg Daily", "Nifedipine ER 30mg Daily", "Vitamin D3 2000 IU Daily"],
        "emergency_contact": "Raj Sharma (Spouse) - +1 (555) 890-4568"
    },
    {
        "id": "pat-010",
        "mrn": "MRN-140928",
        "name": "Samuel Ortiz",
        "age": 51,
        "gender": "Male",
        "dob": "1975-01-20",
        "phone": "+1 (555) 345-6789",
        "email": "samuel.ortiz@example.com",
        "blood_group": "O-",
        "known_allergies": ["Iodinated Contrast Media (Pre-medicate)"],
        "chronic_conditions": ["Post-PCI Stent (LAD - 2024)", "Hyperlipidemia", "Essential Hypertension"],
        "current_medications": ["Clopidogrel 75mg Daily", "Rosuvastatin 40mg Nightly", "Carvedilol 12.5mg BID", "Aspirin 81mg Daily"],
        "emergency_contact": "Lucia Ortiz (Wife) - +1 (555) 345-6780"
    }
]


SAMPLE_CONVERSATIONS: Dict[MedicalSpecialty, Dict[str, Any]] = {
    MedicalSpecialty.CARDIOLOGY: {
        "title": "Hypertension & Exertional Chest Tightness Evaluation",
        "patient_id": "pat-001",
        "specialty": MedicalSpecialty.CARDIOLOGY,
        "audio_duration": "4m 15s",
        "vitals": {
            "bp_systolic": 146,
            "bp_diastolic": 92,
            "heart_rate": 82,
            "respiratory_rate": 16,
            "spo2": 98.0,
            "temperature_c": 36.7,
            "bmi": 28.4,
            "pain_score": 2,
            "triage_notes": "Patient reports intermittent chest tightness when climbing stairs or walking briskly. Vitals show stage 2 elevated systolic BP."
        },
        "dialogue": """[00:00] Doctor: Good morning, Robert. Come on in and take a seat. How have you been feeling since our last visit three months ago?
[00:08] Patient: Good morning, Dr. Rostova. Honestly, I've had a bit more trouble lately. Over the past three weeks, whenever I walk up the stairs at the office or carry heavy groceries, I get this dull pressure across the center of my chest.
[00:24] Doctor: I see. Does that pressure radiate anywhere, like into your left arm, neck, or jaw?
[00:30] Patient: Yes, sometimes it shoots slightly into the inner side of my left shoulder and collarbone. It usually eases off after 3 to 5 minutes once I sit down and rest.
[00:41] Doctor: Have you noticed any accompanying shortness of breath, cold sweats, nausea, or lightheadedness when this happens?
[00:49] Patient: A little bit of breathlessness, doctor. No nausea or dizziness, but it definitely makes me stop in my tracks.
[00:58] Doctor: Got it. And how has your medication compliance been? Have you been taking the Lisinopril 10mg and Atorvastatin 20mg consistently every single day?
[01:08] Patient: I take the Lisinopril every morning without fail, and the cholesterol pill at night. I've been logging my home blood pressures on an app like you asked, and lately the systolic has been hovering around 142 to 148.
[01:22] Doctor: Thank you for keeping that log. The nurse checked your vitals just now: your BP is 146/92, pulse is 82, and oxygen saturation is 98% on room air. Let's do a physical exam now. I'm going to listen to your heart and lungs.
[01:40] Doctor: Breathe in deeply through your mouth... and out. Lungs are clear bilaterally, no crackles or wheezes. Heart rate is regular, S1 and S2 are crisp, no murmurs, gallops, or friction rubs detected. No peripheral edema in your lower extremities, distal pedal pulses are strong and symmetric.
[02:05] Doctor: Robert, given your history of hypertension, hyperlipidemia, and these new exertional symptoms, we need to treat this as Canadian Cardiovascular Society Class II exertional angina secondary to suspected ischemic coronary artery disease.
[02:22] Patient: Is it dangerous, Dr. Rostova? Am I having a heart attack?
[02:27] Doctor: You are not having an acute heart attack right now, but your heart muscle is telling us it needs more blood flow under stress. Here is our plan today: First, we are stepping up your Lisinopril from 10mg to 20mg daily to tighten your blood pressure control. Second, I'm adding Metoprolol Succinate extended-release 25mg once daily, which will reduce myocardial oxygen demand and lower your resting heart rate. Third, I am prescribing a Sublingual Nitroglycerin spray 0.4mg to carry with you—if you ever feel chest pressure, place one spray under your tongue while resting.
[03:05] Doctor: We will also schedule a treadmill nuclear stress test and an echocardiogram for next Tuesday. Remember: if chest pain persists for more than 5 minutes after one dose of nitroglycerin, or if it happens at rest with diaphoresis, call 911 immediately.
[03:26] Patient: That is very clear. I will pick up the prescriptions and schedule the stress test at the front desk.
[03:33] Doctor: Excellent. We will see you back in two weeks after the stress test results are in. Take care, Robert."""
    },
    MedicalSpecialty.PEDIATRICS: {
        "title": "Pediatric Acute Wheezing & Asthma Exacerbation",
        "patient_id": "pat-002",
        "specialty": MedicalSpecialty.PEDIATRICS,
        "audio_duration": "3m 48s",
        "vitals": {
            "bp_systolic": 102,
            "bp_diastolic": 64,
            "heart_rate": 118,
            "respiratory_rate": 28,
            "spo2": 95.0,
            "temperature_c": 37.8,
            "bmi": 16.1,
            "pain_score": 1,
            "triage_notes": "7-year-old female brought in by mother with 2 days of worsening cough, audible expiratory wheeze, and mild tachypnea following a viral upper respiratory infection."
        },
        "dialogue": """[00:00] Doctor: Hi Sarah, hi little Maya! Come on up on the exam table, Maya. How has she been doing over the last couple of days, Sarah?
[00:10] Companion (Mother): Doctor, Maya caught a mild cold from school on Thursday. But yesterday afternoon she started coughing non-stop, and last night I could hear her wheezing from across the room. She was having trouble finishing her sentences without pausing to catch her breath.
[00:26] Doctor: Has she had any fever, vomiting, or difficulty drinking liquids?
[00:31] Companion (Mother): Her temperature was 37.8°C this morning. She drank some apple juice and water, but she's quite fatigued. I gave her two puffs of the rescue Albuterol inhaler at 6 AM, and it helped for about two hours, but then the wheezing returned.
[00:46] Doctor: Good thinking with the Albuterol spacer. Maya, I'm going to place this stethoscope on your back, okay? Take some big breaths like you're blowing out birthday candles.
[01:00] Doctor: Good girl. On auscultation, I hear diffuse bilateral expiratory wheezing across all lung fields, with mildly prolonged expiratory phase. Her respiratory rate is 28, heart rate is 118, and SpO2 is 95% on room air. There are mild subcostal retractions, but no nasal flaring or cyanosis.
[01:25] Doctor: This is an acute moderate pediatric asthma exacerbation, likely triggered by a viral rhinovirus infection.
[01:34] Companion (Mother): What should we do to get her breathing back to normal?
[01:38] Doctor: We will administer a nebulized Albuterol 2.5mg with Ipratropium Bromide (DuoNeb) here in clinic right now. To calm the airway inflammation, I'm prescribing an oral course of Prednisolone syrup at 1 mg/kg/day—which is 25mg once daily for 5 days with breakfast. We will also step up her maintenance Fluticasone inhaler to 2 puffs twice daily with her aerochamber spacer.
[02:08] Companion (Mother): Understood. And what are the red flags we need to watch for at home?
[02:14] Doctor: If you see deep retractions between her ribs or at her neck, if she cannot speak in full sentences, or if she needs rescue Albuterol more frequently than every 3 to 4 hours, proceed immediately to the Pediatric Emergency Room.
[02:30] Companion (Mother): We will follow the asthma action plan to the letter. Thank you so much, Doctor.
[02:36] Doctor: You are doing a wonderful job, Sarah. Let's get Maya her nebulizer treatment right away."""
    },
    MedicalSpecialty.ORTHOPEDICS: {
        "title": "Right Knee Injury & Medial Meniscal Tear Evaluation",
        "patient_id": "pat-003",
        "specialty": MedicalSpecialty.ORTHOPEDICS,
        "audio_duration": "3m 30s",
        "vitals": {
            "bp_systolic": 122,
            "bp_diastolic": 76,
            "heart_rate": 70,
            "respiratory_rate": 14,
            "spo2": 99.0,
            "temperature_c": 36.6,
            "bmi": 23.8,
            "pain_score": 6,
            "triage_notes": "29-year-old male presenting with acute right knee pain, joint line tenderness, and mechanical clicking following a soccer pivot injury 4 days ago."
        },
        "dialogue": """[00:00] Doctor: Hello David, please take a seat. I see you're walking with an antalgic limp on your right leg. Tell me what happened.
[00:09] Patient: I was playing in an adult soccer league on Saturday. I planted my right foot and twisted quickly to pass the ball. I felt a sudden popping sensation in the inner side of my right knee followed by intense pain. By Sunday morning, the whole joint was swollen and stiff.
[00:28] Doctor: Have you noticed any locking where you cannot fully straighten the leg, or giving way sensation?
[00:35] Patient: It hasn't locked completely, but when I try to bend it past 90 degrees, I feel a sharp catch and clicking inside the joint.
[00:46] Doctor: Let's examine the right knee compared to your normal left knee. Looking at inspection, there is moderate suprapatellar effusion on the right. Palpation reveals marked point tenderness along the medial joint line. Active range of motion is 0 to 105 degrees on the right, limited by pain and effusion, compared to 0 to 135 on the left.
[01:12] Doctor: Lachman test is negative, Anterior/Posterior drawer tests are stable, indicating intact ACL and PCL. Varus and Valgus stress tests at 30 degrees show firm endpoints. However, McMurray test is distinctly positive on internal rotation with an audible click and medial pain reproduction.
[01:36] Doctor: David, the clinical exam strongly points towards an acute medial meniscal tear with traumatic effusion.
[01:45] Patient: Do I need surgery, Doctor?
[01:48] Doctor: We will start with non-operative conservative management first. We'll order a non-contrast MRI of the right knee to assess the exact tear geometry and rule out chondral defects. Today, I'm prescribing Meloxicam 15mg once daily with food for anti-inflammatory pain relief, giving you a hinged knee brace for joint stabilization, and referring you to physical therapy for isometric quadriceps strengthening and gentle range-of-motion work.
[02:18] Doctor: Practice strict R.I.C.E protocol—Rest, Ice for 20 minutes 3-4 times a day, Compression wrap, and Elevation. Avoid deep squatting, running, or pivoting activities.
[02:32] Patient: Sounds great. I'll get the MRI scheduled this week and wear the brace.
[02:38] Doctor: Perfect. We'll review the MRI scans together next Thursday."""
    },
    MedicalSpecialty.GENERAL_MEDICINE: {
        "title": "Type 2 Diabetes Mellitus & Neuropathy Follow-up",
        "patient_id": "pat-004",
        "specialty": MedicalSpecialty.GENERAL_MEDICINE,
        "audio_duration": "4m 02s",
        "vitals": {
            "bp_systolic": 134,
            "bp_diastolic": 82,
            "heart_rate": 76,
            "respiratory_rate": 16,
            "spo2": 97.5,
            "temperature_c": 36.8,
            "bmi": 30.2,
            "pain_score": 3,
            "triage_notes": "64-year-old female for routine 6-month diabetic review. Reports burning sensation in both feet at night. Recent HbA1c is 8.4%."
        },
        "dialogue": """[00:00] Doctor: Good afternoon, Eleanor. It's great to see you again. Today is our 6-month diabetic checkup. How have you been feeling?
[00:09] Patient: Hello Dr. Rostova. Overall I've been doing okay, but over the last couple of months I've had this annoying burning and tingling sensation in the soles of both feet, especially at night when I'm lying in bed trying to sleep.
[00:24] Doctor: I noticed your recent lab results came in: your HbA1c is 8.4%, up from 7.5% six months ago. Fasting blood glucose was 168 mg/dL. Kidney function looks stable with eGFR of 78 and urine microalbumin is within target.
[00:41] Patient: I have to admit, with my granddaughter's wedding last month, my diet wasn't as strict as it usually is.
[00:48] Doctor: That's understandable, but we want to make sure your blood sugar is under tight control to protect your nerves and kidneys. Let's do a comprehensive diabetic foot exam right now.
[01:00] Doctor: Looking at the skin of both feet, there are no open ulcers, calluses, or erythema. Dorsalis pedis and posterior tibial pulses are palpable 2+ bilaterally. Testing with the 10-gram Semmes-Weinstein monofilament shows diminished sensation at the plantar surface of the 1st and 5th metatarsal heads bilaterally. Vibratory sensation with the tuning fork is decreased at the great toes.
[01:30] Doctor: Eleanor, this confirms mild-to-moderate diabetic distal symmetric sensory polyneuropathy, aggravated by the recent glycemic elevation.
[01:42] Patient: What can we do for the burning feet, Doctor? It really disturbs my sleep.
[01:47] Doctor: To optimize your glycemic control, we will add Semaglutide (Ozempic) subcutaneous injection starting at 0.25mg once weekly for 4 weeks, then titrating to 0.5mg weekly. This will help lower your HbA1c towards our goal of <7.0% and assist with weight management. For the nocturnal neuropathic pain, we will adjust your Gabapentin to 300mg in the morning and 600mg at bedtime.
[02:18] Doctor: Please inspect your feet daily with a mirror, never walk barefoot even indoors, and wear cushioned diabetic socks. We'll also schedule your annual dilated retinal eye exam.
[02:32] Patient: Thank you so much, Doctor. I'll pick up the Ozempic pen and check my feet every evening.
[02:39] Doctor: Excellent. Let's recheck your HbA1c in 3 months. Have a wonderful day, Eleanor."""
    },
    MedicalSpecialty.PSYCHIATRY: {
        "title": "Major Depressive Episode & Sleep Disturbance Assessment",
        "patient_id": "pat-005",
        "specialty": MedicalSpecialty.PSYCHIATRY,
        "audio_duration": "4m 10s",
        "vitals": {
            "bp_systolic": 118,
            "bp_diastolic": 74,
            "heart_rate": 68,
            "respiratory_rate": 14,
            "spo2": 99.0,
            "temperature_c": 36.5,
            "bmi": 22.1,
            "pain_score": 0,
            "triage_notes": "34-year-old female presenting for psychiatric intake. Completed PHQ-9 score is 18 (Moderately Severe Depression), GAD-7 score is 13 (Moderate Anxiety)."
        },
        "dialogue": """[00:00] Doctor: Good afternoon, Sophia. I want to welcome you to our clinic. Take your time, we have a safe and quiet space here. What brings you in today?
[00:10] Patient: Thank you, Doctor. For the past six weeks, I feel like a heavy cloud has settled over me. I have zero energy, I've lost interest in my painting and hobbies, and getting out of bed in the morning feels like moving mountains.
[00:27] Doctor: I hear how exhausting that must feel. How has your sleep and appetite been during this period?
[00:33] Patient: I wake up at 3:30 AM every morning with racing thoughts and can never fall back asleep. My appetite has dropped, and I've lost about 6 pounds without trying.
[00:46] Doctor: Have you had any thoughts that life isn't worth living, or thoughts of hurting yourself in any way?
[00:53] Patient: No, I don't want to die. I love my husband and my family deeply, and I would never harm myself. I just want this overwhelming numbness and sadness to lift.
[01:06] Doctor: Thank you for your honesty, Sophia. On Mental Status Examination: Sophia presents well-groomed, with psychomotor slowing and decreased eye contact. Speech is low in volume but normal rate and coherent. Mood is described as 'depressed and numb', affect is constricted and tearful at times. Thought process is logical and goal-directed. No delusions, hallucinations, or suicidal/homicidal ideation. Cognition and memory intact. Insight and judgment are good.
[01:42] Doctor: Sophia, your presentation and PHQ-9 score of 18 align with a Major Depressive Episode, single episode, moderate severity, accompanied by initial and terminal insomnia.
[01:57] Patient: Is there a medication that can help me sleep better while lifting this depression?
[02:03] Doctor: Yes. Since Sertraline 50mg provided only partial benefit and caused mild gastrointestinal nausea, we will transition you to Bupropion XL 150mg daily in the morning for motivation and energy, and add Mirtazapine 15mg at bedtime. Mirtazapine has dual action: it will help you fall asleep and stay asleep while enhancing appetite and mood.
[02:32] Doctor: We will also set you up with weekly Cognitive Behavioral Therapy (CBT) sessions with our clinical psychologist, Dr. Adams.
[02:44] Patient: That sounds like a comprehensive plan. I feel hopeful having a clear path forward.
[02:50] Doctor: You are not alone in this journey, Sophia. We will schedule a follow-up in two weeks to check on your sleep and mood."""
    },
    MedicalSpecialty.DERMATOLOGY: {
        "title": "Atopic Dermatitis Flare & Secondary Lichenification",
        "patient_id": "pat-006",
        "specialty": MedicalSpecialty.DERMATOLOGY,
        "audio_duration": "3m 15s",
        "vitals": {
            "bp_systolic": 126,
            "bp_diastolic": 80,
            "heart_rate": 72,
            "respiratory_rate": 15,
            "spo2": 99.0,
            "temperature_c": 36.6,
            "bmi": 26.5,
            "pain_score": 4,
            "triage_notes": "42-year-old male with severe pruritic erythematous plaques across bilateral antecubital fossae, wrists, and neck. Sleep severely disrupted by scratching."
        },
        "dialogue": """[00:00] Doctor: Hello Marcus, welcome to Dermatology. I see you've had a significant flare of your skin condition. Show me the affected areas.
[00:09] Patient: Hi Dr. Rostova. Yes, over the last month my eczema has become unbearable. The itch is constant, especially in the creases of my elbows and around my neck. I catch myself scratching until it bleeds in my sleep.
[00:26] Doctor: Have you applied any prescription creams, or used any new soaps, detergents, or fragrances recently?
[00:33] Patient: I ran out of my prescription cream two months ago and have just been using over-the-counter hydrocortisone 1%, but it barely touches the itch. No new detergents.
[00:46] Doctor: Let's do a close dermatological examination. On inspection, there are confluent erythematous, excoriated plaques with marked lichenification and superficial serous crusting distributed symmetrically over the bilateral antecubital fossae, flexor wrists, and lateral neck. No pustules, honey-colored crusts, or signs of secondary bacterial cellulitis. Dermatoscopy confirms typical atopic eczematous morphology.
[01:18] Doctor: This is an acute-on-chronic moderate-to-severe Atopic Dermatitis flare with chronic itch-scratch cycle lichenification.
[01:29] Patient: How quickly can we get the itching under control?
[01:33] Doctor: We will break the flare immediately with a dual approach: First, Triamcinolone Acetonide 0.1% ointment applied in a thin layer twice daily to the body plaques for 14 days. Second, for the sensitive neck and facial skin, we'll use a steroid-sparing agent, Tacrolimus 0.1% ointment twice daily. Third, I'm prescribing Hydroxyzine 25mg at bedtime to suppress nocturnal histamine release and allow you to sleep without scratching.
[02:08] Doctor: For general skin barrier care: take short lukewarm 5-minute showers, apply a thick ceramide moisturizer (like CeraVe or Cetaphil cream) within 3 minutes of stepping out of the shower while skin is damp, and wear loose cotton clothing.
[02:26] Patient: That makes total sense. The over-the-counter lotion was definitely too thin.
[02:32] Doctor: Exactly, ointment and heavy creams work best for barrier repair. Let's review in 3 weeks."""
    }
}


SAMPLE_PATIENT_HISTORIES: Dict[str, Dict[str, Any]] = {
    "pat-001": {
        "problem_list": [
            {
                "id": "prb-001-1",
                "condition": "Essential (Primary) Hypertension",
                "icd10_code": "I10",
                "diagnosed_date": "2020-03-14",
                "status": "Active (Stage 2)",
                "clinical_notes": "Systolic pressures frequently >140 mmHg at home. On Lisinopril."
            },
            {
                "id": "prb-001-2",
                "condition": "Pure Hypercholesterolemia",
                "icd10_code": "E78.00",
                "diagnosed_date": "2021-08-22",
                "status": "Well-Controlled",
                "clinical_notes": "LDL reduced from 162 to 94 mg/dL on Atorvastatin 20mg."
            },
            {
                "id": "prb-001-3",
                "condition": "Suspected Ischemic Heart Disease / Angina Pectoris",
                "icd10_code": "I20.9",
                "diagnosed_date": "2026-03-01",
                "status": "Active Workup",
                "clinical_notes": "Exertional retrosternal tightness, CCS Class II. Nuclear stress test scheduled."
            }
        ],
        "allergies": [
            {
                "id": "alg-001-1",
                "allergen": "Sulfamethoxazole / Trimethoprim (Sulfa)",
                "reaction": "Diffuse urticaria and facial flushing",
                "severity": "Moderate",
                "verified_date": "2018-09-12",
                "status": "Active"
            },
            {
                "id": "alg-001-2",
                "allergen": "Codeine Phosphate",
                "reaction": "Intense nausea and intractable emesis",
                "severity": "Mild",
                "verified_date": "2015-04-03",
                "status": "Active"
            }
        ],
        "medications": [
            {
                "id": "rx-001-1",
                "drug_name": "Lisinopril",
                "dosage": "20mg",
                "frequency": "Once daily in the morning",
                "route": "Oral",
                "start_date": "2020-03-15",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-001-2",
                "drug_name": "Metoprolol Succinate ER",
                "dosage": "25mg",
                "frequency": "Once daily",
                "route": "Oral",
                "start_date": "2026-03-02",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-001-3",
                "drug_name": "Atorvastatin Calcium",
                "dosage": "20mg",
                "frequency": "Once daily at bedtime",
                "route": "Oral",
                "start_date": "2021-08-25",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-001-4",
                "drug_name": "Aspirin (Enteric Coated)",
                "dosage": "81mg",
                "frequency": "Once daily with lunch",
                "route": "Oral",
                "start_date": "2023-01-10",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-001-5",
                "drug_name": "Hydrochlorothiazide (HCTZ)",
                "dosage": "12.5mg",
                "frequency": "Once daily",
                "route": "Oral",
                "start_date": "2020-03-15",
                "end_date": "2022-06-01",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Discontinued"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-02 09:15",
                "bp_systolic": 146,
                "bp_diastolic": 92,
                "heart_rate": 82,
                "spo2": 98.0,
                "temperature_c": 36.7,
                "bmi": 28.4,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Cardiology Consultation"
            },
            {
                "timestamp": "2025-12-04 10:30",
                "bp_systolic": 142,
                "bp_diastolic": 88,
                "heart_rate": 78,
                "spo2": 98.5,
                "temperature_c": 36.6,
                "bmi": 28.6,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Routine 3-Month Follow-up"
            },
            {
                "timestamp": "2025-08-18 14:00",
                "bp_systolic": 138,
                "bp_diastolic": 84,
                "heart_rate": 74,
                "spo2": 99.0,
                "temperature_c": 36.8,
                "bmi": 28.9,
                "recorded_by": "Nurse Michael Chen, LPN",
                "encounter_type": "Annual Physical Exam"
            }
        ],
        "surgical_history": [
            {
                "procedure": "Laparoscopic Cholecystectomy",
                "year": "2017",
                "facility": "St. Jude Medical Center",
                "notes": "Uncomplicated elective gallbladder removal for symptomatic cholelithiasis."
            },
            {
                "procedure": "Right Inguinal Hernia Repair with Mesh",
                "year": "2012",
                "facility": "Oakland Surgical Pavilion",
                "notes": "Healed well with no recurrence."
            }
        ],
        "family_history": [
            {
                "relation": "Father",
                "condition": "Myocardial Infarction (Fatal at age 62), Severe CAD"
            },
            {
                "relation": "Mother",
                "condition": "Type 2 Diabetes Mellitus, Essential Hypertension"
            },
            {
                "relation": "Brother",
                "condition": "Hyperlipidemia, on Rosuvastatin 20mg"
            }
        ],
        "social_history": "Former tobacco smoker (15 pack-years, quit in 2010). Occasional red wine on weekends (1-2 glasses). Sedentary desk work as regional logistics manager.",
        "immunization_status": "Influenza (Oct 2025), Pneumococcal 20-valent (2024), COVID-19 Booster (Nov 2025)",
        "past_encounters": [
            {
                "id": "enc-past-101",
                "encounter_date": "2025-12-04",
                "specialty": "Cardiology",
                "doctor_name": "Dr. Elena Rostova, MD",
                "encounter_type": "Outpatient Follow-up",
                "chief_complaint": "Routine 3-month blood pressure review",
                "primary_diagnosis": "Essential Hypertension, suboptimally controlled",
                "icd10_codes": ["I10", "E78.00"],
                "soap_summary": {
                    "subjective": "Patient compliant with Lisinopril 10mg. Reports mild morning fatigue. No orthostatic lightheadedness.",
                    "objective": "BP 142/88. S1/S2 normal, no murmurs. Lungs CTA bilaterally.",
                    "assessment": "Stage 1-2 hypertension. Renal panel normal (eGFR 84, Cr 1.0).",
                    "plan": "Continue Lisinopril 10mg, encourage low-sodium DASH diet and daily 30-minute brisk walking."
                },
                "prescriptions_summary": ["Lisinopril 10mg PO Daily", "Atorvastatin 20mg PO Nightly"],
                "status": "Signed & Finalized"
            },
            {
                "id": "enc-past-102",
                "encounter_date": "2025-08-18",
                "specialty": "General Medicine",
                "doctor_name": "Dr. Elena Rostova, MD",
                "encounter_type": "Annual Comprehensive Physical",
                "chief_complaint": "Annual wellness visit and preventive labs",
                "primary_diagnosis": "Primary Hyperlipidemia & Hypertension",
                "icd10_codes": ["Z00.00", "E78.00", "I10"],
                "soap_summary": {
                    "subjective": "Feels well overall. No chest pain, palpitations, or shortness of breath.",
                    "objective": "BP 138/84. BMI 28.9. Normal cardiovascular and abdominal exam.",
                    "assessment": "Well-controlled lipids (LDL 94), stable BP. Screening colonoscopy up to date.",
                    "plan": "Recheck fasting lipid panel and basic metabolic panel in 6 months."
                },
                "prescriptions_summary": ["Atorvastatin 20mg PO Daily", "Lisinopril 10mg PO Daily"],
                "status": "Signed & Finalized"
            }
        ]
    },
    "pat-002": {
        "problem_list": [
            {
                "id": "prb-002-1",
                "condition": "Moderate Persistent Asthma in Children",
                "icd10_code": "J45.41",
                "diagnosed_date": "2022-10-14",
                "status": "Active (Acute Flare)",
                "clinical_notes": "Triggered by viral URIs and cold air. Needs maintenance inhaled corticosteroid."
            },
            {
                "id": "prb-002-2",
                "condition": "Severe Peanut Allergy",
                "icd10_code": "Z91.010",
                "diagnosed_date": "2021-03-08",
                "status": "Active - High Alert",
                "clinical_notes": "Carries dual EpiPen Jr. 0.15mg autoinjectors at school and home."
            },
            {
                "id": "prb-002-3",
                "condition": "Allergic Rhinitis due to Pollen",
                "icd10_code": "J30.1",
                "diagnosed_date": "2023-04-19",
                "status": "Seasonal Flare",
                "clinical_notes": "Springtime nasal congestion and pruritus."
            }
        ],
        "allergies": [
            {
                "id": "alg-002-1",
                "allergen": "Peanuts & Tree Nuts",
                "reaction": "Anaphylaxis (Laryngeal edema, wheezing, hypotension)",
                "severity": "Life-Threatening / Anaphylaxis",
                "verified_date": "2021-03-08",
                "status": "Active"
            },
            {
                "id": "alg-002-2",
                "allergen": "Amoxicillin / Clavulanate",
                "reaction": "Maculopapular pruritic morbilliform trunk rash",
                "severity": "Moderate",
                "verified_date": "2022-01-20",
                "status": "Active"
            }
        ],
        "medications": [
            {
                "id": "rx-002-1",
                "drug_name": "Fluticasone Propionate (Flovent HFA)",
                "dosage": "44mcg/actuation",
                "frequency": "2 puffs twice daily with spacer",
                "route": "Inhalation",
                "start_date": "2022-10-15",
                "prescribed_by": "Dr. Marcus Welby, MD",
                "status": "Active"
            },
            {
                "id": "rx-002-2",
                "drug_name": "Albuterol Sulfate HFA Inhaler",
                "dosage": "90mcg/puff",
                "frequency": "2 puffs Q4-6H PRN acute bronchospasm",
                "route": "Inhalation",
                "start_date": "2022-10-15",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-002-3",
                "drug_name": "EpiPen Jr. Autoinjector",
                "dosage": "0.15mg",
                "frequency": "Use immediately for anaphylaxis, then call 911",
                "route": "Intramuscular",
                "start_date": "2021-03-10",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-002-4",
                "drug_name": "Cetirizine Oral Solution",
                "dosage": "5mg (5mL)",
                "frequency": "Once daily at bedtime PRN allergic rhinitis",
                "route": "Oral",
                "start_date": "2023-04-20",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-05 11:20",
                "bp_systolic": 102,
                "bp_diastolic": 64,
                "heart_rate": 118,
                "spo2": 95.0,
                "temperature_c": 37.8,
                "bmi": 16.1,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Pediatric Urgent Visit"
            },
            {
                "timestamp": "2025-09-12 15:45",
                "bp_systolic": 98,
                "bp_diastolic": 60,
                "heart_rate": 92,
                "spo2": 99.0,
                "temperature_c": 36.6,
                "bmi": 15.8,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Well-Child 6-Year Checkup"
            }
        ],
        "surgical_history": [],
        "family_history": [
            {
                "relation": "Mother",
                "condition": "Atopic Dermatitis, Allergic Rhinitis"
            },
            {
                "relation": "Maternal Uncle",
                "condition": "Childhood Asthma"
            }
        ],
        "social_history": "Attends 2nd grade elementary school. No exposure to second-hand smoke or pet dander at home.",
        "immunization_status": "All CDC/AAP pediatric immunizations complete (DTaP, IPV, MMR, Varicella, HepB, HepA, Annual Flu)",
        "past_encounters": [
            {
                "id": "enc-past-201",
                "encounter_date": "2025-09-12",
                "specialty": "Pediatrics",
                "doctor_name": "Dr. Elena Rostova, MD",
                "encounter_type": "Well-Child Exam",
                "chief_complaint": "Annual 6-year pediatric wellness exam & school sports clearance",
                "primary_diagnosis": "Routine child health check & well-controlled asthma",
                "icd10_codes": ["Z00.129", "J45.40"],
                "soap_summary": {
                    "subjective": "Mother reports Maya is thriving in school. Asthma well-controlled over summer, used rescue inhaler once.",
                    "objective": "Weight 23.5 kg (55th percentile), Height 118 cm (50th percentile). Lungs clear. Vision 20/20 bilaterally.",
                    "assessment": "Healthy 6-year-old female with quiescent moderate persistent asthma.",
                    "plan": "Renewed Flovent HFA 44mcg and EpiPen Jr. prescriptions. Signed school medication authorization forms."
                },
                "prescriptions_summary": ["Flovent HFA 44mcg 2 puffs BID", "EpiPen Jr. 0.15mg 2-pack"],
                "status": "Signed & Finalized"
            }
        ]
    },
    "pat-003": {
        "problem_list": [
            {
                "id": "prb-003-1",
                "condition": "Tear of Medial Meniscus of Right Knee",
                "icd10_code": "M23.22",
                "diagnosed_date": "2026-03-04",
                "status": "Active (Acute Post-Traumatic)",
                "clinical_notes": "Soccer pivot injury with popping sensation and positive McMurray click."
            }
        ],
        "allergies": [],
        "medications": [
            {
                "id": "rx-003-1",
                "drug_name": "Meloxicam",
                "dosage": "15mg",
                "frequency": "Once daily with breakfast",
                "route": "Oral",
                "start_date": "2026-03-04",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-04 14:10",
                "bp_systolic": 122,
                "bp_diastolic": 76,
                "heart_rate": 70,
                "spo2": 99.0,
                "temperature_c": 36.6,
                "bmi": 23.8,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Orthopedic Evaluation"
            }
        ],
        "surgical_history": [
            {
                "procedure": "Wisdom Tooth Extraction (All 4 Molars)",
                "year": "2019",
                "facility": "Dental Surgery Center",
                "notes": "Uneventful."
            }
        ],
        "family_history": [
            {
                "relation": "Father",
                "condition": "Osteoarthritis of Bilateral Knees (Age 55)"
            }
        ],
        "social_history": "Recreational soccer player (plays 2x/week). Non-smoker, drinks socially. Works in software engineering.",
        "immunization_status": "Up to date (Tdap booster in 2022)",
        "past_encounters": []
    },
    "pat-004": {
        "problem_list": [
            {
                "id": "prb-004-1",
                "condition": "Type 2 Diabetes Mellitus with Diabetic Neuropathy",
                "icd10_code": "E11.40",
                "diagnosed_date": "2014-06-11",
                "status": "Active (HbA1c 8.4%)",
                "clinical_notes": "Distal sensory polyneuropathy in bilateral feet, nocturnal burning."
            },
            {
                "id": "prb-004-2",
                "condition": "Essential Hypertension",
                "icd10_code": "I10",
                "diagnosed_date": "2016-09-20",
                "status": "Well-Controlled",
                "clinical_notes": "BP stable on Losartan 50mg daily."
            }
        ],
        "allergies": [
            {
                "id": "alg-004-1",
                "allergen": "Penicillin V & Amoxicillin",
                "reaction": "Angioedema of lips and severe erythematous hives",
                "severity": "Severe",
                "verified_date": "2008-05-14",
                "status": "Active"
            }
        ],
        "medications": [
            {
                "id": "rx-004-1",
                "drug_name": "Metformin HCl ER",
                "dosage": "1000mg",
                "frequency": "Twice daily with meals",
                "route": "Oral",
                "start_date": "2014-06-15",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-004-2",
                "drug_name": "Semaglutide (Ozempic)",
                "dosage": "0.25mg / 0.5mg",
                "frequency": "Subcutaneous injection once weekly",
                "route": "Subcutaneous",
                "start_date": "2026-03-01",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-004-3",
                "drug_name": "Gabapentin",
                "dosage": "300mg AM / 600mg QHS",
                "frequency": "Split dosing morning and bedtime",
                "route": "Oral",
                "start_date": "2025-01-10",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-004-4",
                "drug_name": "Losartan Potassium",
                "dosage": "50mg",
                "frequency": "Once daily",
                "route": "Oral",
                "start_date": "2016-09-22",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-01 13:30",
                "bp_systolic": 134,
                "bp_diastolic": 82,
                "heart_rate": 76,
                "spo2": 97.5,
                "temperature_c": 36.8,
                "bmi": 30.2,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "6-Month Diabetic Comprehensive"
            },
            {
                "timestamp": "2025-09-08 10:15",
                "bp_systolic": 130,
                "bp_diastolic": 80,
                "heart_rate": 72,
                "spo2": 98.0,
                "temperature_c": 36.7,
                "bmi": 30.8,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Diabetic Follow-up"
            }
        ],
        "surgical_history": [
            {
                "procedure": "Total Abdominal Hysterectomy",
                "year": "2009",
                "facility": "Valley Memorial Hospital",
                "notes": "Benign uterine fibroids."
            }
        ],
        "family_history": [
            {
                "relation": "Mother",
                "condition": "Type 2 Diabetes (onset age 50), Diabetic Retinopathy"
            },
            {
                "relation": "Father",
                "condition": "Cerebrovascular Accident (Stroke at age 70)"
            }
        ],
        "social_history": "Retired school principal. Non-smoker, no alcohol. Walks in neighborhood 20 mins daily.",
        "immunization_status": "Up to date (RSV vaccine Oct 2025, Shingrix 2-dose complete in 2023, Flu 2025)",
        "past_encounters": [
            {
                "id": "enc-past-401",
                "encounter_date": "2025-09-08",
                "specialty": "General Medicine",
                "doctor_name": "Dr. Elena Rostova, MD",
                "encounter_type": "Chronic Disease Management",
                "chief_complaint": "6-month diabetic monitoring visit",
                "primary_diagnosis": "Type 2 Diabetes Mellitus without acute complications",
                "icd10_codes": ["E11.9", "I10"],
                "soap_summary": {
                    "subjective": "HbA1c was 7.5%. Taking Metformin 1000mg BID and Losartan 50mg. Mild tingling in toes.",
                    "objective": "BP 130/80. Monofilament sensation intact at 8/10 points bilaterally. No foot ulcers.",
                    "assessment": "Fair diabetic control. eGFR 82, urine microalbumin negative.",
                    "plan": "Encourage continuing diet. Recheck HbA1c in 6 months."
                },
                "prescriptions_summary": ["Metformin 1000mg BID", "Losartan 50mg Daily"],
                "status": "Signed & Finalized"
            }
        ]
    },
    "pat-005": {
        "problem_list": [
            {
                "id": "prb-005-1",
                "condition": "Major Depressive Disorder, Single Episode, Moderate",
                "icd10_code": "F32.1",
                "diagnosed_date": "2026-03-03",
                "status": "Active (PHQ-9: 18)",
                "clinical_notes": "Anhedonia, psychomotor slowing, terminal insomnia, 6 lb weight loss."
            },
            {
                "id": "prb-005-2",
                "condition": "Generalized Anxiety Disorder",
                "icd10_code": "F41.1",
                "diagnosed_date": "2024-02-18",
                "status": "Active (GAD-7: 13)",
                "clinical_notes": "Nocturnal racing thoughts and anticipatory anxiety."
            }
        ],
        "allergies": [],
        "medications": [
            {
                "id": "rx-005-1",
                "drug_name": "Bupropion HCl XL",
                "dosage": "150mg",
                "frequency": "Once daily in the morning",
                "route": "Oral",
                "start_date": "2026-03-03",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-005-2",
                "drug_name": "Mirtazapine",
                "dosage": "15mg",
                "frequency": "Once daily at bedtime",
                "route": "Oral",
                "start_date": "2026-03-03",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-005-3",
                "drug_name": "Sertraline HCl",
                "dosage": "50mg",
                "frequency": "Once daily",
                "route": "Oral",
                "start_date": "2024-02-20",
                "end_date": "2026-03-03",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Discontinued"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-03 16:00",
                "bp_systolic": 118,
                "bp_diastolic": 74,
                "heart_rate": 68,
                "spo2": 99.0,
                "temperature_c": 36.5,
                "bmi": 22.1,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Psychiatric Intake"
            }
        ],
        "surgical_history": [],
        "family_history": [
            {
                "relation": "Mother",
                "condition": "Major Depressive Disorder, on Escitalopram"
            },
            {
                "relation": "Maternal Grandmother",
                "condition": "Bipolar I Disorder"
            }
        ],
        "social_history": "Graphic designer, married. No tobacco, rare glass of wine. No recreational drug use.",
        "immunization_status": "Up to date",
        "past_encounters": []
    },
    "pat-006": {
        "problem_list": [
            {
                "id": "prb-006-1",
                "condition": "Atopic Dermatitis (Eczema), Moderate to Severe",
                "icd10_code": "L20.9",
                "diagnosed_date": "2019-11-10",
                "status": "Active (Acute-on-Chronic Flare)",
                "clinical_notes": "Lichenified excoriated flexural plaques on antecubital fossae, wrists, and neck."
            }
        ],
        "allergies": [
            {
                "id": "alg-006-1",
                "allergen": "Natural Rubber Latex",
                "reaction": "Contact urticaria and erythematous dermatitis",
                "severity": "Moderate",
                "verified_date": "2020-04-15",
                "status": "Active"
            }
        ],
        "medications": [
            {
                "id": "rx-006-1",
                "drug_name": "Triamcinolone Acetonide 0.1% Ointment",
                "dosage": "Apply thin layer BID to body plaques for 14 days",
                "frequency": "Twice daily",
                "route": "Topical",
                "start_date": "2026-03-02",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-006-2",
                "drug_name": "Tacrolimus 0.1% Ointment (Protopic)",
                "dosage": "Apply thin layer BID to neck and face",
                "frequency": "Twice daily",
                "route": "Topical",
                "start_date": "2026-03-02",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            },
            {
                "id": "rx-006-3",
                "drug_name": "Hydroxyzine HCl",
                "dosage": "25mg",
                "frequency": "Once daily at bedtime PRN severe nocturnal itching",
                "route": "Oral",
                "start_date": "2026-03-02",
                "prescribed_by": "Dr. Elena Rostova, MD",
                "status": "Active"
            }
        ],
        "vitals_history": [
            {
                "timestamp": "2026-03-02 11:45",
                "bp_systolic": 126,
                "bp_diastolic": 80,
                "heart_rate": 72,
                "spo2": 99.0,
                "temperature_c": 36.6,
                "bmi": 26.5,
                "recorded_by": "Nurse Sarah Jenkins, RN",
                "encounter_type": "Dermatology Evaluation"
            }
        ],
        "surgical_history": [],
        "family_history": [
            {
                "relation": "Father",
                "condition": "Severe Psoriasis Vulgaris"
            }
        ],
        "social_history": "Landscape architect. High exposure to seasonal outdoor allergens. Non-smoker.",
        "immunization_status": "Up to date",
        "past_encounters": []
    }
}
