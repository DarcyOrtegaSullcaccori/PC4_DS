# Reporte y Red de Mascotas Perdidas

## Backend (FastAPI, venv)
```
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Frontend (React + Vite)
```
cd frontend
npm install
npm run dev
```
Abrir http://localhost:5173 (el backend debe estar corriendo en el puerto 8000).

## Estructura
- `backend/app/interfaces.py` — cascarón de interfaces (Observer, Strategy, State)
- `backend/app/patterns/` — implementaciones concretas de los 3 patrones
- `backend/app/routers/` — endpoints REST por módulo (pets, search, caregivers)
- `frontend/src/components/` — un componente por requisito implementado
- `informe/informe.tex` — informe con análisis de clases, cascarón y trazabilidad de requisitos
