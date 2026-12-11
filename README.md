# Predicción de incumplimiento de tarjetas de crédito

## Objetivo

Proyecto académico de Aprendizaje Automático de la Licenciatura en Actuaría
para estudiar clasificadores que predigan el incumplimiento de clientes de
tarjetas de crédito. La documentación académica se redactará en español.

## Fuente de datos

La fuente es **Default of Credit Card Clients** (conjunto de datos 350 del UCI
Machine Learning Repository). El notebook de preparación obtiene los datos
mediante `ucimlrepo`. Los archivos originales y procesados se guardan localmente
en `datos/` y están excluidos del control de versiones; cada usuario debe
descargarlos o generarlos al ejecutar el flujo.

## Estructura

- `notebooks/`: los 9 notebooks organizados por etapas de preparación,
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
4. [`04_evaluacion_y_seleccion_variables.ipynb`](./notebooks/04_evaluacion_y_seleccion_variables.ipynb):
   evaluación de la representación enriquecida y selección global de variables,
   con énfasis en redundancia e información complementaria.
5. [`05_bagging.ipynb`](./notebooks/modelos/05_bagging.ipynb),
   [`06_random_forest.ipynb`](./notebooks/modelos/06_random_forest.ipynb),
   [`07_gradient_boosting.ipynb`](./notebooks/modelos/07_gradient_boosting.ipynb)
   y [`08_svm.ipynb`](./notebooks/modelos/08_svm.ipynb): desarrollo de los
   modelos de clasificación.
6. [`09_comparacion_final.ipynb`](./notebooks/evaluacion/09_comparacion_final.ipynb):
   comparación final de los modelos mediante métricas de desempeño.

El análisis exploratorio y la ingeniería de variables son etapas iterativas y
complementarias: los hallazgos de una pueden orientar la revisión de la otra.
La evaluación de las variables enriquecidas y su selección se realizan en una
misma etapa antes del desarrollo de los modelos.

## Entorno de trabajo

El entorno preparado en este repositorio utiliza Python 3.11. Para crear e
instalar las dependencias en PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Las versiones de las dependencias directas están fijadas en
[`requirements.txt`](./requirements.txt). En VS Code, abre la raíz del
repositorio y selecciona `.venv\Scripts\python.exe` como intérprete o el kernel
`Python (.venv) Credit-Card-Default-ML`. La raíz del proyecto debe ser el
directorio de trabajo de Jupyter para que las utilidades se puedan importar
desde cualquiera de las subcarpetas de notebooks, por ejemplo:

```python
from utils.config import PROJECT_ROOT
from utils.data_quality import audit_dataframe
from utils.data_utils import load_csv
```

La búsqueda de hiperparámetros del modelo de boosting usa Optuna con el
muestreador TPE (`optuna.samplers.TPESampler`).

Si VS Code no selecciona el kernel automáticamente, elige el intérprete
`.venv\Scripts\python.exe` o el kernel `Python (.venv) Credit-Card-Default-ML`
en el selector de kernel del notebook.

Los objetivos y decisiones metodológicas de cada etapa se describen en sus
respectivos notebooks.

<center>

## Flujo de trabajo
</center>


```mermaid
flowchart TD
    A[Conjunto de datos original] --> B[Preparación y auditoría]
    B --> C{Partición estratificada}

    C -->|70% - 21,000 clientes| D[Entrenamiento]
    C -->|30% - 9,000 clientes| T[Prueba independiente]

    D --> E[Análisis exploratorio multivariado]
    E --> F[Ingeniería de variables]
    F --> G[Evaluación y selección de variables]
    G --> H[Subconjunto NMI-HC-JMI: 61 predictores]

    H --> I1[Bagging]
    H --> I2[Random Forest]
    H --> I3[Gradient Boosting]
    H --> I4[SVM RBF]

    I1 --> J1[Optimización OOB]
    I2 --> J2[Optimización OOB]
    I3 --> J3[Optimización 5-Fold CV]
    I4 --> J4[Optimización 5-Fold CV]

    J1 --> K[Modelos optimizados]
    J2 --> K
    J3 --> K
    J4 --> K

    K --> L[Evaluación y comparación final]
    T --> L

    L --> M{Poder predictivo y parsimonia}
    M --> N[Selección del modelo final]

    classDef start fill:#416F91,color:#ffffff,stroke:#416F91
    classDef process fill:#F2F2F2,color:#2A4163,stroke:#416F91
    classDef decision fill:#E5AC52,color:#2A4163,stroke:#E5AC52
    classDef final fill:#389578,color:#ffffff,stroke:#389578

    class A start
    class B,D,E,F,G,H,I1,I2,I3,I4,J1,J2,J3,J4,K,L,T process
    class C,M decision
    class N final
```