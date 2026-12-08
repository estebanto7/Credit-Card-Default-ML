# Bitácora de decisiones metodológicas

Este documento conserva los acuerdos metodológicos definidos para el proyecto.
Su implementación se realizará progresivamente en los notebooks; esta etapa no
inicia el análisis estadístico.

## Plan de evaluación

- Se contempla una partición estratificada de 70% para entrenamiento y 30% para
  prueba, con un holdout preliminar dentro del entrenamiento para experimentos
  rápidos.
- El conjunto de prueba permanecerá protegido hasta la evaluación final.
- La comparación final considerará las curvas ROC, el AUC y 1,000 remuestras
  bootstrap pareadas y estratificadas.

## Análisis y selección de variables

- El análisis exploratorio multivariado estudiará la estructura de las
  variables originales mediante FAMD, además de identificar perfiles atípicos,
  diferencias entre clases, patrones dirigidos y comportamiento financiero
  histórico.
- El análisis exploratorio y la ingeniería de variables serán etapas
  iterativas y complementarias: los hallazgos del EDA orientarán la construcción
  de características y las variables construidas podrán motivar nuevas
  preguntas exploratorias.
- La ingeniería de variables se fundamentará en conocimiento del dominio,
  literatura científica y soluciones de Kaggle, considerando también los
  hallazgos del EDA.
- La evaluación del enriquecimiento estudiará las características construidas,
  sus relaciones con las variables originales, posibles redundancias y cambios
  en la estructura multivariada. Se podrán considerar proyecciones
  suplementarias o un nuevo FAMD, sin fijar todavía una técnica definitiva.
- La selección de variables evaluará la utilidad predictiva de distintos
  conjuntos de predictores para elegir una representación adecuada para los
  modelos de clasificación.
- Los métodos globales de filtrado de variables se compararán empíricamente
  mediante AUC, sin imponer una tolerancia fija.

## Modelos y validación

- Se estudiarán Bagging, Random Forest, Gradient Boosting y SVM con kernel
  radial.
- Bagging y Random Forest utilizarán OOB para su optimización.
- Gradient Boosting y SVM compartirán una validación cruzada estratificada de
  cinco pliegues.
- Se contempla una comparación complementaria y breve entre escalado Z-score y
  Min-Max.

## Calibración

- Se evaluarán la calibración y el Brier Score, así como posibles procedimientos
  de recalibración.
