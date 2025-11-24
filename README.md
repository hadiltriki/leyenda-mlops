# 🎨 Leyenda MLOps - Système de Traitement d'Images

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Projet MLOps complet pour le traitement automatisé d'images : classification binaire, débruitage et génération de légendes.



## 🎯 Fonctionnalités

### 1. Classification Binaire (Photo vs Non-Photo)
- **Modèle** : EfficientNetB0
- **Performance** : 99% accuracy
- **Dataset** : Custom dataset (62,383 images)

### 2. Débruitage d'Images
- **Modèle** : Efficient Deep CAE
- **Performance** : PSNR 25.5 dB, SSIM 0.81
- **Techniques** : Hybrid Loss, Data Augmentation

### 3. Génération de Légendes (Image Captioning)
- **Modèle** : CNN-LSTM avec Attention de Bahdanau
- **Performance** : BLEU-1 0.58
- **Dataset** : MS COCO

## 🏗️ Architecture
```
Image Input → Classification → Denoising → Captioning → Caption Output
                     ↓              ↓            ↓
                  MLflow      Monitoring    API FastAPI
```

## 🚀 Quick Start

### Installation
```bash
# 1. Cloner le repository
git clone https://github.com/votre-equipe/leyenda-mlops.git
cd leyenda-mlops

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# 3. Installer les dépendances
pip install -e .

# 4. Télécharger les données (DVC)
dvc pull
```

### Utilisation

#### Entraîner les modèles
```bash
# Tout entraîner
python scripts/train_all.py

# Ou modèle par modèle
python models/classification/train.py
python models/denoising/train.py
python models/captioning/train.py
```

#### Lancer l'API
```bash
# Mode développement
uvicorn api.app:app --reload

# Mode production
docker-compose up -d
```

#### Tester l'API
```bash
# Classification
curl -X POST "http://localhost:8000/api/v1/classify" \
  -F "file=@test_image.jpg"

# Débruitage
curl -X POST "http://localhost:8000/api/v1/denoise" \
  -F "file=@noisy_image.jpg" --output denoised.png

# Captioning
curl -X POST "http://localhost:8000/api/v1/caption" \
  -F "file=@test_image.jpg"
```

## 📊 MLOps Stack

| Catégorie | Outils |
|-----------|--------|
| **Versioning** | Git, DVC |
| **Experiment Tracking** | MLflow |
| **API** | FastAPI |
| **Containerization** | Docker, Docker Compose |
| **CI/CD** | GitHub Actions |
| **Monitoring** | Prometheus, Grafana, Evidently |
| **Testing** | pytest, locust |

## 📖 Documentation

- [Architecture détaillée](docs/architecture.md)
- [Guide de déploiement](docs/deployment_guide.md)
- [API Documentation](http://localhost:8000/docs) (après lancement)

## 🧪 Tests
```bash
# Tests unitaires
pytest tests/ -v

# Tests avec couverture
pytest tests/ --cov=src --cov-report=html

# Tests de charge
locust -f tests/load_test.py --host=http://localhost:8000
```

## 📈 Monitoring

Après `docker-compose up -d` :

- **MLflow UI** : http://localhost:5000
- **Prometheus** : http://localhost:9090
- **Grafana** : http://localhost:3000
- **API Docs** : http://localhost:8000/docs

## 📝 Résultats

### Classification Binaire
- Train Accuracy : 99%
- Test Accuracy : 99%
- Precision : 1.00 (non_photo), 0.97 (photo)
- Recall : 0.99 (both)

### Débruitage
- PSNR : 25.5 dB
- SSIM : 0.81
- MSE : 0.0009

### Captioning
- BLEU-1 : 0.58
- BLEU-2 : 0.42
- BLEU-4 : 0.19
- Masked Accuracy : 36.44%

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'Add AmazingFeature'`)
4. Push sur la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

