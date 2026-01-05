import { useEffect, useState } from "react";

export default function TaskForm({ onSubmit, editingTask, onCancel }) {
  const [titulo, setTitulo] = useState("");
  const [descricao, setDescricao] = useState("");

  useEffect(() => {
    if (editingTask) {
      setTitulo(editingTask.titulo);
      setDescricao(editingTask.descricao);
    } else {
      setTitulo("");
      setDescricao("");
    }
  }, [editingTask]);

  function handleSubmit(e) {
    e.preventDefault();

    const t = titulo.trim();
    const d = descricao.trim();

    if (!t || !d) return;

    onSubmit({ titulo: t, descricao: d });
  }

  return (
    <form className="card" onSubmit={handleSubmit}>
      <div className="cardHeader">
        <h2>{editingTask ? "Editar tarefa" : "Nova tarefa"}</h2>
      </div>

      <label className="label">Título</label>
      <input
        className="input"
        value={titulo}
        onChange={(e) => setTitulo(e.target.value)}
        placeholder="Ex.: Comprar pão"
      />

      <label className="label">Descrição</label>
      <textarea
        className="textarea"
        value={descricao}
        onChange={(e) => setDescricao(e.target.value)}
        placeholder="Ex.: Passar na padaria depois do trabalho"
      />

      <div className="actions">
        <button className="btn primary" type="submit">
          {editingTask ? "Salvar" : "Criar"}
        </button>

        {editingTask && (
          <button className="btn" type="button" onClick={onCancel}>
            Cancelar
          </button>
        )}
      </div>
    </form>
  );
}
