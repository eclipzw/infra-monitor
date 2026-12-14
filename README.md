# Infra Monitor

Petit outil de supervision réseau développé en Python pour vérifier la disponibilité de services HTTP et TCP.

Les vérifications sont effectuées régulièrement et les résultats sont enregistrés dans des fichiers CSV.

Un tableau de bord permet de consulter les services et les incidents.

## Lancement

    docker compose up -d --build

Le tableau de bord est disponible sur http://127.0.0.1:8081

## Simulation de panne

Pour vérifier le fonctionnement du programme, j'ai arrêté le conteneur de démonstration puis je l'ai redémarré.

Le programme a bien détecté la panne et le retour du service.

J'ai également rencontré une erreur 404 lors de l'ouverture du tableau de bord, liée aux paramètres présents dans l'URL.

## Aperçu

![Tableau de bord](docs/dashboard.png)

Les résultats des tests sont disponibles dans le dossier docs.
