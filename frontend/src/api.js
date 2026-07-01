const BASE = "http://localhost:8000";

export const api = {
  registerPet: (pet) => post("/pets/lost", pet),
  registerCaregiver: (data) => post("/caregivers", data),
  listCaregivers: () => get("/caregivers"),
  toggleAlerts: (id) => post(`/caregivers/${id}/toggle-alerts`),
  caregiverAlerts: (id) => get(`/caregivers/${id}/alerts`),
  search: (formData) => fetch(`${BASE}/search`, { method: "POST", body: formData }).then((r) => r.json()),
};

function get(path) {
  return fetch(BASE + path).then((r) => r.json());
}

function post(path, body) {
  return fetch(BASE + path, {
    method: "POST",
    headers: body ? { "Content-Type": "application/json" } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  }).then((r) => r.json());
}
