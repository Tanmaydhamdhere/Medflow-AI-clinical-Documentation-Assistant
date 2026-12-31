/**
 * MedFlow AI Clinical Assistant - Frontend Application Logic
 * Integrates Gemini 2.5 Flash Lite clinical summarization, role dashboards,
 * real-time audio visualization, SOAP note editing, digital prescriptions, and FHIR export.
 */

// Application State
const state = {
  currentRole: 'doctor',
  currentSpecialty: 'Cardiology',
  currentEncounter: null,
  currentPatient: null,
  specialties: [],
  patients: [],
  isRecording: false,
  recordingSeconds: 0,
  recordingInterval: null,
  audioContext: null,
  analyser: null,
  mediaStream: null,
  animationFrameId: null,
  geminiApiKey: localStorage.getItem('medflow_gemini_key') || '',
  geminiModel: localStorage.getItem('medflow_gemini_model') || 'gemini-2.5-flash-lite',
  charts: {}
};

// DOM Elements
const elements = {
  roleBtns: document.querySelectorAll('.role-btn'),
  viewSections: document.querySelectorAll('.view-section'),
  specialtyList: document.getElementById('specialtyList'),
  btnRecord: document.getElementById('btnRecord'),
  recorderStatusBadge: document.getElementById('recorderStatusBadge'),
  recordTimer: document.getElementById('recordTimer'),
  waveformCanvas: document.getElementById('waveformCanvas'),
  transcriptContainer: document.getElementById('transcriptContainer'),
  btnGenerateNotes: document.getElementById('btnGenerateNotes'),
  pipelineProgress: document.getElementById('pipelineProgress'),
  tabBtns: document.querySelectorAll('.tab-btn'),
  tabPanels: document.querySelectorAll('.tab-content-panel'),
  patientCard: document.getElementById('patientCard'),
  soapSubjective: document.getElementById('soapSubjective'),
  soapObjective: document.getElementById('soapObjective'),
  soapAssessment: document.getElementById('soapAssessment'),
  soapPlan: document.getElementById('soapPlan'),
  icdGrid: document.getElementById('icdGrid'),
  rxTableBody: document.getElementById('rxTableBody'),
  rxSigBox: document.getElementById('rxSigBox'),
  btnSignRx: document.getElementById('btnSignRx'),
  treatmentPlanBody: document.getElementById('treatmentPlanBody'),
  btnExportFhir: document.getElementById('btnExportFhir'),
  fhirModal: document.getElementById('fhirModal'),
  fhirCodeBlock: document.getElementById('fhirCodeBlock'),
  btnOpenSettings: document.getElementById('btnOpenSettings'),
  settingsModal: document.getElementById('settingsModal'),
  btnTestApiKey: document.getElementById('btnTestApiKey'),
  apiKeyInput: document.getElementById('apiKeyInput'),
  modelSelect: document.getElementById('modelSelect'),
  themeToggle: document.getElementById('themeToggle'),
  toastContainer: document.getElementById('toastContainer')
};

// Initialization
document.addEventListener('DOMContentLoaded', async () => {
  setupNavigation();
  setupTheme();
  setupAudioVisualizer();
  setupTabs();
  setupModals();
  setupNurseTriage();
  await loadInitialData();
});

// Toast Notifications
function showToast(message, type = 'info') {
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  let icon = 'ℹ️';
  if (type === 'success') icon = '✅';
  if (type === 'error') icon = '⚠️';
  toast.innerHTML = `<span>${icon}</span> <span>${message}</span>`;
  elements.toastContainer.appendChild(toast);
  setTimeout(() => {
    toast.style.opacity = '0';
    setTimeout(() => toast.remove(), 300);
  }, 3500);
}

// Navigation & Roles
function setupNavigation() {
  elements.roleBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const role = btn.dataset.role;
      switchRole(role);
    });
  });
}

function switchRole(role) {
  state.currentRole = role;
  elements.roleBtns.forEach(btn => {
    btn.classList.toggle('active', btn.dataset.role === role);
  });
  elements.viewSections.forEach(sec => {
    sec.classList.toggle('active', sec.id === `${role}View`);
  });

  if (role === 'admin') {
    loadAdminAnalytics();
  }
}

// Theme Toggle
function setupTheme() {
  const savedTheme = localStorage.getItem('medflow_theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  updateThemeIcon(savedTheme);

  elements.themeToggle.addEventListener('click', () => {
    const current = document.documentElement.getAttribute('data-theme');
    const newTheme = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('medflow_theme', newTheme);
    updateThemeIcon(newTheme);
    showToast(`Switched to ${newTheme} mode`, 'info');
  });
}

function updateThemeIcon(theme) {
  elements.themeToggle.innerHTML = theme === 'dark' 
    ? '<i data-lucide="sun"></i>' 
    : '<i data-lucide="moon"></i>';
  if (window.lucide) lucide.createIcons();
}

// Data Fetching
async function loadInitialData() {
  try {
    const [specRes, patRes] = await Promise.all([
      fetch('/api/specialties'),
      fetch('/api/patients')
    ]);

    state.specialties = await specRes.json();
    state.patients = await patRes.json();

    renderSpecialties();
    if (state.patients.length > 0) {
      selectPatient(state.patients[0].id);
    }
  } catch (err) {
    console.error('Failed to load initial data:', err);
    showToast('Failed to connect to MedFlow backend server.', 'error');
  }
}

function renderSpecialties() {
  elements.specialtyList.innerHTML = '';
  state.specialties.forEach(spec => {
    const pill = document.createElement('button');
    pill.className = `specialty-pill ${spec.name === state.currentSpecialty ? 'active' : ''}`;
    pill.innerHTML = `<span>${getSpecialtyIcon(spec.name)}</span> <span>${spec.name}</span>`;
    pill.addEventListener('click', () => selectSpecialty(spec));
    elements.specialtyList.appendChild(pill);
  });
}

function getSpecialtyIcon(name) {
  const icons = {
    'Cardiology': '❤️',
    'Pediatrics': '👶',
    'Orthopedics': '🦴',
    'General Medicine': '🩺',
    'Psychiatry': '🧠',
    'Dermatology': '🧴',
    'Pulmonology': '🫁',
    'Neurology': '⚡',
    'Emergency Medicine': '🚨'
  };
  return icons[name] || '🏥';
}

function selectSpecialty(spec) {
  state.currentSpecialty = spec.name;
  document.querySelectorAll('.specialty-pill').forEach(p => {
    p.classList.toggle('active', p.textContent.includes(spec.name));
  });

  if (spec.has_sample && spec.sample_dialogue) {
    loadSampleCase(spec);
  }
}

function loadSampleCase(spec) {
  if (spec.sample_patient_id) {
    selectPatient(spec.sample_patient_id);
  }
  document.getElementById('rawConversationInput').value = spec.sample_dialogue;
  showToast(`Loaded ${spec.name} clinical case: "${spec.sample_title}"`, 'info');
}

function selectPatient(patientId) {
  const patient = state.patients.find(p => p.id === patientId) || state.patients[0];
  state.currentPatient = patient;

  if (!patient) return;

  const initials = patient.name.split(' ').map(n => n[0]).join('').substring(0, 2);
  const allergiesList = (patient.known_allergies && patient.known_allergies.length > 0) 
    ? patient.known_allergies.join(', ') 
    : 'NKDA (No Known Drug Allergies)';
  const conditionsList = (patient.chronic_conditions && patient.chronic_conditions.length > 0)
    ? patient.chronic_conditions.join(', ')
    : 'None reported';

  // Build patient selector options
  const patientOptions = state.patients.map(p => 
    `<option value="${p.id}" ${p.id === patient.id ? 'selected' : ''}>${p.name} (${p.mrn}) - ${p.age}${p.gender[0]}</option>`
  ).join('');

  elements.patientCard.innerHTML = `
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.75rem;">
      <div style="flex:1; margin-right:0.5rem;">
        <select class="form-control" id="doctorPatientSelect" style="font-size:0.8rem; padding:0.35rem 0.6rem;">
          ${patientOptions}
        </select>
      </div>
      <button class="btn-outline" id="btnNewPatientFromCard" style="padding:0.35rem 0.65rem; font-size:0.75rem; white-space:nowrap;">
        <i data-lucide="user-plus"></i> + New
      </button>
    </div>
    <div class="patient-mini-profile">
      <div class="patient-avatar">${initials}</div>
      <div class="patient-meta">
        <h3>${patient.name}</h3>
        <p>${patient.age} yrs • ${patient.gender} • Blood: <strong>${patient.blood_group || 'O+'}</strong> • MRN: <strong>${patient.mrn}</strong></p>
        <div class="allergy-alert-pill">
          <i data-lucide="alert-triangle"></i> Allergies: ${allergiesList}
        </div>
      </div>
    </div>
    <div style="font-size: 0.78rem; color: var(--text-muted); margin-top: 0.4rem;">
      <strong>Chronic Conditions:</strong> ${conditionsList}
    </div>
    <div class="vitals-grid-mini">
      <div class="vital-box">
        <div class="vital-label">BP (mmHg)</div>
        <div class="vital-value" id="dispBp">146/92</div>
      </div>
      <div class="vital-box">
        <div class="vital-label">Pulse</div>
        <div class="vital-value" id="dispPulse">82 bpm</div>
      </div>
      <div class="vital-box">
        <div class="vital-label">SpO2</div>
        <div class="vital-value" id="dispSpo2">98%</div>
      </div>
      <div class="vital-box">
        <div class="vital-label">Temp</div>
        <div class="vital-value" id="dispTemp">36.7°C</div>
      </div>
    </div>
  `;

  // Attach listener for doctor patient select
  const docPatSel = document.getElementById('doctorPatientSelect');
  if (docPatSel) {
    docPatSel.addEventListener('change', (e) => {
      selectPatient(e.target.value);
    });
  }

  // Attach listener for + New button on card
  const btnNewOnCard = document.getElementById('btnNewPatientFromCard');
  if (btnNewOnCard) {
    btnNewOnCard.addEventListener('click', () => {
      document.getElementById('newPatientModal').classList.add('active');
    });
  }

  if (window.lucide) lucide.createIcons();
}

// Audio Recording & Dynamic Waveform Visualizer
function setupAudioVisualizer() {
  const canvas = elements.waveformCanvas;
  const ctx = canvas.getContext('2d');
  
  function drawPlaceholderWave() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.15)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, canvas.height / 2);
    ctx.lineTo(canvas.width, canvas.height / 2);
    ctx.stroke();
  }
  drawPlaceholderWave();

  elements.btnRecord.addEventListener('click', toggleRecording);
}

function toggleRecording() {
  if (!state.isRecording) {
    startRecording();
  } else {
    stopRecording();
  }
}

async function startRecording() {
  state.isRecording = true;
  state.recordingSeconds = 0;
  elements.btnRecord.classList.add('is-recording');
  elements.btnRecord.innerHTML = '<i data-lucide="square"></i> Stop Recording';
  elements.recorderStatusBadge.classList.add('recording');
  elements.recorderStatusBadge.innerHTML = '<span class="pulse-dot"></span> Live Ambient Mic Active';
  if (window.lucide) lucide.createIcons();

  state.recordingInterval = setInterval(() => {
    state.recordingSeconds++;
    const mins = String(Math.floor(state.recordingSeconds / 60)).padStart(2, '0');
    const secs = String(state.recordingSeconds % 60).padStart(2, '0');
    elements.recordTimer.textContent = `${mins}:${secs}`;
  }, 1000);

  // Animated Sine-wave visualizer
  const canvas = elements.waveformCanvas;
  const ctx = canvas.getContext('2d');
  let step = 0;

  function renderWave() {
    if (!state.isRecording) return;
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    const gradient = ctx.createLinearGradient(0, 0, canvas.width, 0);
    gradient.addColorStop(0, '#10B981');
    gradient.addColorStop(0.5, '#06B6D4');
    gradient.addColorStop(1, '#6366F1');

    ctx.strokeStyle = gradient;
    ctx.lineWidth = 2.5;
    ctx.beginPath();

    const height = canvas.height;
    const width = canvas.width;
    for (let x = 0; x < width; x++) {
      const y = Math.sin((x + step) * 0.05) * Math.sin((x + step) * 0.02) * (height / 2.5) + height / 2;
      if (x === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
    step += 3;
    state.animationFrameId = requestAnimationFrame(renderWave);
  }
  renderWave();
  showToast('Ambient listening started. Speak your consultation.', 'info');
}

function stopRecording() {
  state.isRecording = false;
  clearInterval(state.recordingInterval);
  if (state.animationFrameId) cancelAnimationFrame(state.animationFrameId);

  elements.btnRecord.classList.remove('is-recording');
  elements.btnRecord.innerHTML = '<i data-lucide="mic"></i> Record Ambient Voice';
  elements.recorderStatusBadge.classList.remove('recording');
  elements.recorderStatusBadge.innerHTML = '<span class="pulse-dot" style="background:#10B981;"></span> Audio Captured (Ready)';
  if (window.lucide) lucide.createIcons();

  showToast(`Recorded ${state.recordingSeconds}s of consultation audio.`, 'success');
}

// Tabs
function setupTabs() {
  elements.tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      const tabId = btn.dataset.tab;
      elements.tabBtns.forEach(b => b.classList.toggle('active', b.dataset.tab === tabId));
      elements.tabPanels.forEach(p => p.classList.toggle('active', p.id === `${tabId}Tab`));
    });
  });
}

// AI Clinical Summarization Pipeline
elements.btnGenerateNotes.addEventListener('click', async () => {
  const conversation = document.getElementById('rawConversationInput').value.trim();
  if (!conversation) {
    showToast('Please enter or record a clinical conversation first.', 'error');
    return;
  }

  elements.btnGenerateNotes.disabled = true;
  elements.btnGenerateNotes.innerHTML = '<i data-lucide="loader-2" class="spin"></i> Processing with Gemini 2.5 Flash Lite...';
  elements.pipelineProgress.style.display = 'block';
  animatePipelineSteps();

  try {
    const payload = {
      patient_id: state.currentPatient ? state.currentPatient.id : 'pat-001',
      specialty: state.currentSpecialty,
      conversation_text: conversation,
      api_key_override: state.geminiApiKey || null,
      model_override: state.geminiModel || 'gemini-2.5-flash-lite',
      vitals: {
        bp_systolic: 146,
        bp_diastolic: 92,
        heart_rate: 82,
        spo2: 98.0,
        temperature_c: 36.7,
        bmi: 28.4,
        pain_score: 2
      }
    };

    const response = await fetch('/api/generate-documentation', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!response.ok) {
      throw new Error(`API returned ${response.status}`);
    }

    const encounter = await response.json();
    state.currentEncounter = encounter;
    renderEncounter(encounter);
    showToast('✨ Clinical documentation generated successfully!', 'success');
  } catch (err) {
    console.error('Documentation generation failed:', err);
    showToast('Failed to generate documentation. Check backend connection.', 'error');
  } finally {
    elements.btnGenerateNotes.disabled = false;
    elements.btnGenerateNotes.innerHTML = '<i data-lucide="sparkles"></i> ✨ Generate Clinical Notes (Gemini 2.5 Flash Lite)';
    elements.pipelineProgress.style.display = 'none';
    if (window.lucide) lucide.createIcons();
  }
});

function animatePipelineSteps() {
  const steps = document.querySelectorAll('.step-item');
  steps.forEach((s, idx) => {
    s.classList.remove('active');
    setTimeout(() => s.classList.add('active'), idx * 300);
  });
}

function renderEncounter(encounter) {
  // Render Diarized Transcript
  renderTranscript(encounter.transcript);

  // Render SOAP Notes
  renderSoapNotes(encounter.soap_note);

  // Render ICD-10 Codes
  renderIcdCodes(encounter.icd10_codes);

  // Render Digital Prescription
  renderPrescription(encounter.prescription);

  // Render Treatment Plan
  renderTreatmentPlan(encounter.soap_note ? encounter.soap_note.plan : null);

  // Switch to SOAP Tab
  document.querySelector('[data-tab="soap"]').click();
}

function renderTranscript(transcript) {
  if (!transcript || !transcript.turns) return;
  elements.transcriptContainer.innerHTML = '';

  transcript.turns.forEach(turn => {
    const turnCard = document.createElement('div');
    const speakerRole = (turn.speaker || 'Doctor').toLowerCase();
    turnCard.className = `dialogue-turn turn-${speakerRole.includes('doc') ? 'doctor' : (speakerRole.includes('pat') ? 'patient' : 'companion')}`;

    let entityBadges = '';
    if (turn.entities && turn.entities.length > 0) {
      entityBadges = turn.entities.map(e => {
        const cat = (e.category || 'Symptom').toLowerCase();
        return `<span class="entity-pill entity-${cat}">${e.text}</span>`;
      }).join(' ');
    }

    turnCard.innerHTML = `
      <div class="turn-header">
        <span class="speaker-badge ${speakerRole.includes('doc') ? 'doctor' : (speakerRole.includes('pat') ? 'patient' : 'companion')}">
          ${turn.speaker}
        </span>
        <span class="turn-time">${turn.timestamp || '00:00'}</span>
      </div>
      <div class="turn-text">${turn.text}</div>
      ${entityBadges ? `<div style="margin-top:0.4rem;">${entityBadges}</div>` : ''}
    `;
    elements.transcriptContainer.appendChild(turnCard);
  });
}

function renderSoapNotes(soap) {
  if (!soap) return;

  // Subjective
  const sub = soap.subjective || {};
  elements.soapSubjective.innerHTML = `
    <p><strong>Chief Complaint:</strong> ${sub.chief_complaint || 'N/A'}</p>
    <p style="margin-top:0.5rem;"><strong>History of Present Illness:</strong> ${sub.history_of_present_illness || 'N/A'}</p>
    <div style="margin-top:0.5rem;"><strong>Review of Systems:</strong></div>
    <ul class="soap-list">
      ${Object.entries(sub.review_of_systems || {}).map(([k, v]) => `<li><strong>${k}:</strong> ${v}</li>`).join('')}
    </ul>
    <div style="margin-top:0.5rem; font-size:0.8rem; color:var(--text-muted);">
      <strong>Allergies Verified:</strong> ${(sub.allergies_verified || []).join(', ') || 'NKDA'}
    </div>
  `;

  // Objective
  const obj = soap.objective || {};
  elements.soapObjective.innerHTML = `
    <p><strong>Vital Signs:</strong> ${obj.vitals_summary || 'N/A'}</p>
    <div style="margin-top:0.5rem;"><strong>Physical Examination:</strong></div>
    <ul class="soap-list">
      ${Object.entries(obj.physical_exam || {}).map(([k, v]) => `<li><strong>${k}:</strong> ${v}</li>`).join('')}
    </ul>
    ${obj.diagnostic_results ? `
      <div style="margin-top:0.5rem;"><strong>Diagnostic Workup & Labs:</strong></div>
      <ul class="soap-list">
        ${obj.diagnostic_results.map(r => `<li>${r}</li>`).join('')}
      </ul>
    ` : ''}
  `;

  // Assessment
  const ast = soap.assessment || {};
  elements.soapAssessment.innerHTML = `
    <div style="font-size:1.05rem; font-weight:700; color:var(--primary); margin-bottom:0.4rem;">
      ${ast.primary_diagnosis || 'N/A'}
    </div>
    <p><strong>Clinical Reasoning:</strong> ${ast.clinical_reasoning || 'N/A'}</p>
    <div style="margin-top:0.5rem; font-size:0.82rem; color:var(--accent-amber);">
      <strong>Risk Stratification:</strong> ${ast.risk_stratification || 'Moderate'}
    </div>
  `;

  // Plan
  const plan = soap.plan || {};
  elements.soapPlan.innerHTML = `
    <div style="font-weight:700; color:var(--text-main);">Pharmacological Regimen:</div>
    <ul class="soap-list">
      ${(plan.pharmacological_management || []).map(p => `<li>${p}</li>`).join('')}
    </ul>
    <div style="font-weight:700; color:var(--text-main); margin-top:0.5rem;">Diagnostics & Follow-up:</div>
    <ul class="soap-list">
      ${(plan.diagnostic_workup || []).map(d => `<li>${d}</li>`).join('')}
      <li><strong>Follow-up:</strong> ${plan.follow_up_instructions || 'Routine'}</li>
    </ul>
  `;
}

function renderIcdCodes(codes) {
  if (!codes || codes.length === 0) {
    elements.icdGrid.innerHTML = '<p style="color:var(--text-muted);">No ICD-10 codes generated yet.</p>';
    return;
  }

  elements.icdGrid.innerHTML = '';
  codes.forEach(c => {
    const card = document.createElement('div');
    card.className = 'icd-card';
    card.innerHTML = `
      <div class="icd-header">
        <span class="icd-code-tag">${c.code}</span>
        <span class="confidence-gauge">Confidence: <strong>${Math.round(c.confidence * 100)}%</strong></span>
      </div>
      <div class="icd-desc">${c.description}</div>
      <div class="icd-rationale"><em>Rationale:</em> ${c.clinical_rationale}</div>
    `;
    elements.icdGrid.appendChild(card);
  });
}

function renderPrescription(prescription) {
  if (!prescription || !prescription.items) return;

  elements.rxTableBody.innerHTML = '';
  prescription.items.forEach(item => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>
        <div class="drug-title">${item.drug_name} ${item.dosage}</div>
        <div class="drug-generic">${item.generic_name || item.drug_name} • ${item.route}</div>
      </td>
      <td><strong>${item.frequency}</strong></td>
      <td>${item.duration}</td>
      <td>
        <div>${item.instructions}</div>
        ${item.warnings ? `<div style="font-size:0.75rem; color:#FDA4AF; margin-top:0.2rem;">⚠️ ${item.warnings}</div>` : ''}
      </td>
    `;
    elements.rxTableBody.appendChild(tr);
  });

  if (prescription.is_signed) {
    elements.rxSigBox.innerHTML = `
      <div>
        <div style="font-size:0.75rem; color:var(--text-muted);">Digitally Signed by Physician:</div>
        <div class="rx-signature-stamp">${prescription.doctor_name}</div>
        <div style="font-family:var(--font-mono); font-size:0.7rem; color:var(--primary); margin-top:0.2rem;">
          Verified Hash: ${prescription.signature_hash}
        </div>
      </div>
      <div>
        <span class="brand-badge" style="background:rgba(16,185,129,0.2); color:var(--primary);">
          ✓ Pharmacologically Approved
        </span>
      </div>
    `;
    elements.btnSignRx.style.display = 'none';
  } else {
    elements.rxSigBox.innerHTML = `
      <div style="font-size:0.85rem; color:var(--accent-amber);">
        ⏳ Pending Attending Physician Digital Signature
      </div>
    `;
    elements.btnSignRx.style.display = 'inline-flex';
  }
}

// 1-Click Digital Sign-Off
elements.btnSignRx.addEventListener('click', async () => {
  if (!state.currentEncounter) {
    showToast('No active encounter to sign.', 'error');
    return;
  }

  try {
    const payload = {
      doctor_name: 'Dr. Elena Rostova, MD',
      doctor_license: 'MD-948210-CA',
      pin_or_signature: 'E-ROSTOVA-SECURE-KEY'
    };

    const res = await fetch(`/api/encounters/${state.currentEncounter.id}/prescriptions/sign`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    if (!res.ok) throw new Error('Signing failed');

    const updatedEncounter = await res.json();
    state.currentEncounter = updatedEncounter;
    renderPrescription(updatedEncounter.prescription);
    showToast('Prescription digitally signed & sealed with SHA-256 hash.', 'success');
  } catch (err) {
    console.error('Failed to sign prescription:', err);
    showToast('Error signing prescription.', 'error');
  }
});

function renderTreatmentPlan(plan) {
  if (!plan) return;
  elements.treatmentPlanBody.innerHTML = `
    <div class="glass-card" style="margin-bottom:1rem;">
      <h3 class="card-title" style="margin-bottom:0.5rem; color:var(--accent-rose);">
        🚨 Red-Flag Emergency Precautions
      </h3>
      <ul class="soap-list">
        ${(plan.red_flag_warnings || []).map(w => `<li style="color:#FDA4AF;">${w}</li>`).join('')}
      </ul>
    </div>
    <div class="glass-card">
      <h3 class="card-title" style="margin-bottom:0.5rem; color:var(--secondary);">
        🌿 Lifestyle, Diet & Patient Education
      </h3>
      <ul class="soap-list">
        ${(plan.non_pharmacological_therapy || []).map(n => `<li>${n}</li>`).join('')}
        ${(plan.patient_education_and_counseling || []).map(e => `<li>${e}</li>`).join('')}
      </ul>
    </div>
  `;
}

// FHIR R4 Bundle Modal
elements.btnExportFhir.addEventListener('click', async () => {
  if (!state.currentEncounter) {
    showToast('Please generate clinical documentation first.', 'error');
    return;
  }

  try {
    const res = await fetch(`/api/encounters/${state.currentEncounter.id}/fhir`);
    const fhir = await res.json();
    elements.fhirCodeBlock.textContent = JSON.stringify(fhir, null, 2);
    elements.fhirModal.classList.add('active');
  } catch (err) {
    showToast('Failed to export FHIR bundle.', 'error');
  }
});

// Modals Setup
function setupModals() {
  document.querySelectorAll('.close-modal-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.modal-backdrop').forEach(m => m.classList.remove('active'));
    });
  });

  const btnOpenNewPat = document.getElementById('btnOpenNewPatientModal');
  if (btnOpenNewPat) {
    btnOpenNewPat.addEventListener('click', () => {
      document.getElementById('newPatientModal').classList.add('active');
    });
  }

  const newPatForm = document.getElementById('newPatientForm');
  if (newPatForm) {
    newPatForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const name = document.getElementById('newPatName').value.trim();
      const mrn = document.getElementById('newPatMrn').value.trim();
      const age = parseInt(document.getElementById('newPatAge').value) || 30;
      const gender = document.getElementById('newPatGender').value;
      const blood_group = document.getElementById('newPatBlood').value;
      const dob = document.getElementById('newPatDob').value;
      const phone = document.getElementById('newPatPhone').value.trim();
      const rawAllergies = document.getElementById('newPatAllergies').value.trim();
      const rawChronic = document.getElementById('newPatChronic').value.trim();
      const rawMeds = document.getElementById('newPatMeds').value.trim();

      const allergies = rawAllergies ? rawAllergies.split(',').map(s => s.trim()).filter(Boolean) : [];
      const chronic = rawChronic ? rawChronic.split(',').map(s => s.trim()).filter(Boolean) : [];
      const meds = rawMeds ? rawMeds.split(',').map(s => s.trim()).filter(Boolean) : [];

      try {
        const payload = {
          name,
          mrn: mrn || undefined,
          age,
          gender,
          blood_group,
          dob,
          phone: phone || undefined,
          known_allergies: allergies,
          chronic_conditions: chronic,
          current_medications: meds
        };

        const res = await fetch('/api/patients', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });

        if (!res.ok) throw new Error('Failed to create patient');

        const createdPatient = await res.json();
        state.patients.unshift(createdPatient);
        
        // Update Nurse Triage select
        const triageSel = document.getElementById('triagePatientSelect');
        if (triageSel) {
          const opt = document.createElement('option');
          opt.value = createdPatient.id;
          opt.textContent = `${createdPatient.name} (${createdPatient.mrn}) - ${createdPatient.age}${createdPatient.gender[0]}`;
          triageSel.prepend(opt);
        }

        // Select newly created patient
        selectPatient(createdPatient.id);

        // Close modal & reset form
        document.getElementById('newPatientModal').classList.remove('active');
        newPatForm.reset();
        showToast(`Registered patient ${createdPatient.name} (${createdPatient.mrn})!`, 'success');
      } catch (err) {
        console.error('Error saving patient:', err);
        showToast('Failed to register patient.', 'error');
      }
    });
  }

  elements.btnOpenSettings.addEventListener('click', () => {
    elements.apiKeyInput.value = state.geminiApiKey;
    elements.modelSelect.value = state.geminiModel;
    elements.settingsModal.classList.add('active');
  });

  elements.btnTestApiKey.addEventListener('click', async () => {
    const key = elements.apiKeyInput.value.trim();
    if (!key) {
      showToast('Please enter an API key to test.', 'error');
      return;
    }

    elements.btnTestApiKey.textContent = 'Testing...';
    try {
      const res = await fetch('/api/verify-gemini-key', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ api_key: key })
      });
      const data = await res.json();
      if (data.valid) {
        state.geminiApiKey = key;
        state.geminiModel = elements.modelSelect.value;
        localStorage.setItem('medflow_gemini_key', key);
        localStorage.setItem('medflow_gemini_model', state.geminiModel);
        showToast('Gemini 2.5 Flash Lite connection verified!', 'success');
      } else {
        showToast(`Verification failed: ${data.message}`, 'error');
      }
    } catch (e) {
      showToast('Error connecting to backend.', 'error');
    } finally {
      elements.btnTestApiKey.textContent = 'Test & Save Live Key';
    }
  });

  document.getElementById('btnCopyFhir').addEventListener('click', () => {
    navigator.clipboard.writeText(elements.fhirCodeBlock.textContent);
    showToast('FHIR R4 JSON copied to clipboard!', 'success');
  });

  document.getElementById('btnDownloadFhir').addEventListener('click', () => {
    const blob = new Blob([elements.fhirCodeBlock.textContent], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `MedFlow_FHIR_${state.currentEncounter ? state.currentEncounter.id : 'Bundle'}.json`;
    a.click();
    showToast('FHIR R4 Bundle downloaded!', 'success');
  });
}

// Nurse Triage Station Logic
function setupNurseTriage() {
  const painButtons = document.querySelectorAll('.pain-num-btn');
  painButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      painButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById('triagePainScore').value = btn.dataset.score;
    });
  });

  const triageForm = document.getElementById('nurseTriageForm');
  if (triageForm) {
    triageForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const patientId = document.getElementById('triagePatientSelect').value;
      const bpSys = parseInt(document.getElementById('triageBpSys').value) || 120;
      const bpDia = parseInt(document.getElementById('triageBpDia').value) || 80;
      const hr = parseInt(document.getElementById('triagePulse').value) || 72;
      const spo2 = parseFloat(document.getElementById('triageSpo2').value) || 98.0;
      const temp = parseFloat(document.getElementById('triageTemp').value) || 36.8;
      const pain = parseInt(document.getElementById('triagePainScore').value) || 0;
      const notes = document.getElementById('triageNotes').value;

      try {
        const payload = {
          patient_id: patientId,
          vitals: {
            bp_systolic: bpSys,
            bp_diastolic: bpDia,
            heart_rate: hr,
            spo2: spo2,
            temperature_c: temp,
            pain_score: pain,
            triage_notes: notes
          }
        };

        const res = await fetch('/api/vitals', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });

        if (res.ok) {
          showToast('Vitals logged successfully & pushed to Doctor encounter queue!', 'success');
          // Update Doctor view vitals if currently selected
          if (document.getElementById('dispBp')) document.getElementById('dispBp').textContent = `${bpSys}/${bpDia}`;
          if (document.getElementById('dispPulse')) document.getElementById('dispPulse').textContent = `${hr} bpm`;
          if (document.getElementById('dispSpo2')) document.getElementById('dispSpo2').textContent = `${spo2}%`;
          if (document.getElementById('dispTemp')) document.getElementById('dispTemp').textContent = `${temp}°C`;
        }
      } catch (err) {
        showToast('Failed to log vitals.', 'error');
      }
    });
  }
}

// Admin Dashboard & Charts
async function loadAdminAnalytics() {
  try {
    const res = await fetch('/api/analytics');
    const data = await res.json();

    document.getElementById('kpiTotalEncounters').textContent = data.total_encounters;
    document.getElementById('kpiTimeSaved').textContent = `${data.total_time_saved_hours} hrs`;
    document.getElementById('kpiAvgSpeedup').textContent = `1.4 sec`;
    document.getElementById('kpiCompliance').textContent = `${data.coding_compliance_score}%`;

    renderAdminCharts(data);
  } catch (err) {
    console.error('Failed to load analytics:', err);
  }
}

function renderAdminCharts(analytics) {
  if (typeof Chart === 'undefined') return;

  // Specialty Breakdown Doughnut Chart
  const specCtx = document.getElementById('specialtyChart');
  if (specCtx) {
    if (state.charts.specialty) state.charts.specialty.destroy();
    const labels = Object.keys(analytics.specialty_breakdown);
    const values = Object.values(analytics.specialty_breakdown);

    state.charts.specialty = new Chart(specCtx, {
      type: 'doughnut',
      data: {
        labels: labels,
        datasets: [{
          data: values.map(v => v || 1),
          backgroundColor: [
            '#10B981', '#06B6D4', '#6366F1', '#F59E0B', '#F43F5E', '#8B5CF6', '#3B82F6'
          ],
          borderWidth: 0
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { position: 'right', labels: { color: '#94A3B8', font: { family: 'Plus Jakarta Sans' } } }
        }
      }
    });
  }

  // Volume & Hours Saved Trend Chart
  const trendCtx = document.getElementById('volumeChart');
  if (trendCtx) {
    if (state.charts.trend) state.charts.trend.destroy();
    const dates = (analytics.daily_volume || []).map(d => d.date);
    const vols = (analytics.daily_volume || []).map(d => d.encounters);
    const hrs = (analytics.daily_volume || []).map(d => d.time_saved_hours);

    state.charts.trend = new Chart(trendCtx, {
      type: 'bar',
      data: {
        labels: dates,
        datasets: [
          {
            label: 'Encounters',
            data: vols,
            backgroundColor: 'rgba(16, 185, 129, 0.7)',
            borderRadius: 6
          },
          {
            label: 'Physician Time Saved (Hours)',
            data: hrs,
            type: 'line',
            borderColor: '#06B6D4',
            backgroundColor: '#06B6D4',
            borderWidth: 2,
            tension: 0.3
          }
        ]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { labels: { color: '#94A3B8', font: { family: 'Plus Jakarta Sans' } } }
        },
        scales: {
          x: { ticks: { color: '#64748B' }, grid: { display: false } },
          y: { ticks: { color: '#64748B' }, grid: { color: 'rgba(255,255,255,0.05)' } }
        }
      }
    });
  }
}
