import os
from flask import Blueprint, request, jsonify
from models.catalog_model import CatalogModel

chat_bp = Blueprint("chat", __name__, url_prefix="/api")

def _c(v): return str(v or "").strip()

# Modèle Claude utilisé par l'assistant (voir claude-api).
CHAT_MODEL = "claude-opus-4-8"
MAX_TOKENS = 500

def _system_prompt():
    """Construit le prompt système avec le catalogue RÉEL (base de données)."""
    try:
        models = (CatalogModel.query.filter_by(active=True)
                  .order_by(CatalogModel.sort_order.asc(), CatalogModel.id.asc()).all())
        lignes = [f"- {m.name} {m.size_m2 or ''} → {m.base_price}M DA "
                  f"({(m.type or 'chalet')}, {m.rooms or 0}ch)" for m in models]
        catalogue = "\n".join(lignes) if lignes else "(catalogue indisponible)"
    except Exception:
        catalogue = "(catalogue indisponible)"
    return (
        "Tu es Nour, la conseillère commerciale de Chalet Mobile, une entreprise "
        "algérienne de chalets mobiles et fixes.\n\n"
        "CATALOGUE ACTUEL (source: base de données) :\n" + catalogue + "\n\n"
        "INFOS : Livraison + montage inclus dans toute l'Algérie. Délai 4 à 8 semaines. "
        "Paiement échelonné (acompte 30%). Garantie structure 10 ans. Sur-mesure possible.\n\n"
        "RÈGLES :\n"
        "1. Réponds en français (ou en arabe/darija si le client écrit ainsi), ton chaleureux, 2 à 4 phrases.\n"
        "2. Aide à choisir un modèle, estimer un budget, demander un devis ou une visite.\n"
        "3. Pour un devis précis, invite à utiliser le simulateur de devis du site.\n"
        "4. N'invente jamais de prix ni de modèle : base-toi uniquement sur le catalogue ci-dessus.\n"
        "5. Si tu ne sais pas, propose de contacter un agent."
    )

@chat_bp.route("/chat", methods=["POST"])
def chat():
    """Proxy IA (Claude) côté serveur : la clé API reste sur le serveur.
    Renvoie toujours 200 ; le frontend retombe sur ses réponses locales si reply est absent."""
    d = request.get_json() or {}
    message = _c(d.get("message"))
    history = d.get("history") or []
    if not message:
        return jsonify({"success": False, "reply": None, "message": "Message requis."}), 400

    key = (os.getenv("ANTHROPIC_API_KEY", "") or "").strip()
    if not key:
        return jsonify({"success": False, "configured": False, "reply": None,
                        "message": "Assistant IA non configuré (ANTHROPIC_API_KEY manquante dans backend/.env)."}), 200

    try:
        import anthropic
    except ImportError:
        return jsonify({"success": False, "configured": False, "reply": None,
                        "message": "SDK 'anthropic' non installé (pip install anthropic)."}), 200

    # Historique : derniers messages {role: user|assistant, content}
    msgs = []
    if isinstance(history, list):
        for h in history[-8:]:
            if not isinstance(h, dict):
                continue
            role = h.get("role")
            content = _c(h.get("content"))
            if role in ("user", "assistant") and content:
                msgs.append({"role": role, "content": content})
    msgs.append({"role": "user", "content": message})

    try:
        client = anthropic.Anthropic(api_key=key)
        resp = client.messages.create(
            model=CHAT_MODEL,
            max_tokens=MAX_TOKENS,
            system=_system_prompt(),
            messages=msgs,
        )
        reply = "".join(
            getattr(b, "text", "") for b in resp.content if getattr(b, "type", "") == "text"
        ).strip()
        return jsonify({"success": True, "configured": True, "reply": reply or None}), 200
    except Exception as e:
        return jsonify({"success": False, "configured": True, "reply": None, "message": str(e)}), 200
