# Playwright DemoQA + SwagLabs (Python + Pytest)

Automatización UI con **Playwright (Sync)** + **Pytest** usando un modelo reutilizable de funciones (`Funciones_Globales`), con:
- ✅ Evidencia por screenshots
- ✅ Screenshot automático cuando un test falla (fixture en `conftest.py`)
- ✅ Reporte HTML con `pytest-html`

## Sitios probados
- **DemoQA**
  - Practice Form
  - Modal Dialogs
- **Swag Labs (SauceDemo)**
  - Login, carrito y logout

---

## Stack
- Python 3.13+
- pytest
- pytest-playwright
- pytest-html (reporte HTML)

---

## Estructura del proyecto

├─ funciones.py # Clase Funciones_Globales (acciones reutilizables)
├─ conftest.py # Screenshot automático en fallos
├─ test_swaglabs.py # Tests (DemoQA + SwagLabs)
├─ requirements.txt # Dependencias
├─ reports/ # Reporte HTML y screenshots (generado)
└─ Imagenes/ # Evidencias manuales (generado)



---

## Instalación (Windows PowerShell)
1) Crear y activar entorno virtual:
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1

##Instalar dependencias:

python -m pip install -r requirements.txt
python -m pip install pytest-html

##Instalar navegadores Playwright:
python -m playwright install


##Ver ejecución en consola
python -m pytest -s -vv

##Generar reporte HTML
python -m pytest -vv --html=reports\report.html --self-contained-html


