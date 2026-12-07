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

- La ingeniería de variables se fundamentará en literatura y soluciones de
  Kaggle.
- PCA, MCA y LDA tendrán fines exploratorios.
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
