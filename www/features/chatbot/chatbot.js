/**
 * Chalet Mobile — Chatbot IA "Nour" v5.0 FINAL PREMIUM
 * ════════════════════════════════════════════════════════
 * Architecture : NLP TF-IDF + Claude API + Parcours guidé intelligent
 * Nouveautés v5 :
 *  - Recommandation personnalisée par profil (famille/investisseur/pro)
 *  - Calculateur de budget interactif
 *  - Comparateur de modèles côte à côte
 *  - Galerie images des modèles dans le chat
 *  - Détection de la page courante pour réponses contextuelles
 *  - Satisfaction score après interaction
 *  - Mode nuit automatique
 *  - Miniature "aperçu rapide" avant devis
 *  - Réponses multilingues FR/AR/Darija
 */
(function () {
  "use strict";

  // ══════════════════════════════════════════════════════════════
  // CONFIG
  // ══════════════════════════════════════════════════════════════
  const CFG = {
    BOT_NAME: "Nour",
    BOT_TITLE: "Conseillère Chalet Mobile",
    BOT_EMOJI: "🏡",
    USER_EMOJI: "👤",
    COMPANY: "Chalet Mobile 🇩🇿",
    // L'IA est appelée via le proxy serveur /api/chat (la clé reste côté serveur).
    MAX_TOKENS: 500,
    TYPING_MIN: 500,
    TYPING_MAX: 1200,
    HISTORY_KEEP: 8,
    TEL: "+213 000 000 000",
    EMAIL: "contact@chaletmobile.dz",
    ADRESSE: "Blida, Algérie",
  };

  // ══════════════════════════════════════════════════════════════
  // CSS PREMIUM v5
  // ══════════════════════════════════════════════════════════════
  const CSS = `
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap');
  :root{
    --cm-gold:#E6A817;--cm-gold2:#C8860A;--cm-gold-light:#FEF9C3;
    --cm-dark:#0F1923;--cm-dark2:#1A2637;--cm-dark3:#243044;
    --cm-white:#FFFFFF;--cm-gray:#F2F5F9;--cm-gray2:#E4EAF3;
    --cm-text:#1A2637;--cm-muted:#7A8BA0;--cm-green:#22C55E;
    --cm-blue:#3B82F6;--cm-purple:#8B5CF6;--cm-red:#EF4444;
    --cm-radius:22px;--cm-font:'Plus Jakarta Sans',system-ui,sans-serif;
    --cm-shadow:0 32px 80px rgba(0,0,0,.22),0 8px 24px rgba(0,0,0,.12);
    --cm-btn-shadow:0 8px 32px rgba(230,168,23,.45);
  }
  @media(prefers-color-scheme:dark){
    :root{--cm-white:#1A2637;--cm-gray:#0F1923;--cm-gray2:#243044;--cm-text:#E5EAF3;--cm-muted:#8A9BB5;}
  }

  /* ─── Bouton flottant ─── */
  #cmBtn{position:fixed;bottom:26px;right:26px;width:64px;height:64px;border-radius:50%;
    border:none;cursor:pointer;z-index:10000;
    background:linear-gradient(145deg,var(--cm-gold),var(--cm-gold2));
    color:var(--cm-dark);font-size:26px;
    display:flex;align-items:center;justify-content:center;
    box-shadow:var(--cm-btn-shadow);
    transition:transform .25s cubic-bezier(.34,1.56,.64,1),box-shadow .25s;
    animation:cmPulse 3s ease-in-out infinite;font-family:var(--cm-font);}
  #cmBtn:hover{transform:scale(1.13);box-shadow:0 14px 48px rgba(230,168,23,.65);}
  #cmBtn:active{transform:scale(.96);}
  @keyframes cmPulse{0%,100%{box-shadow:0 8px 32px rgba(230,168,23,.45);}
    50%{box-shadow:0 12px 50px rgba(230,168,23,.7),0 0 0 10px rgba(230,168,23,.1);}}

  #cmBadge{position:absolute;top:-4px;right:-4px;min-width:20px;height:20px;border-radius:10px;
    background:#EF4444;border:2.5px solid #fff;font-size:9px;font-weight:900;color:#fff;
    display:none;align-items:center;justify-content:center;padding:0 4px;font-family:var(--cm-font);}
  #cmBadge.visible{display:flex;}

  /* Tooltip d'accueil */
  #cmTooltip{position:fixed;bottom:106px;right:26px;background:var(--cm-dark);color:#fff;
    padding:10px 16px;border-radius:14px;font-size:13px;font-weight:700;
    box-shadow:0 8px 28px rgba(0,0,0,.25);z-index:9999;
    font-family:var(--cm-font);white-space:nowrap;
    animation:cmFadeIn .4s ease;pointer-events:none;}
  #cmTooltip::after{content:'';position:absolute;bottom:-7px;right:22px;
    border:7px solid transparent;border-top-color:var(--cm-dark);border-bottom:none;}

  /* ─── Fenêtre principale ─── */
  #cmWin{position:fixed;bottom:106px;right:26px;width:420px;max-width:calc(100vw - 32px);
    height:620px;max-height:calc(100vh - 130px);background:var(--cm-white);
    border-radius:var(--cm-radius);overflow:hidden;display:none;flex-direction:column;
    z-index:10000;box-shadow:var(--cm-shadow);border:1px solid rgba(255,255,255,.15);
    font-family:var(--cm-font);}
  #cmWin.open{display:flex;animation:cmSlide .35s cubic-bezier(.34,1.2,.64,1);}
  @keyframes cmSlide{from{opacity:0;transform:translateY(24px) scale(.96);}to{opacity:1;transform:none;}}

  /* ─── Header ─── */
  #cmHead{background:linear-gradient(135deg,var(--cm-dark) 0%,var(--cm-dark2) 55%,#162240 100%);
    padding:15px 18px 13px;display:flex;align-items:center;gap:12px;flex-shrink:0;
    position:relative;overflow:hidden;}
  #cmHead::before{content:'';position:absolute;inset:0;
    background:radial-gradient(ellipse at 85% -20%,rgba(230,168,23,.2) 0%,transparent 60%);
    pointer-events:none;}
  #cmHead::after{content:'';position:absolute;bottom:0;left:0;right:0;height:1px;
    background:linear-gradient(90deg,transparent,rgba(230,168,23,.4),transparent);}
  .cm-av{width:46px;height:46px;border-radius:14px;flex-shrink:0;position:relative;z-index:1;
    background:linear-gradient(145deg,var(--cm-gold),var(--cm-gold2));
    display:flex;align-items:center;justify-content:center;font-size:22px;
    box-shadow:0 4px 16px rgba(230,168,23,.4);}
  .cm-av-ring{position:absolute;inset:-3px;border-radius:17px;
    border:1.5px solid rgba(230,168,23,.4);animation:cmRingPulse 3s ease-in-out infinite;}
  @keyframes cmRingPulse{0%,100%{opacity:.4;}50%{opacity:1;}}
  .cm-info{flex:1;position:relative;z-index:1;}
  .cm-name{font-size:15px;font-weight:800;color:#fff;letter-spacing:-.01em;}
  .cm-sub{font-size:11px;color:rgba(255,255,255,.55);margin-top:1px;}
  .cm-online{display:flex;align-items:center;gap:5px;font-size:11px;color:#86efac;margin-top:3px;font-weight:600;}
  .cm-dot{width:7px;height:7px;border-radius:50%;background:var(--cm-green);animation:cmBlink 2s ease-in-out infinite;}
  @keyframes cmBlink{0%,100%{opacity:1;}50%{opacity:.25;}}
  #cmHeadActions{position:relative;z-index:1;display:flex;gap:6px;}
  .cm-hbtn{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.15);color:rgba(255,255,255,.8);
    width:30px;height:30px;border-radius:9px;cursor:pointer;font-size:13px;flex-shrink:0;
    display:flex;align-items:center;justify-content:center;transition:.2s;}
  .cm-hbtn:hover{background:rgba(255,255,255,.2);color:#fff;}

  /* Barre de progression */
  #cmProgress{height:3px;background:var(--cm-dark3);flex-shrink:0;overflow:hidden;}
  #cmProgressFill{height:100%;width:0%;background:linear-gradient(90deg,var(--cm-gold),#FCD34D);transition:width .6s cubic-bezier(.4,0,.2,1);}

  /* ─── Corps ─── */
  #cmBody{flex:1;overflow-y:auto;padding:16px 14px 10px;background:var(--cm-gray);
    scroll-behavior:smooth;display:flex;flex-direction:column;gap:2px;}
  #cmBody::-webkit-scrollbar{width:3px;}
  #cmBody::-webkit-scrollbar-thumb{background:var(--cm-gray2);border-radius:3px;}

  /* ─── Messages ─── */
  .cm-row{display:flex;align-items:flex-end;gap:8px;margin:3px 0;}
  .cm-row.u{flex-direction:row-reverse;}
  .cm-mav{width:30px;height:30px;border-radius:50%;flex-shrink:0;
    display:flex;align-items:center;justify-content:center;font-size:14px;}
  .cm-bav{background:var(--cm-dark);box-shadow:0 2px 8px rgba(15,25,35,.3);}
  .cm-uav{background:linear-gradient(145deg,var(--cm-gold),var(--cm-gold2));}
  .cm-col{display:flex;flex-direction:column;max-width:82%;}
  .cm-row.u .cm-col{align-items:flex-end;}
  .cm-bub{padding:11px 14px;border-radius:18px;font-size:13.5px;line-height:1.6;word-break:break-word;}
  .cm-bub.bot{background:var(--cm-white);color:var(--cm-text);border:1px solid rgba(0,0,0,.06);
    border-bottom-left-radius:5px;box-shadow:0 2px 8px rgba(0,0,0,.06);animation:cmFadeIn .25s ease;}
  .cm-bub.usr{background:linear-gradient(145deg,var(--cm-gold),#D4920A);color:var(--cm-dark);
    font-weight:600;border-bottom-right-radius:5px;box-shadow:0 4px 16px rgba(230,168,23,.3);animation:cmFadeIn .2s ease;}
  @keyframes cmFadeIn{from{opacity:0;transform:translateY(6px) scale(.98);}to{opacity:1;transform:none;}}
  .cm-ts{font-size:10px;color:var(--cm-muted);margin-top:4px;}

  /* ─── Chips ─── */
  .cm-chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px 38px;animation:cmFadeIn .3s ease;}
  .cm-chip{border:1.5px solid var(--cm-gray2);background:var(--cm-white);color:var(--cm-text);
    padding:6px 13px;border-radius:999px;cursor:pointer;font-size:12.5px;font-weight:600;
    transition:all .18s;font-family:var(--cm-font);box-shadow:0 1px 4px rgba(0,0,0,.06);}
  .cm-chip:hover{border-color:var(--cm-gold);background:#FFFBEB;color:var(--cm-gold2);
    transform:translateY(-1px);box-shadow:0 4px 14px rgba(230,168,23,.2);}

  /* ─── Card chalet ─── */
  .cm-card{border:1.5px solid var(--cm-gray2);border-radius:16px;overflow:hidden;
    background:var(--cm-white);margin-top:6px;cursor:pointer;text-decoration:none;display:block;
    transition:border-color .2s,transform .2s,box-shadow .2s;box-shadow:0 2px 8px rgba(0,0,0,.05);}
  .cm-card:hover{border-color:var(--cm-gold);transform:translateY(-2px);box-shadow:0 8px 28px rgba(230,168,23,.18);}
  .cm-card img{width:100%;height:105px;object-fit:cover;display:block;}
  .cm-card-body{padding:10px 12px 12px;}
  .cm-card-name{font-weight:800;font-size:13px;color:var(--cm-text);}
  .cm-card-price{font-size:13px;color:var(--cm-gold2);font-weight:800;margin-top:2px;}
  .cm-card-tags{display:flex;gap:4px;flex-wrap:wrap;margin-top:6px;}
  .cm-tag{background:var(--cm-gold-light);color:#92400E;font-size:10px;font-weight:700;padding:2px 8px;border-radius:20px;}

  /* ─── Comparateur ─── */
  .cm-compare{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px;}
  .cm-compare-col{border:1.5px solid var(--cm-gray2);border-radius:14px;padding:10px;text-align:center;cursor:pointer;transition:.2s;}
  .cm-compare-col:hover,.cm-compare-col.selected{border-color:var(--cm-gold);background:#FFFBEB;}
  .cm-compare-col img{width:100%;height:70px;object-fit:cover;border-radius:10px;margin-bottom:6px;}
  .cm-compare-col .name{font-size:11px;font-weight:800;color:var(--cm-text);}
  .cm-compare-col .price{font-size:12px;color:var(--cm-gold2);font-weight:800;}

  /* ─── Table comparatif ─── */
  .cm-table{width:100%;border-collapse:collapse;font-size:12px;margin-top:8px;}
  .cm-table th{background:var(--cm-dark);color:rgba(255,255,255,.8);padding:7px 10px;text-align:left;font-weight:700;font-size:11px;}
  .cm-table th:last-child{text-align:right;}
  .cm-table td{padding:7px 10px;border-bottom:1px solid var(--cm-gray2);}
  .cm-table tr:last-child td{border-bottom:none;}
  .cm-price{color:var(--cm-gold2);font-weight:800;text-align:right;}

  /* ─── Calculateur budget ─── */
  .cm-calc{background:linear-gradient(135deg,#FEF9C3,#FEF3C7);border:1.5px solid #FDE68A;
    border-radius:16px;padding:14px;margin-top:8px;}
  .cm-calc-title{font-size:13px;font-weight:800;color:#92400E;margin-bottom:10px;}
  .cm-calc-row{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;font-size:12px;}
  .cm-calc-row label{color:#7A8BA0;font-weight:600;}
  .cm-calc-row span{font-weight:800;color:var(--cm-text);}
  .cm-calc-total{background:var(--cm-dark);color:var(--cm-gold);border-radius:12px;padding:10px 14px;
    display:flex;justify-content:space-between;align-items:center;margin-top:10px;}
  .cm-calc-total .lbl{font-size:11px;font-weight:700;}
  .cm-calc-total .val{font-size:16px;font-weight:900;}

  /* ─── Satisfaction ─── */
  .cm-satisfaction{background:var(--cm-white);border:1.5px solid var(--cm-gray2);border-radius:16px;
    padding:14px;margin-top:8px;text-align:center;}
  .cm-satisfaction p{font-size:13px;font-weight:700;color:var(--cm-text);margin-bottom:10px;}
  .cm-stars{display:flex;justify-content:center;gap:8px;}
  .cm-star{font-size:28px;cursor:pointer;transition:.2s;opacity:.4;}
  .cm-star:hover,.cm-star.active{opacity:1;transform:scale(1.2);}

  /* ─── Progress devis ─── */
  .cm-prog{background:var(--cm-gray2);border-radius:99px;height:5px;margin-top:10px;overflow:hidden;}
  .cm-prog-fill{height:100%;border-radius:99px;background:linear-gradient(90deg,var(--cm-gold),#FCD34D);transition:width .5s;}
  .cm-step-label{font-size:10px;color:var(--cm-muted);margin-top:4px;}

  /* ─── Typing ─── */
  .cm-typing{display:inline-flex;align-items:center;gap:4px;padding:4px 2px;}
  .cm-td{width:7px;height:7px;border-radius:50%;background:var(--cm-muted);animation:cmTd 1.3s infinite ease-in-out;}
  .cm-td:nth-child(2){animation-delay:.18s;}.cm-td:nth-child(3){animation-delay:.36s;}
  @keyframes cmTd{0%,60%,100%{transform:translateY(0);opacity:.4;}30%{transform:translateY(-5px);opacity:1;}}

  /* ─── Succès ─── */
  .cm-success{background:linear-gradient(135deg,#F0FDF4,#DCFCE7);border:1px solid #86EFAC;
    border-radius:14px;padding:14px 16px;margin-top:6px;}
  .cm-success .cm-si{font-size:26px;margin-bottom:6px;}
  .cm-success p{font-size:13px;color:#166534;font-weight:700;margin:0;}
  .cm-success .cm-sub2{font-size:12px;font-weight:400;margin-top:4px;color:#15803D;}

  /* ─── Divider date ─── */
  .cm-date-sep{display:flex;align-items:center;gap:8px;font-size:10.5px;color:var(--cm-muted);margin:8px 0;font-weight:600;}
  .cm-date-sep::before,.cm-date-sep::after{content:'';flex:1;height:1px;background:var(--cm-gray2);}

  /* ─── Quick reply badge ─── */
  .cm-qr-badge{display:inline-flex;align-items:center;gap:4px;background:var(--cm-gold-light);
    color:#92400E;font-size:11px;font-weight:700;padding:3px 9px;border-radius:999px;margin-bottom:6px;}

  /* ─── Footer ─── */
  #cmFoot{border-top:1px solid var(--cm-gray2);background:var(--cm-white);padding:10px 12px 9px;flex-shrink:0;}
  #cmBox{display:flex;align-items:center;gap:8px;background:var(--cm-gray);
    border:1.5px solid var(--cm-gray2);border-radius:16px;padding:7px 8px 7px 14px;transition:.2s;}
  #cmBox:focus-within{border-color:var(--cm-gold);background:var(--cm-white);box-shadow:0 0 0 3px rgba(230,168,23,.12);}
  #cmIn{flex:1;border:none;background:transparent;outline:none;font-size:13.5px;color:var(--cm-text);font-family:var(--cm-font);}
  #cmIn::placeholder{color:var(--cm-muted);}
  #cmSend{border:none;background:linear-gradient(145deg,var(--cm-gold),var(--cm-gold2));color:var(--cm-dark);
    width:38px;height:38px;border-radius:12px;cursor:pointer;font-size:16px;flex-shrink:0;
    display:flex;align-items:center;justify-content:center;transition:.15s;box-shadow:0 4px 14px rgba(230,168,23,.3);}
  #cmSend:hover{transform:scale(1.08);}#cmSend:active{transform:scale(.95);}
  #cmPowered{font-size:10px;color:var(--cm-muted);text-align:center;margin-top:6px;letter-spacing:.02em;}
  #cmPowered span{color:var(--cm-gold2);font-weight:700;}

  /* ─── Responsive ─── */
  @media(max-width:640px){
    #cmWin{right:8px;bottom:94px;width:calc(100vw - 16px);height:calc(100vh - 115px);}
    #cmBtn{right:16px;bottom:16px;}
    .cm-chips{margin-left:0;}
    .cm-compare{grid-template-columns:1fr;}
  }
  @media(prefers-reduced-motion:reduce){
    #cmBtn,#cmWin,.cm-bub,.cm-chip{animation:none!important;transition:none!important;}
  }
`;

  // ══════════════════════════════════════════════════════════════
  // CATALOGUE ENRICHI
  // ══════════════════════════════════════════════════════════════
  // Catalogue chargé depuis la base (source de vérité) — /api/models
  let CATALOG = [];
  (function loadCatalog(){
    fetch('/api/models').then(function(r){return r.json();}).then(function(d){
      if(d && d.models){
        CATALOG = d.models.map(function(m){
          return { id:m.slug, name:m.name, size:m.size_m2, price:m.base_price, type:m.type,
                   page:'/features/model/model.html?id='+m.slug, img:m.image, tags:m.tags||[],
                   rooms:m.rooms, bathrooms:m.bathrooms, desc:m.description, rating:m.rating };
        });
      }
    }).catch(function(){});
  })();

  // ══════════════════════════════════════════════════════════════
  // ÉTAT
  // ══════════════════════════════════════════════════════════════
  function _loadHistory() {
    try {
      return JSON.parse(localStorage.getItem("cm_chat_history") || "[]");
    } catch (e) {
      return [];
    }
  }
  function _saveHistory(h) {
    try {
      localStorage.setItem("cm_chat_history", JSON.stringify(h.slice(-20)));
    } catch (e) {}
  }

  let STATE = {
    flow: "idle",
    devis: {},
    devisStep: 0,
    agent: {},
    agentStep: 0,
    compare: [], // ids des modèles à comparer
    profile: null, // 'famille'|'investisseur'|'pro'|'solo'
    history: _loadHistory(),
    busy: false,
    opened: false,
    msgCount: 0,
    satisfShown: false,
  };

  // ══════════════════════════════════════════════════════════════
  // NLP — TF-IDF + Cosine + Hard Rules + Extra Patterns
  // ══════════════════════════════════════════════════════════════
  const CORPUS = {
    greeting: [
      "bonjour",
      "bonsoir",
      "salut",
      "coucou",
      "hello",
      "hey",
      "salam",
      "bjr",
      "slt",
      "marhba",
      "ahlan",
      "bonne journée",
      "bsr",
      "wesh",
      "labas",
      "hi",
      "salam alikoum",
      "assalam",
      "ya nour",
    ],
    thanks: [
      "merci",
      "merci beaucoup",
      "merci bien",
      "thanks",
      "shukran",
      "barak allahou",
      "mrc",
      "cimer",
      "merci a vous",
      "nickel",
      "parfait",
      "super",
    ],
    bye: [
      "au revoir",
      "bye",
      "goodbye",
      "à bientôt",
      "ciao",
      "à plus",
      "bonne soirée",
      "tchao",
      "à la prochaine",
      "bonne continuation",
      "bonne chance",
    ],
    devis: [
      "je veux un devis",
      "demander un devis",
      "faire un devis",
      "simuler",
      "formulaire devis",
      "commander un chalet",
      "acheter un chalet",
      "soumettre une demande",
      "devis gratuit",
      "faire ma demande",
      "je veux commander",
      "comment commander",
      "je veux acheter",
      "passer commande",
      "lancer une commande",
    ],
    message_agent: [
      "contacter un agent",
      "parler à un conseiller",
      "envoyer un message",
      "joindre l equipe",
      "whatsapp",
      "appeler",
      "rappel téléphonique",
      "écrire à un agent",
      "message pour l equipe",
      "conseiller commercial",
      "joindre le service",
      "contact",
      "besoin aide humaine",
    ],
    prix: [
      "combien coûte",
      "quel est le prix",
      "tarif chalet",
      "grille tarifaire",
      "prix des modèles",
      "budget nécessaire",
      "combien faut il",
      "estimation prix",
      "voir les tarifs",
      "coût total",
      "les prix",
      "tarifs",
      "les tarif",
      "liste des prix",
      "cout",
      "tarification",
    ],
    comparaison: [
      "comparer",
      "différence entre",
      "lequel est mieux",
      "versus",
      "vs",
      "avantages et inconvénients",
      "quel est le meilleur",
      "distinguer",
      "choisir entre",
      "comparatif",
      "compare moi",
      "comparez",
    ],
    reco_habitation: [
      "chalet pour habitation",
      "chalet pour famille",
      "logement principal",
      "résidence",
      "vivre dedans",
      "maison principale",
      "foyer",
      "enfants",
      "famille nombreuse",
      "habiter",
      "maison",
      "résidence principale",
    ],
    reco_vacances: [
      "chalet vacances",
      "bord de mer",
      "montagne",
      "location saisonnière",
      "chalet été",
      "plage",
      "tourisme",
      "détente week-end",
      "louer",
      "airbnb",
      "saison",
    ],
    reco_bureau: [
      "bureau modulaire",
      "local professionnel",
      "espace de travail",
      "bureau entreprise",
      "commerce",
      "agence",
      "startup",
      "chalet bureau",
      "professionnel",
      "showroom",
      "boutique",
    ],
    reco_general: [
      "recommandez moi",
      "que me conseillez vous",
      "quel est le meilleur",
      "idéal pour moi",
      "le plus adapté",
      "que proposez vous",
      "aide moi choisir",
      "quel modèle choisir",
      "conseille moi",
      "pour moi",
    ],
    budget_mention: [
      "j ai 200 millions",
      "mon budget est",
      "avec 300 millions",
      "budget limité",
      "je peux mettre",
      "je dispose de",
      "budget de",
      "avec un budget",
    ],
    calculateur: [
      "calculer",
      "simulation",
      "estimer",
      "calcul",
      "simuler le prix",
      "calculer le prix",
      "combien vais payer",
      "total à payer",
      "calcul devis",
      "simulation prix",
    ],
    visite: [
      "planifier une visite",
      "visiter le chalet",
      "voir en vrai",
      "rendez-vous",
      "venir voir",
      "déplacement",
      "showroom",
      "exposition",
      "rdv",
      "je veux venir",
    ],
    livraison: [
      "délai de livraison",
      "combien de temps pour fabriquer",
      "quand sera livré",
      "délai fabrication",
      "durée fabrication",
      "livraison rapide",
      "temps de fabrication",
      "quand",
    ],
    options: [
      "options disponibles",
      "équipements",
      "climatiseur",
      "cuisine équipée",
      "barreaudage",
      "panneau solaire",
      "fenêtres",
      "sanitaire",
      "meubles",
      "accessoires",
      "que comprend",
      "ce qui est inclus",
    ],
    garantie: [
      "garantie",
      "service après vente",
      "sav",
      "couvert par garantie",
      "durée garantie",
      "en cas de problème",
    ],
    solaire: [
      "panneaux solaires",
      "énergie solaire",
      "photovoltaïque",
      "autonome électriquement",
      "solaire",
      "indépendant réseau",
      "énergie renouvelable",
    ],
    financement: [
      "financement",
      "crédit",
      "facilité de paiement",
      "mensualités",
      "payer en tranches",
      "échelonner",
      "traite",
      "crédit bancaire",
    ],
    acompte: [
      "acompte",
      "premier versement",
      "pourcentage à payer",
      "combien pour commencer",
      "avance",
      "dépôt initial",
    ],
    mode_paiement: [
      "virement bancaire",
      "paiement CCP",
      "baridi mob",
      "edahabia",
      "chèque",
      "comment payer",
      "modes de paiement",
    ],
    materiaux: [
      "matériaux construction",
      "panneaux",
      "structure",
      "bois métal acier",
      "de quoi est fait",
      "composition",
      "épaisseur panneaux",
      "qualité",
    ],
    permis: [
      "permis de construire",
      "autorisation",
      "mairie",
      "apc",
      "réglementation",
      "légal",
      "déclaration préalable",
    ],
    investissement: [
      "investissement locatif",
      "louer",
      "rentabilité",
      "revenus locatifs",
      "location saisonnière",
      "retour sur investissement",
      "airbnb",
      "mettre en location",
      "investir",
    ],
    adresse: [
      "où êtes vous",
      "votre adresse",
      "localisation",
      "showroom",
      "dépôt",
      "où trouver",
      "siège",
      "se trouver",
      "votre bureau",
    ],
    suivi_commande: [
      "suivre ma commande",
      "avancement fabrication",
      "état de ma commande",
      "suivi production",
      "où en est ma commande",
    ],
    transport_inclus: [
      "livraison incluse",
      "transport compris",
      "prix tout inclus",
      "frais de livraison",
      "transport payant",
      "montage inclus",
      "frais cachés",
    ],
    durabilite: [
      "durée de vie",
      "combien d années",
      "résiste longtemps",
      "solidité",
      "vie du chalet",
      "longévité",
      "durable",
      "résistance",
    ],
    climat: [
      "résiste au froid",
      "résiste chaleur",
      "isolation thermique",
      "chaud hiver",
      "froid été",
      "température",
      "zones climatiques",
      "intempéries",
    ],
    sav: [
      "problème après livraison",
      "panne",
      "défaut",
      "réparation",
      "cassé",
      "dommage",
      "service après vente",
      "intervention technique",
    ],
  };

  const STOPWORDS = new Set([
    "je",
    "tu",
    "il",
    "elle",
    "nous",
    "vous",
    "ils",
    "elles",
    "le",
    "la",
    "les",
    "un",
    "une",
    "des",
    "de",
    "du",
    "ce",
    "ma",
    "mon",
    "mes",
    "pas",
    "ne",
    "qui",
    "que",
    "mais",
    "ou",
    "et",
    "car",
    "donc",
    "si",
    "est",
    "sont",
    "était",
    "être",
    "avoir",
    "ai",
    "as",
    "a",
    "avons",
    "avez",
    "ont",
    "se",
    "me",
    "te",
    "lui",
    "leur",
    "y",
    "en",
    "au",
    "aux",
    "pour",
    "dans",
    "avec",
    "sur",
    "par",
    "dont",
    "quoi",
    "comment",
    "quel",
    "quelle",
    "quels",
    "quelles",
    "votre",
    "notre",
    "leur",
  ]);

  const TYPO_MAP = {
    bsr: "bonsoir",
    bjr: "bonjour",
    slt: "salut",
    mci: "merci",
    svp: "s il vous plaît",
    wesh: "salut",
    labas: "comment ça va",
    marhba: "bienvenue",
    kifach: "comment faire",
    bghit: "je veux",
    nbghi: "je veux",
    bkam: "combien",
    chhal: "combien",
    garenti: "garantie",
    garrantie: "garantie",
    livreson: "livraison",
    delai: "délai",
    duree: "durée",
    materiau: "matériaux",
    ya: "cher",
    nour: "nour",
  };

  const EXTRA_PATTERNS = [
    [
      /c'est quoi|qu'est.ce|c'est quoi un chalet|qu'est-ce qu'un chalet|presentez|présent/i,
      "greeting",
    ],
    [
      /je veux|j'aimerais|j'aimerai|je souhaite|je cherche|je voudrai|je voudrais/i,
      "reco_general",
    ],
    [
      /moins cher|économique|pas cher|petit budget|abordable|le moins|pas trop cher/i,
      "prix",
    ],
    [
      /le plus grand|plus grand|grande surface|spacieux|maxi/i,
      "reco_habitation",
    ],
    [
      /comment.*fonctionne|comment ça marche|comment commander|comment acheter|processus|étapes|démarche/i,
      "devis",
    ],
    [
      /payer.*combien|faut.*combien|ca coute|coûte combien|quel prix|c'est combien/i,
      "prix",
    ],
    [/disponible|en stock|dispo|faites vous|vous faites/i, "livraison"],
    [
      /region|wilaya|zone|vous livrez|livrez.vous|toute l'algérie|partout/i,
      "transport_inclus",
    ],
    [
      /photo|image|voir|apparence|ressemble|look|style|design|montrez/i,
      "reco_general",
    ],
    [/maison|logement|habiter|vivre|résider|héberg/i, "reco_habitation"],
    [
      /vacances|week.end|détente|repos|loisir|mer|plage|montagne/i,
      "reco_vacances",
    ],
    [
      /travail|bureau|professionnel|entreprise|commerce|magasin|boutique|local/i,
      "reco_bureau",
    ],
    [/bghit|bghi.*chalet|nbghi|bghit.*nchri/i, "devis"],
    [/bkam|beshhal|bchhal/i, "prix"],
    [/wach kayn|kayn.*chalet|fin.*chalet/i, "reco_general"],
    [/kifach|kifesh|comment faire/i, "devis"],
    [/comparer|compare|comparatif|versus|vs|côte à côte/i, "comparaison"],
    [/calculer|simulation|simuler|estimer|calcul/i, "calculateur"],
    [/rentable|rentabilité|investir|revenus|louer/i, "investissement"],
    [
      /^(ok|d'accord|oui|yes|na3am|ewa|wah|ayeh|c'est bon|ça marche)$/i,
      "devis",
    ],
    [
      /info|renseignement|détail|informez.moi|dites.moi|expliquez|en savoir plus/i,
      "reco_general",
    ],
    [/seul|célibataire|jeune|étudiant|une personne/i, "reco_habitation"],
    [
      /famille|enfants|kids|grands.parents|5 personnes|plusieurs personnes/i,
      "reco_habitation",
    ],
    [/urgent|vite|rapidement|dès que possible|asap/i, "livraison"],
  ];

  const HARD_RULES = [
    [
      /\b(bonjour|bonsoir|salut|coucou|hello|hey|salam|bjr|slt|wesh|marhba|ya nour|assalam)\b/i,
      "greeting",
      0.99,
    ],
    [
      /\b(merci|thanks|shukran|mrc|cimer|nickel|parfait|super|excellent)\b/i,
      "thanks",
      0.99,
    ],
    [
      /\b(au revoir|bye|bonne journée|à bientôt|ciao|bonne chance)\b/i,
      "bye",
      0.99,
    ],
    [
      /\b(devis|simuler|commander|acheter|soumettre|je veux commander|passer commande)\b/i,
      "devis",
      0.92,
    ],
    [
      /\b(contacter|agent|conseiller|whatsapp|message|joindre|rappel|appeler)\b/i,
      "message_agent",
      0.9,
    ],
    [
      /\b(visite|visiter|rdv|rendez.?vous|venir voir|showroom)\b/i,
      "visite",
      0.9,
    ],
    [
      /\b(comparer|comparatif|vs|versus|lequel|différence)\b/i,
      "comparaison",
      0.9,
    ],
    [/\b(calculer|simulation|simuler|estimer|calcul)\b/i, "calculateur", 0.9],
    [
      /\b(investir|rentable|revenus|louer|airbnb|locatif)\b/i,
      "investissement",
      0.9,
    ],
    [/\b(solaire|photovolta|panneau.*solaire)\b/i, "solaire", 0.9],
    [/\b(acompte|avance|premier.*versement)\b/i, "acompte", 0.9],
    [/\b(baridi|edahabia|virement|ccp|chèque|payer)\b/i, "mode_paiement", 0.9],
    [/\b(garantie|sav|service après)\b/i, "garantie", 0.85],
    [/\b(sur mesure|personnalis|dimensions spéciales)\b/i, "options", 0.9],
    [
      /\b(famille|enfants|foyer|habitation|logement|maison|résidence)\b/i,
      "reco_habitation",
      0.82,
    ],
    [
      /\b(vacances|mer|plage|montagne|saisonnier|été|tourisme)\b/i,
      "reco_vacances",
      0.85,
    ],
    [
      /\b(bureau|entreprise|commerce|professionnel|agence|startup)\b/i,
      "reco_bureau",
      0.85,
    ],
    [/\b(prix|tarif|combien|coûte|grille|budget|coût)\b/i, "prix", 0.8],
    [/\b(livraison|délai|fabrication|semaine|quand)\b/i, "livraison", 0.8],
    [
      /\b(financement|crédit|mensualité|facilité|traite)\b/i,
      "financement",
      0.85,
    ],
    [/\b(option|équipement|climatiseur|cuisine|inclus)\b/i, "options", 0.8],
    [/\b(matériau|panneau|structure|bois|acier|qualité)\b/i, "materiaux", 0.85],
    [/\b(froid|chaud|chaleur|isolation|thermique|climat)\b/i, "climat", 0.85],
    [
      /\b(adresse|showroom|dépôt|où.*vous|siège|localisation)\b/i,
      "adresse",
      0.88,
    ],
    [/\b(panne|défaut|cassé|réparation|sav)\b/i, "sav", 0.9],
    [
      /\b(transport.*inclus|livraison.*incluse|tout.*compris|frais caché)\b/i,
      "transport_inclus",
      0.9,
    ],
    [/\b(permis|apc|mairie|autorisation|légal)\b/i, "permis", 0.9],
  ];

  function normalize(text) {
    return text
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/[^a-z0-9\s]/g, " ")
      .trim()
      .split(/\s+/)
      .map((w) => TYPO_MAP[w] || w)
      .join(" ");
  }
  function tokenize(text) {
    return normalize(text)
      .split(/\s+/)
      .filter((w) => w.length > 1 && !STOPWORDS.has(w));
  }
  function buildIDF(corpus) {
    const N = Object.keys(corpus).length;
    const df = {};
    Object.values(corpus).forEach((ex) => {
      const ws = new Set(ex.flatMap((e) => tokenize(e)));
      ws.forEach((w) => {
        df[w] = (df[w] || 0) + 1;
      });
    });
    const idf = {};
    Object.keys(df).forEach((w) => {
      idf[w] = Math.log((N + 1) / (df[w] + 1)) + 1;
    });
    return idf;
  }
  function tfidfVec(tokens, idf) {
    const tf = {};
    tokens.forEach((t) => {
      tf[t] = (tf[t] || 0) + 1;
    });
    const total = tokens.length || 1;
    const vec = {};
    Object.keys(tf).forEach((t) => {
      vec[t] = (tf[t] / total) * (idf[t] || Math.log(2));
    });
    return vec;
  }
  function cosine(a, b) {
    const keys = new Set([...Object.keys(a), ...Object.keys(b)]);
    let dot = 0,
      nA = 0,
      nB = 0;
    keys.forEach((k) => {
      const x = a[k] || 0,
        y = b[k] || 0;
      dot += x * y;
      nA += x * x;
      nB += y * y;
    });
    return nA && nB ? dot / Math.sqrt(nA * nB) : 0;
  }

  const _IDF = buildIDF(CORPUS);
  const _VECS = {};
  Object.entries(CORPUS).forEach(([intent, examples]) => {
    _VECS[intent] = tfidfVec(
      examples.flatMap((e) => tokenize(e)),
      _IDF,
    );
  });

  function detect(txt) {
    const t = txt.toLowerCase().trim();
    const bm = t.match(/\b(\d{2,4})\s*(m|millions?|M\b)?/i);
    const budget = bm ? parseInt(bm[1]) : null;
    for (const [re, intent, conf] of HARD_RULES)
      if (re.test(t)) return { intent, confidence: conf, budget };
    for (const [re, intent] of EXTRA_PATTERNS)
      if (re.test(t)) return { intent, confidence: 0.85, budget };
    const tokens = tokenize(txt);
    if (tokens.length) {
      const qVec = tfidfVec(tokens, _IDF);
      let best = "unknown",
        bestScore = 0;
      Object.entries(_VECS).forEach(([intent, vec]) => {
        const s = cosine(qVec, vec);
        if (s > bestScore) {
          bestScore = s;
          best = intent;
        }
      });
      if (bestScore >= 0.1)
        return {
          intent: best,
          confidence: Math.round(bestScore * 100) / 100,
          budget,
        };
    }
    if (budget && budget >= 100 && budget <= 700)
      return { intent: "budget_mention", confidence: 0.8, budget };
    if (t.length < 20) return { intent: "greeting", confidence: 0.6, budget };
    return { intent: "unknown", confidence: 0, budget };
  }

  // ══════════════════════════════════════════════════════════════
  // HELPERS DOM
  // ══════════════════════════════════════════════════════════════
  const $ = (id) => document.getElementById(id);
  const now = () =>
    new Date().toLocaleTimeString("fr-FR", {
      hour: "2-digit",
      minute: "2-digit",
    });
  const esc = (s) =>
    String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const fmt = (s) =>
    s.replace(/\*\*(.*?)\*\*/g, "<b>$1</b>").replace(/\n/g, "<br>");
  const body = () => $("cmBody");
  const scroll = () => {
    const b = body();
    if (b) b.scrollTop = b.scrollHeight;
  };
  const setProgress = (pct) => {
    const f = $("cmProgressFill");
    if (f) f.style.width = pct + "%";
  };

  function addMsg(html, role = "bot") {
    const b = body();
    const row = document.createElement("div");
    row.className = "cm-row" + (role === "user" ? " u" : "");
    const av = document.createElement("div");
    av.className = "cm-mav " + (role === "user" ? "cm-uav" : "cm-bav");
    av.textContent = role === "user" ? CFG.USER_EMOJI : CFG.BOT_EMOJI;
    const col = document.createElement("div");
    col.className = "cm-col";
    const bub = document.createElement("div");
    bub.className = "cm-bub " + (role === "user" ? "usr" : "bot");
    bub.innerHTML = html;
    const ts = document.createElement("div");
    ts.className = "cm-ts";
    ts.textContent = now();
    col.appendChild(bub);
    col.appendChild(ts);
    if (role === "user") {
      row.appendChild(col);
      row.appendChild(av);
    } else {
      row.appendChild(av);
      row.appendChild(col);
    }
    b.appendChild(row);
    scroll();
    STATE.msgCount++;
    // Après 6 messages, proposer satisfaction
    if (STATE.msgCount === 8 && !STATE.satisfShown && STATE.flow === "idle") {
      setTimeout(showSatisfaction, 1000);
    }
    return bub;
  }

  function addChips(items) {
    const b = body();
    const wrap = document.createElement("div");
    wrap.className = "cm-chips";
    items.forEach(({ label, value, emoji }) => {
      const btn = document.createElement("button");
      btn.className = "cm-chip";
      btn.textContent = (emoji ? emoji + " " : "") + label;
      btn.addEventListener("click", () => {
        wrap.remove();
        addMsg(esc((emoji ? emoji + " " : "") + label), "user");
        processInput(value || label);
      });
      wrap.appendChild(btn);
    });
    b.appendChild(wrap);
    scroll();
  }

  function showTyping() {
    const b = body();
    const row = document.createElement("div");
    row.className = "cm-row";
    row.id = "_cmTy";
    const av = document.createElement("div");
    av.className = "cm-mav cm-bav";
    av.textContent = CFG.BOT_EMOJI;
    const col = document.createElement("div");
    col.className = "cm-col";
    const bub = document.createElement("div");
    bub.className = "cm-bub bot";
    bub.innerHTML =
      '<div class="cm-typing"><div class="cm-td"></div><div class="cm-td"></div><div class="cm-td"></div></div>';
    col.appendChild(bub);
    row.appendChild(av);
    row.appendChild(col);
    b.appendChild(row);
    scroll();
  }
  function hideTyping() {
    $("_cmTy")?.remove();
  }

  function chaletCard(c) {
    return `<a href="${c.page}" class="cm-card">
    <img src="${c.img}" alt="${c.name}" onerror="this.src='/shared/images/wh_collection.jpeg'">
    <div class="cm-card-body">
      <div class="cm-card-name">🏡 ${c.name} — ${c.size}</div>
      <div class="cm-card-price">💰 ${c.price} millions DA</div>
      <div style="font-size:11px;color:#7A8BA0;margin-top:3px">${c.desc}</div>
      <div style="display:flex;align-items:center;gap:4px;margin-top:4px">
        <span style="color:#F59E0B;font-size:12px">${"★".repeat(Math.floor(c.rating))}${"☆".repeat(5 - Math.floor(c.rating))}</span>
        <span style="font-size:10px;color:#7A8BA0;font-weight:600">${c.rating}/5</span>
      </div>
      <div class="cm-card-tags">${c.tags
        .slice(0, 3)
        .map((t) => `<span class="cm-tag">${t}</span>`)
        .join("")}</div>
    </div></a>`;
  }

  // ══════════════════════════════════════════════════════════════
  // SATISFACTION
  // ══════════════════════════════════════════════════════════════
  function showSatisfaction() {
    STATE.satisfShown = true;
    const html = `<div class="cm-satisfaction">
    <p>Comment se passe votre expérience avec Nour ? ⭐</p>
    <div class="cm-stars">
      ${[1, 2, 3, 4, 5].map((i) => `<span class="cm-star" onclick="rateSatisfaction(${i})" title="${i} étoile${i > 1 ? "s" : ""}">★</span>`).join("")}
    </div>
    <div id="_satThanks" style="display:none;font-size:12px;color:#22c55e;font-weight:700;margin-top:8px">Merci pour votre avis ! 😊</div>
  </div>`;
    addMsg(html);
  }

  window.rateSatisfaction = function (n) {
    document
      .querySelectorAll(".cm-star")
      .forEach((s, i) => s.classList.toggle("active", i < n));
    const thanks = document.getElementById("_satThanks");
    if (thanks) thanks.style.display = "block";
    try {
      localStorage.setItem(
        "cm_satisfaction",
        JSON.stringify({ score: n, date: new Date().toISOString() }),
      );
    } catch (e) {}
    setTimeout(() => {
      const msgs = [
        "Merci pour votre retour ! Je m'améliore grâce à vous. 🙏",
        "Super ! Votre avis compte beaucoup pour nous. 😊",
      ];
      addMsg(msgs[Math.floor(Math.random() * msgs.length)]);
      addChips([
        { label: "Continuer", emoji: "💬", value: "__menu" },
        { label: "Demander un devis", emoji: "📋", value: "__devis" },
      ]);
    }, 1000);
  };

  // ══════════════════════════════════════════════════════════════
  // CALCULATEUR BUDGET
  // ══════════════════════════════════════════════════════════════
  function showCalculateur(modelId) {
    const c = CATALOG.find((x) => x.id === modelId) || CATALOG[0];
    const prixBase = c.price;
    const acompte30 = Math.round(prixBase * 0.3);
    const milieu40 = Math.round(prixBase * 0.4);
    const solde30 = Math.round(prixBase * 0.3);

    addMsg(`💰 <b>Simulation de budget — ${c.name}</b>
  <div class="cm-calc">
    <div class="cm-calc-title">📊 Répartition des paiements</div>
    <div class="cm-calc-row"><label>Prix total</label><span>${prixBase} millions DA</span></div>
    <div class="cm-calc-row"><label>Acompte (30%)</label><span style="color:#22c55e">${acompte30}M DA</span></div>
    <div class="cm-calc-row"><label>Mi-fabrication (40%)</label><span style="color:#3b82f6">${milieu40}M DA</span></div>
    <div class="cm-calc-row"><label>À la livraison (30%)</label><span style="color:#f59e0b">${solde30}M DA</span></div>
    <div class="cm-calc-total">
      <div><div class="lbl">Livraison + montage</div><div style="font-size:10px;opacity:.7">Inclus dans le prix</div></div>
      <div class="val">✅ Inclus</div>
    </div>
  </div>`);
    addChips([
      { label: "Demander ce devis", emoji: "📋", value: "__devis" },
      { label: "Voir un autre modèle", emoji: "🔄", value: "__modeles" },
      { label: "Contacter un agent", emoji: "👤", value: "__agent" },
    ]);
  }

  // ══════════════════════════════════════════════════════════════
  // COMPARATEUR
  // ══════════════════════════════════════════════════════════════
  function showComparateur() {
    STATE.compare = [];
    addMsg(
      `⚖️ <b>Comparateur de modèles</b><br>Choisissez 2 modèles à comparer côte à côte :`,
    );
    const html = `<div class="cm-compare" id="_compareGrid">
    ${CATALOG.map(
      (c) => `
      <div class="cm-compare-col" id="_cmp_${c.id}" onclick="toggleCompare('${c.id}')">
        <img src="${c.img}" onerror="this.src='/shared/images/wh_collection.jpeg'" alt="${c.name}">
        <div class="name">${c.name}</div>
        <div class="price">${c.size} · ${c.price}M DA</div>
      </div>`,
    ).join("")}
  </div>`;
    const bub = addMsg(html);
    const btn = document.createElement("button");
    btn.className = "cm-chip";
    btn.textContent = "⚖️ Comparer maintenant";
    btn.style.marginTop = "8px";
    btn.style.width = "100%";
    btn.style.borderRadius = "12px";
    btn.style.justifyContent = "center";
    btn.onclick = () => {
      btn.remove();
      execCompare();
    };
    bub.appendChild(btn);
    scroll();
  }

  window.toggleCompare = function (id) {
    const el = document.getElementById("_cmp_" + id);
    if (STATE.compare.includes(id)) {
      STATE.compare = STATE.compare.filter((x) => x !== id);
      el?.classList.remove("selected");
    } else if (STATE.compare.length < 2) {
      STATE.compare.push(id);
      el?.classList.add("selected");
      if (STATE.compare.length === 2) {
        setTimeout(() => {
          document.querySelector('[onclick*="execCompare"]')?.click();
        }, 300);
      }
    }
  };

  function execCompare() {
    if (STATE.compare.length < 2) {
      addMsg("Sélectionnez 2 modèles à comparer.");
      return;
    }
    const [a, b] = STATE.compare.map((id) => CATALOG.find((c) => c.id === id));
    if (!a || !b) return;
    const rows = [
      ["Surface", a.size, b.size],
      ["Prix", a.price + "M DA", b.price + "M DA"],
      ["Chambres", a.rooms || "Open space", b.rooms || "Open space"],
      ["SDB", a.bathrooms, b.bathrooms],
      ["Type", a.type, b.type],
      ["Note", a.rating + "/5", b.rating + "/5"],
    ];
    addMsg(`⚖️ <b>${a.name}</b> vs <b>${b.name}</b>
  <table class="cm-table" style="margin-top:10px">
    <tr><th>Critère</th><th>${a.name}</th><th style="text-align:right">${b.name}</th></tr>
    ${rows.map(([k, va, vb]) => `<tr><td style="color:#7A8BA0;font-size:11px">${k}</td><td style="font-weight:700">${va}</td><td class="cm-price">${vb}</td></tr>`).join("")}
  </table>
  <div style="margin-top:10px;font-size:12px;color:#7A8BA0">${a.desc}</div>`);
    addChips([
      { label: `Devis ${a.name}`, emoji: "📋", value: "__devis" },
      { label: `Devis ${b.name}`, emoji: "📋", value: "__devis" },
      { label: "Comparer d'autres", emoji: "🔄", value: "__comparaison" },
    ]);
    STATE.compare = [];
  }

  // ══════════════════════════════════════════════════════════════
  // RECOMMANDATION PERSONNALISÉE
  // ══════════════════════════════════════════════════════════════
  function showProfileQuiz() {
    addMsg(
      `🎯 <b>Parlons de votre projet !</b><br>Pour vous recommander le modèle parfait, dites-moi :`,
    );
    addChips([
      { label: "🏠 Résidence principale", value: "__prof_habitation" },
      { label: "🌴 Maison de vacances", value: "__prof_vacances" },
      { label: "💼 Bureau / Commerce", value: "__prof_bureau" },
      { label: "📈 Investissement locatif", value: "__prof_invest" },
    ]);
  }

  function recoPersonnalisee(profil, budget) {
    let candidats = CATALOG;
    if (profil === "habitation")
      candidats = CATALOG.filter((c) => c.type === "habitation");
    else if (profil === "vacances")
      candidats = CATALOG.filter((c) => c.type === "vacances");
    else if (profil === "bureau")
      candidats = CATALOG.filter((c) => c.type === "bureau");
    else if (profil === "invest")
      candidats = CATALOG.filter((c) =>
        ["vacances", "habitation"].includes(c.type),
      );
    if (budget) candidats = candidats.filter((c) => c.price <= budget + 50);
    candidats = candidats.slice(0, 3);
    if (!candidats.length) candidats = CATALOG.slice(0, 2);

    const profilMsg = {
      habitation: "Pour une **résidence principale** :",
      vacances: "Pour une **maison de vacances** :",
      bureau: "Pour un **espace professionnel** :",
      invest: "Pour un **investissement locatif** :",
    };
    addMsg(
      (profilMsg[profil] || "Voici mes recommandations :").replace(
        /\*\*(.*?)\*\*/g,
        "<b>$1</b>",
      ),
    );
    candidats.forEach((c) => addMsg(chaletCard(c)));
    addChips([
      { label: "📋 Demander un devis", value: "__devis" },
      { label: "⚖️ Comparer", value: "__comparaison" },
      { label: "💰 Calculer mon budget", value: "__calculateur" },
    ]);
  }

  // ══════════════════════════════════════════════════════════════
  // MENU + RÉPONSES
  // ══════════════════════════════════════════════════════════════
  function showMenu() {
    STATE.flow = "idle";
    setProgress(0);
    addChips([
      { label: "Demander un devis", emoji: "📋", value: "__devis" },
      { label: "Voir les modèles", emoji: "🏡", value: "__modeles" },
      { label: "Comparer des modèles", emoji: "⚖️", value: "__comparaison" },
      { label: "Calculer mon budget", emoji: "💰", value: "__calculateur" },
      { label: "Contacter un agent", emoji: "👤", value: "__agent" },
      { label: "Planifier une visite", emoji: "📅", value: "__visite" },
    ]);
  }

  function replyInfo(intent, text, budget = null) {
    const D = [{ label: "Demander un devis", emoji: "📋", value: "__devis" }];
    const A = [{ label: "Contacter un agent", emoji: "👤", value: "__agent" }];
    const M = [{ label: "Voir les modèles", emoji: "🏡", value: "__modeles" }];
    const P = [{ label: "Voir les prix", emoji: "💰", value: "__prix" }];
    const C = [
      { label: "Calculer mon budget", emoji: "🔢", value: "__calculateur" },
    ];
    const Cmp = [{ label: "Comparer", emoji: "⚖️", value: "__comparaison" }];

    switch (intent) {
      case "prix": {
        const rows = CATALOG.map(
          (c) =>
            `<tr><td>${c.name} ${c.size}</td><td class="cm-price">${c.price}M DA</td></tr>`,
        ).join("");
        addMsg(
          `💰 <b>Nos tarifs 2025 :</b><br><table class="cm-table"><tr><th>Modèle</th><th style="text-align:right">Prix</th></tr>${rows}</table><div style="font-size:11px;color:#7A8BA0;margin-top:8px">✅ Livraison + montage inclus · Devis gratuit sans engagement</div>`,
        );
        addChips([...D, ...Cmp, ...C]);
        return;
      }
      case "livraison":
        addMsg(
          `🚚 <b>Délais de fabrication & livraison :</b><br>• Modèle standard : <b>4 à 6 semaines</b><br>• Avec options sur mesure : <b>6 à 8 semaines</b><br><br>✅ Livraison + montage <b>inclus</b> dans tout le territoire algérien.`,
        );
        addChips([...D, ...A]);
        return;
      case "options":
      case "__options":
        addMsg(
          `🔧 <b>Équipements disponibles :</b><br>• Climatiseur 9000 / 12000 BTU<br>• TV 43 pouces · Cuisine équipée complète<br>• Bloc sanitaire · Barreaudage acier<br>• Panneaux solaires · Chauffage réversible<br>• Revêtement sol · Casquette métallique<br>• Couleurs façade personnalisables`,
        );
        addChips([...D, ...P]);
        return;
      case "financement":
      case "__financement":
        addMsg(
          `💳 <b>Facilités de paiement :</b><br>• <b>30%</b> à la signature (lancement fabrication)<br>• <b>40%</b> à mi-fabrication<br>• <b>30%</b> à la livraison<br><br>Modes : CCP, BADR, Baridi Mob, Edahabia, chèque`,
        );
        addChips([...C, ...D, ...A]);
        return;
      case "acompte":
        addMsg(
          `💳 Acompte de <b>30%</b> requis pour confirmer la commande et lancer la fabrication.`,
        );
        addChips([...D, ...C]);
        return;
      case "mode_paiement":
        addMsg(
          `🏦 <b>Paiements acceptés :</b><br>Virement (CCP, BADR, BNA, BEA…) · Baridi Mob · Edahabia · Chèque certifié · Espèces`,
        );
        addChips([...A, ...D]);
        return;
      case "garantie":
      case "__qualite":
        addMsg(
          `🛡️ <b>Garanties Chalet Mobile :</b><br>• Structure & charpente : <b>10 ans</b><br>• Étanchéité & toiture : <b>5 ans</b><br>• Équipements : garantie fabricant 1-2 ans<br>• SAV intervient sous <b>72h ouvrables</b>`,
        );
        addChips([...D, ...A]);
        return;
      case "materiaux":
        addMsg(
          `🪵 <b>Matériaux :</b><br>• Structure acier galvanisé<br>• Panneaux sandwich <b>18mm haute densité</b><br>• Isolation thermique + acoustique intégrée<br>• Revêtements certifiés · Fabrication locale`,
        );
        addChips([...D]);
        return;
      case "climat":
        addMsg(
          `🌡️ Isolation adaptée aux extrêmes algériens : été (clim + isolation), hiver (18mm + chauffage). Versions renforcées pour zones montagneuses & sahariennes.`,
        );
        addChips([...D, ...A]);
        return;
      case "transport_inclus":
        addMsg(
          `✅ <b>Livraison + montage inclus</b> dans tout le territoire algérien. Aucun frais caché. Nos techniciens assurent l'installation complète.`,
        );
        addChips([...P, ...D]);
        return;
      case "visite":
        addMsg(
          `📅 <b>Visite sur site :</b><br>Notre équipe se déplace chez vous sur rendez-vous dans toute l'Algérie. Demandez un devis et cochez "Je veux une visite" — votre agent confirme sous 24h.`,
        );
        addChips([...D, ...A]);
        return;
      case "adresse":
      case "__adresse":
        addMsg(
          `📍 <b>Chalet Mobile — Blida, Algérie</b><br>📞 ${CFG.TEL}<br>✉️ ${CFG.EMAIL}<br>🕐 Dim–Jeu 8h–17h`,
        );
        addChips([{ label: "📍 Google Maps", value: "__maps" }, ...A, ...D]);
        return;
      case "investissement":
        addMsg(
          `📈 <b>Investissement locatif :</b><br>Le Bord de Mer (269M) et le Compact (135M) sont les plus demandés. Rentabilité estimée : <b>15 à 25% / an</b> selon wilaya et saison.`,
        );
        addChips([...M, ...D, ...C]);
        return;
      case "solaire":
        addMsg(
          `☀️ Option panneaux solaires disponible — autonomie partielle ou totale. Idéal zones isolées ou pour réduire la facture électrique.`,
        );
        addChips([...D, ...A]);
        return;
      case "permis":
        addMsg(
          `📋 En Algérie, un chalet mobile = construction légère. Sur terrain privé : <b>déclaration préalable à l'APC</b> suffit dans la plupart des cas. Notre équipe peut vous orienter.`,
        );
        addChips([...A]);
        return;
      case "sav":
        addMsg(
          `🛠️ SAV intervient sous <b>72h ouvrables</b>. Photos via WhatsApp pour constat urgent. Réparations sous garantie gratuites.`,
        );
        addChips([...A]);
        return;
      case "durabilite":
        addMsg(
          `⏳ Durée de vie estimée : <b>30 à 50 ans</b> avec entretien normal. Panneaux 18mm haute densité résistant aux intempéries algériennes.`,
        );
        addChips([...D]);
        return;
      case "suivi_commande":
        addMsg(
          `📊 Suivi en temps réel dans votre <a href="/features/client-tracking/suivi-client.html" style="color:var(--cm-gold2);font-weight:700">espace personnel →</a><br>Notifications à chaque étape : fabrication, contrôle qualité, expédition, livraison.`,
        );
        return;
      case "comparaison":
      case "__comparaison":
        showComparateur();
        return;
      case "calculateur":
      case "__calculateur":
        addMsg(`🔢 <b>Pour quel modèle calculer le budget ?</b>`);
        addChips(
          CATALOG.map((c) => ({ label: c.name, value: "__calc_" + c.id })),
        );
        return;
      default: {
        if (intent.startsWith("reco_") || intent === "budget_mention") {
          const type =
            intent === "reco_habitation"
              ? "habitation"
              : intent === "reco_vacances"
                ? "vacances"
                : intent === "reco_bureau"
                  ? "bureau"
                  : null;
          const recs = CATALOG.filter((c) => {
            if (type && c.type !== type) return false;
            if (budget && c.price > budget + 60) return false;
            return true;
          }).slice(0, 3);
          if (recs.length) {
            addMsg(
              type
                ? `Voici nos <b>chalets ${type}</b> recommandés 👇`
                : "Voici mes recommandations selon votre budget 👇",
            );
            recs.forEach((c) => addMsg(chaletCard(c)));
          } else {
            addMsg(
              "Je n'ai pas trouvé de modèle correspondant exactement. Élargissez votre budget ou explorez toute notre gamme.",
            );
            addMsg(CATALOG.slice(0, 2).map(chaletCard).join(""));
          }
          addChips([...D, ...Cmp, ...C]);
          return;
        }
        return false;
      }
    }
  }

  // ══════════════════════════════════════════════════════════════
  // AUTHENTIFICATION REQUISE (devis / contact agent)
  // ══════════════════════════════════════════════════════════════
  // Ces actions envoient des données réelles aux agents : on exige une
  // connexion pour disposer d'un nom + email vérifiés (l'agent peut répondre).
  function ensureLoggedIn(introMsg) {
    if (window.Auth && Auth.isLoggedIn()) return true;
    addMsg(
      introMsg ||
        "🔐 Pour cette action, connectez-vous à votre compte. C'est rapide ! 🙂",
    );
    addChips([
      { label: "🔐 Se connecter", value: "__login" },
      { label: "📝 Créer un compte", value: "__register" },
    ]);
    return false;
  }

  // ══════════════════════════════════════════════════════════════
  // FLUX DEVIS
  // ══════════════════════════════════════════════════════════════
  const DEVIS_STEPS = [
    { field: "nom", q: "👤 Votre <b>nom complet</b> ?", icon: "👤" },
    { field: "tel", q: "📞 Votre <b>numéro de téléphone</b> ?", icon: "📞" },
    { field: "wilaya", q: "📍 Votre <b>wilaya</b> ?", icon: "📍" },
    {
      field: "modele",
      q: "🏡 Quel <b>modèle</b> vous intéresse ?",
      icon: "🏡",
    },
    { field: "budget", q: "💰 Votre <b>budget</b> approximatif ?", icon: "💰" },
    {
      field: "visite",
      q: "📅 Souhaitez-vous une <b>visite sur site</b> ?",
      icon: "📅",
    },
    {
      field: "message",
      q: '💬 Un <b>message</b> pour l\'agent ?<br><small style="color:#7A8BA0;font-weight:400">(Entrée pour passer)</small>',
      icon: "💬",
    },
  ];

  function startDevis() {
    if (
      !ensureLoggedIn(
        "📋 Pour demander un devis et le suivre dans votre espace, connectez-vous d'abord — c'est rapide ! 🙂",
      )
    )
      return;
    STATE.flow = "devis";
    STATE.devis = {};
    STATE.devisStep = 0;
    const user = window.Auth ? Auth.getUser() : null;
    if (user) {
      STATE.devis.nom = user.full_name || "";
      STATE.devis.email = user.email || "";
    }
    addMsg(
      `📋 <b>Demande de devis gratuite</b><br><span style="color:#7A8BA0;font-size:12px">Réponse garantie sous 24h. Quelques infos rapides !</span>`,
    );
    nextDevisStep();
  }

  function nextDevisStep() {
    if (STATE.devisStep >= DEVIS_STEPS.length) {
      submitDevis();
      return;
    }
    const step = DEVIS_STEPS[STATE.devisStep];
    if (step.field === "nom" && STATE.devis.nom) {
      STATE.devisStep++;
      nextDevisStep();
      return;
    }
    const pct = Math.round((STATE.devisStep / DEVIS_STEPS.length) * 100);
    setProgress(pct);
    addMsg(
      `${step.q}<div class="cm-prog"><div class="cm-prog-fill" style="width:${pct}%"></div></div><div class="cm-step-label">Étape ${STATE.devisStep + 1}/${DEVIS_STEPS.length}</div>`,
    );
    if (step.field === "modele")
      addChips(
        CATALOG.map((c) => ({ label: c.name + " " + c.size, value: c.name })),
      );
    if (step.field === "wilaya")
      addChips([
        { label: "Alger", value: "Alger" },
        { label: "Oran", value: "Oran" },
        { label: "Constantine", value: "Constantine" },
        { label: "Blida", value: "Blida" },
        { label: "Annaba", value: "Annaba" },
        { label: "Autre", value: "__wilaya_custom" },
      ]);
    if (step.field === "visite")
      addChips([
        { label: "✅ Oui, je veux une visite", value: "Oui" },
        { label: "❌ Non merci", value: "Non" },
      ]);
  }

  function handleDevisInput(text) {
    if (text === "__wilaya_custom") {
      addMsg("Entrez le nom de votre wilaya :");
      return;
    }
    const step = DEVIS_STEPS[STATE.devisStep];
    if (!step) return;
    if (step.field === "tel" && !/\d{9,}/.test(text.replace(/\s/g, ""))) {
      addMsg("⚠️ Numéro invalide. Ex: 0555 123 456");
      return;
    }
    STATE.devis[step.field] = text;
    STATE.devisStep++;
    nextDevisStep();
  }

  async function submitDevis() {
    setProgress(100);
    const d = STATE.devis;
    const est = estimateModelPrice(d.modele);
    const estTxt = est ? est.toLocaleString("fr-FR") + " DA" : "Sur devis";
    addMsg(
      `✅ <b>Récapitulatif :</b><br><table class="cm-table"><tr><td>👤 Nom</td><td style="font-weight:700">${esc(d.nom || "—")}</td></tr><tr><td>📞 Tél</td><td style="font-weight:700">${esc(d.tel || "—")}</td></tr><tr><td>📍 Wilaya</td><td style="font-weight:700">${esc(d.wilaya || "—")}</td></tr><tr><td>🏡 Modèle</td><td style="font-weight:700">${esc(d.modele || "—")}</td></tr><tr><td>💰 Devis estimé</td><td class="cm-price">${estTxt}</td></tr><tr><td>📅 Visite</td><td style="font-weight:700">${esc(d.visite || "Non")}</td></tr></table><div style="font-size:11px;color:#7A8BA0;margin-top:6px">Estimation indicative basée sur le modèle. L'agent confirmera le montant final avec les options.</div>`,
    );
    addChips([
      { label: "✅ Confirmer et envoyer", value: "__confirm_devis" },
      { label: "✏️ Modifier", value: "__edit_devis" },
      { label: "❌ Annuler", value: "__cancel" },
    ]);
  }

  // Estime le prix (en DA) à partir du modèle choisi : base_price est en millions.
  function estimateModelPrice(modelName) {
    if (!modelName || !CATALOG.length) return 0;
    const n = String(modelName).toLowerCase().trim();
    let c = CATALOG.find((x) => n.includes(String(x.name).toLowerCase()));
    if (!c) c = CATALOG.find((x) => String(x.name).toLowerCase().includes(n));
    return c && c.price ? Math.round(Number(c.price) * 1000000) : 0;
  }

  async function confirmDevis() {
    const tok = window.Auth ? Auth.getToken() : null;
    const user = window.Auth ? Auth.getUser() : null;
    if (!tok || !user) {
      ensureLoggedIn(
        "⚠️ Votre session a expiré. Reconnectez-vous pour envoyer votre demande.",
      );
      return;
    }
    showTyping();
    const d = STATE.devis;
    const email = (user.email || d.email || "").toLowerCase();
    const estPrice = estimateModelPrice(d.modele);
    const payload = {
      client_name: d.nom || user.full_name || "Client",
      phone: d.tel || "",
      email,
      wilaya: d.wilaya || "",
      model: d.modele || "",
      chalet_type: "mobile",
      message:
        (d.message || "") + (d.visite === "Oui" ? " [VISITE DEMANDÉE]" : ""),
      total_price: estPrice,
      status: "Nouveau",
      source: "chatbot",
      // Drapeau de visite → visible côté agent dans « Visites demandées »
      visite_requested: d.visite === "Oui",
    };
    // Envoi RÉEL au backend — on vérifie la réponse avant d'annoncer un succès.
    let ok = false,
      quote = null,
      errMsg = "";
    try {
      const r = await fetch("/api/quotes/submit", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + tok,
        },
        body: JSON.stringify(payload),
      });
      const j = await r.json().catch(() => ({}));
      ok = r.ok && j.success;
      quote = j.quote || null;
      if (!ok) errMsg = j.message || "Erreur " + r.status;
    } catch (e) {
      errMsg = "Connexion au serveur impossible.";
    }
    hideTyping();
    if (!ok) {
      addMsg(
        `<div style="background:#FEF2F2;border:1px solid #FCA5A5;border-radius:14px;padding:12px 14px;color:#991B1B;font-size:13px">⚠️ Votre demande n'a pas pu être envoyée.<br><span style="font-size:11.5px;opacity:.85">${esc(errMsg)}</span></div>`,
      );
      addChips([
        { label: "🔄 Réessayer", value: "__confirm_devis" },
        { label: "👤 Contacter un agent", value: "__agent" },
      ]);
      return;
    }
    // Succès — copie locale (le suivi client lit le localStorage, l'API étant réservée au staff)
    const qid = quote && quote.id ? quote.id : Date.now();
    try {
      const key = "cm_my_quotes_" + email;
      const saved = JSON.parse(localStorage.getItem(key) || "[]");
      saved.push(
        quote || { ...payload, id: qid, created_at: new Date().toISOString() },
      );
      localStorage.setItem(key, JSON.stringify(saved));
    } catch (e) {}
    try {
      const bc = new BroadcastChannel("chalet_mobile_sync");
      bc.postMessage({ type: "new_quote" });
      bc.close();
    } catch (e) {}
    const dvNum = "DV-" + String(qid).padStart(4, "0");
    addMsg(
      `<div class="cm-success"><div class="cm-si">🎉</div><p>Demande envoyée avec succès !</p><div class="cm-sub2">Numéro de dossier : <b>${dvNum}</b><br>Un agent vous contacte sous <b>24h</b> au <b>${esc(d.tel || "numéro fourni")}</b>.<br>${d.visite === "Oui" ? "📅 Une visite sera programmée avec vous." : ""}</div></div>`,
    );
    addMsg(
      `Suivez votre dossier dans votre <a href="/features/client-tracking/suivi-client.html" style="color:var(--cm-gold2);font-weight:700">espace personnel →</a>`,
    );
    addChips([
      { label: "📂 Mes devis", value: "__suivi" },
      { label: "⭐ Laisser un avis", value: "__satisfaction" },
      { label: "❓ Autre question", value: "__menu" },
    ]);
    STATE.flow = "idle";
    setProgress(0);
  }

  // ══════════════════════════════════════════════════════════════
  // FLUX AGENT
  // ══════════════════════════════════════════════════════════════
  const AGENT_STEPS = [
    { field: "nom", q: "👤 Votre <b>nom</b> ?" },
    { field: "tel", q: "📞 Votre <b>téléphone</b> pour qu'on vous rappelle ?" },
    { field: "sujet", q: "📌 <b>Sujet</b> de votre message ?" },
    { field: "message", q: "💬 Votre <b>message</b> complet :" },
  ];

  function startAgent() {
    if (
      !ensureLoggedIn(
        "👤 Pour contacter un agent et recevoir sa réponse, connectez-vous d'abord 🙂",
      )
    )
      return;
    STATE.flow = "agent";
    STATE.agent = {};
    STATE.agentStep = 0;
    const user = window.Auth ? Auth.getUser() : null;
    if (user) {
      STATE.agent.nom = user.full_name || "";
      STATE.agent.email = user.email || "";
    }
    addMsg(
      `👤 <b>Message à un agent</b><br><span style="color:#7A8BA0;font-size:12px">Réponse sous 24h. Notre équipe est disponible dim-jeu 8h–17h.</span>`,
    );
    nextAgentStep();
  }

  function nextAgentStep() {
    if (STATE.agentStep >= AGENT_STEPS.length) {
      submitAgent();
      return;
    }
    const step = AGENT_STEPS[STATE.agentStep];
    if (step.field === "nom" && STATE.agent.nom) {
      STATE.agentStep++;
      nextAgentStep();
      return;
    }
    addMsg(step.q);
    if (step.field === "sujet")
      addChips([
        { label: "Prix et tarifs", value: "Prix et tarifs" },
        { label: "Planifier une visite", value: "Planifier une visite" },
        { label: "Délai de livraison", value: "Délai de livraison" },
        { label: "Financement", value: "Financement" },
        { label: "Question technique", value: "Question technique" },
        { label: "Autre", value: "Autre" },
      ]);
  }

  function handleAgentInput(text) {
    const step = AGENT_STEPS[STATE.agentStep];
    if (!step) return;
    STATE.agent[step.field] = text;
    STATE.agentStep++;
    nextAgentStep();
  }

  async function submitAgent() {
    const tok = window.Auth ? Auth.getToken() : null;
    const user = window.Auth ? Auth.getUser() : null;
    if (!tok || !user) {
      ensureLoggedIn(
        "⚠️ Votre session a expiré. Reconnectez-vous pour contacter un agent.",
      );
      return;
    }
    showTyping();
    const ag = STATE.agent;
    const email = (user.email || ag.email || "").toLowerCase();
    // ContactMessage n'a pas de champ "sujet" → on l'intègre au message.
    const payload = {
      name: ag.nom || user.full_name || "Client",
      email,
      phone: ag.tel || "",
      wilaya: "",
      message: "Sujet : " + (ag.sujet || "Question") + "\n\n" + (ag.message || ""),
    };
    // Envoi RÉEL au backend (/api/contact) — visible dans le tableau de bord agent.
    let ok = false,
      errMsg = "";
    try {
      const r = await fetch("/api/contact", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: "Bearer " + tok,
        },
        body: JSON.stringify(payload),
      });
      const j = await r.json().catch(() => ({}));
      ok = r.ok && j.success;
      if (!ok) errMsg = j.message || "Erreur " + r.status;
    } catch (e) {
      errMsg = "Connexion au serveur impossible.";
    }
    hideTyping();
    if (!ok) {
      addMsg(
        `<div style="background:#FEF2F2;border:1px solid #FCA5A5;border-radius:14px;padding:12px 14px;color:#991B1B;font-size:13px">⚠️ Votre message n'a pas pu être envoyé.<br><span style="font-size:11.5px;opacity:.85">${esc(errMsg)}</span></div>`,
      );
      addChips([
        { label: "🔄 Réessayer", value: "__retry_agent" },
        { label: "🏠 Retour", value: "__menu" },
      ]);
      return;
    }
    try {
      const bc = new BroadcastChannel("chalet_mobile_sync");
      bc.postMessage({ type: "new_message" });
      bc.close();
    } catch (e) {}
    addMsg(
      `<div class="cm-success"><div class="cm-si">📨</div><p>Message transmis à notre équipe !</p><div class="cm-sub2">Sujet : <b>${esc(ag.sujet || "Question")}</b><br>Un agent traite votre demande et vous recontacte sous <b>24h</b> au <b>${esc(ag.tel || "numéro fourni")}</b>.</div></div>`,
    );
    addChips([
      { label: "🏠 Retour", value: "__menu" },
      { label: "📋 Demander un devis", value: "__devis" },
    ]);
    STATE.flow = "idle";
  }

  // ══════════════════════════════════════════════════════════════
  // CLAUDE API
  // ══════════════════════════════════════════════════════════════
  const SYSTEM_PROMPT = `Tu es Nour, conseillère commerciale senior de Chalet Mobile Algérie. Tu es experte, chaleureuse et professionnelle.

CATALOGUE :
- Compact 40m² → 135M DA (1ch, solo/couple, économique)
- Classique 60m² → 180M DA (2ch, famille, rapport qualité-prix)
- Bord de Mer 55m² → 269M DA (2ch, vacances/location saisonnière)
- Familial 80m² → 315M DA (3ch, grande famille)
- Luxe Montagne 100m² → 450M DA (4ch, premium)
- Bureau Pro 50m² → 220M DA (professionnel, commerce)

INFOS CLÉS : Livraison+montage inclus toute l'Algérie. 4-8 semaines. Acompte 30%→40%mi→30%livraison. Garantie structure 10ans. Pré-câblé électricité+plomberie. Sur mesure possible.

RÈGLES :
1. Réponds en français, 2-3 phrases max, ton chaleureux
2. Si darija (wesh,bghit,bkam,kifach) → réponds en français avec chaleur
3. Pour devis/contact → dis d'utiliser les boutons du chat
4. Si question floue → pose UNE seule question de clarification
5. Oriente toujours vers une action concrète (devis, visite, agent)
6. Mentionne la note client quand pertinent (ex: "notre Chalet Luxe est noté 5/5")`;

  // Appelle le proxy IA côté serveur (/api/chat) qui détient la clé Claude.
  // Renvoie le texte de réponse, ou null (le chatbot retombe alors sur ses réponses locales).
  async function askClaude(text) {
    try {
      const r = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: text,
          history: STATE.history
            .slice(-CFG.HISTORY_KEEP)
            .map((m) => ({ role: m.r, content: m.c })),
        }),
      });
      if (!r.ok) return null;
      const d = await r.json();
      return d && d.reply ? d.reply : null;
    } catch (e) {
      return null;
    }
  }

  // ══════════════════════════════════════════════════════════════
  // TRAITEMENT PRINCIPAL
  // ══════════════════════════════════════════════════════════════
  async function processInput(text) {
    if (STATE.busy) return;
    STATE.busy = true;

    // Commandes spéciales
    const cmds = {
      __devis: () => {
        STATE.busy = false;
        startDevis();
      },
      __agent: () => {
        STATE.busy = false;
        startAgent();
      },
      __confirm_devis: () => {
        STATE.busy = false;
        confirmDevis();
      },
      __cancel: () => {
        STATE.busy = false;
        addMsg("Pas de souci 😊 Comment puis-je vous aider ?");
        addChips([
          { label: "Demander un devis", emoji: "📋", value: "__devis" },
          { label: "Voir les modèles", emoji: "🏡", value: "__modeles" },
          { label: "Poser une question", emoji: "❓", value: "__question" },
        ]);
      },
      __edit_devis: () => {
        STATE.busy = false;
        startDevis();
      },
      __menu: () => {
        STATE.busy = false;
        addMsg("Que puis-je faire pour vous ? 😊");
        showMenu();
      },
      __suivi: () => {
        STATE.busy = false;
        window.location.href = "/features/client-tracking/suivi-client.html";
      },
      __login: () => {
        STATE.busy = false;
        try {
          sessionStorage.setItem("cm_redirect_after_login", location.href);
        } catch (e) {}
        window.location.href = "/features/auth/login.html";
      },
      __register: () => {
        STATE.busy = false;
        try {
          sessionStorage.setItem("cm_redirect_after_login", location.href);
        } catch (e) {}
        window.location.href = "/features/auth/register.html";
      },
      __retry_agent: () => {
        STATE.busy = false;
        submitAgent();
      },
      __modeles: () => {
        STATE.busy = false;
        addMsg("Voici toute notre gamme 👇");
        CATALOG.forEach((c) => addMsg(chaletCard(c)));
        addChips([
          { label: "⚖️ Comparer", value: "__comparaison" },
          { label: "📋 Demander un devis", value: "__devis" },
        ]);
      },
      __prix: () => {
        STATE.busy = false;
        replyInfo("prix", text);
      },
      __visite: () => {
        STATE.busy = false;
        replyInfo("visite", text);
      },
      __options: () => {
        STATE.busy = false;
        replyInfo("options", text);
      },
      __question: () => {
        STATE.busy = false;
        addMsg(
          "Bien sûr ! Posez votre question directement, je vous réponds tout de suite 😊",
        );
      },
      __financement: () => {
        STATE.busy = false;
        replyInfo("financement", text);
      },
      __comparaison: () => {
        STATE.busy = false;
        showComparateur();
      },
      __calculateur: () => {
        STATE.busy = false;
        replyInfo("calculateur", text);
      },
      __adresse: () => {
        STATE.busy = false;
        replyInfo("adresse", text);
      },
      __maps: () => {
        STATE.busy = false;
        window.open("https://maps.google.com/?q=Blida+Algérie", "_blank");
      },
      __satisfaction: () => {
        STATE.busy = false;
        showSatisfaction();
      },
      __prof_habitation: () => {
        STATE.busy = false;
        STATE.profile = "habitation";
        recoPersonnalisee("habitation", null);
      },
      __prof_vacances: () => {
        STATE.busy = false;
        STATE.profile = "vacances";
        recoPersonnalisee("vacances", null);
      },
      __prof_bureau: () => {
        STATE.busy = false;
        STATE.profile = "bureau";
        recoPersonnalisee("bureau", null);
      },
      __prof_invest: () => {
        STATE.busy = false;
        STATE.profile = "invest";
        recoPersonnalisee("invest", null);
      },
    };

    // Calculateur par modèle
    if (text.startsWith("__calc_")) {
      const id = text.replace("__calc_", "");
      STATE.busy = false;
      showCalculateur(id);
      return;
    }

    if (cmds[text]) {
      cmds[text]();
      return;
    }

    // Flux collecte
    if (STATE.flow === "devis") {
      showTyping();
      await sleep(400 + text.length * 10);
      hideTyping();
      handleDevisInput(text);
      STATE.busy = false;
      return;
    }
    if (STATE.flow === "agent") {
      showTyping();
      await sleep(400 + text.length * 10);
      hideTyping();
      handleAgentInput(text);
      STATE.busy = false;
      return;
    }

    // ── IA D'ABORD : Nour répond comme une vraie IA à TOUT message libre ──
    // (les boutons __commandes et les formulaires devis/agent sont déjà gérés au-dessus)
    showTyping();
    const aiReply = await askClaude(text);
    hideTyping();
    if (aiReply) {
      addMsg(fmt(aiReply));
      STATE.history.push({ r: "user", c: text }, { r: "assistant", c: aiReply });
      _saveHistory(STATE.history);
      addChips([
        { label: "📋 Demander un devis", value: "__devis" },
        { label: "🏡 Voir les modèles", value: "__modeles" },
        { label: "👤 Parler à un agent", value: "__agent" },
      ]);
      STATE.busy = false;
      return;
    }

    // ── IA indisponible → moteur de règles local (secours hors-ligne) ──
    const { intent, confidence, budget } = detect(text);
    const delay = Math.min(CFG.TYPING_MIN + text.length * 14, CFG.TYPING_MAX);
    showTyping();
    await sleep(delay);
    hideTyping();

    // Salutation — naturelle
    if (intent === "greeting") {
      const user = window.Auth ? Auth.getUser() : null;
      const prenom = user ? " " + (user.full_name || "").split(" ")[0] : "";
      const page = window.location.pathname.split("/").pop() || "index.html";
      const contextMsg =
        page.includes("compact") ||
        page.includes("luxe") ||
        page.includes("classique") ||
        page.includes("mer") ||
        page.includes("fam") ||
        page.includes("bureaux")
          ? `Je vois que vous consultez l'un de nos chalets. Je peux vous préparer un devis ou répondre à vos questions !`
          : `Je vous aide à trouver le chalet idéal, obtenir un devis ou contacter notre équipe.`;
      const reps = [
        `Bonjour${prenom} ! 👋 Je suis <b>Nour</b>. ${contextMsg}`,
        `Bonjour${prenom} ! 😊 Ravi de vous accueillir chez Chalet Mobile. ${contextMsg}`,
        `Bonjour${prenom} ! ✨ Je suis <b>Nour</b>, votre conseillère dédiée. ${contextMsg}`,
      ];
      addMsg(reps[Math.floor(Math.random() * reps.length)]);
      await sleep(400);
      addChips([
        { label: "📋 Demander un devis", value: "__devis" },
        { label: "🏡 Voir les modèles", value: "__modeles" },
        { label: "⚖️ Comparer", value: "__comparaison" },
        { label: "💰 Calculer mon budget", value: "__calculateur" },
        { label: "👤 Parler à un agent", value: "__agent" },
      ]);
      STATE.history.push(
        { r: "user", c: text },
        { r: "assistant", c: "Accueil" },
      );
      STATE.busy = false;
      return;
    }
    if (intent === "thanks") {
      const reps = [
        "Avec plaisir ! 😊 N'hésitez pas si vous avez d'autres questions.",
        "Je vous en prie ! Votre projet chalet est entre de bonnes mains. 🏡",
        "C'est un plaisir de vous aider ! Bonne continuation. ✨",
      ];
      addMsg(reps[Math.floor(Math.random() * reps.length)]);
      await sleep(300);
      addChips([
        { label: "❓ Autre question", value: "__question" },
        { label: "📋 Demander un devis", value: "__devis" },
      ]);
      STATE.busy = false;
      return;
    }
    if (intent === "bye") {
      addMsg(
        [
          "Au revoir ! 👋 Bonne continuation pour votre projet chalet.",
          "À bientôt ! N'hésitez pas à revenir. 🏡",
          "Bonne journée ! Notre équipe reste disponible pour votre projet. 😊",
        ][Math.floor(Math.random() * 3)],
      );
      STATE.busy = false;
      return;
    }
    if (intent === "devis") {
      STATE.busy = false;
      startDevis();
      return;
    }
    if (intent === "message_agent") {
      STATE.busy = false;
      startAgent();
      return;
    }
    if (intent === "comparaison") {
      STATE.busy = false;
      showComparateur();
      return;
    }
    if (intent === "calculateur") {
      STATE.busy = false;
      replyInfo("calculateur", text);
      return;
    }

    // Réponse locale
    const localDone = replyInfo(intent, text, budget);
    if (localDone !== false) {
      STATE.busy = false;
      return;
    }

    // IA déjà tentée plus haut (indisponible) → réponse de secours locale
    const fallbacks = [
      "Je suis là pour vous aider à trouver le chalet parfait ! Dites-moi votre usage prévu. 😊",
      "Bonne question ! Demandez un devis gratuit ou contactez notre équipe — réponse sous 24h. ⚡",
      "Notre gamme : de 135M DA (Compact) à 450M DA (Luxe). Quel est votre projet ?",
    ];
    addMsg(fallbacks[Math.floor(Math.random() * fallbacks.length)]);
    addChips([
      { label: "🎯 Recommandation personnalisée", value: "__profil" },
      { label: "🏡 Voir les modèles", value: "__modeles" },
      { label: "📋 Devis gratuit", value: "__devis" },
    ]);
    STATE.busy = false;
  }

  // Commande profil
  const cmdsExt = {
    __profil: () => {
      showProfileQuiz();
    },
  };
  const origProcess = processInput;

  async function sendMsg(text) {
    text = (text || "").trim();
    if (!text || STATE.busy) return;
    $("cmIn").value = "";
    addMsg(esc(text), "user");
    await processInput(text);
  }

  // ══════════════════════════════════════════════════════════════
  // INJECTION UI
  // ══════════════════════════════════════════════════════════════
  function injectUI() {
    const styleEl = document.createElement("style");
    styleEl.textContent = CSS;
    document.head.appendChild(styleEl);

    const wrap = document.createElement("div");
    wrap.innerHTML = `
  <div id="cmTooltip" style="display:none">💬 Bonjour ! Je suis Nour, comment puis-je vous aider ?</div>
  <button id="cmBtn" title="Parler avec ${CFG.BOT_NAME}" aria-label="Ouvrir le chat">
    💬<span id="cmBadge" aria-hidden="true">1</span>
  </button>
  <div id="cmWin" role="dialog" aria-label="Chat avec ${CFG.BOT_NAME}" aria-modal="true">
    <div id="cmHead">
      <div class="cm-av"><div class="cm-av-ring"></div>${CFG.BOT_EMOJI}</div>
      <div class="cm-info">
        <div class="cm-name">${CFG.BOT_NAME} — ${CFG.BOT_TITLE}</div>
        <div class="cm-sub">Chalet Mobile 🇩🇿 · Assistant IA</div>
        <div class="cm-online"><div class="cm-dot"></div>En ligne · Répond instantanément</div>
      </div>
      <div id="cmHeadActions">
        <button class="cm-hbtn" onclick="clearChat()" title="Effacer la conversation">🗑️</button>
        <button class="cm-hbtn" id="cmClose" aria-label="Fermer le chat">✕</button>
      </div>
    </div>
    <div id="cmProgress"><div id="cmProgressFill"></div></div>
    <div id="cmBody" role="log" aria-live="polite"></div>
    <div id="cmFoot">
      <div id="cmBox">
        <input id="cmIn" type="text" placeholder="Écrivez votre message…" autocomplete="off" maxlength="500" aria-label="Votre message"/>
        <button id="cmSend" aria-label="Envoyer">➤</button>
      </div>
      <div id="cmPowered">${CFG.COMPANY} · Propulsé par <span>Assistant IA</span></div>
    </div>
  </div>`;
    document.body.appendChild(wrap);

    const btn = $("cmBtn"),
      win = $("cmWin"),
      close = $("cmClose"),
      inp = $("cmIn"),
      send = $("cmSend"),
      badge = $("cmBadge"),
      tooltip = $("cmTooltip");

    // Tooltip après 4s
    let tooltipTimer = setTimeout(() => {
      if (!STATE.opened && tooltip) tooltip.style.display = "block";
    }, 4000);

    btn.addEventListener("click", () => {
      clearTimeout(tooltipTimer);
      if (tooltip) tooltip.style.display = "none";
      const isOpen = win.classList.contains("open");
      win.classList.toggle("open", !isOpen);
      if (!isOpen) {
        inp?.focus();
        badge.classList.remove("visible");
        // Son d'ouverture
        try {
          const ctx = new (window.AudioContext || window.webkitAudioContext)();
          const o = ctx.createOscillator(),
            g = ctx.createGain();
          o.connect(g);
          g.connect(ctx.destination);
          o.type = "sine";
          o.frequency.value = 523;
          g.gain.setValueAtTime(0.07, ctx.currentTime);
          g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.2);
          o.start();
          o.stop(ctx.currentTime + 0.2);
        } catch (e) {}
        if (!STATE.opened) {
          STATE.opened = true;
          (async () => {
            await sleep(400);
            const user = window.Auth ? Auth.getUser() : null;
            const prenom = user
              ? " " + (user.full_name || "").split(" ")[0]
              : "";
            addMsg(
              `Bonjour${prenom} ! 👋 Je suis <b>Nour</b>, votre conseillère Chalet Mobile.<br>Je peux vous aider à trouver le chalet idéal, obtenir un devis ou contacter notre équipe.`,
            );
            await sleep(700);
            addMsg(`Comment puis-je vous aider aujourd'hui ? 😊`);
            await sleep(400);
            addChips([
              { label: "📋 Demander un devis", value: "__devis" },
              { label: "🏡 Voir les modèles", value: "__modeles" },
              { label: "⚖️ Comparer", value: "__comparaison" },
              { label: "💰 Calculer mon budget", value: "__calculateur" },
              { label: "👤 Parler à un agent", value: "__agent" },
            ]);
          })();
        }
      }
    });

    close?.addEventListener("click", () => win.classList.remove("open"));
    send?.addEventListener("click", () => sendMsg(inp?.value));
    inp?.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        sendMsg(inp.value);
      }
    });

    // Trap focus dans la fenêtre
    win.addEventListener("keydown", (e) => {
      if (e.key === "Escape") win.classList.remove("open");
    });

    // Badge après 3.5s
    setTimeout(() => {
      if (!STATE.opened) badge.classList.add("visible");
    }, 3500);
  }

  // Effacer la conversation
  window.clearChat = function () {
    const b = body();
    if (!b) return;
    b.innerHTML = "";
    STATE.history = [];
    _saveHistory([]);
    STATE.msgCount = 0;
    STATE.satisfShown = false;
    addMsg("Conversation effacée. 🗑️ Comment puis-je vous aider ?");
    addChips([
      { label: "📋 Demander un devis", value: "__devis" },
      { label: "🏡 Voir les modèles", value: "__modeles" },
      { label: "👤 Parler à un agent", value: "__agent" },
    ]);
  };

  if (document.readyState === "loading")
    document.addEventListener("DOMContentLoaded", injectUI);
  else injectUI();
})();
