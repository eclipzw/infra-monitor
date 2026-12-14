# Infra Monitor

J'ai créé ce projet pour apprendre à superviser des services
et à détecter des problèmes sur une infrastructure.

## Fonctionnement

Le programme vérifie si les services HTTP et TCP sont accessibles
et mesure leur temps de réponse toutes les cinq secondes.

Lorsqu'un service ne répond plus, un incident est enregistré.
Les résultats sont accessibles depuis un tableau de bord web.

## Technologies utilisées

- Python
- HTML, CSS et JavaScript
- Docker et Docker Compose
- GitHub Actions

## Installation

    docker compose up -d --build

Le tableau de bord est accessible sur http://127.0.0.1:8081

## Tests

J'ai testé le fonctionnement de l'application en arrêtant
et en redémarrant un conteneur pour simuler une panne.

J'ai également ajouté cinq tests automatisés qui permettent
de vérifier le fonctionnement du programme.

## Ce que j'ai appris

Ce projet m'a permis de mieux comprendre le fonctionnement
de Docker, la communication entre plusieurs conteneurs,
la supervision réseau et les tests automatisés.

Il s'agit d'un projet réalisé dans un environnement local.

## Aperçu

![Tableau de bord Infra Monitor](docs/dashboard.png)
