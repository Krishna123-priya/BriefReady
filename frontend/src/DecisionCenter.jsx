
import "./DecisionCenter.css";

function DecisionCenter({
  missing = [],
  answers = {},
  resolved = {},
  onAnswerChange,
  onResolve,
  onReopen,
}) {
  const pendingCount = missing.filter(
    (_, index) => !resolved[index]
  ).length;

  const resolvedCount = missing.length - pendingCount;

  if (missing.length === 0) {
    return (
      <section className="decision-center">
        <div className="decision-success">
          <span>✓</span>
          <h2>No outstanding decisions!</h2>
          <p>There are no missing decisions to resolve.</p>
        </div>
      </section>
    );
  }

  return (
    <section className="decision-center">
      <div className="decision-center-header">
        <div>
          <span className="decision-eyebrow">
            PROJECT DECISION WORKSPACE
          </span>
          <h2>Decision Center</h2>
          <p>
            Resolve outstanding decisions before development begins.
          </p>
        </div>

        <div className="pending-counter">
          <strong>{pendingCount}</strong>
          <span>Pending</span>
        </div>
      </div>

      <div className="decision-progress">
        <div className="decision-progress-track">
          <div
            className="decision-progress-fill"
            style={{
              width: `${(resolvedCount / missing.length) * 100}%`,
            }}
          />
        </div>

        <span>
          {resolvedCount} of {missing.length} decisions resolved
        </span>
      </div>

      <div className="decision-list">
        {missing.map((item, index) => (
          <div
            className={`interactive-decision ${
              resolved[index] ? "is-resolved" : ""
            }`}
            key={`${item.requirement}-${index}`}
          >
            <div className="interactive-decision-top">
              <div className="decision-title">
                <span className="decision-index">
                  {String(index + 1).padStart(2, "0")}
                </span>

                <div>
                  <h3>{item.requirement}</h3>
                  <p>{item.reason}</p>
                </div>
              </div>

              <span
                className={`decision-status ${
                  resolved[index] ? "resolved" : "pending"
                }`}
              >
                {resolved[index] ? "Resolved" : "Pending"}
              </span>
            </div>

            {resolved[index] ? (
              <div className="saved-answer">
                <div>
                  <span>CLIENT ANSWER</span>
                  <p>{answers[index]}</p>
                </div>

                <button
                  className="reopen-button"
                  onClick={() => onReopen(index)}
                >
                  Edit answer
                </button>
              </div>
            ) : (
              <div className="decision-answer-area">
                <textarea
                  value={answers[index] || ""}
                  onChange={(event) =>
                    onAnswerChange(index, event.target.value)
                  }
                  placeholder="Enter the client's answer..."
                  rows={2}
                />

                <button
                  className="resolve-button"
                  disabled={!answers[index]?.trim()}
                  onClick={() => onResolve(index)}
                >
                  Mark as resolved →
                </button>
              </div>
            )}
          </div>
        ))}
      </div>

      {pendingCount === 0 && (
        <div className="decision-success">
          <span>✓</span>
          <h2>All decisions resolved!</h2>
          <p>All outstanding decisions have client answers.</p>
        </div>
      )}
    </section>
  );
}

export default DecisionCenter;
