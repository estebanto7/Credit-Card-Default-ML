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

- `notebooks/`: los 11 notebooks organizados por etapas de preparación,
  exploración, ingeniería, selección y modelado.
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

## Flujo de notebooks

1. [`01_preparacion_datos.ipynb`](./notebooks/01_preparacion_datos.ipynb):
   obtención, auditoría, validación, preparación y partición de los datos.
2. [`02_analisis_exploratorio_multivariado.ipynb`](./notebooks/02_analisis_exploratorio_multivariado.ipynb):
   comprensión de las variables originales mediante FAMD, detección de perfiles
   atípicos, estudio de diferencias entre clases y exploración financiera.
3. [`03_ingenieria_variables.ipynb`](./notebooks/03_ingenieria_variables.ipynb):
   construcción de características financieras basada en el dominio, la
   literatura científica y los hallazgos exploratorios.
4. [`04_evaluacion_enriquecimiento.ipynb`](./notebooks/04_evaluacion_enriquecimiento.ipynb):
   evaluación de las características construidas, sus relaciones,
   redundancias y cambios en la estructura multivariada.
5. [`05_seleccion_variables.ipynb`](./notebooks/05_seleccion_variables.ipynb):
   evaluación de la utilidad predictiva de conjuntos de predictores y selección
   de una representación para los clasificadores.
6. [`06_bagging.ipynb`](./notebooks/modelos/06_bagging.ipynb),
   [`07_random_forest.ipynb`](./notebooks/modelos/07_random_forest.ipynb),
   [`08_gradient_boosting.ipynb`](./notebooks/modelos/08_gradient_boosting.ipynb)
   y [`09_svm.ipynb`](./notebooks/modelos/09_svm.ipynb): desarrollo de los
   modelos de clasificación.
7. [`10_calibracion.ipynb`](./notebooks/evaluacion/10_calibracion.ipynb) y
   [`11_comparacion_final.ipynb`](./notebooks/evaluacion/11_comparacion_final.ipynb):
   calibración y comparación final.

El análisis exploratorio y la ingeniería de variables son etapas iterativas y
complementarias: los hallazgos de una pueden orientar la revisión de la otra.
La evaluación del enriquecimiento examina las variables construidas antes de
la selección de predictores.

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
[`DECISIONES.md`](./DECISIONES.md).
