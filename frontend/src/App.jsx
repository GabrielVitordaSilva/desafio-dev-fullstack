import { useEffect, useState } from "react";
import { http } from "./api/http.js";
import TaskForm from "./components/TaskForm.jsx";
import TaskList from "./components/TaskList.jsx";

export default function App() {
  const [tasks, setTasks] = useState([]);
  const [editingTask, setEditingTask] = useState(null);
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState("");

  async function loadTasks() {
    setLoading(true);
    setErrorMsg("");
    try {
      const r = await http.get("/tasks");
      setTasks(r.data);
    } catch (err) {
      setErrorMsg("Não consegui carregar as tarefas. Backend está rodando?");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadTasks();
  }, []);

  async function handleCreate(payload) {
    setErrorMsg("");
    try {
      await http.post("/tasks", payload);
      await loadTasks();
    } catch (err) {
      setErrorMsg("Erro ao criar tarefa.");
    }
  }

  async function handleEditSubmit(payload) {
    if (!editingTask) return;

    setErrorMsg("");
    try {
      await http.put(`/tasks/${editingTask.id}`, payload);
      setEditingTask(null);
      await loadTasks();
    } catch (err) {
      setErrorMsg("Erro ao salvar alterações.");
    }
  }

  async function handleDelete(id) {
    setErrorMsg("");
    try {
      await http.delete(`/tasks/${id}`);
      await loadTasks();
    } catch (err) {
      setErrorMsg("Erro ao excluir tarefa.");
    }
  }

  async function handleToggle(task) {
    const next = task.status === "concluida" ? "pendente" : "concluida";
    setErrorMsg("");
    try {
      await http.put(`/tasks/${task.id}`, { status: next });
      await loadTasks();
    } catch (err) {
      setErrorMsg("Erro ao alterar status.");
    }
  }

  return (
    <div className="container">
      <header className="top">
        <h1>To-do</h1>
        <p className="subtitle">CRUD simples (React + FastAPI)</p>
      </header>

      {errorMsg && <div className="error">{errorMsg}</div>}

      <div className="grid">
        <TaskForm
          editingTask={editingTask}
          onCancel={() => setEditingTask(null)}
          onSubmit={editingTask ? handleEditSubmit : handleCreate}
        />

        <section className="card">
          <div className="cardHeader">
            <h2>Tarefas</h2>
            <button className="btn" onClick={loadTasks} disabled={loading}>
              {loading ? "Atualizando..." : "Recarregar"}
            </button>
          </div>

          <TaskList
            tasks={tasks}
            onEdit={setEditingTask}
            onDelete={handleDelete}
            onToggle={handleToggle}
          />
        </section>
      </div>

      <footer className="footer">
        <span>Swagger: http://localhost:8000/docs</span>
      </footer>
    </div>
  );
}
