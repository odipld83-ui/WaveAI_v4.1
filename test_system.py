#!/usr/bin/env python3
"""
Script de test complet pour WaveAI v4
Teste tous les composants critiques avant déploiement
"""

import sys
import os
import sqlite3
import tempfile
import json
import logging
from datetime import datetime

# Configuration du logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class WaveAITester:
    """Testeur complet du système WaveAI"""
    
    def __init__(self):
        self.test_results = []
        self.passed_tests = 0
        self.failed_tests = 0
        
    def log_test(self, test_name, success, message, details=None):
        """Enregistre le résultat d'un test"""
        result = {
            'test': test_name,
            'success': success,
            'message': message,
            'details': details,
            'timestamp': datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        if success:
            self.passed_tests += 1
            logger.info(f"✅ {test_name}: {message}")
        else:
            self.failed_tests += 1
            logger.error(f"❌ {test_name}: {message}")
            
    def test_database_initialization(self):
        """Test l'initialisation de la base de données"""
        try:
            # Utiliser un fichier temporaire pour les tests
            with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
                test_db_path = tmp_db.name
            
            # Importer et tester APIKeyManager
            sys.path.insert(0, '/home/user/waveai_v4_complete')
            from app import APIKeyManager
            
            # Modifier temporairement le chemin de la DB
            original_db_path = APIKeyManager.__init__.__globals__.get('DB_PATH')
            APIKeyManager.__init__.__globals__['DB_PATH'] = test_db_path
            
            # Initialiser le gestionnaire
            manager = APIKeyManager()
            
            # Vérifier que les tables sont créées
            conn = sqlite3.connect(test_db_path)
            cursor = conn.cursor()
            
            # Vérifier la table users
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
            users_table = cursor.fetchone()
            
            # Vérifier la table api_keys
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='api_keys'")
            keys_table = cursor.fetchone()
            
            # Vérifier la table api_tests
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='api_tests'")
            tests_table = cursor.fetchone()
            
            conn.close()
            
            if users_table and keys_table and tests_table:
                self.log_test("Database Initialization", True, "Toutes les tables créées avec succès")
            else:
                self.log_test("Database Initialization", False, f"Tables manquantes: users={bool(users_table)}, api_keys={bool(keys_table)}, api_tests={bool(tests_table)}")
            
            # Nettoyer
            os.unlink(test_db_path)
            
        except Exception as e:
            self.log_test("Database Initialization", False, f"Erreur: {str(e)}")
    
    def test_api_key_management(self):
        """Test la gestion des clés API"""
        try:
            # Utiliser un fichier temporaire pour les tests
            with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as tmp_db:
                test_db_path = tmp_db.name
            
            sys.path.insert(0, '/home/user/waveai_v4_complete')
            from app import APIKeyManager
            
            # Modifier temporairement le chemin de la DB
            APIKeyManager.__init__.__globals__['DB_PATH'] = test_db_path
            
            manager = APIKeyManager()
            
            # Test de sauvegarde des clés
            test_keys = {
                'openai': 'sk-test-key-123',
                'anthropic': 'sk-ant-test-456',
                'huggingface': 'hf_test789'
            }
            
            success = manager.save_api_keys('test@example.com', test_keys)
            
            if success:
                # Test de récupération des clés
                retrieved_keys = manager.get_api_keys('test@example.com')
                
                if retrieved_keys == test_keys:
                    self.log_test("API Key Management", True, "Sauvegarde et récupération des clés OK")
                else:
                    self.log_test("API Key Management", False, f"Clés récupérées différentes. Attendu: {test_keys}, Reçu: {retrieved_keys}")
            else:
                self.log_test("API Key Management", False, "Échec de la sauvegarde des clés")
            
            # Nettoyer
            os.unlink(test_db_path)
            
        except Exception as e:
            self.log_test("API Key Management", False, f"Erreur: {str(e)}")
    
    def test_ai_agent_creation(self):
        """Test la création des agents IA"""
        try:
            sys.path.insert(0, '/home/user/waveai_v4_complete')
            from app import AIAgent
            
            # Tester chaque agent
            agents = ['Alex', 'Lina', 'Marco', 'Sofia', 'Kai']
            all_created = True
            
            for agent_name in agents:
                try:
                    agent = AIAgent(agent_name, agent_name, 'test@example.com')
                    if not hasattr(agent, 'name') or not hasattr(agent, 'get_response'):
                        all_created = False
                        break
                except Exception as e:
                    all_created = False
                    logger.error(f"Erreur création agent {agent_name}: {str(e)}")
                    break
            
            if all_created:
                self.log_test("AI Agent Creation", True, f"Tous les agents créés avec succès ({len(agents)} agents)")
            else:
                self.log_test("AI Agent Creation", False, "Échec de création de certains agents")
                
        except Exception as e:
            self.log_test("AI Agent Creation", False, f"Erreur: {str(e)}")
    
    def test_flask_routes(self):
        """Test les routes Flask principales"""
        try:
            sys.path.insert(0, '/home/user/waveai_v4_complete')
            from app import app
            
            # Tester avec le client de test Flask
            with app.test_client() as client:
                # Test route de login
                response = client.get('/login')
                if response.status_code == 200:
                    login_ok = True
                else:
                    login_ok = False
                
                # Test route principale (doit rediriger vers login)
                response = client.get('/')
                if response.status_code in [200, 302]:  # 302 = redirection
                    main_ok = True
                else:
                    main_ok = False
                
                # Test route de paramètres (doit rediriger vers login)
                response = client.get('/settings')
                if response.status_code in [200, 302]:
                    settings_ok = True
                else:
                    settings_ok = False
                
                if login_ok and main_ok and settings_ok:
                    self.log_test("Flask Routes", True, "Toutes les routes principales accessibles")
                else:
                    self.log_test("Flask Routes", False, f"Erreur routes: login={login_ok}, main={main_ok}, settings={settings_ok}")
                    
        except Exception as e:
            self.log_test("Flask Routes", False, f"Erreur: {str(e)}")
    
    def test_html_templates(self):
        """Test la présence et la validité des templates HTML"""
        try:
            templates_dir = '/home/user/waveai_v4_complete/templates'
            required_templates = ['login.html', 'chat.html', 'settings.html']
            
            all_present = True
            for template in required_templates:
                template_path = os.path.join(templates_dir, template)
                if not os.path.exists(template_path):
                    all_present = False
                    break
                
                # Vérifier que le fichier n'est pas vide
                with open(template_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    if len(content) < 100:  # Fichier trop petit
                        all_present = False
                        break
            
            if all_present:
                self.log_test("HTML Templates", True, f"Tous les templates présents et valides ({len(required_templates)} fichiers)")
            else:
                self.log_test("HTML Templates", False, "Templates manquants ou invalides")
                
        except Exception as e:
            self.log_test("HTML Templates", False, f"Erreur: {str(e)}")
    
    def test_requirements(self):
        """Test la présence du fichier requirements.txt"""
        try:
            req_path = '/home/user/waveai_v4_complete/requirements.txt'
            
            if os.path.exists(req_path):
                with open(req_path, 'r') as f:
                    content = f.read()
                    required_packages = ['Flask', 'openai', 'anthropic', 'requests', 'gunicorn']
                    
                    all_present = True
                    for package in required_packages:
                        if package.lower() not in content.lower():
                            all_present = False
                            break
                    
                    if all_present:
                        self.log_test("Requirements", True, f"Fichier requirements.txt complet ({len(required_packages)} packages)")
                    else:
                        self.log_test("Requirements", False, "Packages manquants dans requirements.txt")
            else:
                self.log_test("Requirements", False, "Fichier requirements.txt manquant")
                
        except Exception as e:
            self.log_test("Requirements", False, f"Erreur: {str(e)}")
    
    def test_api_mock_responses(self):
        """Test les réponses mock des APIs (sans vraies clés)"""
        try:
            sys.path.insert(0, '/home/user/waveai_v4_complete')
            from app import AIAgent
            
            # Créer un agent sans clés API
            agent = AIAgent('Kai', 'test', 'test@example.com')
            
            # Tester la réponse sans clés
            response = agent.get_response("Test message")
            
            if "Aucune clé API configurée" in response:
                self.log_test("API Mock Responses", True, "Gestion correcte de l'absence de clés API")
            else:
                self.log_test("API Mock Responses", False, f"Réponse inattendue sans clés: {response}")
                
        except Exception as e:
            self.log_test("API Mock Responses", False, f"Erreur: {str(e)}")
    
    def run_all_tests(self):
        """Lance tous les tests"""
        logger.info("🚀 Début des tests WaveAI v4...")
        logger.info("=" * 50)
        
        # Lancer tous les tests
        self.test_database_initialization()
        self.test_api_key_management()
        self.test_ai_agent_creation()
        self.test_flask_routes()
        self.test_html_templates()
        self.test_requirements()
        self.test_api_mock_responses()
        
        # Afficher le résumé
        logger.info("=" * 50)
        logger.info(f"📊 RÉSUMÉ DES TESTS:")
        logger.info(f"✅ Tests réussis: {self.passed_tests}")
        logger.info(f"❌ Tests échoués: {self.failed_tests}")
        logger.info(f"📈 Taux de réussite: {(self.passed_tests / (self.passed_tests + self.failed_tests) * 100):.1f}%")
        
        if self.failed_tests == 0:
            logger.info("🎉 TOUS LES TESTS RÉUSSIS ! Le système est prêt.")
            return True
        else:
            logger.error("⚠️ CERTAINS TESTS ONT ÉCHOUÉ. Révision nécessaire.")
            
            # Afficher les détails des échecs
            logger.error("\n📋 DÉTAILS DES ÉCHECS:")
            for result in self.test_results:
                if not result['success']:
                    logger.error(f"  - {result['test']}: {result['message']}")
            
            return False
    
    def save_test_report(self):
        """Sauvegarde un rapport de test détaillé"""
        report_path = '/home/user/waveai_v4_complete/test_report.json'
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'summary': {
                'passed': self.passed_tests,
                'failed': self.failed_tests,
                'total': self.passed_tests + self.failed_tests,
                'success_rate': (self.passed_tests / (self.passed_tests + self.failed_tests) * 100) if (self.passed_tests + self.failed_tests) > 0 else 0
            },
            'tests': self.test_results
        }
        
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        logger.info(f"📄 Rapport de test sauvegardé: {report_path}")

def main():
    """Point d'entrée principal"""
    tester = WaveAITester()
    
    try:
        success = tester.run_all_tests()
        tester.save_test_report()
        
        if success:
            print("\n🎯 VALIDATION COMPLÈTE: Le système WaveAI v4 est 100% fonctionnel !")
            sys.exit(0)
        else:
            print("\n❌ VALIDATION ÉCHOUÉE: Des corrections sont nécessaires.")
            sys.exit(1)
            
    except Exception as e:
        logger.error(f"Erreur critique lors des tests: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()