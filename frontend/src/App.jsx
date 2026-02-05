import React, { useEffect, useState } from 'react';

function App() {
  const API = "/api/todos";
  const [todos, setTodos] = useState([]);
  const [title, setTitle] = useState("");

  const load = async () => {
    const r = await fetch(API);
    setTodos(await r.json());
  };

  const add = async (e) => {
    e.preventDefault();
    await fetch(API, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({title})
    });
    setTitle("");
    load();
  };

  const toggle = async (t) => {
    await fetch(`${API}/${t.id}`, {
      method: "PUT",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({completed: !t.completed})
    });
    load();
  };

  const del = async (t) => {
    await fetch(`${API}/${t.id}`, {method: "DELETE"});
    load();
  };

  useEffect(() => { load(); }, []);

  return (
    <div style={{maxWidth: 600, margin: "40px auto"}}>
      <h1>Todo App</h1>
      <form onSubmit={add}>
        <input value={title} onChange={e => setTitle(e.target.value)} />
        <button>Add</button>
      </form>
      <ul>
        {todos.map(t => (
          <li key={t.id}>
            <span onClick={() => toggle(t)} style={{cursor:"pointer"}}>
              {t.completed ? "✔ " : ""}{t.title}
            </span>
            <button onClick={() => del(t)}>X</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
