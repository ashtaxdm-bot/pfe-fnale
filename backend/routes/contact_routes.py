from flask import Blueprint, request, jsonify
from extensions import db
from models.contact_message import ContactMessage
from utils.decorators import role_required

contact_bp = Blueprint("contact", __name__, url_prefix="/api/contact")
def _c(v): return str(v or "").strip()

@contact_bp.route("", methods=["POST"])
def send_message():
    d=request.get_json() or {}
    name=_c(d.get("name")); email=_c(d.get("email")).lower()
    phone=_c(d.get("phone")); message=_c(d.get("message")); wilaya=_c(d.get("wilaya"))
    if not name or not email or not message:
        return jsonify({"success":False,"message":"Nom, email et message obligatoires."}), 400
    msg=ContactMessage(name=name,email=email,phone=phone,message=message,wilaya=wilaya)
    db.session.add(msg); db.session.commit()
    return jsonify({"success":True,"message":"Message envoyé.","contact":msg.to_dict()}), 201

@contact_bp.route("", methods=["GET"])
@role_required("admin","agent")
def get_messages():
    status=_c(request.args.get("status"))
    q=ContactMessage.query
    if status: q=q.filter_by(status=status)
    msgs=q.order_by(ContactMessage.created_at.desc()).all()
    return jsonify({"success":True,"count":len(msgs),"messages":[m.to_dict() for m in msgs]}), 200

@contact_bp.route("/<int:mid>/status", methods=["PUT"])
@role_required("admin","agent")
def update_status(mid):
    msg=ContactMessage.query.get_or_404(mid); data=request.get_json() or {}
    status=_c(data.get("status"))
    if status not in ["non_lu","lu","traite"]: return jsonify({"success":False,"message":"Statut invalide."}), 400
    msg.status=status; db.session.commit()
    return jsonify({"success":True,"contact":msg.to_dict()}), 200

@contact_bp.route("/<int:mid>/reply", methods=["PUT"])
@role_required("admin","agent")
def reply_message(mid):
    msg=ContactMessage.query.get_or_404(mid); data=request.get_json() or {}
    msg.agent_reply=_c(data.get("reply")); msg.status="traite"; db.session.commit()
    return jsonify({"success":True,"contact":msg.to_dict()}), 200

@contact_bp.route("/<int:mid>", methods=["DELETE"])
@role_required("admin")
def delete_message(mid):
    msg=ContactMessage.query.get_or_404(mid); db.session.delete(msg); db.session.commit()
    return jsonify({"success":True}), 200

@contact_bp.route("/my-replies", methods=["GET"])
def my_replies():
    """Client can check if agent replied to their messages."""
    email = request.args.get("email","").strip().lower()
    if not email:
        return jsonify({"success":False,"message":"Email requis."}), 400
    msgs = ContactMessage.query.filter_by(email=email).filter(
        ContactMessage.agent_reply != None
    ).order_by(ContactMessage.created_at.desc()).all()
    return jsonify({"success":True,"messages":[m.to_dict() for m in msgs]}), 200
