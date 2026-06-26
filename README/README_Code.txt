PROJET : Classification des maladies cardiaques à l’aide du Machine Learning

Description :
Ce projet utilise des algorithmes de Machine Learning pour prédire la présence ou l’absence d’une maladie cardiaque à partir des caractéristiques médicales des patients.

Contenu :

* app.py : Interface Streamlit
* projet.ipynb : Notebook d’entraînement des modèles
* heart_disease_model.pkl : Modèle Random Forest sauvegardé
* heart.csv : Dataset utilisé

Bibliothèques utilisées :

* pandas
* numpy
* matplotlib
* seaborn
* scikit-learn
* xgboost
* streamlit
* joblib

Exécution :

1. Installer les dépendances :
   pip install -r requirements.txt

2. Lancer l’application :
   streamlit run app.py

Modèle retenu :
Random Forest

Accuracy obtenue :
86.89 %
