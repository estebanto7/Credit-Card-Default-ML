# Predicción de incumplimiento de tarjetas de crédito

## Objetivo

Este proyecto académico de Aprendizaje Automático de la Licenciatura en Actuaría busca construir, optimizar y comparar clasificadores para predecir el incumplimiento de clientes de tarjetas de crédito.

## Fuente de datos

Se utilizará la base **Default of Credit Card Clients**, disponible en el conjunto de datos 350 del UCI Machine Learning Repository. Contiene 30,000 observaciones y 23 predictores originales. Los datos se incorporarán y prepararán en etapas posteriores; este repositorio no incluye los datos.

## Modelos

Se estudiarán cuatro clasificadores: Bagging, Random Forest, Gradient Boosting y SVM con kernel radial. Los análisis se desarrollarán en Python y la documentación académica se redactará en español.

## Organización y orden general de trabajo

Los notebooks están numerados para reflejar el flujo de trabajo: preparación de datos, análisis exploratorio, ingeniería de variables, análisis multivariado y selección de variables; después, estudio de cada modelo y evaluación de calibración y comparación final. La carpeta `referencias/` reservará el registro de literatura, soluciones relacionadas y decisiones del proyecto. Los resultados y el informe se incorporarán conforme avance el trabajo.

Como metodología general, se contempla una partición estratificada de 70% para entrenamiento y 30% para prueba, con un holdout preliminar dentro del entrenamiento para experimentos rápidos. El conjunto de prueba permanecerá protegido hasta la evaluación final. La ingeniería de variables se fundamentará en literatura y soluciones de Kaggle; PCA, MCA y LDA tendrán fines exploratorios. Los métodos globales de filtrado de variables se compararán empíricamente mediante AUC, sin imponer una tolerancia fija.

Bagging y Random Forest utilizarán OOB para su optimización. Gradient Boosting y SVM compartirán una validación cruzada estratificada de cinco pliegues. Se contempla una comparación complementaria y breve entre Z-score y Min-Max, así como la evaluación de calibración, Brier Score y posibles procedimientos de recalibración. La comparación final considerará ROC, AUC y 1,000 remuestras bootstrap pareadas y estratificadas. Estos acuerdos describen el plan general; su implementación se realizará progresivamente en los notebooks.

## Estado

Este repositorio contiene únicamente la estructura inicial del proyecto. No se han implementado algoritmos ni descargado o procesado datos.
