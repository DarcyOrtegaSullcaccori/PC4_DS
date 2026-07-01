import { useState } from "react";
import LostPetForm from "./components/LostPetForm.jsx";
import AlertsList from "./components/AlertsList.jsx";
import ImageSearch from "./components/ImageSearch.jsx";
import CaregiverForm from "./components/CaregiverForm.jsx";

const TABS = {
  alertas: { label: "1. Reporte y Alertas", el: (<><LostPetForm /><AlertsList /></>) },
  buscador: { label: "2. Buscador por Imagen", el: <ImageSearch /> },
  cuidadores: { label: "3. Red de Cuidadores", el: <CaregiverForm /> },
};

export default function App() {
  const initial = new URLSearchParams(window.location.search).get("tab");
  const [tab, setTab] = useState(TABS[initial] ? initial : "alertas");
  return (
    <div>
      <h1>Reporte y Red de Mascotas Perdidas</h1>
      <nav>
        {Object.entries(TABS).map(([key, t]) => (
          <button key={key} className={tab === key ? "active" : ""} onClick={() => setTab(key)}>{t.label}</button>
        ))}
      </nav>
      {TABS[tab].el}
    </div>
  );
}
