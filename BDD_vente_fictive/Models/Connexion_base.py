import MySQLdb
import MySQLdb.cursors
import json
from flask import g

def get_db():
    """Obtenir une connexion à la base de données WAMP"""
    if 'db' not in g:
        try:
            # Connexion à MySQL de WAMP (par défaut: root sans mot de passe)
            g.db = MySQLdb.connect(
                host='localhost',      # ou 127.0.0.1
                user='root',            # Utilisateur par défaut de WAMP
                passwd='',              # Mot de passe vide par défaut sous WAMP
                db='smart_transport_2035',
                port=3306,               # Port par défaut de MySQL
                cursorclass=MySQLdb.cursors.DictCursor
            )
            print("✅ Connexion à la base de données WAMP réussie")
        except Exception as e:
            print(f"❌ Erreur de connexion à WAMP MySQL: {e}")
            print("💡 Vérifie que WAMP est bien démarré (icône verte)")
            raise e
    return g.db

def close_db(e=None):
    """Fermer la connexion à la base de données"""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    """Initialiser la base de données avec le script SQL"""
    db = get_db()
    cursor = db.cursor()
    
    # Lire et exécuter le fichier SQL
    try:
        with open('../database/init.sql', 'r', encoding='utf-8') as f:
            sql_script = f.read()
        
        # Exécuter chaque requête séparément
        for statement in sql_script.split(';'):
            if statement.strip():
                try:
                    cursor.execute(statement)
                    print(f"✅ Exécuté: {statement[:50]}...")
                except Exception as e:
                    print(f"⚠️  Erreur sur une requête: {e}")
                    # On continue même si une requête échoue (table可能存在 déjà)
                    pass
        
        db.commit()
        print("✅ Base de données initialisée avec succès dans WAMP")
    except FileNotFoundError:
        print("⚠️  Fichier init.sql non trouvé, création des tables via Python...")
        # Créer les tables directement si le fichier n'existe pas
        create_tables_directly(cursor)
        db.commit()
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation: {e}")
    finally:
        cursor.close()

def create_tables_directly(cursor):
    """Crée les tables directement si le fichier SQL n'est pas trouvé"""
    
    # Création de la base de données
    cursor.execute("CREATE DATABASE IF NOT EXISTS smart_transport_2035")
    cursor.execute("USE smart_transport_2035")
    
    # Table des villes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS villes (
            id INT PRIMARY KEY AUTO_INCREMENT,
            nom VARCHAR(100) UNIQUE NOT NULL,
            latitude DECIMAL(10, 8),
            longitude DECIMAL(11, 8),
            population INT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Table des routes
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            id INT PRIMARY KEY AUTO_INCREMENT,
            ville_depart_id INT,
            ville_arrivee_id INT,
            distance DECIMAL(10, 2) NOT NULL,
            temps_estime DECIMAL(10, 2) NOT NULL,
            etat ENUM('ouverte', 'fermee', 'en_travaux') DEFAULT 'ouverte',
            trafic_coef DECIMAL(3, 2) DEFAULT 1.0,
            qualite_route ENUM('bonne', 'moyenne', 'mauvaise') DEFAULT 'moyenne',
            FOREIGN KEY (ville_depart_id) REFERENCES villes(id),
            FOREIGN KEY (ville_arrivee_id) REFERENCES villes(id),
            UNIQUE KEY unique_route (ville_depart_id, ville_arrivee_id)
        )
    """)
    
    # Table des véhicules
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicules (
            id INT PRIMARY KEY AUTO_INCREMENT,
            immatriculation VARCHAR(20) UNIQUE NOT NULL,
            nom VARCHAR(100),
            type ENUM('taxi_brousse', 'minibus', 'bus') DEFAULT 'taxi_brousse',
            capacite INT NOT NULL,
            carburant_max DECIMAL(10, 2),
            consommation DECIMAL(5, 2),
            disponible BOOLEAN DEFAULT TRUE,
            ville_actuelle_id INT,
            FOREIGN KEY (ville_actuelle_id) REFERENCES villes(id)
        )
    """)
    
    # Table des passagers en attente
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passagers_attente (
            id INT PRIMARY KEY AUTO_INCREMENT,
            ville_id INT,
            taille_groupe INT NOT NULL,
            destination_souhaitee VARCHAR(100),
            heure_arrivee TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            priorite INT DEFAULT 1,
            FOREIGN KEY (ville_id) REFERENCES villes(id)
        )
    """)
    
    # Table des trajets
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trajets (
            id INT PRIMARY KEY AUTO_INCREMENT,
            vehicule_id INT,
            date_depart DATETIME,
            date_arrivee DATETIME,
            distance_totale DECIMAL(10, 2),
            cout_carburant DECIMAL(10, 2),
            nb_passagers INT,
            statut ENUM('planifie', 'en_cours', 'termine', 'annule') DEFAULT 'planifie',
            FOREIGN KEY (vehicule_id) REFERENCES vehicules(id)
        )
    """)
    
    # Table des utilisateurs
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS utilisateurs (
            id INT PRIMARY KEY AUTO_INCREMENT,
            nom VARCHAR(100),
            prenom VARCHAR(100),
            email VARCHAR(100) UNIQUE NOT NULL,
            mot_de_passe VARCHAR(255),
            type ENUM('passager', 'chauffeur', 'cooperative', 'admin') DEFAULT 'passager',
            date_inscription TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Insertion des données initiales si les tables sont vides
    cursor.execute("SELECT COUNT(*) as count FROM villes")
    if cursor.fetchone()['count'] == 0:
        print("📦 Insertion des données initiales...")
        insert_initial_data(cursor)

def insert_initial_data(cursor):
    """Insère les données initiales dans les tables"""
    
    # Villes
    villes = [
        ('Antananarivo', -18.8792, 47.5079, 1391000),
        ('Antsirabe', -19.8658, 47.0333, 265000),
        ('Fianarantsoa', -21.4333, 47.0833, 191000),
        ('Toamasina', -18.1492, 49.4023, 325000),
        ('Mahajanga', -15.7167, 46.3167, 220000),
        ('Toliara', -23.3500, 43.6667, 168000),
        ('Morondava', -20.2833, 44.2833, 53000),
        ('Antsiranana', -12.3000, 49.2833, 115000)
    ]
    
    for ville in villes:
        cursor.execute(
            "INSERT INTO villes (nom, latitude, longitude, population) VALUES (%s, %s, %s, %s)",
            ville
        )
    
    # Récupérer les IDs des villes
    cursor.execute("SELECT id, nom FROM villes")
    ville_ids = {row['nom']: row['id'] for row in cursor.fetchall()}
    
    # Routes
    routes = [
        (ville_ids['Antananarivo'], ville_ids['Antsirabe'], 170, 3, 'bonne'),
        (ville_ids['Antsirabe'], ville_ids['Fianarantsoa'], 200, 4, 'moyenne'),
        (ville_ids['Antananarivo'], ville_ids['Toamasina'], 350, 7, 'bonne'),
        (ville_ids['Antananarivo'], ville_ids['Mahajanga'], 570, 12, 'moyenne'),
        (ville_ids['Fianarantsoa'], ville_ids['Toliara'], 400, 8, 'mauvaise'),
        (ville_ids['Toliara'], ville_ids['Morondava'], 300, 6, 'moyenne'),
        (ville_ids['Morondava'], ville_ids['Mahajanga'], 450, 9, 'moyenne'),
        (ville_ids['Mahajanga'], ville_ids['Antsiranana'], 700, 14, 'mauvaise'),
        (ville_ids['Toamasina'], ville_ids['Antsiranana'], 800, 16, 'moyenne')
    ]
    
    for route in routes:
        cursor.execute("""
            INSERT INTO routes (ville_depart_id, ville_arrivee_id, distance, temps_estime, qualite_route)
            VALUES (%s, %s, %s, %s, %s)
        """, route)
    
    # Véhicules
    vehicules = [
        ('TAB 001 AB', 'Taxi-Brousse Express', 'taxi_brousse', 25, 60, 0.20, ville_ids['Antananarivo']),
        ('TAB 002 CD', 'Minibus Rapid', 'minibus', 30, 70, 0.18, ville_ids['Antsirabe']),
        ('TAB 003 EF', 'Bus Malagasy', 'bus', 45, 100, 0.25, ville_ids['Antananarivo'])
    ]
    
    for v in vehicules:
        cursor.execute("""
            INSERT INTO vehicules (immatriculation, nom, type, capacite, carburant_max, consommation, ville_actuelle_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, v)
    
    # Passagers en attente
    passagers = [
        (ville_ids['Antananarivo'], 5, 'Antsirabe'),
        (ville_ids['Antananarivo'], 3, 'Toamasina'),
        (ville_ids['Antananarivo'], 2, 'Mahajanga'),
        (ville_ids['Antsirabe'], 4, 'Fianarantsoa'),
        (ville_ids['Antsirabe'], 3, 'Antananarivo'),
        (ville_ids['Fianarantsoa'], 2, 'Toliara'),
        (ville_ids['Toamasina'], 4, 'Antananarivo')
    ]
    
    for p in passagers:
        cursor.execute("""
            INSERT INTO passagers_attente (ville_id, taille_groupe, destination_souhaitee)
            VALUES (%s, %s, %s)
        """, p)
    
    # Utilisateurs
    utilisateurs = [
        ('Admin', 'System', 'admin@smarttransport.mg', 'admin123', 'admin'),
        ('RAMANDIMBISON', 'Joel', 'joel@smarttransport.mg', 'password123', 'cooperative')
    ]
    
    for u in utilisateurs:
        cursor.execute("""
            INSERT INTO utilisateurs (nom, prenom, email, mot_de_passe, type)
            VALUES (%s, %s, %s, %s, %s)
        """, u)
    
    print("✅ Données initiales insérées avec succès")