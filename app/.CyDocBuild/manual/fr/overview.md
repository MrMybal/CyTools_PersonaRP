---
id: overview
title: CyTools_PersonaRP
description: Créez des personnages persistants, des mondes et des relations, puis dialoguez avec des modèles locaux. Des conversations d’assistance séparées, les images, la traduction et les outils vocaux complètent les parcours de personnages
section: Guide
order: 0
previous:
next: installation#start
sourceRevision: 66402c11b8c28a72
---

Créez des personnages persistants, des mondes et des relations, puis dialoguez avec des modèles locaux. Des conversations d’assistance séparées, les images, la traduction et les outils vocaux complètent les parcours de personnages.

## Premiers pas {#getting-started}

Suivez ce parcours avec un exemple court ou jetable avant de lancer un traitement important.

```steps
{"items": [{"title": "Préparer le personnage", "body": "Installez un modèle de langage compatible et sélectionnez son moteur de calcul. Ouvrez ou créez un personnage et, si nécessaire, son monde.", "result": "Un modèle installé peut être choisi pour le personnage ou l’assistant.", "troubleshooting": "Dans **Modèles**, vérifiez le moteur de conversation avant de créer une session."}, {"title": "Démarrer une session de jeu de rôle", "body": "Modifiez la fiche, les relations et la mémoire du personnage, puis démarrez une session. Examinez les propositions avant de les appliquer aux données enregistrées.", "result": "Le personnage et le monde choisis fournissent le contexte de la conversation."}, {"title": "Essayer l’assistant ou ajouter une voix", "body": "Utilisez l’espace Assistant pour discuter en dehors du jeu de rôle. Installez séparément un moteur vocal pour lire les dialogues ou traiter des lots de voix.", "result": "L’assistant peut tenir une conversation indépendante. Les fonctions vocales disposent de leur propre moteur."}]}
```

```diagram
{"type": "flow", "title": "Premier parcours", "description": "Visualisez les étapes qui précèdent le premier résultat.", "nodes": [{"id": "step-1", "label": "Préparer le personnage", "x": 0, "y": 0}, {"id": "step-2", "label": "Démarrer une session de jeu de rôle", "x": 285, "y": 0}, {"id": "step-3", "label": "Essayer l’assistant ou ajouter une voix", "x": 570, "y": 0}], "edges": [{"from": "step-1", "to": "step-2"}, {"from": "step-2", "to": "step-3"}]}
```

[Lire le guide d’utilisation](doc:guide-lisez-moi).

## Choisir une rubrique {#topics}

- [Installation et modèles](doc:installation)
- [Réglages et configurations enregistrées](doc:settings)
- [Résoudre un problème](doc:troubleshooting)
- [Automatisation et API](doc:operations)
