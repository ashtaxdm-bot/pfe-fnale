import os
from flask import Flask, send_from_directory, jsonify, request
from sqlalchemy import create_engine, text
from config import Config
from extensions import db, jwt
from flask_cors import CORS
from routes import auth_bp, quote_bp, contact_bp, internal_bp
from models.internal_message import InternalMessage
from models.user import User

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WWW_DIR  = os.path.join(BASE_DIR, '..', 'www')

def _ensure_db():
    e = create_engine(f"mysql+pymysql://{Config.DB_USER}:{Config.DB_PASSWORD}@{Config.DB_HOST}:{Config.DB_PORT}")
    with e.connect() as c:
        c.execute(text(f"CREATE DATABASE IF NOT EXISTS `{Config.DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"))
        c.commit()

def _migrate(app):
    try:
        with app.app_context():
            with db.engine.connect() as conn:
                existing = [r[0] for r in conn.execute(text("SHOW COLUMNS FROM quote_requests"))]
                new_cols = {
                    'visite_requested':'ADD COLUMN visite_requested BOOLEAN DEFAULT FALSE',
                    'visite_date':'ADD COLUMN visite_date VARCHAR(20) NULL',
                    'visite_heure':'ADD COLUMN visite_heure VARCHAR(10) NULL',
                    'visite_confirmed':'ADD COLUMN visite_confirmed BOOLEAN DEFAULT FALSE',
                    'model':'ADD COLUMN model VARCHAR(150) NULL',
                    'surface':'ADD COLUMN surface FLOAT NULL',
                    'usage_type':'ADD COLUMN usage_type VARCHAR(100) NULL',
                    'priority':'ADD COLUMN priority VARCHAR(100) NULL',
                    'options':'ADD COLUMN options JSON NULL',
                    'agent_note':'ADD COLUMN agent_note TEXT NULL',
                    'client_name':'ADD COLUMN client_name VARCHAR(150) NULL',
                    'phone':'ADD COLUMN phone VARCHAR(30) NULL',
                    'message':'ADD COLUMN message TEXT NULL',
                    'chalet_type':'ADD COLUMN chalet_type VARCHAR(50) NULL',
                    'assigned_agent_id':'ADD COLUMN assigned_agent_id INT NULL',
                    'delai_fabrication':'ADD COLUMN delai_fabrication INT NULL',
                    'date_debut_construction':'ADD COLUMN date_debut_construction VARCHAR(20) NULL',
                    'date_livraison_prevue':'ADD COLUMN date_livraison_prevue VARCHAR(20) NULL',
                    'date_livraison_reelle':'ADD COLUMN date_livraison_reelle VARCHAR(20) NULL',
                    'construction_progress':'ADD COLUMN construction_progress INT DEFAULT 0',
                    'construction_note':'ADD COLUMN construction_note TEXT NULL',
                    'facture_finale':'ADD COLUMN facture_finale FLOAT NULL',
                    'facture_note':'ADD COLUMN facture_note TEXT NULL',
                    'facture_validee':'ADD COLUMN facture_validee BOOLEAN DEFAULT FALSE',
                    'montant_verse':'ADD COLUMN montant_verse FLOAT DEFAULT 0',
                    'versements':'ADD COLUMN versements JSON NULL',
                    'paiement_complet':'ADD COLUMN paiement_complet BOOLEAN DEFAULT FALSE',
                    'updated_at':'ADD COLUMN updated_at DATETIME NULL',
                }
                for col, sql in new_cols.items():
                    if col not in existing:
                        try: conn.execute(text(f"ALTER TABLE quote_requests {sql}")); conn.commit()
                        except: pass
                # users table
                existing2 = [r[0] for r in conn.execute(text("SHOW COLUMNS FROM users"))]
                if 'account_status' not in existing2:
                    conn.execute(text("ALTER TABLE users ADD COLUMN account_status VARCHAR(20) DEFAULT 'approved'")); conn.commit()
                # contact_messages table
                try:
                    conn.execute(text("SELECT 1 FROM contact_messages LIMIT 1"))
                except:
                    conn.execute(text("""CREATE TABLE contact_messages(
                        id INT AUTO_INCREMENT PRIMARY KEY,name VARCHAR(150) NOT NULL,
                        email VARCHAR(150) NOT NULL,phone VARCHAR(30),message TEXT NOT NULL,
                        wilaya VARCHAR(100),status VARCHAR(30) DEFAULT 'non_lu',
                        agent_reply TEXT,created_at DATETIME DEFAULT CURRENT_TIMESTAMP)"""))
                    conn.commit()
                # internal_messages table
                try:
                    conn.execute(text("SELECT 1 FROM internal_messages LIMIT 1"))
                except:
                    conn.execute(text("""CREATE TABLE internal_messages(
                        id INT AUTO_INCREMENT PRIMARY KEY,
                        sender_id INT NOT NULL,receiver_id INT NOT NULL,
                        content TEXT NOT NULL,is_read BOOLEAN DEFAULT FALSE,
                        created_at DATETIME DEFAULT CURRENT_TIMESTAMP)"""))
                    conn.commit()
    except Exception as e:
        print(f"Migration: {e}")


def _seed_demo_data():
    """Injecte des données de démonstration si la base est vide."""
    try:
        from models.user import User
        from models.quote_request import QuoteRequest
        from werkzeug.security import generate_password_hash
        from datetime import datetime, timedelta
        import json

        # Ne pas réinsérer si données existent déjà
        if User.query.filter_by(email="admin@chaletmobile.dz").first():
            return

        # Admin
        admin = User(full_name="Administrateur",email="admin@chaletmobile.dz",
            password_hash=generate_password_hash("Admin123!"),role="admin",account_status="approved")
        db.session.add(admin)

        # Agent
        agent = User(full_name="Agent Commercial",email="agent@chaletmobile.dz",
            password_hash=generate_password_hash("Agent123!"),role="agent",account_status="approved",phone="0550000001")
        db.session.add(agent)
        db.session.flush()

        # Devis de démonstration
        devis = [
            dict(client_name="Sara Meziane",email="sara@gmail.com",phone="0550111222",
                wilaya="Alger",chalet_type="Chalet Classique",model="Classique 60m²",
                surface=60,total_price=180000000,status="Paye",
                message="Besoin pour résidence principale famille 4 personnes",
                visite_requested=True,visite_confirmed=True,visite_date="2026-02-15",visite_heure="10:00",
                date_debut_construction="2026-02-20",date_livraison_prevue="2026-04-01",
                date_livraison_reelle="2026-03-28",construction_progress=100,
                facture_finale=185000000,paiement_complet=True,assigned_agent_id=agent.id),
            dict(client_name="Karim Benali",email="karim@gmail.com",phone="0660222333",
                wilaya="Oran",chalet_type="Chalet Familial",model="Familial 80m²",
                surface=80,total_price=315000000,status="En construction",
                message="Pour ma famille, besoin espace vert autour",
                visite_requested=True,visite_confirmed=True,visite_date="2026-03-10",visite_heure="14:00",
                date_debut_construction="2026-03-20",date_livraison_prevue="2026-05-20",
                construction_progress=45,assigned_agent_id=agent.id),
            dict(client_name="Amira Khelil",email="amira@gmail.com",phone="0770333444",
                wilaya="Constantine",chalet_type="Chalet Luxe",model="Luxe Montagne 100m²",
                surface=100,total_price=450000000,status="Visite programmee",
                message="Investissement locatif bord de mer estival",
                visite_requested=True,visite_confirmed=False,visite_date="2026-05-05",visite_heure="11:00",
                assigned_agent_id=agent.id),
            dict(client_name="Mehdi Bouazza",email="mehdi@gmail.com",phone="0550444555",
                wilaya="Tizi Ouzou",chalet_type="Bureau Modulaire",model="Bureau Pro 50m²",
                surface=50,total_price=220000000,status="Contacte",
                message="Agence commerciale, besoin livraison rapide",assigned_agent_id=agent.id),
            dict(client_name="Fatima Zerrouk",email="fatima@gmail.com",phone="0660555666",
                wilaya="Blida",chalet_type="Chalet Compact",model="Compact 40m²",
                surface=40,total_price=135000000,status="Nouveau",
                message="Premier achat, budget limité",assigned_agent_id=agent.id),
        ]
        for d in devis:
            q = QuoteRequest(**d, created_at=datetime.utcnow()-timedelta(days=30))
            db.session.add(q)

        db.session.commit()
    except Exception as e:
        db.session.rollback()
        print(f"Seed warning: {e}")

def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.from_object(Config)
    db.init_app(app); jwt.init_app(app)
    CORS(app, resources={r"/api/*":{"origins":"*"}},
         allow_headers=["Content-Type","Authorization"],
         methods=["GET","POST","PUT","DELETE","OPTIONS","PATCH"])
    app.register_blueprint(auth_bp)
    app.register_blueprint(quote_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(internal_bp)

    @app.after_request
    def cors_fix(resp):
        resp.headers["Access-Control-Allow-Origin"]="*"
        resp.headers["Access-Control-Allow-Headers"]="Content-Type,Authorization"
        resp.headers["Access-Control-Allow-Methods"]="GET,POST,PUT,DELETE,OPTIONS,PATCH"
        return resp

    @app.before_request
    def options_fix():
        if request.method=="OPTIONS":
            from flask import make_response
            r=make_response()
            r.headers["Access-Control-Allow-Origin"]="*"
            r.headers["Access-Control-Allow-Headers"]="Content-Type,Authorization"
            r.headers["Access-Control-Allow-Methods"]="GET,POST,PUT,DELETE,OPTIONS,PATCH"
            return r, 200

    www = os.path.abspath(WWW_DIR)

    @app.route("/")
    def root(): return send_from_directory(www, "index.html")

    @app.route("/<path:filename>")
    def static_files(filename):
        if filename.startswith("api/"): return jsonify({"success":False,"message":"Route API introuvable."}), 404
        fp = os.path.join(www, filename)
        if os.path.isfile(fp): return send_from_directory(www, filename)
        return jsonify({"success":False,"message":f"Fichier introuvable: {filename}"}), 404

    @app.route("/health")
    def health(): return jsonify({"success":True,"status":"ok"}), 200

    @app.route("/init-db")
    def init_db():
        try:
            _ensure_db()
            with app.app_context():
                db.create_all(); _migrate(app)
                if not User.query.filter_by(email="admin@chaletmobile.dz").first():
                    a=User(full_name="Administrateur Chalet Mobile",email="admin@chaletmobile.dz",role="admin",account_status="approved")
                    a.set_password("Admin123!"); db.session.add(a); db.session.commit()
            return jsonify({"success":True,"message":"DB initialisée.","admin":{"email":"admin@chaletmobile.dz","password":"Admin123!"}}), 200
        except Exception as e: return jsonify({"success":False,"message":str(e)}), 500

    @app.route("/reset-db")
    def reset_db():
        try:
            _ensure_db()
            with app.app_context():
                db.drop_all(); db.create_all()
                a=User(full_name="Administrateur Chalet Mobile",email="admin@chaletmobile.dz",role="admin",account_status="approved")
                a.set_password("Admin123!"); db.session.add(a); db.session.commit()
            return jsonify({"success":True,"message":"DB réinitialisée."}), 200
        except Exception as e: return jsonify({"success":False,"message":str(e)}), 500

    @app.errorhandler(404)
    def not_found(_): return jsonify({"success":False,"message":"Route introuvable."}), 404

    return app

app = create_app()

if __name__ == "__main__":
    print("\n"+"="*55)
    print("  CHALET MOBILE — PFE M2")
    print("="*55)
    print("  Accueil  : http://127.0.0.1:5000")
    print("  Agent    : http://127.0.0.1:5000/AGENT.html")
    print("  Admin    : http://127.0.0.1:5000/ADMIN-dashboard.html")
    print("  Init DB  : http://127.0.0.1:5000/init-db")
    print("  Admin ID : admin@chaletmobile.dz / Admin123!")
    print("="*55+"\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
