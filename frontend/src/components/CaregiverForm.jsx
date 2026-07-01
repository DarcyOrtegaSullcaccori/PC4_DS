import { useEffect, useState } from "react";
import { api } from "../api";

const empty = { name: "", role: "solidario", lat: "", lon: "", has_id_document: false };

export default function CaregiverForm() {
  const [form, setForm] = useState(empty);
  const [list, setList] = useState([]);
  const [error, setError] = useState("");

  const refresh = async () => setList(await api.listCaregivers());
  useEffect(() => { refresh(); }, []);

  const submit = async (e) => {
    e.preventDefault();
    await api.registerCaregiver({ ...form, lat: Number(form.lat), lon: Number(form.lon) });
    setForm(empty);
    refresh();
  };

  const toggle = async (id) => {
    setError("");
    const res = await api.toggleAlerts(id);
    if (res.detail) setError(res.detail);
    refresh();
  };

  return (
    <div className="section">
      <h2>RF 3.1 - Registro de cuidador / RF 3.3 - Alternar alertas (State)</h2>
      <form onSubmit={submit}>
        <input required placeholder="Nombre" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
        <select value={form.role} onChange={(e) => setForm({ ...form, role: e.target.value })}>
          <option value="solidario">Cuidador Solidario</option>
          <option value="profesional">Profesional</option>
          <option value="especializado">Especializado</option>
        </select>
        <input required type="number" step="any" placeholder="Latitud" value={form.lat} onChange={(e) => setForm({ ...form, lat: e.target.value })} />
        <input required type="number" step="any" placeholder="Longitud" value={form.lon} onChange={(e) => setForm({ ...form, lon: e.target.value })} />
        <label><input type="checkbox" checked={form.has_id_document} onChange={(e) => setForm({ ...form, has_id_document: e.target.checked })} /> Documento de identidad validado (RNF 3.1)</label>
        <button type="submit">Registrar</button>
      </form>
      {error && <p>{error}</p>}
      <table>
        <thead><tr><th>ID</th><th>Nombre</th><th>Rol</th><th>Estado</th><th></th></tr></thead>
        <tbody>
          {list.map((c) => (
            <tr key={c.id}>
              <td>{c.id}</td><td>{c.name}</td><td>{c.role}</td>
              <td><span className="tag">{c.state}</span></td>
              <td><button className="action" onClick={() => toggle(c.id)}>Alternar alertas</button></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
