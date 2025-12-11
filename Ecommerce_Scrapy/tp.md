Projet - E-commerce Scraper
Objectif : Créer un scraper e-commerce complet

Site : http://books.toscrape.com

Fonctionnalités requises

Spider multi-niveaux

Page d'accueil → Catégories
Catégories → Pages de livres
Pages de livres → Détails
Données à extraire

Informations livre (titre, prix, rating, description)
Catégorie
Nombre d'avis
Image du livre
Traitement

Pipeline de nettoyage des prix
Pipeline de dédoublonnage
Pipeline de sauvegarde en base SQLite (bonus)
Export

Fichier Excel avec 2 feuilles : "Livres" et "Catégories"
JSON pour archivage
Configuration

Rate limiting approprié
User-Agent custom