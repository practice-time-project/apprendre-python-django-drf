# Leçon 3 : les types de données (texte ou nombre ?)

---

## 0. Petite révision des leçons 1 et 2 (5 minutes)

Réponds **dans ta tête ou sur une feuille**, sans exécuter le code, **avant** d'ouvrir les réponses.

**Question 1.** Qu'affiche ce programme ?

```python
couleur = "bleu"
print("couleur")
print(couleur)
```

**Question 2.** Qu'affiche ce programme ?

```python
x = "lion"
y = x
x = "tigre"
print(y)
```

**Question 3.** Quelle erreur obtient-on avec `print(Couleur)` si on a seulement créé `couleur` ? Pourquoi ?

<details>
<summary>Clique ici pour vérifier tes réponses</summary>

1. `couleur` puis `bleu`. Avec les guillemets, Python affiche le mot lui-même. Sans les guillemets, il affiche le contenu de la boîte.
2. `lion`. À la ligne 2, `y` reçoit une **copie** de `"lion"`. Changer `x` ensuite ne touche pas `y`.
3. `NameError`. Python fait la différence entre majuscules et minuscules : `Couleur` et `couleur` sont deux noms différents.

</details>

---

## 1. Le problème à résoudre

Te souviens-tu de la leçon 1 ? Tu avais prédit que `print("3 + 2")` afficherait `32`.
En fait, il affichait `3 + 2`, parce que c'était du **texte**.

Alors une question se pose : **comment fait-on pour que Python calcule vraiment ?**
Un ordinateur sert beaucoup à calculer : un prix total, un âge, une moyenne, une note…

Pour ça, Python doit savoir si une valeur est **du texte** ou **un nombre**.
C'est ce qu'on appelle le **type** d'une valeur.

---

## 2. C'est quoi un type ? (avec des mots simples)

**Le type d'une valeur, c'est sa « famille ». Il dit à Python ce qu'il a le droit de faire avec cette valeur.**

- Avec des **nombres**, on peut faire des calculs : additionner, soustraire…
- Avec du **texte**, on ne calcule pas : on l'affiche, on le colle à un autre texte…

Python regarde **comment la valeur est écrite** pour deviner son type.

---

## 3. L'analogie : la cuisine

Dans une cuisine, il y a des **ingrédients** (riz, tomates) et des **étiquettes écrites** sur les bocaux.

- Avec 2 tomates et 3 tomates, tu peux **compter** : ça fait 5 tomates. ➜ C'est un **nombre**.
- Le mot « tomate » écrit sur une étiquette, tu ne peux pas le manger ni le compter.
  Tu peux seulement le **lire** ou le **recopier**. ➜ C'est du **texte**.

Le chiffre `5` écrit sur une étiquette (`"5"`), c'est un **dessin** du chiffre cinq, pas cinq vraies tomates.
C'est **toute** la différence entre `5` et `"5"` en Python.

---

## 4. Les 3 types de cette leçon

| Type | Nom complet (en anglais) | Ce que c'est | Exemples |
|---|---|---|---|
| `int` | **int**eger = nombre entier | Un nombre **sans virgule** | `5`, `0`, `-12`, `2026` |
| `float` | **float**ing point = nombre à virgule | Un nombre **avec virgule** | `2.5`, `-0.75`, `3.0` |
| `str` | **str**ing = chaîne (de caractères) | Du **texte**, entre guillemets | `"Bonjour"`, `"5"`, `"3 + 2"` |

On appelle « chaîne de caractères » une suite de lettres, de chiffres ou de symboles, accrochés les uns aux autres comme les perles d'un collier.

### ⚠️ Le piège de la virgule

En français, on écrit « deux virgule cinq » comme ceci : **2,5**.
En Python, comme en anglais, on utilise un **point** : **`2.5`**.

```python
prix = 2.5    # ✅ correct : le nombre deux virgule cinq
prix = 2,5    # ❌ pas une erreur, mais pas du tout ce que tu crois !
```

Avec `2,5`, Python ne voit pas « deux virgule cinq ». Il voit **deux nombres séparés** (2 et 5), et il les range ensemble dans la boîte.
`print(prix)` afficherait alors `(2, 5)`. On verra beaucoup plus tard ce que c'est.
Pour l'instant, retiens juste ceci : **dans un nombre, toujours un point, jamais une virgule.**

(Rappel : le `#` et ce qui le suit sont des commentaires, que Python ignore. Je les utilise ici pour t'expliquer.)

### Comment Python devine le type (la règle)

| Comment c'est écrit | Type |
|---|---|
| Entre guillemets, **peu importe ce qu'il y a dedans** | `str` |
| Que des chiffres, sans guillemets, sans point | `int` |
| Des chiffres avec un point, sans guillemets | `float` |

### ✋ Mini-question 1

Donne le type de chaque valeur : `42`, `"42"`, `4.2`, `"Kinshasa"`, `-7`, `"4.2"`, `10.0`

<details>
<summary>Réponse</summary>

- `42` → `int` (chiffres, pas de guillemets, pas de point)
- `"42"` → `str` (guillemets : c'est du texte, même si ce sont des chiffres !)
- `4.2` → `float` (un point)
- `"Kinshasa"` → `str`
- `-7` → `int` (le signe moins ne change rien, c'est un entier négatif)
- `"4.2"` → `str` (guillemets)
- `10.0` → `float` (il y a un point, même si après le point il n'y a que 0)

</details>

---

## 5. Le premier exemple : enfin un vrai calcul !

```python
print(3 + 2)
print("3 + 2")
```

Résultat :

```
5
3 + 2
```

### Chaque morceau expliqué

**Ligne 1 : `print(3 + 2)`**

| Morceau | Ce que c'est | Ce que ça veut dire |
|---|---|---|
| `3` | Un `int` | Le nombre trois (un vrai nombre, pas un dessin). |
| (espaces) | Des espaces | Pas obligatoires, mais les pros mettent un espace de chaque côté du `+`. |
| `+` | L'opérateur d'addition | « Additionne le nombre de gauche et le nombre de droite. » |
| `2` | Un `int` | Le nombre deux. |

Un **opérateur**, c'est un symbole qui fait une opération (un calcul) avec des valeurs.

**Pas à pas :**
1. Python voit `print(...)`. Avant d'afficher, il doit savoir **ce qu'il y a** dans les parenthèses.
2. Il trouve `3 + 2`. Ce sont deux nombres sans guillemets, alors il **calcule** : `3 + 2` donne `5`.
3. Il donne le résultat `5` à `print`, qui l'affiche.

**Ligne 2 : `print("3 + 2")`**

Il y a des guillemets, donc Python ne regarde pas dedans. C'est un `str`, il l'affiche tel quel : `3 + 2`.

> 🧠 **À retenir :** Python **calcule d'abord** ce qu'il y a dans les parenthèses, **puis** il affiche le résultat.

---

## 6. Les 4 opérations de base

| Opération | Symbole | Exemple | Résultat | Remarque |
|---|---|---|---|---|
| Addition | `+` | `7 + 2` | `9` | |
| Soustraction | `-` | `7 - 2` | `5` | |
| Multiplication | `*` | `7 * 2` | `14` | L'**étoile** `*` (et pas `x` !) |
| Division | `/` | `7 / 2` | `3.5` | Le **slash** `/` |

Pourquoi `*` et pas `x` ? Parce que `x` est une lettre : Python croirait que c'est le nom d'une variable (ça te rappelle la `NameError` ?).

### Le cas spécial de la division

```python
print(7 / 2)
print(6 / 2)
```

Résultat :

```
3.5
3.0
```

**Pourquoi `3.0` et pas `3` ?**
En Python, une division avec `/` donne **toujours** un `float`, même quand le résultat « tombe juste ».
C'est une règle de Python : comme une division peut donner une virgule, Python donne toujours un résultat avec virgule.

### Mélanger `int` et `float`

```python
print(2 + 1.5)
print(2.5 + 2.5)
```

Résultat :

```
3.5
5.0
```

Quand un `float` participe au calcul, le résultat est un `float`.
C'est pour ça que `2.5 + 2.5` donne `5.0` et pas `5`.

### ✋ Mini-question 2

Qu'affiche chaque ligne ?

```python
print(10 - 4)
print(3 * 5)
print(9 / 3)
print(1.5 + 1)
```

<details>
<summary>Réponse</summary>

```
6
15
3.0
2.5
```

- `9 / 3` donne `3.0` (et pas `3`), parce que `/` donne toujours un `float`.
- `1.5 + 1` donne `2.5`, parce qu'il y a un `float` dans le calcul.

</details>

---

## 7. Les nombres dans les variables

On peut ranger des nombres dans des boîtes, exactement comme du texte. **Mais sans guillemets !**

### Exemple A : ranger et afficher

```python
age = 25
print(age)
```

Résultat : `25`

### Exemple B : calculer avec des variables

```python
prix_pain = 500
prix_lait = 1200
total = prix_pain + prix_lait
print(total)
```

Résultat : `1700`

**Pas à pas :**

| Ligne | Ce que fait Python | Mémoire |
|---|---|---|
| 1 | Range `500` dans `prix_pain` | `prix_pain → 500` |
| 2 | Range `1200` dans `prix_lait` | `prix_pain → 500`, `prix_lait → 1200` |
| 3 | Regarde **à droite** du `=` : ouvre `prix_pain` (500), ouvre `prix_lait` (1200), calcule `500 + 1200 = 1700`. **Ensuite seulement**, il range `1700` dans `total`. | `… total → 1700` |
| 4 | Affiche le contenu de `total` | Écran : `1700` |

> 🧠 **À retenir :** avec `=`, Python **calcule d'abord tout ce qui est à droite**, puis il range le **résultat** dans la boîte à gauche.

### Exemple C : utiliser une variable pour se calculer elle-même

```python
age = 25
age = age + 1
print(age)
```

Résultat : `26`

Ça paraît bizarre ? En maths, `age = age + 1` est impossible. Mais souviens-toi : en Python, `=` n'est pas « égal », c'est « **range** ».

**Pas à pas pour la ligne 2 :**
1. Python regarde **à droite** : `age + 1`.
2. Il ouvre la boîte `age` et trouve `25`.
3. Il calcule `25 + 1 = 26`.
4. Il range `26` dans la boîte `age`. Le `25` est écrasé.

C'est ce qui se passe à ton anniversaire : on prend l'âge actuel et on ajoute 1. 🎂

### Exemple D : un calcul plus long, découpé en étapes

```python
prix_un_ticket = 1500
nombre_tickets = 3
prix_total = prix_un_ticket * nombre_tickets
print(prix_total)
```

Résultat : `4500`

Les noms de variables **expliquent** le calcul : on comprend tout de suite ce que fait le programme.
C'est une habitude de professionnel.

### ✋ Mini-question 3

Qu'affiche ce programme ? Fais le tableau de la mémoire si tu veux.

```python
points = 10
points = points + 5
points = points * 2
print(points)
```

<details>
<summary>Réponse</summary>

`30`

| Ligne | Calcul à droite | Boîte `points` |
|---|---|---|
| 1 | – | `10` |
| 2 | `10 + 5 = 15` | `15` |
| 3 | `15 * 2 = 30` | `30` |

</details>

---

## 8. Le `+` avec du texte : il COLLE

Le `+` ne fait pas la même chose selon le **type** des valeurs :

```python
print(3 + 2)
print("3" + "2")
print("Ali" + "ance")
```

Résultat :

```
5
32
Aliance
```

- Avec deux **nombres**, `+` **additionne** : `3 + 2` donne `5`.
- Avec deux **textes**, `+` **colle** les textes bout à bout : `"3" + "2"` donne `"32"`.

Coller deux textes, ça s'appelle une **concaténation**.

Ta réponse `32` de la leçon 1 existe bien en Python, mais c'est `"3" + "2"` (deux textes collés) qui la donne, et non `"3 + 2"`.

**Attention aux espaces :** `+` ne met **pas** d'espace tout seul.

```python
prenom = "Alliance"
print("Salut" + prenom)
print("Salut " + prenom)
```

Résultat :

```
SalutAlliance
Salut Alliance
```

La 2e ligne a un espace **à l'intérieur des guillemets**, après « Salut ». C'est lui qui s'affiche.

---

## 9. Comment demander son type à une valeur : `type()`

Python a une fonction qui donne le type d'une valeur : **`type()`**.

```python
print(type(5))
print(type(2.5))
print(type("5"))
```

Résultat :

```
<class 'int'>
<class 'float'>
<class 'str'>
```

**Chaque morceau de la ligne 1 :**
- `type(5)` : « Python, quel est le type de `5` ? » La réponse est `int`.
- `print(...)` : affiche cette réponse.
- On a donc **une fonction dans une fonction**. Python fait d'abord celle de l'intérieur (`type`), puis celle de l'extérieur (`print`). C'est comme les poupées russes : on commence par celle du milieu.
- `<class 'int'>` : c'est la façon dont Python écrit « c'est un `int` ». Le mot `class` veut dire « famille ». Ignore les `< >`, retiens juste le mot entre les apostrophes.

On peut aussi l'utiliser avec une variable :

```python
age = 25
print(type(age))
```

Résultat : `<class 'int'>`. Python regarde ce qu'il y a dans la boîte, puis il donne son type.

**À quoi ça sert ?** C'est un outil de **détective**. Quand ton programme fait quelque chose de bizarre, tu peux vérifier si une boîte contient bien le type que tu crois.

---

## 10. Contre-exemples : ce qui NE marche PAS (et pourquoi)

### Erreur 1 : mélanger texte et nombre avec `+`

```python
print("3" + 2)
```

```
TypeError: can only concatenate str (not "int") to str
```

Traduction : « Erreur de type : on peut seulement coller (concaténer) un `str` à un `str` (pas un `int`). »

**Pourquoi ?** Python voit un texte d'un côté et un nombre de l'autre. Il ne sait pas s'il doit additionner ou coller.
Plutôt que de deviner (et peut-être se tromper), il **s'arrête** et te le dit.
C'est une bonne chose : un programme qui devine au hasard, c'est dangereux (imagine une banque qui fait ça avec ton argent !).

### Erreur 2 : un nombre « déguisé » en texte

```python
age = "25"
print(age + 1)
```

```
TypeError: can only concatenate str (not "int") to str
```

Ici, le piège est **caché**. À la ligne 1, `"25"` est entre guillemets, donc c'est un **texte**, pas un nombre.
Ce genre d'erreur arrive souvent. C'est exactement dans ces cas-là que `print(type(age))` t'aide à comprendre.

### Erreur 3 : écrire `x` pour multiplier

```python
print(3 x 4)
```

```
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

Python ne connaît pas `x` comme opérateur. La multiplication s'écrit `*`.
(Python propose « Peut-être as-tu oublié une virgule ? ». Ici il se trompe de piste : ses suggestions sont des **pistes**, pas des certitudes. C'est toi qui réfléchis.)

### Erreur 4 : diviser par zéro

```python
print(5 / 0)
```

```
ZeroDivisionError: division by zero
```

Comme en maths, on ne peut pas diviser par zéro. Python s'arrête avec une erreur spéciale.

### ✋ Mini-question 4

Pour chaque programme : est-ce qu'il marche ? Si oui, qu'affiche-t-il ? Si non, quelle erreur ?

```python
# Programme A
print("5" + "5")

# Programme B
print(5 + 5)

# Programme C
nombre = "5"
print(nombre + 5)
```

<details>
<summary>Réponse</summary>

- **A** marche et affiche `55` (deux textes collés).
- **B** marche et affiche `10` (deux nombres additionnés).
- **C** ne marche **pas** : `TypeError`. `nombre` contient le texte `"5"`, et on essaie de lui ajouter le nombre `5`.

</details>

---

## 11. Lexique (les mots nouveaux de la leçon)

| Mot | Signification simple |
|---|---|
| **Type** | La « famille » d'une valeur. Il dit ce qu'on peut faire avec elle. |
| **`int`** | Nombre entier, sans virgule : `5`, `-12`. |
| **`float`** | Nombre à virgule, écrit avec un **point** : `2.5`, `3.0`. |
| **`str`** | Texte (chaîne de caractères), toujours entre guillemets : `"Bonjour"`, `"5"`. |
| **Opérateur** | Un symbole qui fait une opération : `+`, `-`, `*`, `/`. |
| **Concaténation** | Coller deux textes bout à bout avec `+`. |
| **`type()`** | Fonction qui donne le type d'une valeur. |
| **`TypeError`** | Erreur : « tu essaies de faire quelque chose qui n'a pas de sens avec ce type ». |
| **`ZeroDivisionError`** | Erreur : division par zéro. |

---

## 12. Résumé en 7 phrases

1. Chaque valeur a un **type** : `int` (entier), `float` (à virgule) ou `str` (texte).
2. **Entre guillemets = toujours du texte**, même si ce sont des chiffres : `"5"` n'est pas un nombre.
3. Dans un nombre à virgule, on met un **point** : `2.5`, jamais `2,5`.
4. Les opérateurs : `+` `-` `*` `/`. La division `/` donne toujours un `float`.
5. Avec `=`, Python **calcule d'abord la droite**, puis range le résultat à gauche (`age = age + 1` marche).
6. `+` **additionne** des nombres, mais **colle** des textes. Mélanger les deux donne une `TypeError`.
7. `type(valeur)` dit le type d'une valeur. C'est l'outil du détective.

---

## Exercice

Crée le fichier `exercices/lecon03.py`.

### Partie 1 : la course au marché

Tu vas au marché. Écris un programme qui :

1. Crée une variable pour le **prix d'un kilo de riz** : `2500` (francs).
2. Crée une variable pour le **nombre de kilos** que tu achètes : `3`.
3. Crée une variable pour le **prix d'une bouteille d'huile** : `4000`.
4. Calcule le **prix du riz** (prix d'un kilo × nombre de kilos) et range-le dans une variable.
5. Calcule le **total à payer** (riz + huile) et range-le dans une variable.
6. Affiche le prix du riz, puis le total.

Choisis des **noms de variables clairs** (règles de la leçon 2).

**Résultat attendu :**

```
7500
11500
```

### Partie 2 : l'argent qui reste

7. Crée une variable pour l'**argent que tu as dans ta poche** : `20000`.
8. Calcule ce qu'il te **reste** après avoir payé le total, et affiche-le.
9. Le vendeur te fait une **remise** : il divise le total par 2 (c'est une promo !).
   Calcule le total après la remise et affiche-le.
   **Avant d'exécuter**, écris en commentaire (avec `#`) ce que tu penses voir s'afficher, et pourquoi.

### Partie 3 : le détective des types (défi)

10. Affiche le **type** de trois de tes variables avec `type()`.
11. Crée une variable `quantite = "3"` (avec les guillemets !) et essaie de l'utiliser dans un calcul avec un nombre.
    Lance le programme et **copie le message d'erreur**.
12. Réponds à ces questions dans ta réponse :
    - Quel est le nom de l'erreur ?
    - Pourquoi Python refuse-t-il ce calcul ?
    - Comment l'as-tu repéré ? Comment pourrais-tu le vérifier avec `type()` ?
13. Corrige ton code pour que tout marche.

⚠️ N'utilise **que** ce qu'on a vu dans les leçons 1, 2 et 3. Si tu es bloqué, demande un indice.

**Rappel :** fais des commits pendant que tu travailles, par exemple après chaque partie.

Quand tu as fini, dis « j'ai fini ».

---

## Questions de vérification (à la fin de la correction)

1. Quelle est la différence entre `5`, `5.0` et `"5"` ?
2. Pourquoi `print(8 / 2)` affiche-t-il `4.0` et pas `4` ?
3. Que fait `+` avec deux nombres ? Et avec deux textes ? Et avec un texte et un nombre ?
4. Explique pas à pas ce que fait Python avec la ligne `argent = argent - 1000`.
