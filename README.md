GestionProduit est une application web complète développée en Python avec le framework Django. Elle permet à une entreprise ou un particulier de gérer efficacement un catalogue de produits, les commandes clients, les paniers d'achat ainsi que les utilisateurs de la plateforme. L'application repose sur une architecture MVT (Modèle – Vue – Template) propre et modulaire, facilitant la maintenance et l'évolution du code.
Le projet est structuré en plusieurs applications Django indépendantes — produits, panier, commandes, utilisateurs — chacune responsable d'un domaine fonctionnel précis. Cette séparation des responsabilités rend le code lisible, testable et extensible. L'interface utilisateur est construite avec Bootstrap, offrant un rendu moderne et responsive sur tous les appareils.
⚙️  Fonctionnalités
Gestion des Produits
Le module produits constitue le cœur de l'application. Il permet de créer, modifier, supprimer et consulter des produits avec leurs informations complètes : nom, description, prix, image et stock disponible. Une commande de gestion personnalisée (fake_data) permet de générer automatiquement des données de démonstration pour tester l'application rapidement.
→	Création et modification de fiches produit
→	Téléchargement d'images associées aux produits
→	Affichage en liste avec filtres et pagination
→	Génération de données fictives via commande Django

Panier d'Achat
Le module panier offre une expérience d'achat fluide. Chaque utilisateur connecté dispose de son propre panier persistant, dans lequel il peut ajouter, modifier la quantité ou retirer des produits. Le total est calculé dynamiquement à chaque modification.
→	Ajout de produits au panier depuis la liste ou la fiche produit
→	Modification des quantités en temps réel
→	Suppression d'articles du panier
→	Calcul automatique du sous-total et du total

Gestion des Commandes
Lorsqu'un utilisateur valide son panier, une commande est créée automatiquement avec le détail des articles, les quantités et les prix au moment de l'achat. L'historique des commandes est consultable depuis l'espace personnel de l'utilisateur.
→	Validation du panier et création de commande
→	Enregistrement des lignes de commande avec prix figé
→	Suivi du statut des commandes
→	Historique des commandes par utilisateur

Gestion des Utilisateurs
L'application intègre un système d'authentification complet permettant l'inscription, la connexion et la déconnexion des utilisateurs. Chaque compte dispose d'un espace personnel regroupant ses commandes et ses informations de profil.
→	Inscription et création de compte utilisateur
→	Connexion et déconnexion sécurisées
→	Espace personnel avec historique des achats
→	Protection des routes réservées aux utilisateurs connectés

🛠  Stack Technique
Backend
→	Python 3.14 — langage principal du projet
→	Django — framework web MVT pour la gestion des routes, vues et modèles
→	SQLite — base de données relationnelle embarquée pour le développement
→	Django Migrations — gestion du schéma de base de données

Frontend
→	HTML5 / CSS3 — structure et mise en forme des pages
→	Bootstrap 5 — framework CSS pour un design responsive
→	JavaScript / Bootstrap Bundle — interactions côté client
