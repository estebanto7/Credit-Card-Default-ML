"""Rutas comunes del proyecto, independientes del directorio de ejecución."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "datos"
RAW_DATA_DIR = DATA_DIR / "originales"
PROCESSED_DATA_DIR = DATA_DIR / "procesados"
RESULTS_DIR = PROJECT_ROOT / "resultados"
AUDIT_DIR = RESULTS_DIR / "auditoria"
FIGURES_DIR = RESULTS_DIR / "figuras"
TABLES_DIR = RESULTS_DIR / "tablas"
MODELS_DIR = RESULTS_DIR / "modelos"
PREDICTIONS_DIR = RESULTS_DIR / "predicciones"
REPORT_DIR = PROJECT_ROOT / "informe"
