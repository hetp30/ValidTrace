"use client";

import { useEffect, useState, type FormEvent } from "react";

type Project = { id: string; name: string; created_at: string };

function Status({ text }: { text: string }) {
  return <p role="status">{text}</p>;
}

export default function Dashboard() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [message, setMessage] = useState("Loading projects…");
  const [analysis, setAnalysis] = useState("Checking service…");
  const [name, setName] = useState("");
  const [saving, setSaving] = useState(false);

  async function refresh() {
    try {
      const response = await fetch("/api/projects", { cache: "no-store" });
      if (!response.ok) throw Error();
      const rows: Project[] = await response.json();
      setProjects(rows);
      setMessage(rows.length ? `${rows.length} project(s)` : "Create your first local project.");
    } catch {
      setMessage("Projects could not be loaded. Refresh to retry.");
    }
  }

  useEffect(() => {
    void refresh();
    fetch("/api/health").then(response => {
      if (!response.ok) throw Error();
      return response.json();
    }).then(data => setAnalysis(`Analysis status: ${data.analysis}`))
      .catch(() => setAnalysis("Service unavailable."));
  }, []);

  async function create(event: FormEvent) {
    event.preventDefault();
    setSaving(true);
    try {
      const response = await fetch("/api/projects", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name })
      });
      if (!response.ok) { setMessage((await response.json()).error); return; }
      setName("");
      await refresh();
    } catch {
      setMessage("Could not save project. Refresh to check its status.");
    } finally {
      setSaving(false);
    }
  }

  return <><h1>Project workspace</h1><section id="projects"><h2>Projects</h2>
    <form onSubmit={create}><label htmlFor="project-name">Project name</label>
      <input id="project-name" required maxLength={100} value={name} onChange={e => setName(e.target.value)} />
      <button disabled={saving}>Create project</button></form>
    <Status text={message}/><ul>{projects.map(p => <li key={p.id}>{p.name}</li>)}</ul>
    <button onClick={refresh}>Refresh projects</button></section>
    <section id="assurance"><h2>Test assurance</h2><Status text={analysis}/></section></>;
}
