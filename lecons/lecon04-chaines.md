# Leçon 4 : les chaînes de caractères (fabriquer de belles phrases)

---

## 0. Petite révision des leçons 1 à 3 (5 à 10 minutes)

Réponds **sur une feuille**, sans exécuter le code, **avant** d'ouvrir les réponses.

**Question 1.** Qu'affiche ce programme ? Combien de boîtes y a-t-il en mémoire ?

```python
argent = 5000
argent = argent - 1000
argent = argent - 500
print(argent)
```

**Question 2.** Tu as 10000 francs et tu paies 3500 francs. Quelle ligne calcule ce qu'il te reste ?

```python
reste = 3500 - 10000    # ligne A
reste = 10000 - 3500    # ligne B
```

**Question 3.** Qu'affiche chaque ligne ?

```python
print("4" + "4")
print(4 + 4)
print(4 / 4)
```

<details>
<summary>Clique ici pour vérifier tes réponses</summary>

1. `3500`. Il y a **une seule** boîte, `argent`. Elle contient d'abord 5000, puis 4000, puis 3500.
   À droite du `=`, on lit la boîte. À gauche, on remplit **la même** boîte.
2. La ligne **B** : ce que j'ai, moins ce que je paie. La ligne A donnerait `-6500`, un nombre négatif : ce n'est pas logique ici.
3. `44` (deux textes collés), puis `8` (deux nombres additionnés), puis `1.0` (la division `/` donne toujours un `float`).

</details>

---

## 1. Le problème à résoudre

Dans la leçon 3, ton programme affichait ceci :

```
12500
7500
```

Toi, tu sais ce que ces nombres veulent dire. Mais une autre personne ? Elle ne comprend rien !
Elle préférerait lire :

```
Total à payer : 12500 francs
Il te reste 7500 francs
```

Il faut donc **mélanger du texte et des valeurs** dans une même phrase.
C'est ce que tu vas apprendre aujourd'hui.

---

## 2. Rappel : c'est quoi une chaîne de caractères ?

**Une chaîne de caractères, c'est du texte entre guillemets.** Son type est `str`.

Un **caractère**, c'est **un seul** signe : une lettre, un chiffre, un espace, un point, un `!`…
Une **chaîne**, c'est plusieurs caractères accrochés à la suite, comme les perles d'un collier.

Voici le collier de `"Riz 5!"` :

```
R  i  z  (espace)  5  !
1  2  3     4      5  6
```

Il y a **6** perles. **L'espace est une perle aussi**, même si on ne le voit pas !

---

## 3. Première méthode : coller avec `+` (et ses problèmes)

Tu connais déjà cette méthode, la **concaténation** :

```python
prenom = "Awa"
print("Bonjour " + prenom + " !")
```

Résultat :

```
Bonjour Awa !
```

Ça marche, mais il y a deux problèmes.

**Problème 1 : il faut penser aux espaces.** Si tu oublies l'espace après `Bonjour`, tu obtiens `BonjourAwa !`.

**Problème 2 : ça ne marche pas avec un nombre.**

```python
age = 10
print("Age : " + age)
```

```
TypeError: can only concatenate str (not "int") to str
```

Tu connais cette erreur : Python refuse de coller un texte et un nombre.

Il existe une méthode bien plus simple. Les professionnels l'utilisent tous les jours.

---

## 4. La bonne méthode : la f-string

### L'analogie : le formulaire à trous

Imagine une carte d'invitation déjà imprimée :

> Bonjour ________ , tu as ________ ans.

Le texte est déjà écrit. Il reste seulement à **remplir les trous**.

Une **f-string**, c'est exactement ça : un texte avec des **trous**, que Python remplit avec le contenu de tes boîtes.
(`f` vient de *formatted*, « mis en forme », et `string` veut dire « chaîne ».)

### Le premier exemple

```python
prenom = "Awa"
print(f"Bonjour {prenom} !")
```

Résultat :

```
Bonjour Awa !
```

### Chaque morceau de la ligne 2

| Morceau | Ce que c'est | Ce que ça veut dire |
|---|---|---|
| `print(` | La fonction d'affichage | « Affiche ce qui suit. » |
| `f` | La lettre f, **collée** au guillemet | « Attention Python, ce texte a des trous à remplir ! » |
| `"` | Le guillemet ouvrant | Le texte commence. |
| `Bonjour ` | Du texte normal (avec un espace à la fin) | Affiché tel quel. |
| `{` | L'accolade ouvrante | Le trou commence. |
| `prenom` | Le nom d'une variable | « Va lire cette boîte. » |
| `}` | L'accolade fermante | Le trou est fini. |
| ` !` | Du texte normal | Affiché tel quel. |
| `"` | Le guillemet fermant | Le texte est fini. |
| `)` | La parenthèse fermante | L'instruction est finie. |

**Où sont les accolades sur le clavier ?** Sur un clavier français (AZERTY) : `AltGr` + `4` pour `{`, et `AltGr` + `=` pour `}`.
Sur un clavier anglais (QWERTY) : `Maj` + `[` et `Maj` + `]`.

### Pas à pas

1. Ligne 1 : Python range `"Awa"` dans la boîte `prenom`.
2. Ligne 2 : Python voit le `f`. Il sait qu'il doit chercher des trous `{ }`.
3. Il trouve `{prenom}`. Il ouvre la boîte `prenom` et lit `Awa`.
4. Il met `Awa` à la place du trou. Le texte devient `Bonjour Awa !`.
5. `print` affiche ce texte.

> 🧠 **À retenir :** un `f` devant les guillemets, et les variables entre accolades `{ }`.

### ✋ Mini-question 1

Qu'affiche ce programme ?

```python
ville = "Goma"
print(f"J'habite à {ville}.")
```

<details>
<summary>Réponse</summary>

`J'habite à Goma.` Python remplace le trou `{ville}` par le contenu de la boîte. Les accolades ne s'affichent pas.

</details>

---

## 5. D'autres exemples, du plus simple au moins simple

### Exemple A : avec un nombre

```python
age = 10
print(f"Tu as {age} ans.")
```

Résultat : `Tu as 10 ans.`

**Pas de `TypeError` !** Dans un trou, Python transforme lui-même la valeur en texte.
Tu peux donc y mettre un `int`, un `float` ou un `str`.

### Exemple B : plusieurs trous

```python
prenom = "Awa"
age = 10
print(f"{prenom} a {age} ans.")
```

Résultat : `Awa a 10 ans.`

Python remplit les trous **de gauche à droite**. Tu peux en mettre autant que tu veux.

### Exemple C : un calcul dans le trou

```python
prix = 500
nombre = 3
print(f"Total : {prix * nombre} francs")
```

Résultat : `Total : 1500 francs`

Python **calcule d'abord** ce qu'il y a dans le trou (`500 * 3 = 1500`), puis il écrit le résultat.

### Exemple D : ranger la phrase dans une boîte

```python
prenom = "Awa"
message = f"Bienvenue {prenom} !"
print(message)
```

Résultat : `Bienvenue Awa !`

Une f-string donne un `str` comme les autres. On peut donc la ranger dans une variable.

### ⚠️ Dans le trou ou en dehors ?

```python
print(f"2 + 3 = {2 + 3}")
```

Résultat : `2 + 3 = 5`

- `2 + 3 = ` est **en dehors** du trou : c'est du texte, affiché tel quel.
- `{2 + 3}` est **dans** le trou : Python calcule.

### ✋ Mini-question 2

Qu'affiche chaque `print` ?

```python
a = 4
print(f"a + 1")
print(f"{a} + 1")
print(f"{a + 1}")
```

<details>
<summary>Réponse</summary>

```
a + 1
4 + 1
5
```

- Ligne 2 : il n'y a aucun trou, donc tout est du texte.
- Ligne 3 : seul `a` est dans le trou. Le ` + 1` est du texte.
- Ligne 4 : tout le calcul est dans le trou, donc Python calcule `4 + 1`.

</details>

---

## 6. Compter les caractères : `len()`

`len` vient de *length*, « longueur ». La fonction `len()` **compte les perles du collier**.

```python
print(len("Riz"))
print(len("Riz 5!"))
print(len(""))
```

Résultat :

```
3
6
0
```

- `"Riz"` : 3 lettres, donc `3`.
- `"Riz 5!"` : l'espace, le chiffre et le `!` comptent aussi, donc `6`.
- `""` : des guillemets avec **rien** dedans. C'est une **chaîne vide**, donc `0`.

**Les guillemets ne comptent pas.** Ils disent seulement où le texte commence et où il finit.

Avec une variable :

```python
fruit = "mangue"
print(f"Le mot {fruit} a {len(fruit)} lettres.")
```

Résultat : `Le mot mangue a 6 lettres.`

`len(fruit)` donne un nombre (un `int`), et on peut le mettre dans un trou.

**À quoi ça sert ?** Par exemple, un site vérifie qu'un mot de passe contient au moins 8 caractères.

### ✋ Mini-question 3

Que donnent `len("Bon jour")` et `len("2026")` ?

<details>
<summary>Réponse</summary>

- `len("Bon jour")` donne `8` : 3 lettres + 1 espace + 4 lettres.
- `len("2026")` donne `4` : c'est un texte de 4 caractères, pas le nombre 2026.

</details>

---

## 7. Majuscules et minuscules : `.upper()` et `.lower()`

```python
fruit = "Mangue"
print(fruit.upper())
print(fruit.lower())
```

Résultat :

```
MANGUE
mangue
```

- *upper* veut dire « majuscules » ; *lower* veut dire « minuscules ».

### Chaque morceau de `fruit.upper()`

| Morceau | Ce que ça veut dire |
|---|---|
| `fruit` | La boîte qui contient le texte. |
| `.` | « Demande à ce texte de… » |
| `upper` | « …te donner sa version en majuscules. » |
| `()` | « Fais-le maintenant ! » (les parenthèses sont obligatoires) |

Une action qu'on demande à une valeur avec un point s'appelle une **méthode**.

- Une **fonction** s'écrit devant : `len(fruit)`
- Une **méthode** s'écrit derrière, avec un point : `fruit.upper()`

### ⚠️ Le grand piège : la boîte ne change pas !

```python
fruit = "Mangue"
fruit.upper()
print(fruit)
```

Résultat :

```
Mangue
```

Surprise : ce n'est pas `MANGUE` ! **Pourquoi ?**

`.upper()` fabrique une **nouvelle copie** en majuscules. Elle ne touche pas l'original.
C'est comme une **photocopieuse** : tu obtiens une nouvelle feuille, mais ta feuille de départ reste pareille.
Ici, on n'a rangé la photocopie nulle part, donc elle est perdue.

Pour la garder, il faut la **ranger** avec `=` :

```python
fruit = "Mangue"
fruit = fruit.upper()
print(fruit)
```

Résultat : `MANGUE`

**Pas à pas pour la ligne 2 :**

1. Python regarde **à droite** : il ouvre la boîte `fruit` et lit `Mangue`.
2. `.upper()` fabrique `MANGUE`.
3. Python range `MANGUE` dans **la même boîte** `fruit`. `Mangue` est écrasé.

C'est exactement comme `argent = argent - 1000` !

### ✋ Mini-question 4

Qu'affiche ce programme ?

```python
pays = "Congo"
grand = pays.upper()
print(pays)
print(grand)
```

<details>
<summary>Réponse</summary>

```
Congo
CONGO
```

La copie en majuscules est rangée dans `grand`. La boîte `pays` n'a pas changé.

</details>

---

## 8. Contre-exemples : ce qui NE marche PAS (et pourquoi)

### Erreur 1 : oublier le `f`

```python
prenom = "Awa"
print("Bonjour {prenom} !")
```

Résultat :

```
Bonjour {prenom} !
```

**Pas de message d'erreur**, mais ce n'est pas ce qu'on voulait. Sans le `f`, Python ne sait pas qu'il y a des trous : les accolades sont du texte normal.
👉 Si tu vois des accolades à l'écran, tu as sûrement oublié le `f`.

### Erreur 2 : oublier de fermer l'accolade

```python
prenom = "Awa"
print(f"Bonjour {prenom !")
```

Python affiche une `SyntaxError` : le trou est ouvert, mais jamais fermé. C'est comme une parenthèse oubliée.

### Erreur 3 : une variable qui n'existe pas dans le trou

```python
prenom = "Awa"
print(f"Bonjour {Prenom} !")
```

```
NameError: name 'Prenom' is not defined. Did you mean: 'prenom'?
```

Tu connais cette erreur : majuscule et minuscule, ce sont deux noms différents.

### Erreur 4 : compter les caractères d'un nombre

```python
print(len(2026))
```

```
TypeError: object of type 'int' has no len()
```

Traduction : « un `int` n'a pas de longueur. » `len()` compte des caractères, et un nombre n'est pas un collier de caractères.

### Erreur 5 : oublier les parenthèses de `.upper()`

```python
fruit = "Mangue"
print(fruit.upper)
```

Python affiche quelque chose de bizarre, qui commence par `<built-in method upper of str object…`.
Ce n'est pas une erreur : il te montre l'outil **au lieu de l'utiliser**. Sans `()`, l'action n'est pas lancée.

### ✋ Mini-question 5

Trouve le problème de chaque programme :

```python
# Programme A
ville = "Goma"
print("Je vis à {ville}")

# Programme B
ville = "Goma"
ville.lower()
print(ville)      # je voulais voir : goma
```

<details>
<summary>Réponse</summary>

- **A** : il manque le `f` devant les guillemets. Le programme affiche `Je vis à {ville}`.
- **B** : la copie en minuscules n'est pas rangée. Il faut écrire `ville = ville.lower()`. Le programme affiche `Goma`.

</details>

---

## 9. Lexique (les mots nouveaux de la leçon)

| Mot | Signification simple |
|---|---|
| **Caractère** | Un seul signe : une lettre, un chiffre, un espace, un `!`… |
| **f-string** | Un texte avec des trous que Python remplit : `f"Bonjour {prenom}"`. |
| **Accolades `{ }`** | Elles entourent un trou dans une f-string. |
| **`len()`** | Fonction qui compte les caractères d'un texte. |
| **Chaîne vide** | Un texte sans aucun caractère : `""`. |
| **Méthode** | Une action demandée à une valeur avec un point : `fruit.upper()`. |
| **`.upper()`** | Donne une copie du texte en MAJUSCULES. |
| **`.lower()`** | Donne une copie du texte en minuscules. |

---

## 10. Résumé en 7 phrases

1. Une chaîne est une suite de **caractères**, et l'espace en est un aussi.
2. Une **f-string** est un texte à trous : un `f` devant, et les trous entre `{ }`.
3. Dans un trou, on peut mettre une variable ou un calcul, avec du texte **ou** un nombre.
4. Sans le `f`, les accolades s'affichent telles quelles, sans message d'erreur.
5. `len(texte)` compte les caractères, mais ne marche pas avec un nombre.
6. `.upper()` et `.lower()` donnent une **copie** : l'original ne change pas.
7. Pour garder la copie, il faut la **ranger** : `fruit = fruit.upper()`.

---

## Exercice

Crée le fichier `exercices/lecon04.py`.

Fais un commit **après chaque partie**.

### Partie 1 : la carte de présentation

1. Crée trois variables : un prénom, une ville et un âge (l'âge est un **nombre**).
2. Avec des **f-strings**, affiche ces trois lignes (avec tes propres valeurs) :

```
Bonjour, je m'appelle Awa.
J'habite à Goma et j'ai 10 ans.
L'année prochaine, j'aurai 11 ans.
```

⚠️ Pour la 3e ligne, n'écris pas `11` toi-même : c'est Python qui doit le calculer.

### Partie 2 : le ticket de marché

3. Crée les variables : l'article (`"riz"`, en minuscules), le prix d'un kilo (`2500`), le nombre de kilos (`3`) et l'argent en poche (`20000`).
4. Calcule le total et l'argent qui reste, dans des variables.
5. Affiche ce ticket :

```
===== TICKET =====
Article : RIZ
3 kg x 2500 francs = 7500 francs
Il te reste 12500 francs
==================
```

⚠️ `RIZ` doit venir de ta variable `"riz"`. Si tu changes un prix ou une quantité en haut du fichier, **tout** le ticket doit se mettre à jour.

### Partie 3 : le détective des mots (défi)

6. Crée une variable `mot` qui contient `"Kinshasa"`.
7. Affiche avec une f-string : `Le mot Kinshasa contient 8 caractères.` (c'est Python qui compte !)
8. Remplace `"Kinshasa"` par `"bonjour tout le monde"`.
   **Avant d'exécuter**, écris en commentaire (`#`) le nombre que tu prévois, et pourquoi.
9. Enlève le `f` d'une de tes f-strings et exécute. Que se passe-t-il ? Est-ce que Python affiche une erreur ?
   Note ta réponse, puis **remets le `f`**.

⚠️ N'utilise **que** ce qu'on a vu dans les leçons 1 à 4. Si tu es bloqué, demande un indice.

Quand tu as fini, dis « j'ai fini », et envoie tes réponses aux questions ci-dessous **dans le chat**.

---

## Questions de vérification (à envoyer avec « j'ai fini »)

1. À quoi sert le `f` devant les guillemets ? Que se passe-t-il si on l'oublie ?
2. Pourquoi `f"Age : {age}"` marche, alors que `"Age : " + age` donne une `TypeError` (quand `age` est un nombre) ?
3. Que donne `len("a b c")` ? Explique comment tu as compté.
4. Après `nom = "Awa"` puis `nom.upper()`, que contient la boîte `nom` ? Pourquoi ?
