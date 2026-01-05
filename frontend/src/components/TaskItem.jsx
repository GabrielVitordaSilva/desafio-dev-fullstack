export default function TaskItem({ task, onEdit, onDelete, onToggle }) {
  const done = task.status === "concluida";

  return (
    <div className={`task ${done ? "done" : ""}`}>
      <div className="taskMain">
        <div className="taskTitleRow">
          <h3 className="taskTitle">{task.titulo}</h3>
          <span className="badge">{done ? "Concluída" : "Pendente"}</span>
        </div>

        <p className="taskDesc">{task.descricao}</p>

        <p className="taskMeta">
          Criada em: {new Date(task.data_criacao).toLocaleString()}
        </p>
      </div>

      <div className="taskBtns">
        <button className="btn small" onClick={() => onToggle(task)}>
          {done ? "Marcar pendente" : "Concluir"}
        </button>

        <button className="btn small" onClick={() => onEdit(task)}>
          Editar
        </button>

        <button className="btn small danger" onClick={() => onDelete(task.id)}>
          Excluir
        </button>
      </div>
    </div>
  );
}
