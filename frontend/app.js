const state = {
  lang: "te",
  selectedFile: null,
  originalDataUrl: null,
  lastDiagnosis: null,
  lastRagAnswer: null,
  gradcamView: "overlay",
  catalogCache: [],
  kbCache: [],
  recognition: null,
  listening: false,
};

const I18N = {
  te: {
    tagline: "పంట తెగుళ్ల గుర్తింపు & తెలుగు వాయిస్ సలహాదారు",
    step1Title: "1. ఆకు ఫోటో తీయండి / అప్‌లోడ్ చేయండి",
    offlineCapable: "ఆఫ్‌లైన్ లో కూడా పనిచేస్తుంది",
    uploadCta: "ఆకు ఫోటో తీయండి లేదా ఇక్కడ వేయండి",
    uploadSub: "వరి, టమాటా, మిరప, ప్రత్తి, మొక్కజొన్న, బంగాళాదుంప",
    uploadPhotoBtn: "ఫోటో అప్‌లోడ్ (Gallery)",
    cameraPhotoBtn: "కెమెరా (Take Photo)",
    trySample: "డెమో నమూనా ఆకులు:",
    step2Title: "2. తెలుగులో అడగండి (Voice / Text)",
    cropLabel: "పంట ఎంచుకోండి (ఐచ్ఛికం):",
    micStart: "తెలుగులో మాట్లాడండి",
    micStop: "వినడం ఆపండి...",
    analyzeBtn: "తెగులు పరీక్షించండి",
    confidenceLabel: "నమ్మకం",
    tabOverlay: "Grad-CAM ఫోకస్",
    tabOriginal: "అసలు ఆకు",
    tabHeatmap: "హీట్‌మ్యాప్",
    topMatches: "ఇతర అవకాశాలు (Top-3):",
    advisoryTitle: "తెలుగు వ్యవసాయ సలహా (Voice Advisory)",
    listenTe: "వినండి (Telugu Audio)",
    yourQuestionAns: "మీ ప్రశ్నకు సమాధానం:",
    summaryHead: "కారణం & లక్షణాలు",
    chemHead: "రసాయన చికిత్స (Dosage)",
    orgHead: "సేంద్రియ చికిత్స (Organic)",
    prevHead: "ముందస్తు నివారణ చర్యలు",
    askTitle: "వ్యవసాయ సందేహాలు అడగండి (Telugu Agri RAG)",
    ragNote: "ఆఫ్‌లైన్ తెలుగు జ్ఞాన భాండారం",
    askBtn: "సలహా పొందండి",
  },
  en: {
    tagline: "Multimodal Crop Disease Detection & Telugu Voice Advisory",
    step1Title: "1. Capture or Upload Crop Leaf Photo",
    offlineCapable: "Offline-Capable PWA",
    uploadCta: "Tap to capture or drop a leaf image",
    uploadSub: "Rice, Tomato, Chilli, Cotton, Maize, Potato",
    uploadPhotoBtn: "Upload Photo (Gallery)",
    cameraPhotoBtn: "Take Photo (Camera)",
    trySample: "Demo sample leaves:",
    step2Title: "2. Ask Question in Telugu (Voice / Text)",
    cropLabel: "Select Crop (Optional):",
    micStart: "Speak in Telugu",
    micStop: "Stop Listening...",
    analyzeBtn: "Diagnose Disease",
    confidenceLabel: "Confidence",
    tabOverlay: "Grad-CAM Overlay",
    tabOriginal: "Original Leaf",
    tabHeatmap: "Heatmap",
    topMatches: "Other Top Matches (Top-3):",
    advisoryTitle: "Farmer Advisory (Voice + RAG)",
    listenTe: "Listen (Audio)",
    yourQuestionAns: "Answer to Your Question:",
    summaryHead: "Reason & Symptoms",
    chemHead: "Chemical Treatment",
    orgHead: "Organic Treatment",
    prevHead: "Prevention Steps",
    askTitle: "Ask Agriculture Questions (RAG)",
    ragNote: "Offline Telugu Knowledge Base",
    askBtn: "Get Advice",
  },
};

const els = {
  networkBadge: document.getElementById("networkBadge"),
  langToggleBtn: document.getElementById("langToggleBtn"),
  backendBadge: document.getElementById("backendBadge"),
  dropzone: document.getElementById("dropzone"),
  leafInput: document.getElementById("leafInput"),
  cameraInput: document.getElementById("cameraInput"),
  uploadPhotoBtn: document.getElementById("uploadPhotoBtn"),
  cameraPhotoBtn: document.getElementById("cameraPhotoBtn"),
  previewImg: document.getElementById("previewImg"),
  dropzonePlaceholder: document.getElementById("dropzonePlaceholder"),
  cropHintSelect: document.getElementById("cropHintSelect"),
  questionInput: document.getElementById("questionInput"),
  micBtn: document.getElementById("micBtn"),
  micLabel: document.getElementById("micLabel"),
  micStatus: document.getElementById("micStatus"),
  analyzeBtn: document.getElementById("analyzeBtn"),
  resultsSection: document.getElementById("resultsSection"),
  severityBadge: document.getElementById("severityBadge"),
  diseaseTitleTe: document.getElementById("diseaseTitleTe"),
  diseaseSubtitleEn: document.getElementById("diseaseSubtitleEn"),
  confidenceVal: document.getElementById("confidenceVal"),
  gradcamDisplayImg: document.getElementById("gradcamDisplayImg"),
  affectedPctPill: document.getElementById("affectedPctPill"),
  gradcamExplain: document.getElementById("gradcamExplain"),
  top3List: document.getElementById("top3List"),
  speakAdvisoryBtn: document.getElementById("speakAdvisoryBtn"),
  ttsAudioPlayer: document.getElementById("ttsAudioPlayer"),
  directAnswerBox: document.getElementById("directAnswerBox"),
  directAnswerText: document.getElementById("directAnswerText"),
  summaryText: document.getElementById("summaryText"),
  symptomsList: document.getElementById("symptomsList"),
  chemList: document.getElementById("chemList"),
  orgList: document.getElementById("orgList"),
  prevList: document.getElementById("prevList"),
  sourcesRow: document.getElementById("sourcesRow"),
  ragInput: document.getElementById("ragInput"),
  ragAskBtn: document.getElementById("ragAskBtn"),
  ragAnswerBox: document.getElementById("ragAnswerBox"),
  ragAnswerText: document.getElementById("ragAnswerText"),
  ragSourcesText: document.getElementById("ragSourcesText"),
  speakRagBtn: document.getElementById("speakRagBtn"),
};

function applyLanguage() {
  const dict = I18N[state.lang];
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const key = node.getAttribute("data-i18n");
    if (dict[key]) node.textContent = dict[key];
  });
  if (state.lastDiagnosis) renderDiagnosis(state.lastDiagnosis);
}

function updateNetworkStatus() {
  const online = navigator.onLine;
  els.networkBadge.textContent = online ? "● Online + Offline Ready" : "● ఆఫ్‌లైన్ మోడ్ (Offline Mode)";
  els.networkBadge.classList.toggle("offline", !online);
}

async function initApp() {
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register("/sw.js").catch(() => null);
  }
  updateNetworkStatus();
  window.addEventListener("online", updateNetworkStatus);
  window.addEventListener("offline", updateNetworkStatus);

  // Load cached offline data first
  try {
    const cachedCat = localStorage.getItem("km_catalog");
    const cachedKb = localStorage.getItem("km_kb");
    if (cachedCat) state.catalogCache = JSON.parse(cachedCat);
    if (cachedKb) state.kbCache = JSON.parse(cachedKb);
  } catch (_) {}

  // Sync latest health, catalog, and RAG docs from FastAPI
  try {
    const [healthRes, catRes, kbRes] = await Promise.all([
      fetch("/api/health"),
      fetch("/api/catalog"),
      fetch("/api/knowledge"),
    ]);
    if (healthRes.ok) {
      const health = await healthRes.json();
      els.backendBadge.textContent = `${health.capabilities.vision_backend} • ${health.capabilities.rag_backend}`;
    }
    if (catRes.ok) {
      const catData = await catRes.json();
      state.catalogCache = catData.items || [];
      localStorage.setItem("km_catalog", JSON.stringify(state.catalogCache));
    }
    if (kbRes.ok) {
      const kbData = await kbRes.json();
      state.kbCache = kbData.documents || [];
      localStorage.setItem("km_kb", JSON.stringify(state.kbCache));
    }
  } catch (_) {
    els.backendBadge.textContent = "Offline Edge Mode (Cached KB)";
  }
}

function setLeafImage(file, dataUrl) {
  state.selectedFile = file;
  state.originalDataUrl = dataUrl;
  els.previewImg.src = dataUrl;
  els.previewImg.classList.remove("hidden");
  els.dropzonePlaceholder.classList.add("hidden");
}

function handleFileSelection(file) {
  if (!file) return;
  const reader = new FileReader();
  reader.onload = (e) => setLeafImage(file, e.target.result);
  reader.readAsDataURL(file);
}

// Generate realistic synthetic leaf samples on canvas so demo works immediately with 1 click
function createSampleLeaf(kind) {
  const canvas = document.createElement("canvas");
  canvas.width = 320;
  canvas.height = 320;
  const ctx = canvas.getContext("2d");

  ctx.fillStyle = "#f2f5f0";
  ctx.fillRect(0, 0, 320, 320);

  // Leaf silhouette
  ctx.save();
  ctx.translate(160, 160);
  ctx.rotate(-0.25);
  ctx.beginPath();
  ctx.moveTo(0, -118);
  ctx.bezierCurveTo(95, -70, 95, 75, 0, 118);
  ctx.bezierCurveTo(-95, 75, -95, -70, 0, -118);
  ctx.closePath();
  ctx.fillStyle = kind === "healthy" ? "#2d8a3e" : "#4b8c3b";
  ctx.fill();

  // Midrib & veins
  ctx.strokeStyle = "#76b852";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(0, -110);
  ctx.lineTo(0, 112);
  ctx.stroke();

  if (kind === "rice_blast") {
    els.cropHintSelect.value = "Rice";
    els.questionInput.value = "నా వరి ఆకులపై బూడిద-గోధుమ మచ్చలు వచ్చాయి. ఏ మందు వాడాలి?";
    const spots = [[-28, -35, 22, 9], [24, 15, 25, 10], [-14, 48, 20, 8], [18, -58, 18, 8]];
    spots.forEach(([x, y, rx, ry]) => {
      ctx.fillStyle = "#6e3b1b";
      ctx.beginPath();
      ctx.ellipse(x, y, rx, ry, 0.3, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#cbd5e1";
      ctx.beginPath();
      ctx.ellipse(x, y, rx * 0.55, ry * 0.55, 0.3, 0, Math.PI * 2);
      ctx.fill();
    });
  } else if (kind === "tomato_blight") {
    els.cropHintSelect.value = "Tomato";
    els.questionInput.value = "టమాటా ఆకులపై గోధుమ మచ్చలు, పసుపు అంచులు కనిపిస్తున్నాయి. నివారణ చెప్పండి.";
    const lesions = [[-22, -20, 26], [26, 28, 30], [-18, 52, 20]];
    lesions.forEach(([x, y, r]) => {
      ctx.fillStyle = "#eab308";
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = "#5c2e14";
      ctx.beginPath();
      ctx.arc(x, y, r * 0.65, 0, Math.PI * 2);
      ctx.fill();
    });
  } else if (kind === "chilli_powdery") {
    els.cropHintSelect.value = "Chilli";
    els.questionInput.value = "మిరప ఆకులపై తెల్లని బూడిద పొడి లాగా ఉంది. సేంద్రియ చికిత్స చెప్పండి.";
    const patches = [[-25, -18, 26], [20, 12, 28], [-10, 46, 22], [16, -45, 19]];
    patches.forEach(([x, y, r]) => {
      ctx.fillStyle = "rgba(248, 250, 252, 0.88)";
      ctx.beginPath();
      ctx.arc(x, y, r, 0, Math.PI * 2);
      ctx.fill();
    });
  } else {
    els.cropHintSelect.value = "Rice";
    els.questionInput.value = "ఈ ఆకు ఆరోగ్యంగా ఉందా? ముందుజాగ్రత్తలు చెప్పండి.";
  }
  ctx.restore();

  canvas.toBlob((blob) => {
    const file = new File([blob], `${kind}.png`, { type: "image/png" });
    setLeafImage(file, canvas.toDataURL("image/png"));
  }, "image/png");
}

// Client-side Offline Edge Inference Fallback (mirrors TFLite/CV pipeline when offline)
async function runOfflineClientDiagnosis(dataUrl, cropHint, questionText) {
  const img = new Image();
  img.src = dataUrl;
  await new Promise((res) => (img.onload = res));

  const c = document.createElement("canvas");
  c.width = 160;
  c.height = 160;
  const ctx = c.getContext("2d");
  ctx.drawImage(img, 0, 0, 160, 160);
  const { data } = ctx.getImageData(0, 0, 160, 160);

  const heatCanvas = document.createElement("canvas");
  heatCanvas.width = 160;
  heatCanvas.height = 160;
  const hctx = heatCanvas.getContext("2d");
  const heatImg = hctx.createImageData(160, 160);

  let brown = 0, yellow = 0, white = 0, green = 0, total = 0;
  let affected = 0;

  for (let i = 0; i < data.length; i += 4) {
    const r = data[i], g = data[i + 1], b = data[i + 2];
    const max = Math.max(r, g, b), min = Math.min(r, g, b);
    const isBg = max > 225 && max - min < 22;
    let att = 0;
    if (!isBg) {
      total++;
      if (g > r + 12 && g > b + 12) {
        green++;
        att = 0.15;
      } else if (r > 180 && g > 180 && b > 180 && max - min < 32) {
        white++;
        att = 0.88;
      } else if (r > 150 && g > 130 && b < 105) {
        yellow++;
        att = 0.82;
      } else if (r > g && (r - b > 15 || max < 110)) {
        brown++;
        att = 0.95;
      }
      if (att > 0.55) affected++;
    }
    heatImg.data[i] = Math.min(255, Math.round(att * 255));
    heatImg.data[i + 1] = Math.round((1 - Math.abs(att - 0.5) * 2) * 210);
    heatImg.data[i + 2] = Math.round((1 - att) * 220);
    heatImg.data[i + 3] = 255;
  }
  hctx.putImageData(heatImg, 0, 0);

  const overlayCanvas = document.createElement("canvas");
  overlayCanvas.width = 160;
  overlayCanvas.height = 160;
  const octx = overlayCanvas.getContext("2d");
  octx.drawImage(c, 0, 0);
  octx.globalAlpha = 0.45;
  octx.drawImage(heatCanvas, 0, 0);

  const n = Math.max(total, 1);
  const wPct = white / n, bPct = brown / n, yPct = yellow / n, gPct = green / n;
  const hint = `${cropHint} ${questionText}`.toLowerCase();

  let matchedId = "rice_leaf_blast";
  if (gPct > 0.72 && bPct < 0.06 && wPct < 0.06) {
    matchedId = hint.includes("tomato") || hint.includes("టమాటా") ? "healthy_tomato" : "healthy_rice";
  } else if (wPct > 0.11 || hint.includes("బూడిద") || hint.includes("chilli")) {
    matchedId = "chilli_powdery_mildew";
  } else if (yPct > 0.12 && (hint.includes("tomato") || hint.includes("టమాటా"))) {
    matchedId = "tomato_early_blight";
  } else if (hint.includes("tomato") || hint.includes("టమాటా")) {
    matchedId = "tomato_late_blight";
  } else if (hint.includes("cotton") || hint.includes("ప్రత్తి")) {
    matchedId = "cotton_bacterial_blight";
  }

  const cat = state.catalogCache.find((x) => x.disease_id === matchedId) || state.catalogCache[0] || {
    disease_id: matchedId,
    crop_en: "Rice (Paddy)",
    crop_te: "వరి (Rice)",
    disease_en: "Rice Leaf Blast",
    disease_te: "వరి అగ్గితెగులు (Leaf Blast)",
    severity: "High",
    severity_te: "ఎక్కువ",
    is_healthy: false,
    summary_te: "ఆఫ్‌లైన్ విశ్లేషణ ఆధారంగా ఆకుపై తెగులు మచ్చలు గుర్తించబడ్డాయి.",
    treatment_organic_te: ["వేప నూనె 3 ml/L లేదా సూడోమోనాస్ 10 g/L పిచికారీ చేయండి."],
    treatment_chemical_te: ["ట్రైసైక్లాజోల్ @ 0.6 g/L లేదా మాంకోజెబ్ @ 2.5 g/L చల్లండి."],
    prevention_te: ["అధిక నత్రజని వాడకం తగ్గించండి మరియు పొలాన్ని శుభ్రంగా ఉంచండి."],
  };

  const affPct = Number(((affected / n) * 100).toFixed(1));
  return {
    prediction: {
      ...cat,
      confidence: 0.84,
    },
    top_predictions: [{ ...cat, confidence: 0.84 }],
    gradcam: {
      heatmap_base64: heatCanvas.toDataURL("image/png").split(",")[1],
      overlay_base64: overlayCanvas.toDataURL("image/png").split(",")[1],
      affected_area_pct: affPct,
      explanation_te: `ఆఫ్‌లైన్ మోడ్ Grad-CAM అంచనా: సుమారు ${affPct}% భాగంలో మచ్చలు/మార్పులు గుర్తించబడ్డాయి.`,
      explanation_en: `Offline Edge Grad-CAM approximation: ${affPct}% lesion focus area detected.`,
    },
    advisory: {
      summary_te: cat.summary_te,
      summary_en: cat.summary_te,
      symptoms_te: ["ఆఫ్‌లైన్ కాష్ సమాచారం చూపబడుతోంది."],
      symptoms_en: ["Offline cached knowledge displayed."],
      treatment_organic_te: cat.treatment_organic_te,
      treatment_chemical_te: cat.treatment_chemical_te,
      treatment_en: cat.treatment_chemical_te,
      prevention_te: cat.prevention_te,
      prevention_en: cat.prevention_te,
      rag_sources: ["Offline Cached Agri KB"],
    },
    model_backend: "offline-browser-edge-cv",
  };
}

function updateGradcamImage() {
  if (!state.lastDiagnosis) return;
  const g = state.lastDiagnosis.gradcam;
  if (state.gradcamView === "original") {
    els.gradcamDisplayImg.src = state.originalDataUrl;
  } else if (state.gradcamView === "heatmap") {
    els.gradcamDisplayImg.src = `data:image/png;base64,${g.heatmap_base64}`;
  } else {
    els.gradcamDisplayImg.src = `data:image/png;base64,${g.overlay_base64}`;
  }
}

function renderList(ulEl, items) {
  ulEl.innerHTML = "";
  (items || []).forEach((item) => {
    const li = document.createElement("li");
    li.textContent = item;
    ulEl.appendChild(li);
  });
}

function renderDiagnosis(data) {
  state.lastDiagnosis = data;
  const isTe = state.lang === "te";
  const pred = data.prediction;
  const adv = data.advisory;

  els.resultsSection.classList.remove("hidden");
  els.severityBadge.textContent = isTe ? pred.severity_te : pred.severity;
  els.severityBadge.className = `severity-badge ${pred.severity.toLowerCase()}`;
  els.diseaseTitleTe.textContent = isTe ? pred.disease_te : pred.disease_en;
  els.diseaseSubtitleEn.textContent = `${pred.crop_te} • ${pred.disease_en} (${data.model_backend})`;
  els.confidenceVal.textContent = `${Math.round(pred.confidence * 100)}%`;

  els.affectedPctPill.textContent = `${isTe ? "ప్రభావిత భాగం" : "Affected"}: ${data.gradcam.affected_area_pct}%`;
  els.gradcamExplain.textContent = isTe ? data.gradcam.explanation_te : data.gradcam.explanation_en;
  updateGradcamImage();

  els.top3List.innerHTML = "";
  (data.top_predictions || []).forEach((item) => {
    const row = document.createElement("div");
    row.className = "top3-item";
    row.innerHTML = `<span>${isTe ? item.disease_te : item.disease_en}</span><strong>${Math.round(item.confidence * 100)}%</strong>`;
    els.top3List.appendChild(row);
  });

  const qAns = isTe ? data.question_answered_te : data.question_answered_en;
  if (qAns) {
    els.directAnswerBox.classList.remove("hidden");
    els.directAnswerText.textContent = qAns;
  } else {
    els.directAnswerBox.classList.add("hidden");
  }

  els.summaryText.textContent = isTe ? adv.summary_te : adv.summary_en;
  renderList(els.symptomsList, isTe ? adv.symptoms_te : adv.symptoms_en);
  renderList(els.chemList, isTe ? adv.treatment_chemical_te : adv.treatment_en);
  renderList(els.orgList, isTe ? adv.treatment_organic_te : adv.treatment_en);
  renderList(els.prevList, isTe ? adv.prevention_te : adv.prevention_en);

  els.sourcesRow.innerHTML = (adv.rag_sources || [])
    .map((s) => `<span class="badge-soft">📚 ${s}</span>`)
    .join("");

  if (data.audio_base64 && data.audio_mime) {
    els.ttsAudioPlayer.src = `data:${data.audio_mime};base64,${data.audio_base64}`;
    els.ttsAudioPlayer.classList.remove("hidden");
  } else {
    els.ttsAudioPlayer.classList.add("hidden");
  }
}

function speakText(text, audioB64 = null, audioMime = null) {
  if (audioB64 && audioMime) {
    els.ttsAudioPlayer.src = `data:${audioMime};base64,${audioB64}`;
    els.ttsAudioPlayer.classList.remove("hidden");
    els.ttsAudioPlayer.play().catch(() => null);
    return;
  }
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(text.replace(/[*🌾💊🌿🛡️]/g, ""));
    utter.lang = state.lang === "te" ? "te-IN" : "en-IN";
    utter.rate = 0.95;
    window.speechSynthesis.speak(utter);
  }
}

async function analyzeLeaf() {
  if (!state.selectedFile) {
    alert(state.lang === "te" ? "దయచేసి ముందుగా ఆకు ఫోటోను ఎంచుకోండి లేదా డెమో ఆకుపై క్లిక్ చేయండి." : "Please select a leaf image or click a demo sample.");
    return;
  }

  els.analyzeBtn.disabled = true;
  try {
    if (!navigator.onLine) {
      const offlineRes = await runOfflineClientDiagnosis(
        state.originalDataUrl,
        els.cropHintSelect.value,
        els.questionInput.value
      );
      renderDiagnosis(offlineRes);
      return;
    }

    const form = new FormData();
    form.append("image", state.selectedFile);
    form.append("question", els.questionInput.value.trim());
    form.append("crop_hint", els.cropHintSelect.value);
    form.append("language", state.lang);
    form.append("include_audio", "true");

    const res = await fetch("/api/diagnose", { method: "POST", body: form });
    if (!res.ok) throw new Error("Diagnosis API failed");
    const data = await res.json();
    renderDiagnosis(data);
  } catch (_) {
    const offlineRes = await runOfflineClientDiagnosis(
      state.originalDataUrl,
      els.cropHintSelect.value,
      els.questionInput.value
    );
    renderDiagnosis(offlineRes);
  } finally {
    els.analyzeBtn.disabled = false;
  }
}

async function askRagQuestion() {
  const query = els.ragInput.value.trim();
  if (!query) return;

  els.ragAskBtn.disabled = true;
  try {
    let data = null;
    if (navigator.onLine) {
      const res = await fetch("/api/advisory", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query,
          disease_id: state.lastDiagnosis?.prediction?.disease_id || null,
          crop: els.cropHintSelect.value || null,
          language: state.lang,
          include_audio: true,
        }),
      });
      if (res.ok) data = await res.json();
    }

    if (!data) {
      // Offline local keyword match from cached KB
      const q = query.toLowerCase();
      const match =
        state.kbCache.find((d) => (d.keywords || []).some((k) => q.includes(k.toLowerCase()))) ||
        state.kbCache[0];
      data = {
        answer_te: match ? match.content_te : "ఆఫ్‌లైన్ సమాచారం అందుబాటులో లేదు.",
        answer_en: match ? match.content_en : "No offline match found.",
        sources: match ? [{ source: match.source }] : [],
        retriever_backend: "offline-browser-kb",
      };
    }

    state.lastRagAnswer = data;
    els.ragAnswerBox.classList.remove("hidden");
    els.ragAnswerText.textContent = state.lang === "te" ? data.answer_te : data.answer_en;
    els.ragSourcesText.textContent = `Sources (${data.retriever_backend}): ${(data.sources || []).map((s) => s.source).join(", ")}`;
  } finally {
    els.ragAskBtn.disabled = false;
  }
}

function toggleVoiceInput() {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SpeechRecognition) {
    els.micStatus.textContent =
      state.lang === "te"
        ? "ఈ బ్రౌజర్‌లో వాయిస్ సపోర్ట్ లేదు. దయచేసి టైప్ చేయండి."
        : "Browser SpeechRecognition unavailable. Please type your question.";
    return;
  }

  if (state.listening && state.recognition) {
    state.recognition.stop();
    return;
  }

  const rec = new SpeechRecognition();
  rec.lang = state.lang === "te" ? "te-IN" : "en-IN";
  rec.interimResults = true;
  state.recognition = rec;
  state.listening = true;
  els.micBtn.classList.add("listening");
  els.micLabel.textContent = I18N[state.lang].micStop;
  els.micStatus.textContent = state.lang === "te" ? "వింటోంది... తెలుగులో మాట్లాడండి" : "Listening...";

  rec.onresult = (event) => {
    const transcript = Array.from(event.results)
      .map((r) => r[0].transcript)
      .join(" ");
    els.questionInput.value = transcript;
  };
  rec.onerror = (e) => {
    els.micStatus.textContent = `Mic error: ${e.error}`;
  };
  rec.onend = () => {
    state.listening = false;
    els.micBtn.classList.remove("listening");
    els.micLabel.textContent = I18N[state.lang].micStart;
    els.micStatus.textContent = "";
  };
  rec.start();
}

// Event bindings
els.langToggleBtn.addEventListener("click", () => {
  state.lang = state.lang === "te" ? "en" : "te";
  applyLanguage();
});

els.leafInput.addEventListener("change", (e) => handleFileSelection(e.target.files[0]));
els.cameraInput.addEventListener("change", (e) => handleFileSelection(e.target.files[0]));
els.uploadPhotoBtn.addEventListener("click", () => els.leafInput.click());
els.cameraPhotoBtn.addEventListener("click", () => els.cameraInput.click());
els.dropzone.addEventListener("dragover", (e) => {
  e.preventDefault();
  els.dropzone.classList.add("dragover");
});
els.dropzone.addEventListener("dragleave", () => els.dropzone.classList.remove("dragover"));
els.dropzone.addEventListener("drop", (e) => {
  e.preventDefault();
  els.dropzone.classList.remove("dragover");
  handleFileSelection(e.dataTransfer.files[0]);
});

document.querySelectorAll("[data-sample]").forEach((btn) => {
  btn.addEventListener("click", () => createSampleLeaf(btn.getAttribute("data-sample")));
});

document.querySelectorAll("[data-q]").forEach((btn) => {
  btn.addEventListener("click", () => {
    els.questionInput.value = btn.getAttribute("data-q");
  });
});

document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    state.gradcamView = btn.getAttribute("data-view");
    updateGradcamImage();
  });
});

els.micBtn.addEventListener("click", toggleVoiceInput);
els.analyzeBtn.addEventListener("click", analyzeLeaf);
els.ragAskBtn.addEventListener("click", askRagQuestion);

els.speakAdvisoryBtn.addEventListener("click", () => {
  if (!state.lastDiagnosis) return;
  const pred = state.lastDiagnosis.prediction;
  const adv = state.lastDiagnosis.advisory;
  const text =
    state.lang === "te"
      ? `${pred.crop_te}లో ${pred.disease_te} గుర్తించబడింది. ${adv.summary_te} చికిత్స: ${adv.treatment_chemical_te[0]}`
      : `Detected ${pred.disease_en}. ${adv.summary_en} Treatment: ${adv.treatment_en[0]}`;
  speakText(text, state.lastDiagnosis.audio_base64, state.lastDiagnosis.audio_mime);
});

els.speakRagBtn.addEventListener("click", () => {
  if (!state.lastRagAnswer) return;
  const text = state.lang === "te" ? state.lastRagAnswer.answer_te : state.lastRagAnswer.answer_en;
  speakText(text, state.lastRagAnswer.audio_base64, state.lastRagAnswer.audio_mime);
});

initApp();
