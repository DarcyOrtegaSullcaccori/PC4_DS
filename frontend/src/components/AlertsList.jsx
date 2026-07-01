import { useEffect, useState } from "react";
import { api } from "../api";

export default function AlertsList() {
  const [id, setId] = useState("1");
  const [alerts, setAlerts] = useState([]);

  const load = async () => setAlerts(await api.caregiverAlerts(id));
  useEffect(() => { load(); }, []);

  return (
    <div className="section">
      <h2>RF 1.4 - Alertas recibidas por un cuidador (Observer)</h2>
      <div style={{ display: "flex", gap: ".5rem", maxWidth: 300 }}>
        <input placeholder="ID de cuidador" value={id} onChange={(e) => setId(e.target.value)} />
        <button className="action" onClick={load}>Ver alertas</button>
      </div>
      <table>
        <thead><tr><th>Mascota</th><th>Especie</th><th>Distancia (km)</th></tr></thead>
        <tbody>
          {alerts.map((a, i) => (
            <tr key={i}><td>{a.name}</td><td>{a.species}</td><td>{a.distance_km}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
