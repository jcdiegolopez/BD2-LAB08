# Ejecutar el proyecto

## 1) Crear y activar entorno virtual

PowerShell (Windows):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## 2) Instalar dependencias

```powershell
pip install -r requirements.txt
```

## 3) Configurar variables de entorno

Crear archivo `.env` en la raiz con este contenido:

```env
NEO4J_URI=neo4j+ssc://<tu-instancia>.databases.neo4j.io
NEO4J_USER=neo4j
NEO4J_PASSWORD=<tu-password>
NEO4J_DATABASE=
```

Notas:
- Usa `neo4j+s://...` si tu entorno valida certificados correctamente.
- Si tienes error SSL, usa `neo4j+ssc://...`.
- Deja `NEO4J_DATABASE` vacio salvo que tengas un nombre de base especifico.

## 4) Ejecutar

```powershell
python lab08.py
```
