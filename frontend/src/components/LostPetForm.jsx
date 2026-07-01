import { useState } from "react";
import { api } from "../api";

const empty = { name: "", species: "", breed: "", photo_url: "", description: "", lat: "", lon: "", radius_km: 1 };

export default function LostPetForm() {
  const [form, setForm] = useState(empty);
  const [sent, setSent] = useState(null);

  const submit = async (e) => {
    e.preventDefault();
    const pet = { ...form, lat: Number(form.lat), lon: Number(form.lon), radius_km: Number(form.radius_km) };
    const res = await api.registerPet(pet);
    setSent(res);
    setForm(empty);
  };

  return (
    <div className="section">
      <h2>RF 1.1 / RF 1.2 / RF 1.4 - Reportar mascota perdida</h2>
      <form onSubmit={submit}>
        <input required placeholder="Nombre" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />
        <input required placeholder="Especie" value={form.species} onChange={(e) => setForm({ ...form, species: e.target.value })} />
        <input required placeholder="Raza" value={form.breed} onChange={(e) => setForm({ ...form, breed: e.target.value })} />
        <input required placeholder="URL de foto" value={form.photo_url} onChange={(e) => setForm({ ...form, photo_url: e.target.value })} />
        <textarea required placeholder="Descripcion" value={form.description} onChange={(e) => setForm({ ...form, description: e.target.value })} />
        <input required type="number" step="any" placeholder="Latitud (GPS)" value={form.lat} onChange={(e) => setForm({ ...form, lat: e.target.value })} />
        <input required type="number" step="any" placeholder="Longitud (GPS)" value={form.lon} onChange={(e) => setForm({ ...form, lon: e.target.value })} />
        <input required type="number" placeholder="Radio de alerta (km)" value={form.radius_km} onChange={(e) => setForm({ ...form, radius_km: e.target.value })} />
        <button type="submit">Reportar y notificar (Observer)</button>
      </form>
      {sent && <p>Reporte #{sent.id} creado. Se notifico a los cuidadores en {sent.radius_km} km.</p>}
    </div>
  );
}
