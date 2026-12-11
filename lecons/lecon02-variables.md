# Leçon 2 : les variables (des boîtes avec une étiquette)

---

## 0. Petite révision de la leçon 1 (5 minutes)

Réponds dans ta tête (ou sur une feuille) **avant** de lire la suite.

1. Que fait `print("Bonjour")` ?
2. Dans quel ordre Python lit-il les lignes d'un fichier ?
3. Qu'affiche `print("10 + 5")` ?

<details>
<summary>Clique ici pour vérifier tes réponses</summary>

1. Il affiche le texte `Bonjour` à l'écran.
2. De haut en bas, une ligne après l'autre.
3. Il affiche `10 + 5`. C'est du texte, car c'est entre guillemets, donc Python ne calcule rien.

</details>

Si tu as eu une seule erreur, relis la leçon 1 avant de continuer. Ce n'est pas grave, c'est comme ça qu'on apprend.

---

## 1. Le problème à résoudre

Imagine que tu écris un programme qui dit bonjour à quelqu'un **trois fois** :

```python
print("Bonjour Alliance")
print("Comment vas-tu Alliance ?")
print("Au revoir Alliance")
```

Ça marche. Mais maintenant, ton ami **Jonas** veut utiliser ton programme.
Tu dois changer « Alliance » en « Jonas » **à 3 endroits**.

Si ton programme avait 100 lignes avec le prénom écrit 50 fois, il faudrait le changer 50 fois.
Et si tu en oublies un seul, le programme affiche le mauvais prénom. 😬

👉 **Il nous faut un moyen d'écrire le prénom UNE SEULE FOIS, puis de le réutiliser partout.**

C'est exactement à ça que sert une **variable**.

---

## 2. C'est quoi une variable ? (avec des mots simples)

**Une variable, c'est une boîte avec une étiquette, dans laquelle on range une information.**

- L'**étiquette**, c'est le **nom** de la variable (par exemple `prenom`).
- Le **contenu** de la boîte, c'est la **valeur** (par exemple `"Alliance"`).

Quand on veut l'information, on ne la réécrit pas : on dit simplement le nom de la boîte,
et Python va regarder ce qu'il y a dedans.

---

## 3. L'analogie : les casiers de l'école

Imagine un mur de casiers dans une école. Chaque casier a une **étiquette** collée dessus.

```
 ┌──────────────┐
 │   prenom     │  ← l'étiquette (le nom)
 ├──────────────┤
 │  "Alliance"  │  ← ce qu'il y a dedans (la valeur)
 └──────────────┘
```

- Pour **ranger** quelque chose, tu choisis une étiquette et tu mets un objet dedans.
- Pour **retrouver** l'objet, tu n'as pas besoin de le décrire : tu dis juste « ouvre le casier `prenom` ».
- Tu peux **changer** l'objet dans le casier : tu enlèves l'ancien et tu mets un nouveau.
  L'étiquette, elle, reste la même.

L'**ordinateur**, c'est ce mur de casiers. Ces casiers sont dans la **mémoire** de l'ordinateur.

---

## 4. Le premier exemple, tout petit

```python
prenom = "Alliance"
print(prenom)
```

Résultat affiché :

```
Alliance
```

### 4.1 Chaque morceau expliqué, symbole par symbole

**Ligne 1 : `prenom = "Alliance"`**

| Morceau | Ce que c'est | Ce que ça veut dire |
|---|---|---|
| `prenom` | Le **nom** de la variable | C'est l'étiquette de la boîte. C'est **toi** qui choisis ce nom. |
| (espace) | Un espace | Il n'est pas obligatoire, mais il rend le code plus facile à lire. Les pros mettent toujours un espace avant et après le `=`. |
| `=` | Le signe **d'affectation** | ⚠️ **Ce n'est PAS « égal » comme en maths !** Il veut dire : « **range** ce qui est à droite dans la boîte dont le nom est à gauche ». |
| `"Alliance"` | La **valeur** | C'est du texte (entre guillemets, comme à la leçon 1). C'est ce qu'on range dans la boîte. |

On lit cette ligne comme ceci, **de droite à gauche** :
> « Prends le texte `"Alliance"` et range-le dans une boîte appelée `prenom`. »

Ranger une valeur dans une variable, ça s'appelle **affecter** une valeur (ou faire une **affectation**).

**Ligne 2 : `print(prenom)`**

| Morceau | Ce que c'est | Ce que ça veut dire |
|---|---|---|
| `print` | La fonction que tu connais | « Affiche à l'écran ». |
| `(` `)` | Les parenthèses | Elles contiennent ce qu'on donne à `print`. |
| `prenom` | Le nom de la variable, **SANS guillemets** | Python comprend : « va voir dans la boîte `prenom` et affiche ce qu'il y a dedans ». |

### 4.2 Ce que fait Python, pas à pas

Suivons Python comme si on était dans sa tête :

1. **Python lit la ligne 1.** Il voit un `=`. Il regarde d'abord à **droite** : le texte `"Alliance"`.
   Il crée une boîte, colle l'étiquette `prenom` dessus et met `"Alliance"` dedans.
   **Rien ne s'affiche à l'écran.** Ranger quelque chose dans une boîte, ça ne montre rien.

   ```
   Mémoire :   prenom → "Alliance"
   ```

2. **Python lit la ligne 2.** Il voit `print(prenom)`. `prenom` n'a pas de guillemets,
   donc ce n'est pas du texte : c'est un **nom**. Python cherche une boîte qui s'appelle `prenom`.
   Il la trouve, regarde dedans, voit `"Alliance"`, et l'affiche.

   ```
   Écran :     Alliance
   ```

### ✋ Mini-question 1 (réponds avant de continuer)

Combien de lignes s'affichent à l'écran quand on exécute ce programme ? Pourquoi pas 2 ?

<details>
<summary>Réponse</summary>

**Une seule ligne** (`Alliance`). La ligne 1 range une valeur dans une boîte, et ça n'affiche rien.
Seul `print` affiche quelque chose.

</details>

---

## 5. LE point le plus important : avec ou sans guillemets ?

C'est **la** différence à bien comprendre aujourd'hui. Regarde :

```python
prenom = "Alliance"
print(prenom)
print("prenom")
```

Résultat :

```
Alliance
prenom
```

**Pourquoi ?**

| Code | Python comprend… | Affiche |
|---|---|---|
| `print(prenom)` | Pas de guillemets → c'est un **nom de boîte** → « montre ce qu'il y a DANS la boîte » | `Alliance` |
| `print("prenom")` | Des guillemets → c'est du **texte** → « affiche ces lettres telles quelles » | `prenom` |

Analogie : si je te dis **« montre-moi ta trousse »**, tu ouvres ta trousse et tu me montres les stylos.
Si je te dis **« écris le mot "trousse" »**, tu écris les lettres t-r-o-u-s-s-e.
C'est la même différence.

> 🧠 **À retenir :** des guillemets → du texte affiché tel quel.
> Pas de guillemets → un nom : Python va chercher ce qu'il y a dans la boîte.

### ✋ Mini-question 2

```python
ville = "Kinshasa"
print("ville")
print(ville)
```

Qu'est-ce qui s'affiche ? Écris les 2 lignes.

<details>
<summary>Réponse</summary>

```
ville
Kinshasa
```

La 1re ligne a des guillemets, donc elle affiche le mot `ville`.
La 2e ligne n'en a pas, donc elle affiche le contenu de la boîte : `Kinshasa`.

</details>

---

## 6. Plusieurs exemples (du plus simple au moins simple)

### Exemple A : plusieurs boîtes

```python
prenom = "Alliance"
ville = "Kinshasa"
langage = "Python"
print(prenom)
print(ville)
print(langage)
```

Résultat :

```
Alliance
Kinshasa
Python
```

Python crée 3 boîtes (lignes 1 à 3) sans rien afficher, puis il affiche leur contenu (lignes 4 à 6).

```
Mémoire :   prenom  → "Alliance"
            ville   → "Kinshasa"
            langage → "Python"
```

### Exemple B : réutiliser la même boîte plusieurs fois

```python
plat = "fufu"
print(plat)
print(plat)
print(plat)
```

Résultat :

```
fufu
fufu
fufu
```

On a écrit `"fufu"` **une seule fois**, et on l'a utilisé **3 fois**.
C'est la solution au problème de la section 1 !

### Exemple C : changer le contenu d'une boîte (réaffecter)

```python
humeur = "content"
print(humeur)
humeur = "fatigué"
print(humeur)
```

Résultat :

```
content
fatigué
```

**Pas à pas :**

| Ligne | Ce que fait Python | Contenu de la boîte `humeur` | Écran |
|---|---|---|---|
| 1 | Crée la boîte `humeur` et met `"content"` dedans | `"content"` | (rien) |
| 2 | Affiche le contenu de `humeur` | `"content"` | `content` |
| 3 | **Jette** l'ancien contenu et met `"fatigué"` à la place | `"fatigué"` | (rien) |
| 4 | Affiche le contenu de `humeur` | `"fatigué"` | `fatigué` |

> 🧠 **À retenir :** une boîte ne contient **qu'une seule valeur à la fois**.
> Quand on range une nouvelle valeur, l'ancienne est **perdue**, remplacée.
> C'est pour ça qu'on l'appelle une **variable** : son contenu peut **varier** (changer).

### Exemple D : copier le contenu d'une boîte dans une autre

```python
a = "pomme"
b = a
print(b)
```

Résultat :

```
pomme
```

**Pas à pas :**
1. Ligne 1 : la boîte `a` reçoit `"pomme"`.
2. Ligne 2 : Python regarde à **droite** du `=`. Il voit `a` sans guillemets, donc c'est une boîte.
   Il regarde dedans, trouve `"pomme"`, et range une **copie** de `"pomme"` dans une nouvelle boîte `b`.
3. Ligne 3 : affiche le contenu de `b`, donc `pomme`.

### ✋ Mini-question 3

```python
fruit = "mangue"
fruit = "banane"
print(fruit)
```

Qu'est-ce qui s'affiche ? Une ligne ou deux ?

<details>
<summary>Réponse</summary>

Une seule ligne : `banane`. Il n'y a qu'un seul `print`. Au moment où il s'exécute,
la boîte contient `"banane"`, car `"mangue"` a été remplacée à la ligne 2.

</details>

---

## 7. Contre-exemples : ce qui NE marche PAS (et pourquoi)

Faire des erreurs exprès, c'est la meilleure façon d'apprendre à les reconnaître.

### Erreur 1 : utiliser une boîte avant de l'avoir créée

```python
print(prenom)
prenom = "Alliance"
```

Python lit **de haut en bas**. À la ligne 1, la boîte `prenom` n'existe **pas encore**.

```
NameError: name 'prenom' is not defined
```

Traduction : « Erreur de nom : le nom `prenom` n'est pas défini. »
En clair : « Je ne connais aucune boîte qui s'appelle `prenom` ! »

### Erreur 2 : une faute de frappe dans le nom

```python
prenom = "Alliance"
print(prenon)
```

```
NameError: name 'prenon' is not defined
```

Pour Python, `prenom` et `prenon` sont **deux noms totalement différents**.
Il ne devine jamais ce que tu voulais dire : il fait exactement ce qui est écrit (comme le robot cuisinier de la leçon 1).

### Erreur 3 : les majuscules comptent

```python
prenom = "Alliance"
print(Prenom)
```

```
NameError: name 'Prenom' is not defined
```

`prenom` (avec un petit p) et `Prenom` (avec un grand P) sont **deux noms différents**.
On dit que Python est **sensible à la casse**. La « casse », c'est le fait d'écrire en majuscules ou en minuscules.

### Erreur 4 : mettre la valeur à gauche

```python
"Alliance" = prenom
```

```
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

Traduction : « On ne peut pas ranger quelque chose dans une valeur écrite telle quelle. »
(La fin du message parle de `==`. C'est un autre symbole qu'on verra plus tard, avec les conditions. Ignore-le pour l'instant.)

Le `=` range toujours **ce qui est à droite** dans **la boîte à gauche**.
Ici, à gauche il y a du texte, pas un nom de boîte. On ne peut pas ranger quelque chose dans du texte.
C'est comme essayer de ranger ta trousse… dans le mot « trousse » écrit sur un papier.

### Erreur 5 : oublier les guillemets autour du texte

```python
prenom = Alliance
```

```
NameError: name 'Alliance' is not defined
```

Sans guillemets, Python croit que `Alliance` est **le nom d'une autre boîte**.
Il la cherche, ne la trouve pas, et s'arrête.

### ✋ Mini-question 4

Pourquoi l'erreur 5 dit `NameError` et pas `SyntaxError` ?
(Indice : relis ce que Python pense quand il voit un mot **sans** guillemets.)

<details>
<summary>Réponse</summary>

Parce que la phrase est bien écrite : `nom = autre_nom` est une forme correcte en Python, donc il n'y a pas d'erreur de syntaxe.
Le problème, c'est que Python cherche une boîte appelée `Alliance` et qu'elle n'existe pas.
C'est donc une erreur de **nom**.

</details>

---

## 8. Les règles pour choisir un nom de variable

### Les règles obligatoires (sinon Python affiche une erreur)

| Règle | ✅ Correct | ❌ Interdit | Pourquoi interdit |
|---|---|---|---|
| Seulement des lettres, des chiffres et le tiret bas `_` | `ma_ville` | `ma-ville` | Python lit `-` comme un « moins » (une soustraction) |
| Pas d'espace | `ma_ville` | `ma ville` | Python croit voir deux noms séparés |
| Ne commence pas par un chiffre | `ville2` | `2ville` | Python croit que c'est un nombre |
| Pas un mot réservé de Python | `classe_eleve` | `class` | Python utilise déjà ce mot pour autre chose |

Le **tiret bas** `_` (touche 8 sur un clavier AZERTY) sert à remplacer l'espace entre deux mots.

### Les bonnes pratiques des professionnels (Python ne t'oblige pas, mais fais-le toujours)

1. **Des noms qui veulent dire quelque chose.** `prenom` plutôt que `p` ou `x`.
   Dans 6 mois, toi ou un collègue devez comprendre le code sans deviner.
2. **Tout en minuscules, mots séparés par `_`** : `ville_natale`, `nom_complet`.
   Cette façon d'écrire s'appelle le **snake_case** (« écriture serpent », car le `_` ressemble à un serpent par terre 🐍).
   C'est la règle officielle de Python, écrite dans un document appelé **PEP 8**.
3. **Pas d'accents dans les noms** : écris `prenom`, pas `prénom`.
   Python accepte les accents, mais les pros les évitent pour ne pas avoir de problèmes avec les claviers étrangers.
   (Dans le **texte entre guillemets**, les accents sont parfaits : `"première leçon"`.)
4. **Un espace avant et après le `=`** : `ville = "Kinshasa"`, pas `ville="Kinshasa"`.

### ✋ Mini-question 5

Lesquels de ces noms sont **interdits** par Python ? Lesquels sont autorisés mais **mal choisis** ?

`age`, `mon age`, `1er_prenom`, `x`, `nom_de_famille`, `NomDeFamille`, `nom-famille`

<details>
<summary>Réponse</summary>

- **Interdits :** `mon age` (espace), `1er_prenom` (commence par un chiffre), `nom-famille` (tiret `-`).
- **Autorisés mais mal choisis :** `x` (on ne sait pas ce qu'il contient) et `NomDeFamille` (pas en snake_case).
- **Bien choisis :** `age`, `nom_de_famille`.

</details>

---

## 9. Lexique (les mots nouveaux de la leçon)

| Mot | Signification simple |
|---|---|
| **Variable** | Une boîte avec une étiquette (un nom), qui contient une valeur. |
| **Nom de variable** | L'étiquette de la boîte. On le choisit nous-mêmes. |
| **Valeur** | Ce qu'on range dans la boîte (par exemple `"Alliance"`). |
| **Affectation** | Ranger une valeur dans une variable avec `=`. |
| **`=`** | « Range ce qui est à droite dans la boîte à gauche ». Ce n'est pas le « égal » des maths. |
| **Réaffecter** | Mettre une nouvelle valeur dans une boîte qui existe déjà. L'ancienne valeur est perdue. |
| **Mémoire** | L'endroit de l'ordinateur où sont rangées les boîtes pendant que le programme tourne. |
| **`NameError`** | Erreur : « je ne connais pas ce nom ». Souvent une faute de frappe, une boîte pas encore créée ou des guillemets oubliés. |
| **Sensible à la casse** | Python fait la différence entre majuscules et minuscules (`prenom` ≠ `Prenom`). |
| **snake_case** | La façon d'écrire les noms en Python : minuscules + `_` (`ville_natale`). |
| **PEP 8** | Le guide officiel des bonnes pratiques d'écriture en Python. |

---

## 10. Résumé en 6 phrases

1. Une variable est une **boîte avec un nom** qui contient une **valeur**.
2. `nom = valeur` **range** la valeur dans la boîte. Ça n'affiche rien.
3. `print(nom)` (**sans** guillemets) affiche **le contenu** de la boîte.
   `print("nom")` (**avec** guillemets) affiche **le mot** lui-même.
4. Une boîte ne contient qu'**une valeur à la fois**. Si on en range une nouvelle, l'ancienne disparaît.
5. Il faut **créer** la boîte **avant** de l'utiliser, sinon on obtient une `NameError`.
6. Les noms : minuscules, `_` entre les mots, pas d'espace, pas de chiffre au début, et un sens clair.

---

## Exercice

Crée le fichier `exercices/lecon02.py`.

### Partie 1 : ta carte d'identité

1. Crée **4 variables** avec des noms bien choisis (règles de la section 8) qui contiennent :
   - ton prénom,
   - ta ville,
   - le langage que tu apprends,
   - ton plat préféré.
2. Affiche le contenu des 4 variables avec `print`, une par ligne.

### Partie 2 : le changement

3. Après tes 4 `print`, **change** le contenu de la variable du plat préféré pour mettre un autre plat.
4. Affiche à nouveau cette variable.

**Résultat attendu** (avec tes propres valeurs) :

```
Alliance
Kinshasa
Python
<ton plat préféré>
<ton autre plat>
```

### Partie 3 : le détective d'erreurs (défi)

5. Ajoute à la fin une ligne qui affiche une variable avec une **faute de frappe** dans son nom.
   Lance le programme, puis **copie le message d'erreur**.
6. Réponds dans ta tête ou sur une feuille :
   - Quel est le nom de l'erreur ?
   - Sur quelle ligne Python dit-il que l'erreur se trouve ?
   - Est-ce que les lignes **avant** l'erreur se sont affichées ? Pourquoi ?
7. Corrige la faute de frappe, puis vérifie que tout marche.

⚠️ N'utilise **que** ce qu'on a vu dans les leçons 1 et 2. Si tu es bloqué, demande un indice.

N'oublie pas de faire un commit et un push quand tu as fini (et aussi pendant que tu travailles, si tu passes plus de 20-30 minutes).

Quand tu as fini, dis « j'ai fini ».

---

## Questions de vérification (à la fin de la correction)

1. Explique avec tes mots ce que fait le signe `=` en Python. Pourquoi ce n'est pas le « égal » des maths ?
2. Quelle est la différence entre `print(ville)` et `print("ville")` ?
3. Que se passe-t-il si on range une nouvelle valeur dans une variable qui en contenait déjà une ?
4. Donne 2 raisons pour lesquelles Python peut afficher une `NameError`.
