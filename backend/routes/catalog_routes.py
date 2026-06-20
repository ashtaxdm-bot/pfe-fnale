from flask import Blueprint, request, jsonify
from extensions import db
from models.catalog_model import CatalogModel
from models.catalog_option import CatalogOption
from models.testimonial import Testimonial
from utils.decorators import role_required

catalog_bp = Blueprint("catalog", __name__, url_prefix="/api")

def _c(v): return str(v or "").strip()
def _b(v): return bool(v) if isinstance(v, bool) else str(v).lower() in ("1", "true", "yes", "on")
def _i(v, d=0):
    try: return int(v)
    except: return d
def _f(v, d=0):
    try: return float(v)
    except: return d

# ──────────────────────────────── MODELS (catalogue produits) ────────────────────────────────
@catalog_bp.route("/models", methods=["GET"])
def list_models():
    q = CatalogModel.query
    if not _b(request.args.get("all")):
        q = q.filter_by(active=True)
    items = q.order_by(CatalogModel.sort_order.asc(), CatalogModel.id.asc()).all()
    return jsonify({"success": True, "models": [m.to_dict() for m in items]}), 200

@catalog_bp.route("/models/<slug>", methods=["GET"])
def get_model(slug):
    m = CatalogModel.query.filter_by(slug=slug).first()
    if not m: return jsonify({"success": False, "message": "Modèle introuvable."}), 404
    return jsonify({"success": True, "model": m.to_dict()}), 200

@catalog_bp.route("/models", methods=["POST"])
@role_required("admin")
def create_model():
    d = request.get_json() or {}
    slug = _c(d.get("slug")).lower().replace(" ", "-")
    name = _c(d.get("name"))
    if not slug or not name:
        return jsonify({"success": False, "message": "slug et name obligatoires."}), 400
    if CatalogModel.query.filter_by(slug=slug).first():
        return jsonify({"success": False, "message": "slug déjà utilisé."}), 409
    m = CatalogModel(
        slug=slug, name=name, size_m2=_c(d.get("size_m2")) or None,
        base_price=_i(d.get("base_price")), type=_c(d.get("type")) or None,
        image=_c(d.get("image")) or None, description=_c(d.get("description")) or None,
        rooms=_i(d.get("rooms")), bathrooms=_i(d.get("bathrooms")), rating=_f(d.get("rating")),
        tags=d.get("tags") if isinstance(d.get("tags"), list) else [],
        active=_b(d.get("active", True)), sort_order=_i(d.get("sort_order")))
    db.session.add(m); db.session.commit()
    return jsonify({"success": True, "model": m.to_dict()}), 201

@catalog_bp.route("/models/<int:mid>", methods=["PUT"])
@role_required("admin")
def update_model(mid):
    m = CatalogModel.query.get_or_404(mid)
    d = request.get_json() or {}
    if "slug" in d and _c(d.get("slug")): m.slug = _c(d.get("slug")).lower().replace(" ", "-")
    if "name" in d: m.name = _c(d.get("name")) or m.name
    if "size_m2" in d: m.size_m2 = _c(d.get("size_m2")) or None
    if "base_price" in d: m.base_price = _i(d.get("base_price"))
    if "type" in d: m.type = _c(d.get("type")) or None
    if "image" in d: m.image = _c(d.get("image")) or None
    if "description" in d: m.description = _c(d.get("description")) or None
    if "rooms" in d: m.rooms = _i(d.get("rooms"))
    if "bathrooms" in d: m.bathrooms = _i(d.get("bathrooms"))
    if "rating" in d: m.rating = _f(d.get("rating"))
    if "tags" in d and isinstance(d.get("tags"), list): m.tags = d.get("tags")
    if "active" in d: m.active = _b(d.get("active"))
    if "sort_order" in d: m.sort_order = _i(d.get("sort_order"))
    db.session.commit()
    return jsonify({"success": True, "model": m.to_dict()}), 200

@catalog_bp.route("/models/<int:mid>", methods=["DELETE"])
@role_required("admin")
def delete_model(mid):
    m = CatalogModel.query.get_or_404(mid)
    db.session.delete(m); db.session.commit()
    return jsonify({"success": True}), 200

# ──────────────────────────────── OPTIONS (équipements simulateur) ────────────────────────────────
@catalog_bp.route("/options", methods=["GET"])
def list_options():
    q = CatalogOption.query
    if not _b(request.args.get("all")):
        q = q.filter_by(active=True)
    items = q.order_by(CatalogOption.sort_order.asc(), CatalogOption.id.asc()).all()
    return jsonify({"success": True, "options": [o.to_dict() for o in items]}), 200

@catalog_bp.route("/options", methods=["POST"])
@role_required("admin")
def create_option():
    d = request.get_json() or {}
    name = _c(d.get("name"))
    if not name: return jsonify({"success": False, "message": "name obligatoire."}), 400
    o = CatalogOption(
        name=name, price=_i(d.get("price")), category=_c(d.get("category")) or "Autres",
        description=_c(d.get("description")) or None, image=_c(d.get("image")) or None,
        active=_b(d.get("active", True)), sort_order=_i(d.get("sort_order")))
    db.session.add(o); db.session.commit()
    return jsonify({"success": True, "option": o.to_dict()}), 201

@catalog_bp.route("/options/<int:oid>", methods=["PUT"])
@role_required("admin")
def update_option(oid):
    o = CatalogOption.query.get_or_404(oid)
    d = request.get_json() or {}
    if "name" in d: o.name = _c(d.get("name")) or o.name
    if "price" in d: o.price = _i(d.get("price"))
    if "category" in d: o.category = _c(d.get("category")) or "Autres"
    if "description" in d: o.description = _c(d.get("description")) or None
    if "image" in d: o.image = _c(d.get("image")) or None
    if "active" in d: o.active = _b(d.get("active"))
    if "sort_order" in d: o.sort_order = _i(d.get("sort_order"))
    db.session.commit()
    return jsonify({"success": True, "option": o.to_dict()}), 200

@catalog_bp.route("/options/<int:oid>", methods=["DELETE"])
@role_required("admin")
def delete_option(oid):
    o = CatalogOption.query.get_or_404(oid)
    db.session.delete(o); db.session.commit()
    return jsonify({"success": True}), 200

# ──────────────────────────────── TESTIMONIALS (avis clients) ────────────────────────────────
@catalog_bp.route("/testimonials", methods=["GET"])
def list_testimonials():
    q = Testimonial.query
    if not _b(request.args.get("all")):
        q = q.filter_by(active=True)
    items = q.order_by(Testimonial.sort_order.asc(), Testimonial.id.asc()).all()
    return jsonify({"success": True, "testimonials": [t.to_dict() for t in items]}), 200

@catalog_bp.route("/testimonials/submit", methods=["POST"])
def submit_testimonial():
    """Soumission PUBLIQUE d'un avis client (sans rôle admin). Persisté en base
    (source de vérité) et visible immédiatement. L'admin peut ensuite modérer."""
    d = request.get_json() or {}
    name = _c(d.get("name")); text = _c(d.get("text"))
    if not name or not text:
        return jsonify({"success": False, "message": "Nom et avis obligatoires."}), 400
    if len(text) < 5:
        return jsonify({"success": False, "message": "Votre avis est trop court."}), 400
    rating = max(1, min(5, _i(d.get("rating", 5))))
    t = Testimonial(name=name, role=_c(d.get("role")) or "Client vérifié",
                    text=text, rating=rating, date=_c(d.get("date")) or None,
                    active=True, sort_order=0)
    db.session.add(t); db.session.commit()
    return jsonify({"success": True, "testimonial": t.to_dict()}), 201

@catalog_bp.route("/testimonials", methods=["POST"])
@role_required("admin")
def create_testimonial():
    d = request.get_json() or {}
    name = _c(d.get("name")); text = _c(d.get("text"))
    if not name or not text:
        return jsonify({"success": False, "message": "name et text obligatoires."}), 400
    t = Testimonial(name=name, role=_c(d.get("role")) or "Client", text=text,
                    rating=_i(d.get("rating", 5)), date=_c(d.get("date")) or None,
                    active=_b(d.get("active", True)), sort_order=_i(d.get("sort_order")))
    db.session.add(t); db.session.commit()
    return jsonify({"success": True, "testimonial": t.to_dict()}), 201

@catalog_bp.route("/testimonials/<int:tid>", methods=["PUT"])
@role_required("admin")
def update_testimonial(tid):
    t = Testimonial.query.get_or_404(tid)
    d = request.get_json() or {}
    if "name" in d: t.name = _c(d.get("name")) or t.name
    if "role" in d: t.role = _c(d.get("role")) or "Client"
    if "text" in d: t.text = _c(d.get("text")) or t.text
    if "rating" in d: t.rating = _i(d.get("rating", 5))
    if "date" in d: t.date = _c(d.get("date")) or None
    if "active" in d: t.active = _b(d.get("active"))
    if "sort_order" in d: t.sort_order = _i(d.get("sort_order"))
    db.session.commit()
    return jsonify({"success": True, "testimonial": t.to_dict()}), 200

@catalog_bp.route("/testimonials/<int:tid>", methods=["DELETE"])
@role_required("admin")
def delete_testimonial(tid):
    t = Testimonial.query.get_or_404(tid)
    db.session.delete(t); db.session.commit()
    return jsonify({"success": True}), 200
