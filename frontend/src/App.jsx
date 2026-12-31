
import { useState } from "react";
import DecisionCenter from "./DecisionCenter";
import "./App.css";

const API_URL = `${
  (import.meta.env.VITE_API_URL || "http://127.0.0.1:8000").replace(/\/$/, "")
}/analyze`;

function SidebarLink({ href, icon, label, active }) {
  return (
    <a
      href={href}
      className={`sidebar-link ${active ? "active" : ""}`}
    >
      <span className="sidebar-icon">{icon}</span>
      <span>{label}</span>
    </a>
  );
}

function App() {
  const [request, setRequest] = useState("");
  const [result, setResult] = useState(null);
  const [brief, setBrief] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [copyMessage, setCopyMessage] = useState("");
  const [decisionAnswers, setDecisionAnswers] = useState({});
  const [decisionResolved, setDecisionResolved] = useState({});
  const [history, setHistory] = useState(() => {
    try {
      const storedHistory = JSON.parse(
        localStorage.getItem("briefready-history") || "[]"
      );
      return Array.isArray(storedHistory) ? storedHistory : [];
    } catch {
      return [];
    }
  });
  const [currentHistoryId, setCurrentHistoryId] = useState(null);
  const [saveNotice, setSaveNotice] = useState("");

  const requirements = result?.requirements || [];

  const confirmed = requirements.filter(
    (item) =>
      item.proposed_label === "Confirmed" &&
      item.polarity === "include"
  );

  const unclear = requirements.filter(
    (item) => item.proposed_label === "Unclear"
  );

  const excluded = requirements.filter(
    (item) => item.polarity === "exclude"
  );

  const missing = result?.missing_requirements || [];
  const questions = result?.clarification_questions || [];
  const contradictions = result?.contradictions || [];

  const persistHistory = (items) => {
    setHistory(items);
    try {
      localStorage.setItem("briefready-history", JSON.stringify(items));
    } catch {
      setSaveNotice("Browser storage is full. Export your brief to keep a copy.");
    }
  };

  const saveCurrentAnalysis = (data, briefText, requestText) => {
    const id = Date.now();
    const entry = {
      id,
      title: data.project_type || "Project analysis",
      request: requestText,
      result: data,
      brief: briefText,
      savedAt: new Date().toISOString(),
    };
    setCurrentHistoryId(id);
    persistHistory([entry, ...history].slice(0, 20));
  };

  const loadHistoryItem = (item) => {
    setResult(item.result);
    setRequest(item.request || "");
    setBrief(item.brief || JSON.stringify(item.result?.editable_brief || {}, null, 2));
    setCurrentHistoryId(item.id);
    const decisions = item.result?.missing_requirements || [];
    let savedBrief;
    try { savedBrief = JSON.parse(item.brief || "{}"); } catch { savedBrief = {}; }
    const answers = {};
    const resolved = {};
    (savedBrief.client_decisions || []).forEach((decision) => {
      const index = decisions.findIndex((missingItem) => missingItem.requirement === decision.decision);
      if (index >= 0) {
        answers[index] = decision.answer || "";
        resolved[index] = decision.status === "Resolved";
      }
    });
    setDecisionAnswers(answers);
    setDecisionResolved(resolved);
    setSaveNotice("Previous project loaded from history.");
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const deleteHistoryItem = (id) => {
    persistHistory(history.filter((item) => item.id !== id));
    if (currentHistoryId === id) setCurrentHistoryId(null);
  };

  const saveBriefChanges = () => {
    try {
      const parsed = JSON.parse(brief || "{}");
      const id = currentHistoryId || Date.now();
      const entry = {
        id,
        title: parsed.project_overview?.project_type || result?.project_type || "Project analysis",
        request: parsed.project_overview?.original_request || request,
        result,
        brief: JSON.stringify(parsed, null, 2),
        savedAt: new Date().toISOString(),
      };
      setBrief(entry.brief);
      setCurrentHistoryId(id);
      persistHistory([entry, ...history.filter((item) => item.id !== id)].slice(0, 20));
      setSaveNotice("Brief changes saved in this browser.");
    } catch {
      setSaveNotice("The brief is not valid JSON. Fix the formatting before saving.");
    }
  };

  const copyQuestions = async () => {
    const text = questions.map((item, index) => `${index + 1}. ${item.question}`).join("\n");
    try {
      await navigator.clipboard.writeText(text);
      setCopyMessage("Clarification questions copied!");
    } catch {
      setCopyMessage("Unable to copy questions. Please select and copy them manually.");
    }
  };

  const getScopeUpdates = () => {
    try {
      const data = JSON.parse(brief || "{}");
      return (data.client_decisions || []).filter((item) => item.answer?.trim());
    } catch {
      return [];
    }
  };

  const analyzeRequest = async () => {
    if (request.trim().length < 10) {
      setError("Please enter at least 10 characters.");
      return;
    }

    setLoading(true);
    setError("");
    setCopyMessage("");
    setResult(null);
    setBrief("");
    setDecisionAnswers({});
    setDecisionResolved({});

    try {
      const response = await fetch(API_URL, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          request_text: request.trim(),
        }),
      });

      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(
          errorData.detail ||
          `Analysis failed with status ${response.status}.`
        );
      }

      const data = await response.json();

      if (!data || !Array.isArray(data.requirements)) {
        throw new Error("Invalid response received from the backend.");
      }

      setResult(data);
      const initialBriefText = JSON.stringify(data.editable_brief || {}, null, 2);
      setBrief(initialBriefText);
      saveCurrentAnalysis(data, initialBriefText, request.trim());
      setSaveNotice("");

      window.scrollTo({ top: 0, behavior: "smooth" });
    } catch (err) {
      setError(
        err.message ||
        "Unable to connect to the BriefReady backend."
      );
    } finally {
      setLoading(false);
    }
  };

  const resetAnalysis = () => {
    setRequest("");
    setResult(null);
    setBrief("");
    setError("");
    setCopyMessage("");
    setDecisionAnswers({});
    setDecisionResolved({});
    setCurrentHistoryId(null);
    setSaveNotice("");
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  const copyBrief = async () => {
    try {
      await navigator.clipboard.writeText(brief);
      setCopyMessage("Brief copied successfully!");
    } catch {
      setCopyMessage("Unable to copy. Please copy the text manually.");
    }
  };

  
const downloadBriefPDF = () => {
  let data;

  try {
    data = JSON.parse(brief || "{}");
  } catch {
    setCopyMessage("Please fix the brief JSON before exporting.");
    return;
  }

  const escapeHtml = (value) =>
    String(value ?? "").replace(/[&<>"']/g, (character) => ({
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#39;",
    })[character]);

  const renderItems = (items) => {
    if (!Array.isArray(items) || items.length === 0) {
      return '<p class="empty">None specified.</p>';
    }

    return `<ul>${items.map((item) => {
      if (typeof item === "string") {
        return `<li>${escapeHtml(item)}</li>`;
      }

      const title =
        item.requirement ||
        item.decision ||
        item.question ||
        item.message ||
        "Item";

      const evidence =
        item.evidence ||
        item.answer ||
        item.reason ||
        "";

      const priority = item.priority
        ? `<span class="priority">${escapeHtml(item.priority)} priority</span>`
        : "";

      const status = item.status
        ? `<span class="status">${escapeHtml(item.status)}</span>`
        : "";

      return `
        <li>
          <strong>${escapeHtml(title)}</strong>
          ${priority}
          ${status}
          ${evidence ? `<p>${escapeHtml(evidence)}</p>` : ""}
        </li>
      `;
    }).join("")}</ul>`;
  };

  const overview = data.project_overview || {};
  const originalRequest =
    overview.original_request || request || "Original request not available";

  // Use the same requirement groups displayed on the website.
  const confirmedItems = confirmed;
  const unclearItems = unclear.map((item) => {
  const requirement = item.requirement.toLowerCase();
  const evidence = item.evidence || "";

  let relevantEvidence = evidence;

  if (requirement.includes("payment")) {
    relevantEvidence =
      "The client has not decided which payment methods to support.";
  } else if (requirement.includes("subscription")) {
    relevantEvidence =
      "The subscription plans have not yet been decided.";
  } else if (requirement.includes("live class")) {
    relevantEvidence =
      "The client has not confirmed whether live classes are required.";
  }

  return {
    ...item,
    evidence: relevantEvidence,
  };
});
  const excludedItems = excluded.filter((item, index, self) => {
  const key = `${item.requirement?.toLowerCase().trim()}-${item.evidence?.toLowerCase().trim()}`;
  return index === self.findIndex((other) => {
    const otherKey = `${other.requirement?.toLowerCase().trim()}-${other.evidence?.toLowerCase().trim()}`;
    return key === otherKey;
  });
});

  // Include client-provided answers, not internal project history.
  const clientDecisions = missing.map((item, index) => ({
  decision: item.requirement,
  answer: decisionAnswers[index] || "",
  status: decisionResolved[index] ? "Resolved" : "Pending",
}));

const scopeUpdates = clientDecisions.filter(
  (item) => item.answer.trim()
);
  console.log("PDF client decisions:", data.client_decisions);
  console.log("PDF scope updates:", scopeUpdates);
  console.log("Decision answers:", decisionAnswers);
  console.log("Decision resolved:", decisionResolved);

  const summary = `
    <div class="summary-grid">
      <div><strong>${confirmedItems.length}</strong><span>Confirmed</span></div>
      <div><strong>${unclearItems.length}</strong><span>Unclear</span></div>
      <div><strong>${missing.length}</strong><span>Missing</span></div>
      <div><strong>${excludedItems.length}</strong><span>Excluded</span></div>
    </div>
  `;

  const popup = window.open("", "_blank", "width=900,height=700");

  if (!popup) {
    setCopyMessage("Please allow pop-ups to export your PDF.");
    return;
  }

  popup.document.write(`<!doctype html>
  <html>
  <head>
    <title>BriefReady - Complete Project Report</title>
    <meta charset="utf-8" />

    <style>
      
@page {
  size: A4;
  margin: 14mm 16mm;
}

* {
  box-sizing: border-box;
}

html {
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}

body {
  font-family: Arial, sans-serif;
  color: #29213f;
  line-height: 1.45;
  font-size: 12px;
}

header {
  border-bottom: 4px solid #7650c8;
  padding-bottom: 12px;
  margin-bottom: 17px;
}

.brand {
  color: #7650c8;
  font-size: 19px;
  font-weight: 800;
}

h1 {
  font-size: 26px;
  margin: 9px 0 4px;
}

.muted {
  color: #817b91;
  font-size: 10px;
}

h2 {
  color: #6742ad;
  font-size: 15px;
  margin: 17px 0 8px;
  padding-bottom: 5px;
  border-bottom: 1px solid #e5dcf5;
}

h3 {
  color: #33264d;
  font-size: 13px;
  margin-top: 12px;
}

p {
  margin: 4px 0;
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

ul {
  padding-left: 19px;
  margin: 7px 0;
}

li {
  margin: 8px 0;
  padding-left: 2px;
  break-inside: avoid;
}

li p {
  color: #777187;
  font-size: 10px;
  margin-top: 3px;
}

.request {
  background: #f5f0ff;
  border-left: 4px solid #7650c8;
  padding: 12px;
  border-radius: 7px;
  line-height: 1.6;
}

.summary-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 8px;
  margin: 12px 0;
}

.summary-grid div {
  background: #f2ecfc;
  padding: 10px 6px;
  border-radius: 8px;
  text-align: center;
}

.summary-grid strong {
  display: block;
  color: #7650c8;
  font-size: 21px;
}

.summary-grid span {
  color: #625875;
  font-size: 9px;
}

.status {
  color: #28764c;
  font-size: 10px;
  font-weight: bold;
}

.priority {
  color: #7650c8;
  font-size: 10px;
  font-weight: bold;
}

.empty {
  color: #999;
  font-style: italic;
}

.scope-item {
  background: #f8f5fd;
  border: 1px solid #e8e0f3;
  border-radius: 8px;
  padding: 10px;
  margin: 7px 0;
  break-inside: avoid;
}

.scope-item strong {
  color: #6742ad;
}

section {
  break-inside: auto;
}

footer {
  margin-top: 5px;
  padding-top: 5px;
  border-top: 1px solid #e5dcf5;
  color: #817b91;
  font-size: 8px;
  line-height: 1.2;
  break-inside: avoid;
}

@media screen {
  body {
    max-width: 760px;
    margin: 30px auto;
    padding: 0 24px;
  }
}

    </style>
  </head>

  <body>

    <header>
      <div class="brand">BriefReady.</div>
      <h1>Complete Project Analysis Report</h1>
      <div class="muted">
        Clarity before development · Generated on
        ${escapeHtml(new Date().toLocaleDateString("en-IN"))}
      </div>
    </header>

    <section>
      <h2>1. Project Overview</h2>

      <p><strong>Project type:</strong>
        ${escapeHtml(overview.project_type || result?.project_type || "Not specified")}
      </p>

      <p><strong>Extraction source:</strong>
        ${escapeHtml(result?.extraction_source || "Not specified")}
      </p>

      <h3>Original Client Request</h3>
      <p class="request">${escapeHtml(originalRequest)}</p>
    </section>

    <section>
      <h2>2. Analysis Summary</h2>
      ${summary}
    </section>

    <section>
      <h2>3. Confirmed Requirements</h2>
      ${renderItems(confirmedItems)}
    </section>

    <section>
      <h2>4. Unclear Requirements</h2>
      ${renderItems(unclearItems)}
    </section>

    <section>
      <h2>5. Explicit Exclusions</h2>
      ${renderItems(excludedItems)}
    </section>

    <section>
      <h2>6. Missing Decisions</h2>
      ${renderItems(missing)}
    </section>

    <section>
      <h2>7. Clarification Questions</h2>
      ${renderItems(questions)}
    </section>

    <section>
      <h2>8. Potential Contradictions</h2>
      ${renderItems(contradictions)}
    </section>

    <section>
      <h2>9. Scope Decision Tracker</h2>

      ${
        scopeUpdates.length === 0
          ? '<p class="empty">No client-provided scope decisions recorded.</p>'
          : scopeUpdates.map((item) => `
              <div class="scope-item">
                <strong>${escapeHtml(item.decision)}</strong>
                <p>${escapeHtml(item.answer)}</p>
                <span class="status">${escapeHtml(item.status || "Recorded")}</span>
                <p>Client-provided answer</p>
              </div>
            `).join("")
      }
    </section>

    <section>
      <h2>10. Client Decision Status</h2>
      ${renderItems(clientDecisions)}
    </section>

    <section>
      <h2>11. Outstanding Decisions</h2>
      ${renderItems(
  clientDecisions
    .filter((item) => item.status === "Pending")
    .map((item) => item.decision)
)}
    </section>

    <footer>
      <strong>BriefReady.</strong>
      <p>
       Generated by BriefReady — Evidence-backed project analysis.
       Review outstanding decisions with the client before development.
     </p>
    </footer>

    <script>
      window.onload = () => window.print();
    </script>

  </body>
  </html>`);

  popup.document.close();
};

  const syncDecisionsToBrief = (answers, resolved) => {
    setBrief((previousBrief) => {
      try {
        const currentBrief = JSON.parse(previousBrief || "{}");

        const clientDecisions = missing.map((item, index) => ({
          decision: item.requirement,
          answer: answers[index] || "",
          status: resolved[index] ? "Resolved" : "Pending",
        }));

        return JSON.stringify(
          {
            ...currentBrief,
            client_decisions: clientDecisions,
            resolved_decisions: clientDecisions.filter(
              (item) => item.status === "Resolved"
            ),
            outstanding_decisions: clientDecisions
              .filter((item) => item.status === "Pending")
              .map((item) => item.decision),
          },
          null,
          2
        );
      } catch {
        return previousBrief;
      }
    });
  };

  const handleDecisionAnswer = (index, value) => {
    const updatedAnswers = {
      ...decisionAnswers,
      [index]: value,
    };

    setDecisionAnswers(updatedAnswers);
    syncDecisionsToBrief(updatedAnswers, decisionResolved);
  };

  const handleDecisionResolve = (index) => {
    if (!decisionAnswers[index]?.trim()) return;

    const updatedResolved = {
      ...decisionResolved,
      [index]: true,
    };

    setDecisionResolved(updatedResolved);
    syncDecisionsToBrief(decisionAnswers, updatedResolved);
  };

  const handleDecisionReopen = (index) => {
    const updatedResolved = {
      ...decisionResolved,
      [index]: false,
    };

    setDecisionResolved(updatedResolved);
    syncDecisionsToBrief(decisionAnswers, updatedResolved);
  };

  const RequirementCard = ({ item, type }) => (
    <article className={`requirement-card requirement-${type.toLowerCase()}`}>
      <div className="requirement-top">
        <div className="requirement-name">
          <span className="requirement-indicator" />
          <strong>{item.requirement}</strong>
        </div>

        <span className={`status-pill ${type.toLowerCase()}`}>
          {type}
        </span>
      </div>

      <div className="evidence">
        <span className="evidence-label">
          ORIGINAL CLIENT EVIDENCE
        </span>
        <p>"{item.evidence || "No exact evidence provided."}"</p>
      </div>
    </article>
  );

 

  return (
    <div className={`app ${result ? "workspace-app" : "landing-app"}`}>

      {!result ? (
        <>
          <nav className="landing-navbar">
            <a className="brand" href="#top">
              <span className="brand-symbol">B</span>
              <span>BriefReady<span className="brand-dot">.</span></span>
            </a>

            <span className="landing-nav-caption">
              Intelligent requirement management
            </span>

            <span className="nav-workspace-pill">
              <span className="nav-status-dot" />
              AI workspace
            </span>
          </nav>

          <main className="landing-main" id="top">
            <section className="hero">
              <div className="hero-glow" />

              <div className="eyebrow">
                <span className="eyebrow-dot" />
                AI-POWERED REQUIREMENT INTELLIGENCE
              </div>

              <h1>
                Every great project
                <br />
                begins with <span>clarity.</span>
              </h1>

              <p className="hero-description">
                Turn informal client conversations into structured,
                evidence-backed project briefs. Identify missing
                decisions before development begins.
              </p>

              <div className="hero-points">
                <span>✦ Evidence-backed analysis</span>
                <span>✓ Requirement validation</span>
                <span>↗ Scope clarity</span>
              </div>
            </section>

            <section className="input-card">
              <div className="input-heading">
                <div>
                  <span className="card-eyebrow">START YOUR ANALYSIS</span>
                  <h2>What does your client want to build?</h2>
                  <p>
                    Paste the original request. BriefReady will identify
                    what is clear and what still needs attention.
                  </p>
                </div>

                <div className="input-icon">✦</div>
              </div>

              <div className="textarea-wrapper">
                <textarea
                  className="request-input"
                  value={request}
                  onChange={(event) => setRequest(event.target.value)}
                  placeholder="Example: Build an e-commerce website with user registration, online payments and product management..."
                  maxLength={10000}
                />

                <div className="textarea-bottom">
                  <span>✎ Original client request</span>
                  <span>{request.length.toLocaleString()} / 10,000</span>
                </div>
              </div>

              <div className="input-footer">
                <div className="input-helper">
                  <span className="helper-icon">i</span>
                  Minimum 10 characters required
                </div>

                <button
                  className="primary-button analyze-button"
                  onClick={analyzeRequest}
                  disabled={loading || !request.trim()}
                >
                  {loading ? (
                    <>
                      <span className="loading-spinner" />
                      Analysing request...
                    </>
                  ) : (
                    <>Analyse my request <span>→</span></>
                  )}
                </button>
              </div>

              {error && (
                <div className="error-message">
                  <span>!</span> {error}
                </div>
              )}
            </section>
{history.length > 0 && (
  <section className="recent-projects">
    <div className="recent-projects-heading">
      <div>
        <span className="card-eyebrow">YOUR WORKSPACE</span>
        <h2>Recent projects</h2>
        <p>Continue working on a previously analysed project.</p>
      </div>
      <span className="recent-count">
        {history.length} saved
      </span>
    </div>

    <div className="recent-projects-list">
      {history.slice(0, 5).map((item) => (
        <article className="recent-project-item" key={item.id}>
          <div className="recent-project-info">
            <strong>{item.title || "Project analysis"}</strong>
            <p>
              {(item.request || "").slice(0, 120)}
              {(item.request || "").length > 120 ? "..." : ""}
            </p>
            <small>
              {new Date(item.savedAt).toLocaleString()}
            </small>
          </div>

          <button
            type="button"
            className="recent-open-button"
            onClick={() => loadHistoryItem(item)}
          >
            Open →
          </button>
        </article>
      ))}
    </div>
  </section>
)}

            <section className="landing-features">
              <div className="landing-feature">
                <span className="feature-symbol purple">01</span>
                <div>
                  <strong>Understand</strong>
                  <p>Extract requirements from informal requests.</p>
                </div>
              </div>

              <div className="landing-feature">
                <span className="feature-symbol green">02</span>
                <div>
                  <strong>Validate</strong>
                  <p>Check evidence before confirming requirements.</p>
                </div>
              </div>

              <div className="landing-feature">
                <span className="feature-symbol orange">03</span>
                <div>
                  <strong>Clarify</strong>
                  <p>Identify decisions that still need client input.</p>
                </div>
              </div>
            </section>

            <section className="landing-trust">
              <span className="trust-mark">✓</span>
              <p>
                Every confirmed requirement is checked against the
                original client request.
              </p>
            </section>
          </main>

          <footer className="landing-footer">
            <strong>BriefReady<span>.</span></strong>
            <span>Clarity before development.</span>
            <span>Built for better project decisions.</span>
          </footer>
        </>
      ) : (
        <div className="workspace-layout">

          <aside className="sidebar">
            <a className="sidebar-brand" href="#overview">
              <span className="brand-symbol">B</span>
              <span>BriefReady<span className="brand-dot">.</span></span>
            </a>

            <div className="sidebar-section-label">WORKSPACE</div>

            <nav className="sidebar-navigation">
              <SidebarLink
                href="#overview"
                icon="▦"
                label="Overview"
                active
              />
              <SidebarLink
                href="#decision-center"
                icon="◎"
                label="Decision Center"
              />
              <SidebarLink
                href="#requirements"
                icon="☷"
                label="Requirements"
              />
              <SidebarLink
                href="#questions"
                icon="?"
                label="Clarification questions"
              />
              <SidebarLink
                href="#contradictions"
                icon="⚠"
                label="Contradictions"
              />
              <SidebarLink
                href="#project-brief"
                icon="▤"
                label="Project brief"
              />
              <SidebarLink
                href="#project-history"
                icon="◷"
                label="Project history"
              />
            </nav>

            <div className="sidebar-bottom">
              <div className="sidebar-help">
                <span className="sidebar-help-icon">✦</span>
                <div>
                  <strong>Stay clear.</strong>
                  <p>Resolve unknowns before development.</p>
                </div>
              </div>

              <button
                className="sidebar-new-button"
                onClick={resetAnalysis}
              >
                <span>＋</span> New analysis
              </button>
            </div>
          </aside>

          <div className="workspace-main">
            <header className="workspace-topbar">
              <div className="breadcrumb">
                <span>Workspace</span>
                <span className="breadcrumb-separator">/</span>
                <strong>Project analysis</strong>
              </div>

              <div className="topbar-right">
                <span className="workspace-status">
                  <span className="nav-status-dot" />
                  Analysis complete
                </span>
                <div className="topbar-avatar">B</div>
              </div>
            </header>

<div className="sticky-request-bar">
  <div className="sticky-request-label">
    <span className="sticky-request-icon">✦</span>
    <strong>Original request</strong>
  </div>

  <p title={request}>
    {request.length > 150
      ? `${request.slice(0, 150)}...`
      : request}
  </p>

  <button
    type="button"
    onClick={() => {
      document.getElementById("original-request")?.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    }}
  >
    View full ↓
  </button>
</div>

<main className="workspace-content" id="overview">

              <section className="workspace-welcome">
                <div>
                  <span className="section-kicker">PROJECT WORKSPACE</span>
                  <h1>Your project, <span>clarified.</span></h1>
                  <p>
                    Review what the client has specified and what
                    still needs a decision.
                  </p>
                </div>

                <button
                  className="secondary-button"
                  onClick={resetAnalysis}
                >
                  ＋ New analysis
                </button>
              </section>
              <section className="original-request-card" id="original-request">
                <div className="original-request-heading">
                  <div>
                    <span className="section-kicker">SOURCE INPUT</span>
                     <h2>Original client request</h2>
                     <p>The exact request submitted for this analysis.</p>
                  </div>
                    <span className="original-request-badge">Original input</span>
                  </div>
                    <div className="original-request-content">
                         {request}
                    </div>
                </section>

              <section className="project-overview-card">
                <div className="overview-card-heading">
                  <div className="project-avatar">P</div>
                  <div>
                    <span className="overview-label">CURRENT PROJECT</span>
                    <h2>{result.project_type || "Project analysis"}</h2>
                  </div>
                  <span className="analysis-complete-pill">
                    <span /> Analysed
                  </span>
                </div>

                <div className="overview-meta-grid">
                  <div>
                    <span>PROJECT TYPE</span>
                    <strong>{result.project_type || "Unknown"}</strong>
                  </div>
                  <div>
                    <span>EXTRACTION SOURCE</span>
                    <strong>
                      {result.extraction_source === "llm"
                        ? "AI extraction"
                        : result.extraction_source === "rule_based_fallback"
                          ? "Rule-based fallback"
                          : "Unknown"}
                    </strong>
                  </div>
                  <div>
                    <span>REQUIREMENTS FOUND</span>
                    <strong>{requirements.length}</strong>
                  </div>
                </div>
              </section>

              <section className="workspace-section history-section" id="project-history">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">SAVED WORK</span>
                    <h2>Project history</h2>
                    <p>Reopen recent analyses saved in this browser.</p>
                  </div>
                  <span className="section-total">{history.length} saved</span>
                </div>
                {history.length === 0 ? (
                  <p className="empty-state">Your completed analyses will appear here.</p>
                ) : (
                  <div className="history-list">
                    {history.map((item) => (
                      <article className="history-item" key={item.id}>
                        <div>
                          <strong>{item.title || "Project analysis"}</strong>
                          <p>{(item.request || "").slice(0, 120)}{(item.request || "").length > 120 ? "…" : ""}</p>
                          <small>{new Date(item.savedAt).toLocaleString()}</small>
                        </div>
                        <div className="history-actions">
                          <button className="secondary-button" onClick={() => loadHistoryItem(item)}>Open</button>
                          <button className="history-delete" onClick={() => deleteHistoryItem(item.id)} aria-label="Delete saved analysis">Delete</button>
                        </div>
                      </article>
                    ))}
                  </div>
                )}
              </section>

              <section className="workspace-section" id="summary">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">AT A GLANCE</span>
                    <h2>Requirement overview</h2>
                  </div>
                  <span className="section-subtitle">
                    Based on the original client request
                  </span>
                </div>

                <div className="summary-grid">
                  <div className="summary-card confirmed-card">
                    <div className="summary-card-top">
                      <span className="summary-icon">✓</span>
                      <span className="summary-label">01</span>
                    </div>
                    <h2>{confirmed.length}</h2>
                    <p>Confirmed</p>
                    <small>Explicitly requested</small>
                  </div>

                  <div className="summary-card unclear-card">
                    <div className="summary-card-top">
                      <span className="summary-icon">?</span>
                      <span className="summary-label">02</span>
                    </div>
                    <h2>{unclear.length}</h2>
                    <p>Unclear</p>
                    <small>Needs clarification</small>
                  </div>

                  <div className="summary-card missing-card">
                    <div className="summary-card-top">
                      <span className="summary-icon">!</span>
                      <span className="summary-label">03</span>
                    </div>
                    <h2>{missing.length}</h2>
                    <p>Missing</p>
                    <small>Decisions not specified</small>
                  </div>

                  <div className="summary-card excluded-card">
                    <div className="summary-card-top">
                      <span className="summary-icon">−</span>
                      <span className="summary-label">04</span>
                    </div>
                    <h2>{excluded.length}</h2>
                    <p>Excluded</p>
                    <small>Explicitly not requested</small>
                  </div>
                </div>
              </section>

              <section className="decision-workspace-section" id="decision-center">
                <div className="section-title-row decision-section-heading">
                  <div>
                    <span className="section-kicker">YOUR NEXT STEP</span>
                    <h2>Resolve the unknowns.</h2>
                    <p>
                      Capture client decisions before the project
                      moves into development.
                    </p>
                  </div>
                  <span className="decision-heading-symbol">✦</span>
                </div>

                <DecisionCenter
                  missing={missing}
                  answers={decisionAnswers}
                  resolved={decisionResolved}
                  onAnswerChange={handleDecisionAnswer}
                  onResolve={handleDecisionResolve}
                  onReopen={handleDecisionReopen}
                />
              </section>

              <section className="workspace-section scope-tracker-section" id="scope-tracker">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">CLIENT-DEFINED UPDATES</span>
                    <h2>Scope decision tracker</h2>
                    <p>Client answers captured after the initial analysis. These are recorded decisions, not automatically inferred scope changes.</p>
                  </div>
                  <span className="section-total">{getScopeUpdates().length} updates</span>
                </div>
                {getScopeUpdates().length === 0 ? (
                  <p className="empty-state">No client decisions have been recorded yet. Add an answer in Decision Center to track it here.</p>
                ) : (
                  <div className="scope-update-list">
                    {getScopeUpdates().map((item, index) => (
                      <article className="scope-update-item" key={`${item.decision}-${index}`}>
                        <span className="scope-update-mark">↗</span>
                        <div><strong>{item.decision}</strong><p>{item.answer}</p><small>{item.status || "Recorded"} · Client-provided answer</small></div>
                      </article>
                    ))}
                  </div>
                )}
              </section>

              <section className="workspace-section results-section" id="requirements">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">REQUIREMENT BREAKDOWN</span>
                    <h2>What did we understand?</h2>
                    <p>
                      Each requirement is shown with evidence from
                      the original client request.
                    </p>
                  </div>
                </div>

                <div className="section-heading">
                  <div>
                    <span className="section-number confirmed-number">01</span>
                    <h3>Confirmed requirements</h3>
                  </div>
                  <span className="section-count">
                    {confirmed.length} {confirmed.length === 1 ? "item" : "items"}
                  </span>
                </div>

                {confirmed.length === 0 ? (
                  <p className="empty-state">No confirmed requirements found.</p>
                ) : (
                  confirmed.map((item, index) => (
                    <RequirementCard
                      key={index}
                      item={item}
                      type="Confirmed"
                    />
                  ))
                )}

                <div className="section-heading">
                  <div>
                    <span className="section-number unclear-number">02</span>
                    <h3>Unclear requirements</h3>
                  </div>
                  <span className="section-count">
                    {unclear.length} {unclear.length === 1 ? "item" : "items"}
                  </span>
                </div>

                {unclear.length === 0 ? (
                  <p className="empty-state">No unclear requirements found.</p>
                ) : (
                  unclear.map((item, index) => (
                    <RequirementCard
                      key={index}
                      item={item}
                      type="Unclear"
                    />
                  ))
                )}

                <div className="section-heading">
                  <div>
                    <span className="section-number excluded-number">03</span>
                    <h3>Explicit exclusions</h3>
                  </div>
                  <span className="section-count">
                    {excluded.length} {excluded.length === 1 ? "item" : "items"}
                  </span>
                </div>

                {excluded.length === 0 ? (
                  <p className="empty-state">No explicit exclusions found.</p>
                ) : (
                  excluded.map((item, index) => (
                    <RequirementCard
                      key={index}
                      item={item}
                      type="Excluded"
                    />
                  ))
                )}
              </section>

              <section className="workspace-section" id="questions">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">CLIENT FOLLOW-UP</span>
                    <h2>Clarification questions</h2>
                    <p>Questions that can help close outstanding decisions.</p>
                  </div>
                  <div className="question-actions">
                    <span className="section-total">{questions.length} questions</span>
                    <button className="secondary-button" onClick={copyQuestions} disabled={questions.length === 0}>Copy questions</button>
                  </div>
                </div>

                {questions.length === 0 ? (
                  <p className="empty-state">
                    No clarification questions generated.
                  </p>
                ) : (
                  questions.map((item, index) => (
                    <article className="question-card" key={index}>
                      <span className="question-number">
                        Q{String(index + 1).padStart(2, "0")}
                      </span>

                      <div className="question-content">
                        <strong>{item.question}</strong>
                        <p>{item.reason}</p>
                      </div>

                      <span
                        className={`priority-pill ${(item.priority || "low").toLowerCase()}`}
                      >
                        {item.priority || "Low"} priority
                      </span>
                    </article>
                  ))
                )}
              </section>

              <section className="workspace-section" id="contradictions">
                <div className="section-title-row">
                  <div>
                    <span className="section-kicker">VALIDATION</span>
                    <h2>Potential contradictions</h2>
                    <p>Statements that may need a closer look.</p>
                  </div>
                  <span className="section-total">
                    {contradictions.length} found
                  </span>
                </div>

                {contradictions.length === 0 ? (
                  <div className="no-contradictions">
                    <span>✓</span>
                    <div>
                      <strong>No potential contradictions detected.</strong>
                      <p>
                        No conflicting statements were identified in this request.
                      </p>
                    </div>
                  </div>
                ) : (
                  contradictions.map((item, index) => (
                    <article className="contradiction-card" key={index}>
                      <span className="contradiction-icon">!</span>
                      <p>{item.message}</p>
                    </article>
                  ))
                )}
              </section>

              <section className="workspace-section brief-section" id="project-brief">
                <div className="brief-heading">
                  <div>
                    <span className="section-kicker">YOUR PROJECT DOCUMENT</span>
                    <h2>Editable project brief</h2>
                    <p>
                      Review and edit the generated brief before sharing.
                    </p>
                  </div>

                  <div className="brief-actions">
                    <button
                      className="secondary-button"
                      onClick={saveBriefChanges}
                      disabled={!brief}
                    >
                      ✓ Save changes
                    </button>
                    <button
                      className="secondary-button"
                      onClick={downloadBriefPDF}
                      disabled={!brief}
                    >
                      ↓ Download PDF
                    </button>
                    <button
                      className="primary-button"
                      onClick={copyBrief}
                      disabled={!brief}
                    >
                      ▣ Copy brief
                    </button>
                  </div>
                </div>

                <textarea
                  className="brief-editor"
                  value={brief}
                  onChange={(event) => {
                    setBrief(event.target.value);
                    setCopyMessage("");
                  }}
                  spellCheck={false}
                />

                {copyMessage && (
                  <p className="copy-message">✓ {copyMessage}</p>
                )}
                {saveNotice && <p className="copy-message">{saveNotice}</p>}
              </section>

              <footer className="workspace-footer">
                <strong>BriefReady<span>.</span></strong>
                <span>Clarity before development.</span>
                <button onClick={resetAnalysis}>Start another project</button>
              </footer>

            </main>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;
