# Gestion universitaire

Mini-application utilisée pour pratiquer Git et les stratégies de branchement.

## Fonctionnalités

- Création d'un étudiant
- Validation des informations
- Tests unitaires
- Numéro de téléphone facultatif

## Exécution des tests

python -m unittest discover -s tests -v
Statut du projet : version stable, documentation mise à jour.

## Stratégie de branchement
GitHub Flow : `main` reste stable, chaque changement passe par une branche courte et une Pull Request.

## Règles de gouvernance
- Pas de push direct, de force push ni de suppression de `main`.
- Pull Request et conversations résolues avant fusion.
- Tests réussis avant fusion (politique d'équipe).
- Messages au format Conventional Commits.
- Aucun secret dans le dépôt.