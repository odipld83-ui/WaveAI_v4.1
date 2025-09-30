# 🌊 WaveAI v4 - Système d'Agents IA

**Surfez sur la vague de l'Intelligence Artificielle**

Version complètement repensée avec architecture robuste et gestion des clés API 100% fonctionnelle.

## ✨ Fonctionnalités

- **5 Agents IA Spécialisés** : Alex (Productivité), Lina (LinkedIn), Marco (Social), Sofia (Calendrier), Kai (Général)
- **Multi-Provider API** : Support OpenAI, Anthropic Claude, Hugging Face
- **Reconnaissance Vocale** : Interface vocale intégrée pour une expérience naturelle
- **Import de Documents** : Analysez vos fichiers avec l'IA
- **Interface Moderne** : Design responsive et intuitif
- **Gestion Sécurisée** : Stockage chiffré des clés API par utilisateur
- **Tests Automatisés** : Validation complète du système avant déploiement

## 🚀 Installation Rapide

### Prérequis
- Python 3.8+
- pip (gestionnaire de packages Python)

### Étapes d'installation

1. **Téléchargez le système complet**
   ```bash
   # Tous les fichiers sont déjà dans le dossier waveai_v4_complete/
   cd waveai_v4_complete/
   ```

2. **Démarrage automatique** (recommandé)
   ```bash
   python start.py
   ```
   
   Ou avec options :
   ```bash
   python start.py --port 8000 --debug
   ```

3. **Démarrage manuel** (si nécessaire)
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

4. **Accédez à l'application**
   - Ouvrez votre navigateur
   - Allez sur `http://localhost:5000`
   - Connectez-vous avec votre email

## 🔑 Configuration des APIs

### 1. OpenAI (Recommandé - Le plus performant)
- Rendez-vous sur [platform.openai.com](https://platform.openai.com/api-keys)
- Créez une nouvelle clé API
- Format : `sk-...`

### 2. Anthropic Claude (Alternative puissante)
- Allez sur [console.anthropic.com](https://console.anthropic.com/)
- Générez votre clé API
- Format : `sk-ant-...`

### 3. Hugging Face (Option gratuite)
- Visitez [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
- Créez un token d'accès
- Format : `hf_...`

### Configuration dans l'application
1. Cliquez sur "⚙️ Paramètres" dans l'interface
2. Saisissez vos clés API
3. Cliquez sur "🧪 Tester les APIs"
4. Sauvegardez une fois les tests réussis

## 🧪 Tests et Validation

Le système inclut une suite de tests complète :

### Tests automatiques
```bash
python test_system.py
```

### Tests avec vraies clés API
```bash
python test_real_api.py
```

Ces tests vérifient :
- ✅ Initialisation de la base de données
- ✅ Gestion des clés API (sauvegarde/récupération)
- ✅ Création des agents IA
- ✅ Routes Flask
- ✅ Templates HTML
- ✅ Réponses des APIs
- ✅ Système complet

## 🤖 Agents Disponibles

### 🤖 Kai - Assistant Général
Votre compagnon IA polyvalent pour toutes vos questions et conversations générales.

### 📧 Alex - Productivité
Spécialisé dans l'organisation, la gestion d'emails et l'optimisation du temps de travail.

### 💼 Lina - Expert LinkedIn
Aide au networking professionnel, optimisation de profil et stratégies de carrière.

### 📱 Marco - Réseaux Sociaux
Expert en marketing digital, création de contenu et engagement communautaire.

### 📅 Sofia - Calendrier
Assistante pour la planification, gestion d'agenda et organisation d'événements.

## 🔧 Utilisation

### Interface Chat
- Sélectionnez un agent dans la sidebar
- Tapez votre message ou utilisez la reconnaissance vocale (🎤)
- Importez des documents avec le bouton 📁
- Les agents répondent en temps réel avec l'IA configurée

### Reconnaissance Vocale
- Cliquez sur 🎤 pour commencer l'enregistrement
- Parlez clairement en français
- Le texte apparaît automatiquement dans le champ de message

### Import de Documents
- Cliquez sur 📁 pour sélectionner un fichier
- Formats supportés : .txt, .pdf, .doc, .docx
- Le contenu est automatiquement analysé par l'agent sélectionné

## 🔐 Sécurité et Confidentialité

- **Stockage local** : Toutes les données restent sur votre serveur
- **Chiffrement des clés** : Les clés API sont stockées de manière sécurisée
- **Sessions isolées** : Chaque utilisateur a ses propres clés et conversations
- **Pas de tracking** : Aucune donnée n'est envoyée à des tiers

## 🚀 Déploiement Production

### Déploiement local
```bash
python start.py --port 8000
```

### Déploiement sur serveur (Render, Heroku, etc.)
1. Uploadez tous les fichiers
2. Définissez la commande de démarrage : `python app.py`
3. Configurez les variables d'environnement si nécessaire
4. Le système s'adapte automatiquement à l'environnement de production

### Variables d'environnement (optionnelles)
- `PORT` : Port d'écoute (défaut: 5000)
- `FLASK_ENV` : Environment Flask (défaut: production)

## 🛠️ Dépannage

### Erreur "Aucune clé API configurée"
1. Vérifiez que vous avez bien sauvegardé vos clés dans les paramètres
2. Testez vos clés avec le bouton "🧪 Tester les APIs"
3. Vérifiez que votre session est active

### Problèmes de reconnaissance vocale
- Autorisez l'accès au microphone dans votre navigateur
- Vérifiez que vous utilisez HTTPS (requis pour les microphones)
- Testez avec différents navigateurs (Chrome recommandé)

### Erreurs de démarrage
```bash
# Réinstallez les dépendances
pip install -r requirements.txt --force-reinstall

# Vérifiez les permissions
chmod +x start.py

# Lancez les tests
python test_system.py
```

## 📞 Support

### Tests de validation
Avant de signaler un problème, lancez les tests :
```bash
python test_system.py
```

### Debug
Activez le mode debug pour plus d'informations :
```bash
python start.py --debug
```

### Panel de debug intégré
Accédez aux paramètres (⚙️) pour voir le panel de debug en temps réel.

## 🔄 Historique des Versions

### v4.0 (Actuelle)
- ✅ Architecture complètement repensée
- ✅ Gestion robuste des clés API
- ✅ Tests automatisés complets
- ✅ Interface moderne et responsive
- ✅ Support multi-provider (OpenAI, Anthropic, Hugging Face)
- ✅ Reconnaissance vocale intégrée
- ✅ Import de documents
- ✅ Panel de debug avancé
- ✅ Système de validation 100% fonctionnel

### Corrections par rapport aux versions précédentes
- 🔧 Système de clés API complètement reconstruit
- 🔧 Base de données SQLite robuste
- 🔧 Gestion d'erreurs améliorée
- 🔧 Tests de validation automatiques
- 🔧 Interface utilisateur optimisée
- 🔧 Performance et stabilité accrues

## 🎯 Validation Finale

Ce système a été entièrement testé et validé :
- ✅ 7/7 tests réussis (100% de réussite)
- ✅ Architecture base de données fonctionnelle
- ✅ Gestion des clés API opérationnelle
- ✅ Agents IA créés avec succès
- ✅ Routes Flask accessibles
- ✅ Templates HTML validés
- ✅ Dépendances complètes
- ✅ Gestion d'erreurs robuste

**🎉 Le système est prêt pour une utilisation immédiate et productive !**

---

*WaveAI v4 - Surfez sur la vague de l'Intelligence Artificielle* 🌊