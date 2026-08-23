import React from "react";
import { BrowserRouter as Router, Route, Switch } from "react-router-dom";
import "./index.css";

type Task = {
  id: string;
  description: string;
  criticality: number;
  urgency: number;
  corridor: string;
  status: string;
};

type PlanningData = {
  defects: Task[];
  overdue_tasks: Task[];
  corridors: { id: string; available_from: string; available_until: string }[];
};

type NetworkCondition = {
  corridor: string;
  observed_at: string;
  temperature_c: number | null;
  wind_kmh: number | null;
  precipitation_mm: number | null;
  summary: string;
  source: string;
};

type Schedule = {
  task_id: string;
  start_time: string;
  end_time: string;
  corridor: string;
};

const API_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

const HomePage: React.FC = () => {
  const [data, setData] = React.useState<PlanningData | null>(null);
  const [schedule, setSchedule] = React.useState<Schedule[]>([]);
  const [conditions, setConditions] = React.useState<NetworkCondition[]>([]);
  const [conditionsRefreshedAt, setConditionsRefreshedAt] = React.useState("");
  const [loading, setLoading] = React.useState(true);
  const [error, setError] = React.useState("");
  const [submitted, setSubmitted] = React.useState("");
  const [form, setForm] = React.useState({
    name: "",
    email: "",
    corridor: "North Line",
    description: "",
    urgency: 3,
  });
  const [feedback, setFeedback] = React.useState({
    name: "",
    email: "",
    message: "",
  });

  const loadPlanning = async () => {
    setLoading(true);
    setError("");
    try {
      const [dataResponse, scheduleResponse] = await Promise.all([
        fetch(`${API_URL}/maintenance-data`),
        fetch(`${API_URL}/optimize-blocks`, { method: "POST" }),
      ]);
      if (!dataResponse.ok || !scheduleResponse.ok)
        throw new Error("The planning service is unavailable.");
      setData(await dataResponse.json());
      setSchedule((await scheduleResponse.json()).optimized_schedule);
      await loadConditions();
    } catch (requestError) {
      setError(
        requestError instanceof Error
          ? requestError.message
          : "Unable to load planning data.",
      );
    } finally {
      setLoading(false);
    }
  };

  const loadConditions = async () => {
    try {
      const response = await fetch(`${API_URL}/network-conditions`);
      if (!response.ok) return;
      const result = await response.json();
      setConditions(result.conditions);
      setConditionsRefreshedAt(result.refreshed_at);
    } catch {
      // Planning remains usable when the public weather service is unavailable.
    }
  };

  React.useEffect(() => {
    loadPlanning();
    const refreshTimer = window.setInterval(loadConditions, 15 * 60 * 1000);
    return () => window.clearInterval(refreshTimer);
  }, []);

  const tasks = data ? [...data.defects, ...data.overdue_tasks] : [];
  const submitReport = async (event: React.FormEvent) => {
    event.preventDefault();
    const response = await fetch(`${API_URL}/submissions`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    if (response.ok) {
      setSubmitted("Report received.");
      setForm({ ...form, description: "" });
    } else setError("Please check the report details and try again.");
  };
  const submitFeedback = async (event: React.FormEvent) => {
    event.preventDefault();
    const response = await fetch(`${API_URL}/feedback`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(feedback),
    });
    if (response.ok) {
      setSubmitted("Feedback received.");
      setFeedback({ ...feedback, message: "" });
    } else setError("Please check the feedback details and try again.");
  };
  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="brand-mark">AB</div>
        <div>
          <span className="eyebrow">Rail operations</span>
          <strong>Automatic Block Planning</strong>
        </div>
        <button className="refresh" onClick={loadPlanning}>
          Refresh plan
        </button>
      </header>
      <main className="dashboard">
        <section className="intro">
          <div>
            <span className="eyebrow accent">Monday, 24 August 2026</span>
            <h1>Keep the network moving.</h1>
            <p>
              One clear view of defects, overdue work, and the blocks available
              to resolve them.
            </p>
          </div>
          <div className="status-pill">
            <span className="status-dot" /> Planning horizon: 24 hours
          </div>
        </section>
        {error && (
          <div className="alert">
            {error} <button onClick={loadPlanning}>Try again</button>
          </div>
        )}
        <section className="report-section">
          <div>
            <span className="eyebrow accent">Field input</span>
            <h2>Report maintenance work</h2>
            <p>
              Send a defect or overdue task to the planning queue. Your contact
              details are used only to follow up.
            </p>
          </div>
          <form className="report-form" onSubmit={submitReport}>
            <label>
              Name
              <input
                required
                value={form.name}
                onChange={(event) =>
                  setForm({ ...form, name: event.target.value })
                }
              />
            </label>
            <label>
              Email
              <input
                required
                type="email"
                value={form.email}
                onChange={(event) =>
                  setForm({ ...form, email: event.target.value })
                }
              />
            </label>
            <label>
              Corridor
              <select
                value={form.corridor}
                onChange={(event) =>
                  setForm({ ...form, corridor: event.target.value })
                }
              >
                {data?.corridors.map((corridor) => (
                  <option key={corridor.id}>{corridor.id}</option>
                ))}
              </select>
            </label>
            <label>
              Urgency
              <select
                value={form.urgency}
                onChange={(event) =>
                  setForm({ ...form, urgency: Number(event.target.value) })
                }
              >
                <option value="1">1 · Low</option>
                <option value="3">3 · Medium</option>
                <option value="5">5 · Immediate</option>
              </select>
            </label>
            <label className="wide">
              Description
              <textarea
                required
                minLength={5}
                value={form.description}
                onChange={(event) =>
                  setForm({ ...form, description: event.target.value })
                }
              />
            </label>
            <div className="form-action">
              <button className="submit" type="submit">
                Submit report
              </button>
              {submitted && <span className="success">{submitted}</span>}
            </div>
          </form>
        </section>
        <section className="feedback-section">
          <div>
            <span className="eyebrow">Product feedback</span>
            <h2>Tell us what would help.</h2>
          </div>
          <form className="feedback-form" onSubmit={submitFeedback}>
            <input
              required
              placeholder="Your name"
              value={feedback.name}
              onChange={(event) =>
                setFeedback({ ...feedback, name: event.target.value })
              }
            />
            <input
              required
              type="email"
              placeholder="Email address"
              value={feedback.email}
              onChange={(event) =>
                setFeedback({ ...feedback, email: event.target.value })
              }
            />
            <textarea
              required
              minLength={5}
              placeholder="Your feedback"
              value={feedback.message}
              onChange={(event) =>
                setFeedback({ ...feedback, message: event.target.value })
              }
            />
            <button className="submit" type="submit">
              Send feedback
            </button>
          </form>
        </section>
        <section className="metrics">
          <div className="metric">
            <span>Open work</span>
            <b>{tasks.length}</b>
            <small>across the network</small>
          </div>
          <div className="metric">
            <span>Critical items</span>
            <b>{tasks.filter((task) => task.criticality >= 4).length}</b>
            <small>priority 4 or higher</small>
          </div>
          <div className="metric">
            <span>Available corridors</span>
            <b>{data?.corridors.length || 0}</b>
            <small>ready for planning</small>
          </div>
          <div className="metric highlight">
            <span>Planned blocks</span>
            <b>{schedule.length}</b>
            <small>optimized for today</small>
          </div>
        </section>
        <section className="conditions-panel">
          <div className="panel-heading">
            <div>
              <span className="eyebrow">Global conditions</span>
              <h2>Corridor weather</h2>
            </div>
            <span className="count">
              {conditionsRefreshedAt
                ? `Updated ${new Date(conditionsRefreshedAt).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })} UTC`
                : "Updating"}
            </span>
          </div>
          <div className="conditions-grid">
            {conditions.map((condition) => (
              <div className="condition" key={condition.corridor}>
                <strong>{condition.corridor}</strong>
                <span>{condition.summary}</span>
                <div>
                  <b>
                    {condition.temperature_c === null
                      ? "--"
                      : `${condition.temperature_c}°C`}
                  </b>
                  <small>
                    {" "}
                    · wind{" "}
                    {condition.wind_kmh === null
                      ? "--"
                      : `${condition.wind_kmh} km/h`}
                  </small>
                </div>
                <small>
                  {condition.precipitation_mm === null
                    ? "No live reading"
                    : `${condition.precipitation_mm} mm precipitation`}{" "}
                  · {condition.source}
                </small>
              </div>
            ))}
          </div>
        </section>
        {loading ? (
          <div className="loading">Loading the network plan...</div>
        ) : (
          <section className="content-grid">
            <div className="panel">
              <div className="panel-heading">
                <div>
                  <span className="eyebrow">Work queue</span>
                  <h2>Maintenance priorities</h2>
                </div>
                <span className="count">{tasks.length} items</span>
              </div>
              <div className="task-list">
                {tasks.map((task) => (
                  <div className="task" key={task.id}>
                    <div className={`priority p${task.criticality}`}>
                      <b>{task.criticality}</b>
                      <span>priority</span>
                    </div>
                    <div className="task-copy">
                      <strong>{task.description}</strong>
                      <span>
                        {task.id} · {task.corridor}
                      </span>
                    </div>
                    <span className={`tag ${task.status.toLowerCase()}`}>
                      {task.status}
                    </span>
                  </div>
                ))}
              </div>
            </div>
            <div className="panel schedule-panel">
              <div className="panel-heading">
                <div>
                  <span className="eyebrow">Optimized output</span>
                  <h2>Next blocks</h2>
                </div>
                <span className="count">{schedule.length} blocks</span>
              </div>
              {schedule.map((block) => (
                <div className="schedule" key={block.task_id}>
                  <div className="time">
                    <strong>
                      {new Date(block.start_time).toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </strong>
                    <span>
                      {new Date(block.end_time).toLocaleTimeString([], {
                        hour: "2-digit",
                        minute: "2-digit",
                      })}
                    </span>
                  </div>
                  <div>
                    <strong>{block.task_id}</strong>
                    <span>{block.corridor}</span>
                  </div>
                </div>
              ))}
            </div>
          </section>
        )}
      </main>
    </div>
  );
};

const MaintenancePage: React.FC = HomePage;

const NotFoundPage: React.FC = () => (
  <main>
    <h1>Page not found</h1>
    <a href="/">Return home</a>
  </main>
);

const App: React.FC = () => {
  return (
    <Router>
      <Switch>
        <Route path="/" exact component={HomePage} />
        <Route path="/maintenance" component={MaintenancePage} />
        <Route component={NotFoundPage} />
      </Switch>
    </Router>
  );
};

export default App;
