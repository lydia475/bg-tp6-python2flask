# TP6 (Part 2) – Python / Flask (PRAVAN)

Application de gestion de personnes (nom, prénom, points) réalisée côté serveur avec Flask.

## Lancer
```
pip install flask
python app.py
```
Puis ouvrir http://localhost:5000

## Structure
```
app.py                  application Flask (routes, liste persons)
templates/index.html    tableau, résumé, boutons
templates/formAdd.html  formulaire d'ajout (name = nom, prenom, points)
templates/formDelete.html formulaire de suppression (name = id)
templates/dataJson.html affichage du JSON (data, lignes, points)
static/style.css        styles (style du TP4_2 réutilisé + quelques ajouts pour les pages de formulaire)
```

## Routes
`/`  `/formAdd`  `/addPerson` (POST)  `/formDelete`  `/deletePerson` (POST)  `/dataJson`

## id et classes (repris du TP4_2)
table_container, container_summary (p1, p2, p3), container_btn, btn-add, btn-consol, btn-del,
form_group, form_label, form_field, form_nom, form_prenom, form_points, col_number, col_text.
