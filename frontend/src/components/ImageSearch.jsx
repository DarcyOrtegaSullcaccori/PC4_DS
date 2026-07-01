import { useState } from "react";
import { api } from "../api";

export default function ImageSearch() {
  const [file, setFile] = useState(null);
  const [intent, setIntent] = useState("adopcion");
  const [species, setSpecies] = useState("");
  const [results, setResults] = useState(null);

  const submit = async (e) => {
    e.preventDefault();
    const fd = new FormData();
    fd.append("intent", intent);
    fd.append("species", species);
    if (file) fd.append("image", file);
    setResults(await api.search(fd));
  };

  return (
    <div className="section">
      <h2>RF 2.1 / RF 2.2 - Buscador multiproposito por imagen (Strategy)</h2>
      <form onSubmit={submit}>
        <input required type="file" accept="image/jpeg,image/png" onChange={(e) => setFile(e.target.files[0])} />
        <select value={intent} onChange={(e) => setIntent(e.target.value)}>
          <option value="adopcion">Adopcion</option>
          <option value="venta">Venta</option>
          <option value="verificar_perdida">Verificar perdida</option>
        </select>
        <input placeholder="Especie (opcional)" value={species} onChange={(e) => setSpecies(e.target.value)} />
        <button type="submit">Buscar</button>
      </form>
      {results && (
        <table>
          <thead><tr><th>Origen</th><th>Especie</th><th>Tipo</th></tr></thead>
          <tbody>
            {results.results.map((r, i) => (
              <tr key={i}><td>{r.origen}</td><td>{r.especie}</td><td>{r.tipo}</td></tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}
