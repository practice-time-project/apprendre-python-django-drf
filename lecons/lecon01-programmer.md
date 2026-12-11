# Leçon 1 : qu'est-ce que programmer ?

## 1. C'est quoi, avec des mots simples ?

**Programmer, c'est écrire une liste d'instructions qu'un ordinateur va suivre, une par une, dans l'ordre.**

L'ordinateur est très rapide, mais il ne réfléchit pas. Il fait exactement ce qu'on lui écrit, ni plus ni moins.

## 2. Pourquoi ça existe ?

L'ordinateur ne comprend au fond que des 0 et des 1. Écrire en 0 et en 1, c'est presque impossible pour un humain.
Alors on a inventé des **langages de programmation**, comme **Python**. Ils ressemblent un peu à de l'anglais.

Un programme appelé **l'interpréteur Python** lit ton texte et le traduit pour l'ordinateur, ligne par ligne.

## 3. Une analogie

Imagine une **recette de cuisine** donnée à un robot cuisinier :

- La recette, c'est **ton programme**.
- Le robot, c'est **l'ordinateur**.
- Le traducteur qui lit la recette au robot, c'est **l'interpréteur Python**.

Si tu écris « casser 2 œufs » avant « prendre les œufs », le robot ne corrige pas : il suit l'ordre.
Et si tu fais une faute de frappe comme « cazzer », il s'arrête et dit qu'il ne comprend pas.
C'est ce qu'on appelle une **erreur**.

## 4. Un premier exemple

```python
print("Bonjour")
print("Je m'appelle Python")
```

## 5. Chaque élément expliqué

| Élément | Signification |
|---|---|
| `print` | Une **fonction** déjà fournie par Python. Elle veut dire « affiche à l'écran ». |
| `(` `)` | Les parenthèses contiennent **ce qu'on donne** à la fonction. On les ouvre et on les ferme toujours. |
| `"Bonjour"` | Une **chaîne de caractères**, c'est-à-dire du texte. Les guillemets disent à Python : « ceci est du texte, ne cherche pas à le comprendre comme une instruction ». |
| Ligne 2 | Python l'exécute **après** la ligne 1, de haut en bas. |

Dans la ligne 2, l'apostrophe `'` de « m'appelle » ne pose pas de problème, parce que le texte
est entouré de guillemets doubles `"`.

## 6. Le résultat attendu

```
Bonjour
Je m'appelle Python
```

**Pourquoi ?** Chaque `print` affiche son texte puis passe à la ligne.
Les guillemets ne s'affichent pas : ils servent seulement à délimiter le texte.

## Comment exécuter ton code dans VS Code

1. Crée un fichier `lecon01.py` dans le dossier `C:\programmation\exercices`. L'extension `.py` indique que c'est du Python.
2. Écris ton code et enregistre (Ctrl+S).
3. Ouvre le terminal (Ctrl+ù ou *Terminal → Nouveau terminal*) et tape :

   ```
   python exercices/lecon01.py
   ```

   Si cette commande ne marche pas, essaie `py exercices/lecon01.py` et note le message affiché.

---

## Exercice

Dans `exercices/lecon01.py`, écris un programme qui affiche **exactement** ces 3 lignes, dans cet ordre :

```
Salut, je m'appelle <ton prénom>
J'apprends Python
Aujourd'hui c'est ma première leçon
```

**Petit défi en plus :** après avoir réussi, mets volontairement une erreur. Par exemple, retire une
parenthèse fermante ou un guillemet, puis relance le programme. Copie le message d'erreur et
explique ce que tu en comprends.

Quand tu as fini, dis « j'ai fini » : ton fichier sera lu et corrigé.

## Questions de vérification (à la fin de la correction)

1. Dans quel ordre Python exécute-t-il les lignes d'un fichier ?
2. À quoi servent les guillemets autour du texte ?
3. Que se passe-t-il si on oublie une parenthèse fermante ?
