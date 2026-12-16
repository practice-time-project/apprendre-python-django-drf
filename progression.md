# Bilan de progression

**Phase actuelle :** Phase 1 : fondamentaux de Python
**Leçon en cours :** aucune. Leçon 3 (`lecons/lecon03-types.md`) validée, leçon 4 en attente du feu vert de l'élève.

## Notions maîtrisées
- `print()` : afficher du texte (leçon 1).
- Ordre d'exécution de haut en bas.
- Chaînes de caractères entre guillemets doubles, avec une apostrophe à l'intérieur.
- Lire un message d'erreur simple (`SyntaxError`, ligne, flèche `^`).
- Variables : créer, afficher, réaffecter, copier (`b = a`) (leçon 2).
- `print(nom)` (contenu de la boîte) ou `print("nom")` (le mot lui-même).
- `NameError` : boîte pas encore créée, faute de frappe, majuscule, guillemets oubliés.
- Python lit de haut en bas : les lignes avant une erreur s'affichent, puis le programme s'arrête.
- Règles de nommage et snake_case.
- Types `int`, `float`, `str` et `type()` (leçon 3).
- Opérateurs `+ - * /` ; `/` donne toujours un `float` ; `+` additionne ou colle selon le type.
- `TypeError` : texte et nombre mélangés avec `+`.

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

- Leçon 3 (16/12/2026), **validée** : `exercices/lecon03.py`.
  Partie 1 ✅ (7500 et 11500). Partie 3 : `TypeError` provoquée, comprise et corrigée seul ✅.
  Au 1er essai : `argent_poche` à 2000 au lieu de 20000, soustraction du reste à l'envers,
  `type()` et prédiction absents. Au 2e essai, les 3 points sont corrigés grâce aux indices ✅ :
  le code est entièrement correct.
  Oubli restant (mineur) : le prix du riz n'est plus affiché.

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
  dont les guillemets oubliés). Question 1 ✅ après un indice (« age contient 10, pas égal à 10 »).
  A. Explication lignes 11 et 6 ✅.
  B. Prédiction ❌ : pense que `autre = plat_prefere` relie les deux boîtes (a répondu « Riz »
  au lieu de « Fufu ») et compte 3 variables au lieu de 2. Notion fragile : la copie au moment
  de l'affectation. Indice donné (tableau de la mémoire ligne par ligne).
  2e réponse juste (« autre conserve Fufu »), mais **pas validée** : le programme de prédiction
  a été copié dans `exercices/lecon02.py` (donc probablement exécuté), et la réponse a un style
  très différent des habitudes de l'élève. Le tableau demandé n'a pas été rempli. Nouvelle prédiction posée.
  3e prédiction (a/b/c, chat/chien) ✅ **validée** : raisonnement pas à pas dans son propre style,
  copie bien comprise. Dit encore « trois variables » à juste titre cette fois (a, b, c).
  C. Modification à chaud ✅ (`pays` affiché entre ville et langage, fichier remis en ordre).
  Partie 3 : cause de `Prenom` ✅ (sensible à la casse). N° de ligne ✅, lignes affichées
  avant l'erreur ✅, `#` = commentaire ✅ (cherché sur internet, de façon honnête).
- **Leçon 2 VALIDÉE le 11/12/2026.**
  Signal : utilise les commentaires `#` (pas encore enseignés, sans doute vus avant ou ailleurs).
  Partie 3 : ligne fautive supprimée, questions de l'étape 6 sans réponse. C : pas encore fait.
  Signaux d'alerte : aucun (code simple, dans le style de l'élève, commit `3b3d54d`).

- Leçon 3 : questions du cours 1, 2 et 3 ✅. Question 4 : calcul juste (4000, ancienne valeur écrasée),
  mais dit que les deux `argent` ne sont « pas une même variable » ❌, idée réexpliquée.
  A. Explication ✅ (lit les valeurs, calcule, range le résultat).
  B. Prédiction ✅ du premier coup : 6, 20, 3.0, avec « double ne change pas » et `/` donne un float.
  C. Modification à chaud (2 savons) ✅ : 12500, 7500 et 6250.0, calculs et noms corrects (commit `bf25d84`).
  Petit nettoyage demandé : commentaire périmé (5750.0), remise affichée deux fois (faits ✅),
  prix du riz à réafficher (pas encore fait).
- **Leçon 3 VALIDÉE le 16/12/2026.**
  Signaux d'alerte : aucun (commits progressifs, réponses dans son propre style).

## Notions fragiles (détail)
- `argent = argent - 1000` : c'est la même boîte à gauche et à droite du `=` (leçon 3).
  Bien appliqué dans la prédiction `stock = stock - 4`. À revoir en révision de la leçon 4.
- Sens d'une soustraction, et vérifier qu'un résultat a du sens dans la vraie vie (leçon 3).
- Texte entre guillemets ≠ calcul : compris après un indice. À revérifier quand on verra les nombres.
- `b = a` copie la valeur au moment où la ligne s'exécute. Si on change `a` ensuite, `b` ne change pas (leçon 2).

## Prochaine étape
- Attendre le feu vert de l'élève pour la leçon 4. Commencer par réviser : même boîte des deux côtés du `=`, sens de la soustraction.
