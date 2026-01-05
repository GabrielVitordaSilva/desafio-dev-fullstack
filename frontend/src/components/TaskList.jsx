import TaskItem from "./TaskItem.jsx";

export default function TaskList({ tasks, onEdit, onDelete, onToggle }) {
  if (!tasks.length) {
    return <div className="empty">Sem tarefas ainda. Crie a primeira 🙂</div>;
  }

  return (
    <div className="list">
      {tasks.map((t) => (
        <TaskItem
          key={t.id}
          task={t}
          onEdit={onEdit}
          onDelete={onDelete}
          onToggle={onToggle}
        />
      ))}
    </div>
  );
}
