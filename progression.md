# Bilan de progression

**Phase actuelle :** Phase 1 : fondamentaux de Python
**Leçon en cours :** Leçon 2 : les variables (`lecons/lecon02-variables.md`)

## Notions maîtrisées
- `print()` : afficher du texte (leçon 1).
- Ordre d'exécution de haut en bas.
- Chaînes de caractères entre guillemets doubles, avec une apostrophe à l'intérieur.
- Lire un message d'erreur simple (`SyntaxError`, ligne, flèche `^`).

## Notions fragiles
- (aucune pour l'instant)

## Erreurs récurrentes
- (aucune pour l'instant)

## Exercices terminés
- Leçon 1 (11/12/2026) : `exercices/lecon01.py` correct, affichage exact.
  Défi « erreur volontaire » fait : `SyntaxError: '(' was never closed` lu et bien compris.

- Leçon 2 (11/12/2026) : `exercices/lecon02.py` parties 1 et 2 correctes (noms bien choisis,
  snake_case `plat_prefere`, réaffectation réussie). Partie 3 commencée : `NameError` provoquée
  avec `Prenom`, mais la cause précise (majuscule) n'est pas encore expliquée, et la faute n'est pas corrigée.

## Vérification de compréhension
- Leçon 1 : questions du cours répondues correctement (11/12/2026).
- A. Explication (apostrophe dans des guillemets doubles) : ✅ très bonne, l'élève a même
  expliqué ce qui se passerait avec des guillemets simples.
- B. Prédiction `print("3 + 2")` : ❌ au 1er essai (« 32 »), puis ✅ après un indice :
  « 3 + 2 s'affiche sans calcul, car c'est du texte entre guillemets ».
- C. Modification à chaud : ✅ faite tout de suite (commit `988afeb`).
  Le « ! » oublié au départ a été ajouté.
- **Leçon 1 VALIDÉE le 11/12/2026.**
- Signaux d'alerte : aucun. Commits progressifs, le message de commit est devenu plus parlant.

- Leçon 2 : mini-question 1 ✅. Questions du cours : 2, 3 et 4 ✅ (2 bonnes causes de NameError,
  dont les guillemets oubliés). Question 1 : `=` = affectation ✅, mais la différence avec le « égal »
  des maths n'est pas encore expliquée. Partie 3, A, B et C : en attente.
  Signaux d'alerte : aucun (code simple, dans le style de l'élève, commit `3b3d54d`).

## Notions fragiles (détail)
- Texte entre guillemets ≠ calcul : compris après un indice. À revérifier quand on verra les nombres.

## Prochaine étape
- Finir la partie 3 de la leçon 2 et répondre aux questions de vérification.
