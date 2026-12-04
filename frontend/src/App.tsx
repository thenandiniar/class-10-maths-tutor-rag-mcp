import { useEffect, useState } from "react";
import type { ChangeEvent } from "react";
import "./App.css";

type LearnerType = "quick" | "confused";

type VerificationCheck = {
  from_step: number;
  to_step: number;
  previous: string;
  current: string;
  status: "correct" | "incorrect" | "unverified";
};

type TutorResponse = {
  message: string;
  question: string | null;
  steps: string[];
  unclear_content: string[];
  verification: {
    status: string;
    first_incorrect_step: number | null;
    incorrect_expression?: string;
    checks: VerificationCheck[];
  };
  tutoring: {
    learner_type: string;
    message: string;
    hint: string;
    incorrect_step?: number;
    incorrect_expression?: string;
  };
  status: string;
};

const backgroundTiles = [
  { title: "Algebra Made Easy", visual: "x + 5 = 12", style: "tile-blue" },
  { title: "Geometry Basics", visual: "△", style: "tile-dark" },
  { title: "Linear Equations", visual: "2x + 3 = 9", style: "tile-cyan" },
  { title: "NCERT Maths", visual: "Class 10", style: "tile-navy" },
  { title: "Step-by-Step Solutions", visual: "x = 4", style: "tile-purple" },
  { title: "Quadratic Equations", visual: "ax² + bx + c", style: "tile-blue" },
  { title: "Trigonometry", visual: "sin θ", style: "tile-dark" },
  { title: "Learn Mathematics", visual: "π = 3.14", style: "tile-cyan" },
  { title: "Understand Functions", visual: "f(x)", style: "tile-navy" },
  { title: "Practice Every Day", visual: "∑ x", style: "tile-purple" },
  { title: "Algebra Practice", visual: "(a + b)²", style: "tile-dark" },
  { title: "Maths Concepts", visual: "√ 144", style: "tile-blue" },
  { title: "Master Equations", visual: "y = mx + c", style: "tile-cyan" },
  { title: "Geometry", visual: "a² + b² = c²", style: "tile-navy" },
  { title: "Build Confidence", visual: "x → ∞", style: "tile-purple" },
  { title: "Maths Made Clear", visual: "∫ f(x)", style: "tile-dark" },
];

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [preview, setPreview] = useState<string | null>(null);
  const [learnerType, setLearnerType] = useState<LearnerType>("quick");
  const [result, setResult] = useState<TutorResponse | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!file) {
      setPreview(null);
      return;
    }

    const objectUrl = URL.createObjectURL(file);
    setPreview(objectUrl);

    return () => URL.revokeObjectURL(objectUrl);
  }, [file]);

  const handleFileChange = (event: ChangeEvent<HTMLInputElement>) => {
    const selectedFile = event.target.files?.[0];

    if (!selectedFile) return;

    if (!selectedFile.type.startsWith("image/")) {
      setError("Please select an image file.");
      event.target.value = "";
      return;
    }

    if (selectedFile.size > 10 * 1024 * 1024) {
      setError("Image size must be less than 10 MB.");
      event.target.value = "";
      return;
    }

    setFile(selectedFile);
    setResult(null);
    setError("");
  };

  const removeFile = () => {
    setFile(null);
    setResult(null);
    setError("");

    const input = document.getElementById("math-image") as HTMLInputElement;
    if (input) input.value = "";
  };

  const analyseSolution = async () => {
    if (!file) {
      setError("Please upload a photo of your handwritten maths solution first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("learner_type", learnerType);

try {
const response = await fetch(`${API_BASE_URL}/tutor`, {
        method: "POST",
        body: formData,
      });

      let data: any;
      const contentType = response.headers.get("content-type");
      if (contentType && contentType.includes("application/json")) {
        data = await response.json();
      } else {
        data = {};
      }

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to analyse the image. Please try again."
        );
      }

      setResult(data as TutorResponse);

      setTimeout(() => {
        document.getElementById("analysis-results")?.scrollIntoView({
          behavior: "smooth",
          block: "start",
        });
      }, 100);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Could not connect to the MathMitra backend. Make sure the backend is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const scrollTo = (sectionId: string) => {
    document.getElementById(sectionId)?.scrollIntoView({
      behavior: "smooth",
    });
  };

  const getStepStatus = (stepNumber: number) => {
    if (!result) return "pending";

    const check = result.verification.checks.find(
      (item) => item.to_step === stepNumber
    );

    if (!check) return "pending";
    return check.status;
  };

  return (
    <div className="app">
      <div className="background-mosaic" aria-hidden="true">
        {backgroundTiles.map((tile, index) => (
          <div
            className={`mosaic-tile ${tile.style}`}
            key={`${tile.title}-${index}`}
          >
            <span className="mosaic-title">{tile.title}</span>
            <span className="mosaic-visual">{tile.visual}</span>
          </div>
        ))}
      </div>

      <div className="background-overlay" aria-hidden="true" />

      <header className="navbar">
        <a className="brand" href="#home" aria-label="MathMitra home">
          <span className="brand-icon">M</span>
          <span>MathMitra</span>
        </a>

        <nav className="nav-links">
          <button onClick={() => scrollTo("how-it-works")}>How It Works</button>
          <button onClick={() => scrollTo("features")}>Features</button>
          <button onClick={() => scrollTo("about")}>About</button>
        </nav>

        <button className="nav-cta" onClick={() => scrollTo("workspace")}>
          Start Learning <span>→</span>
        </button>
      </header>

      <main id="home">
        <section className="hero">
          <div className="hero-badge">
            <span className="badge-dot" />
            YOUR PERSONAL AI MATHS TUTOR
          </div>

          <h1>
            Your Maths Journey,
            <span>One Step at a Time.</span>
          </h1>

          <p className="hero-description">
            Upload your handwritten maths solution. Find mistakes,
            <br className="desktop-break" />
            understand concepts and learn through personalized AI guidance.
          </p>

          <div className="hero-actions">
            <button
              className="primary-button"
              onClick={() => scrollTo("workspace")}
            >
              Start Learning <span>→</span>
            </button>

            <button
              className="secondary-button"
              onClick={() => scrollTo("how-it-works")}
            >
              <span className="play-icon">▶</span>
              Explore How It Works
            </button>
          </div>
        </section>

        <section className="workspace" id="workspace">
          <div className="workspace-column upload-column">
            <div className="step-label">STEP 1</div>
            <h2>Upload Your Solution</h2>
            <p className="workspace-description">
              Share a clear photo of your
              <br />
              handwritten maths work.
            </p>

            <label className={`upload-area ${preview ? "has-preview" : ""}`}>
              <input
                id="math-image"
                type="file"
                accept="image/png,image/jpeg,image/jpg"
                onChange={handleFileChange}
              />

              {preview ? (
                <img src={preview} alt="Preview of uploaded maths solution" />
              ) : (
                <>
                  <span className="upload-symbol">⇧</span>
                  <strong>Drag & drop your image here</strong>
                  <span>or click to browse</span>
                  <small>PNG, JPG or JPEG · Max 10 MB</small>
                </>
              )}
            </label>

            {file && (
              <div className="selected-file">
                <span>✓ {file.name}</span>
                <button type="button" onClick={removeFile}>
                  Remove
                </button>
              </div>
            )}
          </div>

          <div className="workspace-column learner-column">
            <div className="step-label">STEP 2</div>
            <h2>Choose Your Learning Style</h2>

            <div className="learner-options">
              <button
                className={`learner-card ${learnerType === "quick" ? "selected" : ""}`}
                onClick={() => setLearnerType("quick")}
                type="button"
              >
                <span className="learner-symbol">ϟ</span>
                <span className="learner-radio">
                  {learnerType === "quick" ? "●" : ""}
                </span>
                <strong>Quick Learner</strong>
                <small>
                  Short hints,
                  <br />
                  direct feedback.
                </small>
              </button>

              <button
                className={`learner-card ${learnerType === "confused" ? "selected" : ""}`}
                onClick={() => setLearnerType("confused")}
                type="button"
              >
                <span className="learner-symbol">☼</span>
                <span className="learner-radio">
                  {learnerType === "confused" ? "●" : ""}
                </span>
                <strong>Need More Help</strong>
                <small>
                  Detailed explanations
                  <br />
                  and step-by-step guidance.
                </small>
              </button>
            </div>
          </div>

          <div className="workspace-column analyse-column">
            <div className="analyse-content">
              <button
                className="analyse-button"
                onClick={analyseSolution}
                disabled={loading}
              >
                {loading ? (
                  <>
                    <span className="loading-spinner" />
                    Analysing Your Solution...
                  </>
                ) : (
                  <>
                    <span>✦</span> Analyse My Solution <span>→</span>
                  </>
                )}
              </button>

              <div className="trust-points">
                <span>🛡 Secure & Private</span>
                <span>ϟ Instant Feedback</span>
                <span>✦ Powered by AI</span>
              </div>
            </div>
          </div>

          {error && <div className="error-message">{error}</div>}
        </section>

        {result && (
          <section className="results-section" id="analysis-results">
            <div className="section-eyebrow">YOUR AI ANALYSIS</div>
            <h2 className="section-title">Let's understand your solution.</h2>

            <div className="question-card">
              <span className="result-label">QUESTION DETECTED</span>
              <h3>{result.question || "Question could not be identified."}</h3>
            </div>

            <div className="result-grid">
              <div className="result-card">
                <h3>Your Mathematical Steps</h3>
                {result.steps.map((step, index) => {
                  const stepStatus = getStepStatus(index + 1);
                  const isIncorrect =
                    result.verification.first_incorrect_step === index + 1;

                  return (
                    <div
                      className={`solution-step ${isIncorrect ? "incorrect" : ""}`}
                      key={`${step}-${index}`}
                    >
                      <span>Step {index + 1}</span>
                      <strong>{step}</strong>
                      <span className={`step-status ${stepStatus}`}>
                        {stepStatus === "correct"
                          ? "✓ Correct"
                          : stepStatus === "incorrect"
                            ? "✕ Check this"
                            : stepStatus === "unverified"
                              ? "Needs review"
                              : "—"}
                      </span>
                    </div>
                  );
                })}
              </div>

              <div className="result-card tutor-card">
                <div className="section-eyebrow">PERSONALIZED FEEDBACK</div>
                <h3>{result.tutoring.message}</h3>
                <p>{result.tutoring.hint}</p>

                <div className="verification-status">
                  Verification: {result.verification.status.replace(/_/g, " ")}
                </div>

                {result.unclear_content?.length > 0 && (
                  <div className="unclear-content">
                    <strong>Unclear content:</strong>
                    <ul>
                      {result.unclear_content.map((item, index) => (
                        <li key={index}>{item}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            </div>

            <button className="try-again-button" onClick={removeFile}>
              Try Another Solution ↗
            </button>
          </section>
        )}

        <section className="how-section" id="how-it-works">
          <div className="section-eyebrow">HOW IT WORKS</div>
          <h2 className="section-title">Learn Smarter, Not Harder</h2>

          <div className="process-flow">
            <div className="process-card">
              <span>▧</span>
              <strong>1. Upload<br />Your Work</strong>
            </div>
            <span className="process-arrow">→</span>
            <div className="process-card">
              <span>✳</span>
              <strong>2. Get AI<br />Analysis</strong>
            </div>
            <span className="process-arrow">→</span>
            <div className="process-card">
              <span>☼</span>
              <strong>3. Understand<br />& Improve</strong>
            </div>
          </div>
        </section>

        <section className="features-section" id="features">
          <div className="section-eyebrow">BUILT FOR BETTER LEARNING</div>
          <h2 className="section-title">More than just the final answer.</h2>

          <div className="feature-grid">
            <article className="feature-card">
              <span>⌕</span>
              <h3>Handwriting Recognition</h3>
              <p>Turn a photo of your handwritten maths work into readable steps.</p>
            </article>

            <article className="feature-card">
              <span>✓</span>
              <h3>Step Verification</h3>
              <p>Identify the first incorrect mathematical transition.</p>
            </article>

            <article className="feature-card">
              <span>✦</span>
              <h3>Adaptive Guidance</h3>
              <p>Get short hints or more detailed guidance based on your learning style.</p>
            </article>
          </div>
        </section>

        <section className="about-section" id="about">
          <div className="section-eyebrow">ABOUT MATHMITRA</div>
          <h2>Understand the process.<br /><span>Own the solution.</span></h2>
          <p>
            MathMitra is an AI-powered maths tutor designed to help students
            understand their mistakes instead of simply showing them the answer.
          </p>
        </section>
      </main>

      <footer className="footer">
        <div className="footer-brand">
          <span className="brand-icon">M</span>
          <strong>MathMitra</strong>
        </div>
        <span>Learn one step at a time.</span>
      </footer>
    </div>
  );
}

export default App;