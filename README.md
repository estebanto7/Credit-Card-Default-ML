# Predicción de incumplimiento de tarjetas de crédito

## Objetivo

Proyecto académico de Aprendizaje Automático de la Licenciatura en Actuaría
para estudiar clasificadores que predigan el incumplimiento de clientes de
tarjetas de crédito. La documentación académica se redactará en español.

## Fuente de datos

La fuente prevista es **Default of Credit Card Clients**, conjunto de datos 350
del UCI Machine Learning Repository. El dataset no se ha descargado ni se
incluye en este repositorio.

## Estructura

- `notebooks/`: los 11 notebooks del flujo de trabajo; sus celdas aún no se han
  implementado.
- `utils/`: configuración de rutas y utilidades reutilizables para datos.
- `datos/originales/` y `datos/procesados/`: directorios locales excluidos del
  control de versiones, excepto sus archivos `.gitkeep`.
- `resultados/auditoria/`: reportes de auditoría de calidad de datos.
- `resultados/figuras/` y `resultados/tablas/`: resultados agregados que pueden
  publicarse.
- `resultados/modelos/` y `resultados/predicciones/`: salidas locales; los
  modelos serializados y las predicciones individuales están excluidos.
- `informe/`: se conserva vacío hasta finalizar el análisis; el PDF final se
  puede publicar.
- `DECISIONES.md`: bitácora metodológica del proyecto.

## Entorno de trabajo

El entorno preparado en este repositorio utiliza Python 3.11.9, pues Python
3.12 no está instalado en el equipo. Para activarlo en PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Las versiones instaladas de las dependencias directas están fijadas en
`requirements.txt`. En VS Code, abre la raíz del repositorio. La configuración
del workspace selecciona `.venv` como intérprete y establece la raíz del
proyecto como directorio de trabajo de Jupyter, por lo que las utilidades se
pueden importar desde cualquiera de las subcarpetas de notebooks, por ejemplo:

```python
from utils.config import PROJECT_ROOT
from utils.data_quality import audit_dataframe
from utils.data_utils import load_csv
```

Si VS Code no selecciona el kernel automáticamente, elige el intérprete
`.venv\Scripts\python.exe` o el kernel `Python (.venv) Credit-Card-Default-ML`
en el selector de kernel del notebook.

## Metodología

Los acuerdos metodológicos actuales y sus detalles están documentados en
[`DECISIONES.md`](./DECISIONES.md). Su implementación se realizará notebook por
notebook en etapas posteriores.
