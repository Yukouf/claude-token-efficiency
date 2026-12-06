<p align="center"><img src="assets/banner-pixel.webp" alt="Token Efficiency" width="100%"></p>

# Token Efficiency : Moins de tokens gaspillés, même exigence de qualité

<p align="center"><a href="README_en.md">English</a> &bull; <strong>Français</strong></p>

> Un skill léger pour Claude Code qui vise à limiter les lectures inutiles, les sorties de terminal volumineuses et les tentatives répétitives, sans sacrifier la qualité du code, les tests ou la sécurité.

![Version](https://img.shields.io/badge/version-2.2-e1a080) ![Claude Code](https://img.shields.io/badge/Claude-Code-333333) ![Platforms](https://img.shields.io/badge/platforms-Windows%20%7C%20Linux%20%7C%20macOS%20%7C%20WSL-0078D4) ![License](https://img.shields.io/badge/license-MIT-green) ![Benchmark](https://img.shields.io/badge/benchmark-pending-lightgrey)

---

## En 30 secondes

Imagine que tu demandes à Claude de corriger un bug dans un projet de 100 fichiers. Il peut lire beaucoup de code avant de trouver la cause, examiner des centaines de lignes de logs et refaire plusieurs fois les mêmes commandes.

Token Efficiency lui donne une méthode de travail : **chercher avant de lire, modifier uniquement ce qui est nécessaire, vérifier le résultat et s'arrêter lorsque la tâche est terminée.**

Un skill est un fichier d'instructions que Claude Code peut charger pour guider son comportement. Celui-ci n'installe aucun programme supplémentaire, ne change pas ton abonnement et ne contourne pas les quotas.

## Le problème résolu

<p align="center"><img src="assets/context-search.webp" alt="Recherche ciblée dans une arborescence : une fonction sélectionnée, les autres fichiers restent disponibles" width="100%"></p>

<p align="center"><sub>Suivre les branches pertinentes, repérer la fonction recherchée, puis lire son contexte utile. Les autres fichiers restent disponibles si l’investigation doit s’élargir. Illustration du comportement visé, sans gain mesuré.</sub></p>

Les tokens servent notamment à représenter les instructions, le code, l'historique et les réponses du modèle. Accumuler du contexte inutile peut augmenter la consommation. Réduire uniquement la longueur des réponses ne suffit donc pas.

| Sans stratégie d'économie (exemple) | Avec les consignes du skill |
|---|---|
| Lire un fichier de 2 000 lignes pour trouver une fonction | Rechercher la fonction puis lire les sections pertinentes |
| Afficher un journal complet | Isoler les erreurs utiles, en conservant le statut d'exécution |
| Relancer plusieurs fois une commande qui échoue | Changer d'hypothèse avant de réessayer |
| Réécrire un fichier entier pour une petite correction | Appliquer une modification ciblée |
| Lancer immédiatement tous les tests | Commencer par les tests ciblés, puis les vérifications nécessaires |

Ces exemples illustrent le comportement recherché, pas des résultats mesurés.

## Comment ça marche

<p align="center"><img src="assets/workflow.webp" alt="Chaîne de réparation : repérer le défaut, inspecter, corriger une pièce et tester le résultat" width="100%"></p>

<p align="center"><sub>Repérer le défaut → inspecter son contexte → corriger uniquement la partie concernée → tester. Un contrôle échoué ramène à l’investigation ; un résultat vérifié permet de terminer.</sub></p>


## Fonctionnalités

- **Contexte :** privilégier les recherches ciblées et réutiliser les informations vérifiées.
- **Outils :** limiter les sorties volumineuses et les appels redondants.
- **Debug :** distinguer les erreurs temporaires, les échecs déterministes et les écritures dont le résultat est incertain.
- **Code :** préserver les modifications existantes et éviter les refactorings inutiles.
- **Tests :** adapter la vérification aux risques, sans supprimer les tests nécessaires.
- **Sessions longues :** conserver les décisions, résultats et prochaines étapes avant une compaction ou un transfert de contexte.

<p align="center"><img src="assets/session-checkpoint.webp" alt="Relais entre deux sessions : transmettre décisions, fichiers modifiés, résultats vérifiés et prochaines étapes" width="100%"></p>

<p align="center"><sub>Préparer une passation compacte : décisions, fichiers modifiés, résultats vérifiés et prochaines étapes. La nouvelle session reprend à partir de ces éléments ; tout l’historique n’est pas recopié.</sub></p>

Les [exemples de recherche et de filtrage](plugins/token-efficiency/skills/token-efficiency/references/output-patterns.md) sont chargés seulement pour les sorties volumineuses. Le skill cible surtout les dépôts inconnus, les gros logs et le travail répétitif ; une petite modification connue ne nécessite pas son activation. Il ne modifie aucun réglage de Claude Code.

## Installation

Prérequis : Claude Code fonctionnel (v2.1.275 ou plus récent pour l'installation en une commande).

**Option 1 : plugin (recommandé)**

Dans Claude Code :

```text
/plugin install token-efficiency --marketplace Yukouf/claude-token-efficiency
```

Ou en deux étapes, depuis un terminal :

```bash
claude plugin marketplace add Yukouf/claude-token-efficiency
claude plugin install token-efficiency@yukouf-skills
```

Seul le dossier du plugin est installé : pas d'images, de README ni de benchmark dans le dossier du skill. Les mises à jour passent par `/plugin`.

**Option 2 : skill manuel**

Copie uniquement le dossier du skill, pas tout le dépôt.

Linux / macOS / WSL :

```bash
git clone --depth 1 https://github.com/Yukouf/claude-token-efficiency.git /tmp/cte
mkdir -p ~/.claude/skills
cp -R /tmp/cte/plugins/token-efficiency/skills/token-efficiency ~/.claude/skills/
```

Windows (PowerShell) :

```powershell
git clone --depth 1 https://github.com/Yukouf/claude-token-efficiency.git "$env:TEMP\cte"
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse "$env:TEMP\cte\plugins\token-efficiency\skills\token-efficiency" "$HOME\.claude\skills\"
```

Si le dossier existe déjà, sauvegarde ton ancien skill avant de le remplacer.

## Utilisation

Dans Claude Code, lance :

```text
/token-efficiency:token-efficiency
```

(ou `/token-efficiency` avec l'installation manuelle)

Puis demande par exemple :

```text
Corrige le bug de connexion. Identifie la cause,
applique une correction ciblée et vérifie les tests concernés.
```

Pour encourager son utilisation automatique sur les tâches pertinentes, ajoute à ton fichier global `~/.claude/CLAUDE.md` (ou `$HOME\.claude\CLAUDE.md` sous Windows) :

```markdown
Apply token-efficiency when exploring unfamiliar repositories, diagnosing
large logs, or recovering from repeated reads and failed attempts.
```

L'activation automatique reste à la discrétion de Claude ; la commande explicite est préférable pour un test contrôlé.

## Résultats : ce qui est fait et ce qui reste à vérifier

| Élément | Statut |
|---|---|
| Skill V2.2 et documentation | Disponibles |
| Protocole de comparaison A/B | Disponible |
| Harnais de benchmark pilote (3 tâches) | Disponible, pas encore exécuté |
| Réduction réelle des tokens sur Claude Code | Non mesurée |
| Économie sur les quotas d'abonnement | Non démontrée |
| Qualité comparative des tâches terminées | À tester |

Le skill consomme lui-même du contexte. Il peut être contre-productif sur une tâche très simple. Aucun pourcentage d'économie n'est promis.

Pour lancer le pilote : `ANTHROPIC_API_KEY=... benchmarks/run.sh -n 3`. Le [protocole de benchmark](benchmarks/methodology.md) explique comment comparer des tâches identiques avec et sans skill, en séparant les tokens de cache et en contrôlant la réussite des tests.

## FAQ

**Est-ce gratuit ?** Le skill n'utilise aucun service payant supplémentaire. Ton utilisation de Claude Code reste soumise à ton abonnement ou à ta facturation API.

**Est-ce que cela augmente mon quota ?** Non. Le but est de mieux utiliser le quota existant.

**Est-ce compatible avec RTK ou d'autres skills ?** Aucune intégration spécifique n'est requise, mais leur effet combiné n'a pas été testé.

**Dois-je l'utiliser pour chaque tâche ?** Non. Il est surtout destiné aux tâches impliquant des lectures, des outils et plusieurs étapes.

**Puis-je conserver les réponses en français ?** Oui. Le fichier d'instructions est en anglais, mais tu peux demander des réponses en français.

**Comment signaler un problème ?** [Ouvre une issue](https://github.com/Yukouf/claude-token-efficiency/issues/new) avec ta version de Claude Code, le modèle, la tâche et les résultats anonymisés. Ne publie pas de secrets.

## Structure du projet

```text
claude-token-efficiency/
├── .claude-plugin/marketplace.json
├── plugins/token-efficiency/
│   ├── .claude-plugin/plugin.json
│   └── skills/token-efficiency/
│       ├── SKILL.md
│       └── references/output-patterns.md
├── benchmarks/
│   ├── methodology.md
│   ├── run.sh
│   ├── bench.py
│   └── tasks/ (log-diagnosis, localized-bug, small-edit)
├── assets/ (illustrations .webp, illustration-prompts.json)
├── .github/workflows/validate.yml
├── README.md · README_en.md · CHANGELOG.md · LICENSE
```

## Auteur

[Yukouf](https://github.com/Yukouf) — projet indépendant, non affilié à Anthropic.

Licence [MIT](LICENSE).
