# Playwright avec Python et Pytest

Projet d'apprentissage construit autour de la playlist YouTube [Playwright with Python And Pytest](https://www.youtube.com/playlist?list=PLUDwpEzHYYLtFprdVOrMLBJcqCJ-gRDYa). Il regroupe des exemples de tests web automatisés avec Python, Playwright et Pytest, organisés par session.

Les scénarios ciblent plusieurs sites de démonstration, notamment [demowebshop.tricentis.com](https://demowebshop.tricentis.com/), ainsi que d'autres sites utilisés dans les exercices. Ils nécessitent donc une connexion Internet et peuvent dépendre de l'état ou du contenu de ces sites.

## Contenu

| Session | Notions illustrées |
| --- | --- |
| 1 | Mise en place de l'environnement, premiers tests, vérification d'URL et de titre |
| 2 | Locators Playwright intégrés : texte, rôle, label, placeholder, titre et test ID |
| 3 | Locators CSS et sélection d'éléments dans une page |
| 5 | Champs de saisie, boutons radio et cases à cocher |
| 6 | Menus déroulants simples, multiples et triés |
| 7 | Menus Bootstrap et menus déroulants cachés |
| 8 | Tableaux HTML statiques |
| 9 | Tableaux dynamiques, filtres et pagination |
| 10 | Sélecteurs de date Bootstrap et jQuery |
| 11 | Dialogues, frames et frames imbriquées |
| 12 | Survol, clic droit, double-clic et glisser-déposer |
| 13 | Clavier, téléchargement et envoi de fichiers |
| 14 | Contextes de navigateur, popups, authentification et onglets |
| 15 | Captures d'écran, vidéos, traces Playwright et exemples de tests instables |
| 16 | Tests pilotés par les données depuis Python, JSON, CSV et Excel |
| 17 | Rapports Pytest HTML et Allure, avec capture d'écran en cas d'échec |

La session 4 n'est pas présente dans les fichiers actuels du dépôt. Certains exemples sont volontairement ignorés ou dépendent des sites externes et ne constituent pas une suite de régression stable.

## Prérequis

- Windows et PowerShell (les commandes ci-dessous utilisent PowerShell).
- Python installé et accessible avec `python`.
- Une connexion Internet pour accéder aux sites de démonstration.
- Java et Allure CLI uniquement pour consulter ou générer les rapports Allure.

## Installation

Depuis la racine du dépôt, créez et activez un environnement virtuel, installez les dépendances Python, puis les navigateurs utilisés par les exemples :

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium firefox
```

Les versions Python des dépendances sont fixées dans `requirements.txt`. L'environnement virtuel installe le plugin Pytest d'Allure, mais **pas** Allure Command-Line Tool ni Java : ce sont des prérequis séparés.

Pour Allure sous Windows :

1. Installer un JDK ou JRE compatible avec la version d'Allure utilisée.
2. Définir `JAVA_HOME` vers le dossier d'installation Java et ajouter `%JAVA_HOME%\bin` au `Path`.
3. Télécharger Allure CLI depuis les [releases officielles d'Allure 2](https://github.com/allure-framework/allure2/releases), extraire l'archive et ajouter son dossier `bin` au `Path`.
4. Ouvrir un nouveau terminal et vérifier avec `java -version` et `allure --version`.

## Exécuter les tests

La configuration racine `pytest.ini` s'applique par défaut aux exécutions Pytest. Elle lance Firefox en mode visible (`--headed`), conserve les vidéos et traces en cas d'échec, prend une capture d'écran en cas d'échec et active les rapports HTML et Allure.

Exécuter tous les tests :

```powershell
python -m pytest -v
```

Exécuter un fichier ou un test précis :

```powershell
python -m pytest "Setup Environment & Writing Tests (Session 1)\test_playwright.py" -v
python -m pytest "Playwright Built-In Locators (Session 2)\test_locators.py::test_verify_pw_locator_text" -v
```

Afficher les tests collectés sans les exécuter :

```powershell
python -m pytest --collect-only -q
```

### Problèmes de collecte connus

Lors de la dernière vérification, la collecte globale s'est arrêtée sur deux problèmes préexistants :

- `Data Driven Testing using JSON, CSV & Excel Files (Session 16)\test_dd_login_json.py` ne peut pas charger `testdata\data.json`, qui contient une erreur de syntaxe JSON.
- Le module `test_sample.py` existe dans les sessions 15 et 17. Pytest signale un conflit de module lors de la collecte globale.

Par conséquent, la collecte globale et l'exécution complète ne sont pas encore fiables. Ces exemples peuvent être lancés individuellement, en sélectionnant un chemin de test spécifique.

## Rapports

La configuration Pytest génère les fichiers suivants à partir de la racine du dépôt :

- `report_.html` : rapport HTML autonome produit par `pytest-html`.
- `reports\allure-results\` : résultats bruts produits par `allure-pytest`.
- `test-results\` : vidéos, traces et captures gérées par `pytest-playwright` selon la configuration et le résultat des tests.

Ouvrir un rapport Allure temporaire dans le navigateur :

```powershell
allure serve .\reports\allure-results
```

Générer un rapport HTML Allure persistant puis l'ouvrir :

```powershell
allure generate .\reports\allure-results -o .\reports\allure-reports --clean
allure open .\reports\allure-reports
```

La commande `allure serve` nécessite que le dossier de résultats existe et contienne les résultats d'une exécution Pytest.

## Organisation

Chaque dossier de session contient principalement les scripts de test et, lorsqu'elles existent, des notes de commandes ou des données d'exemple. Les données JSON, CSV et Excel de la session 16 se trouvent dans `Data Driven Testing using JSON, CSV & Excel Files (Session 16)\testdata\`.

Les rapports et autres artefacts d'exécution (traces, vidéos, captures d'écran et caches Pytest) sont générés par les outils au fil des exécutions.
