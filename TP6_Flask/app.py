# -*- coding: utf-8 -*-
"""
TP6 (Part 2) - Python / Flask
Programmation Avancée (PRAVAN) - Dr. BOUBENIA Mohamed, USTHB

Application de gestion de personnes (nom, prénom, points),
réalisée côté serveur avec Flask (reprise du TP4_2 écrit en JavaScript).

Routes :
    /              -> index.html      (tableau + résumé + boutons)
    /formAdd       -> formAdd.html    (formulaire d'insertion)
    /addPerson     -> traite l'ajout  (méthode POST)
    /formDelete    -> formDelete.html (formulaire de suppression)
    /deletePerson  -> traite la suppression (méthode POST)
    /dataJson      -> dataJson.html   (JSON des données)
"""
# Ceci est un commentaire sur plusieurs lignes (docstring "..." ci-dessus) : slide 23

# On importe le module json de Python pour encoder une liste de dictionnaires
# en JSON (utilisation d'un module existant : slide 50 ; json.dumps : slide 33)
import json

# On importe le module Flask (slide 98) ainsi que :
#   - render_template : pour retourner un document HTML (slide 113)
#   - request         : pour lire les champs du formulaire envoyé (slides 124 et 132)
#   - redirect, url_for : pour revenir à la route "/" après une action
#     (non détaillés dans le cours : ils servent juste à rediriger vers une route)
from flask import Flask, render_template, request, redirect, url_for

# On instancie une application Flask (slide 99).
# Les dossiers "templates" et "static" respectent l'arborescence imposée (slide 115).
app = Flask(__name__)

# Liste de dictionnaires "persons" (slides 26, 31 et 32) : variable globale du
# module (slide 44). Attributs de chaque dictionnaire : nom, prenom, points.
# Les valeurs de la colonne N° ne sont pas stockées : elles sont calculées
# dynamiquement dans le template (voir index.html).
persons = [
    {"nom": "nom1", "prenom": "prenom1", "points": 5},
    {"nom": "nom2", "prenom": "prenom2", "points": 10},
    {"nom": "nom3", "prenom": "prenom3", "points": 15},
]


# Définition d'une fonction (slide 41) qui calcule le résumé du tableau.
# La liste persons est modifiable : elle est passée par référence (slide 41),
# donc on la lit directement sans avoir besoin du mot-clé global (slides 44-45).
def calculer_resume():
    # len() donne le nombre de lignes de la liste (slide 26)
    lignes = len(persons)
    # List compréhension (slide 40) : on construit la liste des points,
    # puis sum() calcule le total
    total_points = sum([p["points"] for p in persons])
    # On retourne les deux valeurs (slide 41)
    return lignes, total_points


# ---------------------------------------------------------------------------
# Route "/" : affichage initial (index.html)
# ---------------------------------------------------------------------------
# @app.route est un décorateur qui lie la route à la fonction (slides 105 et 107)
@app.route("/")
def index():
    lignes, total_points = calculer_resume()
    # render_template retourne le document HTML du dossier templates (slides 113 et 116)
    # Les variables passées (persons, lignes, total_points) seront affichées avec
    # les doubles accolades et les boucles Jinja (slides 134 à 140)
    return render_template(
        "index.html",
        persons=persons,
        lignes=lignes,
        total_points=total_points,
    )


# ---------------------------------------------------------------------------
# Route "/formAdd" : page d'insertion (formAdd.html)
# ---------------------------------------------------------------------------
@app.route("/formAdd")
def form_add():
    # Simple affichage du formulaire (slide 113)
    return render_template("formAdd.html", erreur=None)


# ---------------------------------------------------------------------------
# Route "/addPerson" : traitement de l'ajout
# ---------------------------------------------------------------------------
# Le formulaire envoie ses données avec la méthode POST (slides 130 à 132).
# On accepte aussi GET pour qu'un accès direct à /addPerson affiche le formulaire.
@app.route("/addPerson", methods=["GET", "POST"])
def add_person():
    # Condition if (slides 35 et 36) : si on arrive sans avoir soumis le formulaire,
    # on affiche simplement la page d'insertion
    if request.method != "POST":
        return render_template("formAdd.html", erreur=None)

    # On récupère les champs du formulaire grâce à l'objet request.form (slide 132).
    # Les noms "nom", "prenom" et "points" correspondent aux attributs name du HTML.
    # .get(..., "") évite une erreur si un champ est absent, .strip() retire les espaces.
    nom = request.form.get("nom", "").strip()
    prenom = request.form.get("prenom", "").strip()
    points_saisis = request.form.get("points", "").strip()

    # Vérification des données saisies (conditions : slides 35 et 36,
    # opérateur logique "or" : slide 34)
    if nom == "" or prenom == "" or points_saisis == "":
        return render_template(
            "formAdd.html", erreur="Tous les champs sont obligatoires."
        ), 400

    # Les valeurs d'un formulaire sont toujours du texte : on vérifie que les
    # points sont un entier positif avant de convertir avec int() (slide 24, types primitifs)
    if not points_saisis.isdecimal():
        return render_template(
            "formAdd.html", erreur="Les points doivent être un nombre entier positif."
        ), 400

    # On crée un dictionnaire (slide 31) et on l'ajoute à la liste (slide 26)
    persons.append({"nom": nom, "prenom": prenom, "points": int(points_saisis)})

    # Retour à la page d'accueil, qui affichera le tableau mis à jour
    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# Route "/formDelete" : page de suppression (formDelete.html)
# ---------------------------------------------------------------------------
@app.route("/formDelete")
def form_delete():
    return render_template("formDelete.html", erreur=None)


# ---------------------------------------------------------------------------
# Route "/deletePerson" : traitement de la suppression
# ---------------------------------------------------------------------------
# Méthode POST (slides 130 à 132) ; GET accepté pour afficher le formulaire
@app.route("/deletePerson", methods=["GET", "POST"])
def delete_person():
    # Condition (slides 35 et 36)
    if request.method != "POST":
        return render_template("formDelete.html", erreur=None)

    # Lecture du champ name="id" du formulaire (slide 132)
    id_saisi = request.form.get("id", "").strip()

    # L'ID saisi correspond au numéro (N°) de la ligne affichée dans le tableau :
    # il doit être un entier compris entre 1 et le nombre de lignes
    if not id_saisi.isdecimal():
        return render_template(
            "formDelete.html", erreur="L'ID doit être un nombre entier."
        ), 400

    numero = int(id_saisi)
    # Opérateurs rationnels et logiques (slide 34)
    if numero < 1 or numero > len(persons):
        return render_template(
            "formDelete.html",
            erreur="Aucune ligne ne porte le numéro " + str(numero) + ".",
        ), 400

    # Les numéros commencent à 1 alors que les index d'une liste commencent à 0
    # (slide 26) : on supprime donc l'élément à l'index numero - 1
    del persons[numero - 1]

    return redirect(url_for("index"))


# ---------------------------------------------------------------------------
# Route "/dataJson" : affichage du JSON (dataJson.html)
# ---------------------------------------------------------------------------
@app.route("/dataJson")
def data_json():
    lignes, total_points = calculer_resume()

    # Dictionnaire (slide 31) regroupant les 3 variables : persons, lignes et points
    donnees = {"data": persons, "lignes": lignes, "points": total_points}

    # Encodage en JSON avec json.dumps (slide 33).
    # ensure_ascii=False conserve les accents tels quels.
    donnees_json = json.dumps(donnees, ensure_ascii=False)

    return render_template("dataJson.html", donnees_json=donnees_json)


# Structure d'un programme Python (slide 56) : ce bloc ne s'exécute que lorsque
# on lance directement "python app.py" (slides 89 à 92).
# Le serveur local de développement écoute sur le port 5000 (slides 93 à 96).
if __name__ == "__main__":
    app.run(debug=True)
