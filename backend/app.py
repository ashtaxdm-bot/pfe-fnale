import os
from flask import Flask, send_from_directory, jsonify, request
from config import Config
from extensions import db, jwt
from flask_cors import CORS
from routes import auth_bp, quote_bp, contact_bp, internal_bp, catalog_bp, chat_bp
from models.user import User

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WWW_DIR  = os.path.join(BASE_DIR, '..', 'www')


def _init_db_safe(app):
    """Init migration-safe : la base MySQL existe déjà (importée depuis le dump).
    On ne crée/supprime JAMAIS de tables — on vérifie la connexion puis on seed
    les comptes par défaut s'ils manquent (idempotent)."""
    with app.app_context():
        try:
            from sqlalchemy import text
            db.session.execute(text("SELECT 1"))   # sanity check (pas de create_all global)
            # Créer UNIQUEMENT les nouvelles tables catalogue si absentes
            # (checkfirst=True → ne touche jamais les tables existantes).
            from models.catalog_model import CatalogModel
            from models.catalog_option import CatalogOption
            from models.testimonial import Testimonial
            for _m in (CatalogModel, CatalogOption, Testimonial):
                _m.__table__.create(bind=db.engine, checkfirst=True)
            _seed_admin(app)
            _seed_catalog(app)
            print(f"[DB] OK ({getattr(Config,'DB_ENGINE','?')})")
        except Exception as e:
            print(f"[DB] Erreur: {e}")


def _seed_admin(app):
    """Crée admin + agent par défaut si absents."""
    try:
        with app.app_context():
            if not User.query.filter_by(email="admin@chaletmobile.dz").first():
                a = User(full_name="Administrateur", email="admin@chaletmobile.dz",
                         role="admin", account_status="approved")
                a.set_password("Admin123!")
                db.session.add(a)
            if not User.query.filter_by(email="agent@chaletmobile.dz").first():
                ag = User(full_name="Agent Commercial", email="agent@chaletmobile.dz",
                          role="agent", account_status="approved", phone="0550000001")
                ag.set_password("Agent123!")
                db.session.add(ag)
            db.session.commit()
    except Exception as e:
        try: db.session.rollback()
        except: pass
        print(f"[Seed] {e}")


def _seed_catalog(app):
    """Insère le catalogue initial (modèles, options, avis) depuis catalog_seed.json
    UNIQUEMENT si les tables sont vides. Idempotent — la base reste la source de vérité."""
    import json
    from models.catalog_model import CatalogModel
    from models.catalog_option import CatalogOption
    from models.testimonial import Testimonial
    seed_path = os.path.join(BASE_DIR, "catalog_seed.json")
    if not os.path.exists(seed_path):
        return
    try:
        with app.app_context():
            data = json.load(open(seed_path, encoding="utf-8"))
            if CatalogModel.query.count() == 0:
                for m in data.get("models", []):
                    db.session.add(CatalogModel(**m))
            if CatalogOption.query.count() == 0:
                for o in data.get("options", []):
                    db.session.add(CatalogOption(**o))
            if Testimonial.query.count() == 0:
                for t in data.get("testimonials", []):
                    db.session.add(Testimonial(**t))
            db.session.commit()
    except Exception as e:
        try: db.session.rollback()
        except: pass
        print(f"[SeedCatalog] {e}")


def create_app():
    app = Flask(__name__, static_folder=None)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)

    CORS(app, resources={r"/api/*": {"origins": "*"}},
         allow_headers=["Content-Type", "Authorization"],
         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"])

    app.register_blueprint(auth_bp)
    app.register_blueprint(quote_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(internal_bp)
    app.register_blueprint(catalog_bp)
    app.register_blueprint(chat_bp)

    @app.after_request
    def cors_fix(resp):
        resp.headers["Access-Control-Allow-Origin"]  = "*"
        resp.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
        resp.headers["Access-Control-Allow-Methods"] = "GET,POST,PUT,DELETE,OPTIONS,PATCH"
        return resp

    @app.before_request
    def options_fix():
        if request.method == "OPTIONS":
            from flask import make_response
            r = make_response()
            r.headers["Access-Control-Allow-Origin"]  = "*"
            r.headers["Access-Control-Allow-Headers"] = "Content-Type,Authorization"
            r.headers["Access-Control-Allow-Methods"] = "GET,POST,PUT,DELETE,OPTIONS,PATCH"
            return r, 200

    www = os.path.abspath(WWW_DIR)

    @app.route("/")
    def root(): return send_from_directory(www, "index.html")

    @app.route("/<path:filename>")
    def static_files(filename):
        if filename.startswith("api/"):
            return jsonify({"success": False, "message": "Route API introuvable."}), 404
        fp = os.path.join(www, filename)
        if os.path.isfile(fp): return send_from_directory(www, filename)
        return send_from_directory(www, "index.html")

    @app.route("/health")
    def health():
        engine = getattr(Config, 'DB_ENGINE', 'unknown')
        return jsonify({"success": True, "status": "ok",
                        "db_engine": engine, "version": "4.0"}), 200

    @app.route("/init-db")
    def init_db():
        # Migration-safe : ne crée plus les tables (importées). Seed idempotent.
        try:
            _seed_admin(app)
            engine = getattr(Config, 'DB_ENGINE', 'mysql')
            return jsonify({
                "success": True,
                "message": f"✅ Comptes par défaut vérifiés ({engine}). Tables gérées via le dump SQL.",
                "db_engine": engine
            }), 200
        except Exception as e:
            return jsonify({"success": False, "message": str(e)}), 500

    @app.route("/reset-db")
    def reset_db():
        # DÉSACTIVÉ : la base MySQL est la source de vérité. On ne drop/recrée plus
        # les tables (cela détruirait les données réelles). Voir AUDIT_REPORT.md C1.
        return jsonify({
            "success": False,
            "message": "Réinitialisation désactivée : MySQL est la source de vérité. "
                       "Restaurez via le dump SQL si nécessaire."
        }), 403

    @app.errorhandler(404)
    def not_found(_): return jsonify({"success": False, "message": "Route introuvable."}), 404

    @app.errorhandler(500)
    def server_error(e): return jsonify({"success": False, "message": str(e)}), 500

    # Init auto au démarrage
    _init_db_safe(app)

    return app


app = create_app()

if __name__ == "__main__":
    engine = getattr(Config, 'DB_ENGINE', 'sqlite')
    print("\n" + "="*55)
    print("  CHALET MOBILE — PFE M2")
    print("="*55)
    print(f"  Base de données : {engine.upper()}")
    print("  Accueil  : http://127.0.0.1:5000")
    print("  Agent    : http://127.0.0.1:5000/AGENT.html")
    print("  Admin    : http://127.0.0.1:5000/ADMIN-dashboard.html")
    print("  Init DB  : http://127.0.0.1:5000/init-db")
    print("  Admin    : admin@chaletmobile.dz / Admin123!")
    print("  Agent    : agent@chaletmobile.dz / Agent123!")
    print("="*55 + "\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
