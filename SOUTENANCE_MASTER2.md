# Dossier de Soutenance — Master 2
## Projet « Chalet Mobile » — Plateforme web de vente et de gestion de chalets préfabriqués avec CRM intégré et assistant IA

> Document préparé dans une posture d'encadreur universitaire et de membre de jury.
> Source principale : `PROJECT_REPORT.md` (analyse du code source du projet).
> Niveau : Master 2 — Génie logiciel / Architecture web.

---

# A. PLAN POWERPOINT FINAL (diapositive par diapositive)

Pour **chaque** diapositive : **(1)** le titre, **(2)** le contenu exact à
afficher, **(3)** les éléments visuels recommandés, **(4)** ce qu'il faut dire à
l'oral, **(5)** les mots-clés à souligner devant le jury.

Présentation recommandée : **22 diapositives** pour une soutenance de 15–20 min
(≈ 45–55 secondes par diapositive en moyenne, plus de temps sur l'architecture
et la démonstration).

---

## Diapositive 1 — Page de titre

**Contenu à afficher :**
- Établissement / Université / Faculté / Département
- « Mémoire de fin d'études — Master 2 Informatique (Génie Logiciel) »
- **Titre : Chalet Mobile — Plateforme web de vente et de gestion de chalets préfabriqués avec CRM intégré et assistant conversationnel IA**
- Nom de l'étudiant · Nom de l'encadreur · Membres du jury
- Année universitaire 2025–2026

**Visuels :** logo de l'université, logo « Chalet Mobile » (`www/shared/images/logo.png`), une image d'un modèle de chalet en arrière-plan discret.

**À dire à l'oral :**
« Monsieur le Président, Mesdames et Messieurs les membres du jury, je vous
remercie de votre présence. Je vais vous présenter aujourd'hui mon projet de fin
d'études de Master 2, intitulé *Chalet Mobile* : une plateforme web complète qui
couvre à la fois la vente en ligne de chalets préfabriqués et la gestion interne
de la relation client à travers un CRM intégré. »

**Mots-clés à souligner :** plateforme web full-stack · CRM · cycle de vente complet.

---

## Diapositive 2 — Plan de la présentation

**Contenu :** Contexte → Problématique → Objectifs → Étude de l'existant →
Solution proposée → Architecture → Technologies → UML → Base de données →
Sécurité & RBAC → Fonctionnalités → Démonstration → Résultats → Limites →
Perspectives → Conclusion.

**Visuels :** sommaire numéroté, idéalement avec une barre de progression réutilisée en pied de page tout au long.

**À dire :** « Ma présentation se déroulera en cinq grandes parties : d'abord le
cadrage du projet (contexte, problématique, objectifs), ensuite la conception
(architecture, base de données, UML), puis la réalisation technique et la
sécurité, une démonstration des fonctionnalités clés, et enfin un bilan critique
avec les limites et les perspectives. »

**Mots-clés :** fil conducteur · démarche d'ingénierie.

---

## Diapositive 3 — Contexte

**Contenu :**
- Marché en croissance des **chalets préfabriqués mobiles et fixes** en Algérie (habitation, location saisonnière, bureaux modulaires).
- Une entreprise qui vend ces chalets a besoin de **présenter son catalogue**, **capter des prospects** et **suivre chaque vente** jusqu'à la livraison et le paiement.
- Contexte algérien : 58 wilayas, devise en Dinar (DA), clientèle francophone.

**Visuels :** carte des 58 wilayas (le projet contient un GeoJSON), photos de modèles, icônes habitation/vacances/bureau.

**À dire :** « Le contexte du projet est celui d'une entreprise algérienne
spécialisée dans la commercialisation de chalets préfabriqués, qu'ils soient
mobiles ou fixes. Ces produits s'adressent à trois usages : l'habitation, la
location de vacances et les bureaux modulaires. L'entreprise doit non seulement
exposer son catalogue à un large public, mais surtout accompagner chaque client
tout au long d'un cycle de vente long et complexe — du premier devis jusqu'à la
livraison et le paiement échelonné. »

**Mots-clés :** chalets préfabriqués · cycle de vente long · contexte algérien (58 wilayas, DA).

---

## Diapositive 4 — Problématique

**Contenu :**
- Comment **digitaliser l'intégralité du parcours client**, du premier contact anonyme jusqu'au paiement final ?
- Comment **unifier** sur une seule plateforme : la vitrine commerciale, l'estimation de prix, et la gestion interne (CRM) ?
- Comment garantir que **chaque acteur** (visiteur, client, agent, administrateur) n'accède **qu'à ce qui le concerne** ?
- Comment offrir une **assistance immédiate** au prospect sans mobiliser un commercial 24h/24 ?

**Visuels :** schéma « avant/après » — d'un côté outils dispersés (téléphone, Excel, papier), de l'autre une plateforme unifiée.

**À dire :** « La problématique centrale est la suivante : comment concevoir une
plateforme unique capable de digitaliser l'ensemble du parcours, depuis un
visiteur anonyme qui découvre le produit, jusqu'à un client dont on suit la
construction et les versements ? Cela soulève trois défis : l'unification de la
vitrine et du back-office, la maîtrise fine des droits d'accès selon le rôle de
chaque utilisateur, et la disponibilité d'une assistance permanente pour le
prospect. »

**Mots-clés :** digitalisation de bout en bout · unification vitrine/CRM · contrôle d'accès · disponibilité 24/7.

---

## Diapositive 5 — Objectifs

**Contenu :**
- **Objectif général :** concevoir et développer une application web full-stack unifiée pour la vente et la gestion des chalets.
- **Objectifs spécifiques :**
  1. Vitrine publique + catalogue dynamique géré en base.
  2. **Simulateur de devis interactif** (prix en temps réel).
  3. **CRM** avec pipeline commercial (devis → visite → construction → facture → paiement).
  4. **Contrôle d'accès par rôles (RBAC)** : visiteur / client / agent / administrateur.
  5. **Assistant conversationnel IA** alimenté par le catalogue réel.
  6. Architecture **en couches**, maintenable et sécurisée.

**Visuels :** 6 cartes/icônes, une par objectif.

**À dire :** « L'objectif général était de bâtir une application web unifiée. Je
l'ai décliné en six objectifs spécifiques, mesurables : une vitrine avec
catalogue dynamique, un simulateur de devis en temps réel, un CRM couvrant tout
le pipeline commercial, un contrôle d'accès rigoureux par rôle, un assistant IA,
et une architecture logicielle propre et sécurisée. Ces objectifs ont tous été
atteints, comme je le montrerai dans la partie résultats. »

**Mots-clés :** full-stack unifié · simulateur · CRM · RBAC · IA · architecture en couches.

---

## Diapositive 6 — Étude de l'existant

**Contenu :**
- **Sites vitrines classiques** : présentent des produits mais sans devis dynamique ni suivi.
- **Solutions e-commerce (type marketplace)** : pensées pour des produits standardisés à panier, mal adaptées à un produit **sur-mesure à cycle long** et à paiement échelonné.
- **CRM commerciaux génériques (Salesforce, HubSpot…)** : puissants mais coûteux, surdimensionnés, non spécialisés et déconnectés de la vitrine publique.
- **Constat :** aucune solution n'unifie vitrine + simulateur sur-mesure + CRM spécialisé + assistant IA pour ce métier précis.

**Visuels :** tableau comparatif (lignes = critères : devis dynamique, suivi de construction, paiement échelonné, RBAC, IA ; colonnes = vitrine / e-commerce / CRM générique / **notre solution**) avec des ✅/❌.

**À dire :** « J'ai analysé trois familles de solutions existantes. Les sites
vitrines exposent un catalogue mais s'arrêtent là. Les plateformes e-commerce
classiques sont conçues pour des produits standardisés en panier, ce qui ne
correspond pas à un chalet sur-mesure dont la fabrication dure plusieurs semaines
et se paie par versements. Enfin, les CRM génériques comme Salesforce sont
puissants mais coûteux, complexes et déconnectés de la vitrine. Aucune solution
ne réunissait les quatre besoins métier sur une même plateforme : c'est ce vide
que mon projet vient combler. »

**Mots-clés :** comparatif · produit sur-mesure à cycle long · spécialisation métier · niche non couverte.

---

## Diapositive 7 — Solution proposée

**Contenu :**
- Une **plateforme web unique** servie par un serveur Flask, accessible sur un seul domaine.
- **Deux faces, une même application :**
  - *Front-office* : vitrine, catalogue, simulateur de devis, chatbot, espace client de suivi.
  - *Back-office* : tableau de bord agent et administrateur (CRM).
- **Quatre rôles** avec des droits distincts.
- **Catalogue et données 100 % en base** (MySQL = source de vérité).

**Visuels :** schéma « 2-en-1 » : un cercle « Front-office public » et un cercle « Back-office CRM » reliés par le noyau Flask + MySQL.

**À dire :** « La solution que je propose est une plateforme web unique qui réunit
deux faces complémentaires : un front-office public — vitrine, catalogue,
simulateur, chatbot et espace de suivi client — et un back-office de gestion — le
CRM utilisé par les agents et les administrateurs. Choix d'architecture
important : c'est le serveur Flask lui-même qui sert à la fois l'API et les pages
du site, sur un seul et même domaine. Et toutes les données — y compris le
catalogue produit — vivent dans la base MySQL, qui est la seule source de
vérité. »

**Mots-clés :** plateforme unifiée · front-office / back-office · single-origin · base source de vérité.

---

## Diapositive 8 — Architecture générale

**Contenu :**
- Modèle **client-serveur** à **origine unique** (Flask sert l'API `/api/*` ET les fichiers statiques `www/`).
- Communication **frontend ↔ backend** par requêtes HTTP/JSON.
- **Authentification par jeton JWT** transmis dans l'en-tête `Authorization`.
- Base de données relationnelle **MySQL**.
- **Proxy IA** côté serveur vers l'API Groq.

**Visuels :** diagramme de déploiement — Navigateur (HTML/JS) ↔ Serveur Flask (API + statique) ↔ MySQL, avec une flèche latérale Flask → API Groq (IA).

**À dire :** « Sur le plan de l'architecture générale, j'ai retenu un modèle
client-serveur classique mais avec une particularité : le serveur Flask joue un
double rôle. Il expose l'API REST sous le préfixe `/api`, et il sert également
les pages HTML et les ressources statiques. Tout passe donc par une seule
origine, ce qui élimine les problèmes de CORS et simplifie le déploiement. Le
navigateur communique avec le serveur en JSON, l'authentification repose sur des
jetons JWT, et la persistance est assurée par MySQL. L'assistant IA, lui, est
appelé depuis le serveur — j'expliquerai pourquoi ce choix est important pour la
sécurité. »

**Mots-clés :** client-serveur · origine unique (single-origin) · REST/JSON · JWT · déploiement simplifié.

---

## Diapositive 9 — Architecture logicielle détaillée (en couches)

**Contenu — le flux complet :**
```
Pages HTML (features/*.html)
        │
        ▼
Couche Services JS (authService, quoteService, internalService…)
        │
        ▼
api.js  — point unique d'accès réseau (injecte le JWT, parse le JSON)
        │  HTTP /api/*
        ▼
Couche Routes Flask (Blueprints)  ── protégée par ──▶ @role_required
        │
        ▼
Couche Modèles (SQLAlchemy ORM)
        │
        ▼
Base de données MySQL
```
- **Règle stricte côté front :** une page n'appelle **jamais** `fetch()`
  directement ; elle passe par un service, qui passe par `api.js`.
- **Séparation des responsabilités côté back :** les *routes* gèrent HTTP +
  autorisation, les *modèles* gèrent les données.
- **Organisation par fonctionnalité (feature-based)** : chaque domaine métier a
  son dossier.

**Visuels :** le schéma en couches ci-dessus, avec un code couleur par couche (présentation / service / API / métier / données).

**À dire :** « Voici le cœur de ma conception logicielle : une architecture
strictement en couches. Côté frontend, une page ne fait jamais d'appel réseau
directement. Elle appelle un objet *service* dédié à son domaine — par exemple
`QuoteService` pour les devis — et ce service passe par un module unique,
`api.js`, qui centralise toute la communication : il attache automatiquement le
jeton JWT, sérialise le JSON et gère les erreurs. Côté backend, la symétrie est
respectée : les *routes*, organisées en Blueprints Flask, gèrent le protocole
HTTP et l'autorisation, tandis que les *modèles* SQLAlchemy encapsulent l'accès
aux données. Cette séparation rend le code testable, maintenable et évolutif :
on peut modifier la base sans toucher aux pages, ou changer une page sans
toucher à la logique métier. »

**Mots-clés :** architecture en couches · séparation des responsabilités · point d'accès réseau unique · Blueprints · ORM · feature-based.

---

## Diapositive 10 — Technologies utilisées

**Contenu (tableau) :**
| Couche | Technologie |
|--------|-------------|
| Backend / API | **Python Flask 3.0** |
| ORM | **Flask-SQLAlchemy** |
| Authentification | **Flask-JWT-Extended (JWT)** |
| Base de données | **MySQL / MariaDB** (PyMySQL) |
| Hachage mots de passe | **Werkzeug (scrypt)** |
| Assistant IA | **API Groq** (modèle Llama 3.3 70B) via proxy serveur |
| Frontend | **JavaScript "vanilla"**, HTML5, CSS3 (sans framework, sans build) |
| Configuration | **python-dotenv** (.env) |

**Visuels :** logos des technologies, regroupés par couche.

**À dire :** « Concernant la pile technologique, j'ai privilégié des choix
robustes et justifiés. Côté serveur, Flask, un micro-framework Python léger et
mature, avec SQLAlchemy comme ORM pour dialoguer avec MySQL sans écrire de SQL
manuel, et Flask-JWT-Extended pour l'authentification par jeton. Les mots de
passe ne sont jamais stockés en clair : ils sont hachés avec l'algorithme
scrypt. Pour l'assistant IA, j'utilise l'API Groq avec un modèle Llama 3.3.
Enfin, choix délibéré côté frontend : du JavaScript pur, sans framework ni
chaîne de build. Cela montre la maîtrise des fondamentaux du web et garantit une
application légère, sans dépendances lourdes. »

**Mots-clés :** Flask · SQLAlchemy (ORM) · JWT · MySQL · scrypt · Groq/Llama · vanilla JS (maîtrise des fondamentaux).

---

## Diapositive 11 — Diagrammes UML : Cas d'utilisation

**Contenu :** diagramme de cas d'utilisation avec **4 acteurs** :
- **Visiteur** : consulter le catalogue, simuler un devis, soumettre un devis, envoyer un message de contact, dialoguer avec le chatbot.
- **Client** *(hérite du visiteur)* : s'authentifier, suivre ses demandes, demander une visite, messagerie avec le staff.
- **Agent** *(hérite du client)* : gérer le pipeline des devis, confirmer les visites, suivre la construction, établir factures et versements, traiter les messages de contact.
- **Administrateur** *(hérite de l'agent)* : approuver/rejeter les agents, gérer les utilisateurs, gérer le catalogue, affecter les devis, consulter le tableau de bord global.

**Visuels :** le diagramme de cas d'utilisation (relations « include », « extend » et héritage d'acteurs).

**À dire :** « J'ai modélisé le système en UML. Voici le diagramme de cas
d'utilisation, structuré autour de quatre acteurs en relation d'héritage : le
client hérite des cas du visiteur, l'agent de ceux du client, et
l'administrateur de ceux de l'agent. Cette hiérarchie d'acteurs traduit
directement le modèle de droits *cumulatifs* que j'ai implémenté : chaque rôle
supérieur dispose des capacités du rôle inférieur, plus les siennes propres. »

**Mots-clés :** 4 acteurs · héritage d'acteurs · droits cumulatifs · include/extend.

---

## Diapositive 12 — Diagrammes UML : Classes / Diagramme de séquence

**Contenu :**
- **Diagramme de classes** (les 7 entités) : `User`, `QuoteRequest`,
  `ContactMessage`, `InternalMessage`, `CatalogModel`, `CatalogOption`,
  `Testimonial`, avec les associations (un `User` agent ↔ plusieurs
  `QuoteRequest` assignés ; `InternalMessage` relie deux `User`).
- **Diagramme de séquence recommandé** : « Soumission et traitement d'un devis »
  (Visiteur → simulateur → POST /quotes/submit → BD ; puis Agent → consultation →
  changement de statut → suivi de construction → facture → versement).

**Visuels :** diagramme de classes simplifié + un diagramme de séquence pour le scénario « devis ».

**À dire :** « Le diagramme de classes reflète fidèlement mon modèle de données :
sept entités, dont la classe centrale `QuoteRequest`, qui porte tout le cycle de
vie d'une vente. Un agent peut se voir affecter plusieurs devis, et la
messagerie interne relie deux utilisateurs. J'ai également produit des diagrammes
de séquence pour les scénarios critiques — par exemple la soumission d'un devis
par un visiteur puis son traitement complet par un agent — qui montrent la
collaboration entre les couches présentées précédemment. »

**Mots-clés :** diagramme de classes · entité centrale QuoteRequest · associations · diagramme de séquence · scénarios critiques.

---

## Diapositive 13 — Base de données

**Contenu — 7 tables, base `chalet_mobile_db` (MySQL utf8mb4) :**
- `users` — identité (rôle, statut de compte, mot de passe haché).
- **`quote_requests`** — entité centrale du CRM (demande, pipeline, visite, construction, facture, versements en JSON, affectation agent).
- `contact_messages` — messages du formulaire de contact public.
- `internal_messages` — messagerie interne (émetteur, destinataire).
- `catalog_models` — catalogue des modèles de chalets.
- `catalog_options` — options/équipements du simulateur (24 options seedées).
- `testimonials` — avis affichés en page d'accueil.
- **Principe directeur :** MySQL est la **source de vérité** ; l'application ne
  détruit jamais les tables ; le « seed » est *idempotent*.

**Visuels :** le schéma relationnel (MCD/MLD) avec les clés étrangères vers `users`.

**À dire :** « La persistance repose sur une base MySQL de sept tables. La table
pivot est `quote_requests` : elle ne stocke pas seulement une demande de devis,
mais l'intégralité du cycle de vie d'une affaire — le statut commercial, les
informations de visite, l'avancement de la construction en pourcentage, la
facture finale et la liste des versements, stockée au format JSON. J'ai aussi
fait un choix de conception assumé : la base est la *source unique de vérité*.
Le code applicatif ne recrée ni ne supprime jamais les tables ; l'amorçage des
données par défaut est *idempotent*, c'est-à-dire qu'il peut être relancé sans
jamais dupliquer ni écraser de données réelles. »

**Mots-clés :** 7 tables · entité pivot QuoteRequest · JSON (options, versements) · source de vérité · seed idempotent.

---

## Diapositive 14 — Rôles utilisateurs (RBAC)

**Contenu — matrice de droits (résumée) :**
| Capacité | Visiteur | Client | Agent | Admin |
|----------|:---:|:---:|:---:|:---:|
| Catalogue, simulateur, devis, contact, chatbot | ✅ | ✅ | ✅ | ✅ |
| Authentification | — | ✅ | ✅* | ✅ |
| Suivi de ses demandes / demande de visite | — | ✅ | ✅ | ✅ |
| Messagerie interne | — | ✅ (staff) | ✅ | ✅ |
| Gérer le pipeline des devis / construction / facture / versement | — | — | ✅ | ✅ |
| Traiter le formulaire de contact | — | — | ✅ | ✅ |
| Approuver/rejeter les agents · gérer utilisateurs | — | — | — | ✅ |
| Gérer le catalogue · affecter devis · supprimer · dashboard global | — | — | — | ✅ |

*\* Un agent ne peut se connecter qu'après **approbation** par un administrateur (statut `pending`).*

**Visuels :** la matrice ci-dessus + une pyramide à 4 niveaux (Visiteur → Client → Agent → Admin) illustrant les droits cumulatifs.

**À dire :** « Le contrôle d'accès basé sur les rôles — le RBAC — est l'une des
pierres angulaires du projet. Quatre rôles, en droits cumulatifs. Le point que je
veux mettre en avant est le circuit d'approbation des agents : lorsqu'une
personne s'inscrit comme agent commercial, son compte est créé avec le statut
*en attente*. Elle ne peut pas se connecter tant qu'un administrateur ne l'a pas
explicitement approuvée. C'est une mesure de sécurité métier : on n'ouvre pas
l'accès au back-office à n'importe qui. Le client, lui, est approuvé
automatiquement. »

**Mots-clés :** RBAC · droits cumulatifs · workflow d'approbation des agents · statut de compte.

---

## Diapositive 15 — Sécurité

**Contenu :**
- **Authentification JWT** : à la connexion, le serveur émet un jeton signé (durée 7 jours) contenant le **rôle** de l'utilisateur.
- **Autorisation côté serveur (faisant autorité)** : décorateur `@role_required(...)` qui lit le rôle *dans le jeton* et renvoie **403** si non autorisé → le rôle **ne peut pas être falsifié** côté client.
- **Double barrière** : garde-fous côté frontend (redirections, masquage des liens) **pour l'ergonomie**, mais la décision réelle est **toujours** prise par le backend.
- **Mots de passe** : hachés avec **scrypt** (jamais en clair).
- **Clé IA protégée** : la clé Groq reste sur le serveur (proxy) — jamais exposée au navigateur.

**Visuels :** schéma du flux JWT (login → token → requête avec en-tête → vérification du rôle → 200/403).

**À dire :** « La sécurité a été pensée à plusieurs niveaux. À la connexion, le
serveur génère un jeton JWT signé qui embarque le rôle de l'utilisateur. Pour
chaque requête sensible, un décorateur côté serveur, `role_required`, extrait ce
rôle *du jeton lui-même* et autorise ou refuse l'accès avec un code 403. C'est
fondamental : comme le rôle est dans un jeton signé cryptographiquement, un
utilisateur malveillant ne peut pas se faire passer pour un administrateur en
modifiant son navigateur. Les contrôles côté frontend n'existent que pour le
confort d'utilisation — la véritable barrière est toujours côté serveur. Les
mots de passe sont hachés avec scrypt, et la clé de l'API d'intelligence
artificielle reste confinée au serveur grâce à un proxy. »

**Mots-clés :** JWT signé · rôle dans le token · @role_required · 403 · le serveur fait autorité · scrypt · proxy (clé protégée).

---

## Diapositive 16 — Fonctionnalités principales

**Contenu :**
1. **Vitrine + catalogue dynamique** (modèles, options, avis gérés en base).
2. **Simulateur de devis** en temps réel (modèle ou chalet sur-mesure + options → prix en DA).
3. **Assistant IA "Nour"** alimenté par le catalogue réel.
4. **CRM / pipeline commercial** : Nouveau → Contacté → En attente → Visite → Construction → Livré → Payé / Fermé.
5. **Suivi client** : statut, visite, avancement construction (%), facture, versements.
6. **Messagerie interne** + **formulaire de contact**.
7. **Administration** : utilisateurs, agents, catalogue, statistiques & revenus.

**Visuels :** 7 icônes/cartes ; ou une frise du pipeline commercial avec ses statuts.

**À dire :** « Le système offre sept grandes familles de fonctionnalités, que je
regrouperai en trois blocs lors de la démonstration : le bloc *commercial public*
— catalogue, simulateur de devis et chatbot ; le bloc *suivi client* ; et le
bloc *gestion interne* — le CRM avec son pipeline, la messagerie et
l'administration. »

**Mots-clés :** catalogue dynamique · simulateur · chatbot IA · pipeline CRM · suivi client · administration.

---

## Diapositive 17 — Focus : Simulateur de devis & Assistant IA

**Contenu :**
- **Simulateur :** sélection d'un modèle (prix de base) **ou** d'un chalet fixe sur-mesure (prix selon la surface) + ajout d'options catégorisées (fenêtres, portes, sécurité, sanitaire, électroménager, finitions) → **total recalculé en direct** → soumission sans compte.
- **Snapshot des prix :** les options choisies sont enregistrées en JSON dans le devis → le devis conserve ses prix même si le catalogue évolue.
- **Assistant IA "Nour" :** proxy serveur vers Groq ; le *prompt système* est **construit dynamiquement à partir du catalogue en base** → l'IA **n'invente jamais** de prix ni de modèle ; repli sur des réponses locales si l'IA est indisponible.

**Visuels :** capture du simulateur (sélection + total) et une bulle de conversation du chatbot.

**À dire :** « Deux fonctionnalités me semblent particulièrement valorisantes. La
première, le simulateur de devis : le visiteur choisit un modèle ou configure un
chalet fixe selon sa surface, ajoute des options classées par catégorie, et le
prix se recalcule instantanément. Détail de conception important : au moment de
la soumission, les options retenues sont figées dans le devis au format JSON, ce
qui garantit la traçabilité du prix même si le catalogue change par la suite. La
seconde, l'assistant IA "Nour" : son prompt système est généré dynamiquement à
partir du catalogue réel en base de données. Conséquence : l'IA ne peut jamais
inventer un prix ou un modèle inexistant — elle reste ancrée dans les données de
l'entreprise. »

**Mots-clés :** calcul en temps réel · sur-mesure · snapshot JSON (traçabilité) · IA ancrée sur la base · repli (fallback) gracieux.

---

## Diapositive 18 — Focus : CRM & cycle de vie d'une affaire

**Contenu :** le cycle de vie complet porté par `quote_requests` :
- **Prospection :** devis créé (statut *Nouveau*) → l'agent contacte.
- **Visite :** le client *demande* une visite → l'agent la *confirme*.
- **Construction :** délai de fabrication, dates prévues/réelles, **avancement en %**, notes.
- **Facturation & paiement :** facture finale, **versements** successifs, calcul automatique du **solde restant** et du statut *Payé* quand le total est atteint.
- **Pilotage :** affectation à un agent (admin), tableau de bord et **chiffre d'affaires**.

**Visuels :** frise chronologique du cycle de vie + capture d'une fiche devis côté agent.

**À dire :** « Le CRM est le véritable cœur métier. Une affaire suit un cycle de
vie complet, entièrement porté par l'entité `quote_requests`. Après la création
du devis, l'agent fait avancer le dossier : il confirme une visite demandée par
le client, renseigne l'avancement de la construction en pourcentage, établit la
facture finale, puis enregistre les versements du client. Le système calcule
automatiquement le solde restant et bascule le dossier en statut *Payé* dès que
le montant total est couvert. L'administrateur, lui, supervise : il affecte les
dossiers aux agents et suit le chiffre d'affaires global via un tableau de
bord. »

**Mots-clés :** cycle de vie de l'affaire · pipeline · suivi de construction (%) · versements & solde automatique · supervision / CA.

---

## Diapositive 19 — Interfaces importantes à montrer (démonstration)

**Contenu (ordre de démonstration suggéré) :**
1. **Page d'accueil + catalogue** (vue visiteur).
2. **Simulateur de devis** → soumission.
3. **Chatbot "Nour"** (une question sur un modèle).
4. **Connexion** + **espace de suivi client** (`suivi-client.html`).
5. **Back-office agent** (`AGENT.html`) : le devis reçu, changement de statut, suivi de construction, versement.
6. **Tableau de bord administrateur** (`ADMIN-dashboard.html`) : approbation d'un agent, gestion du catalogue, statistiques/revenus.

**Visuels :** captures d'écran annotées de chaque interface (prévoir une **vidéo de secours** de la démo).

**À dire :** « Je vous propose maintenant une démonstration suivant le parcours
réel : je pars de la position d'un visiteur, je simule et soumets un devis,
j'interroge l'assistant IA. Puis je me connecte côté client pour suivre la
demande. Ensuite, je bascule côté agent pour traiter ce devis — changement de
statut, suivi de construction, enregistrement d'un versement. Et je termine côté
administrateur, où j'approuve un nouvel agent et je consulte les statistiques. »

**Mots-clés :** démonstration par parcours utilisateur · 4 rôles enchaînés · vidéo de secours.

---

## Diapositive 20 — Résultats obtenus

**Contenu :**
- Application **fonctionnelle de bout en bout**, déployable en une commande (`LANCER.bat`).
- **Tous les objectifs spécifiques atteints** (catalogue, simulateur, CRM, RBAC, IA, architecture en couches).
- **7 entités** persistées, **6 Blueprints** d'API, **4 rôles** opérationnels.
- Données réelles de test présentes (utilisateurs, devis à différents stades du pipeline, messages).
- Architecture **propre, documentée et maintenable**.

**Visuels :** tableau de correspondance « objectif → résultat (✅) » ; quelques chiffres (nombre de tables, d'endpoints, de modèles catalogue).

**À dire :** « En termes de résultats, j'ai abouti à une application pleinement
fonctionnelle, couvrant la totalité du parcours, et déployable très simplement.
Chaque objectif spécifique fixé au départ a été atteint. Le système compte sept
entités persistées, six modules d'API, quatre rôles opérationnels, et il est
peuplé de données de test réalistes représentant des affaires à différents
stades du pipeline. Au-delà du fonctionnel, je tiens à souligner la qualité
architecturale : un code organisé en couches, documenté, et pensé pour
évoluer. »

**Mots-clés :** objectifs atteints · application complète · déploiement simple · qualité architecturale.

---

## Diapositive 21 — Limites du projet

**Contenu (honnêteté académique = point fort) :**
- **Endpoints de devis ouverts (risque IDOR)** : certaines opérations sur les devis ne sont pas authentifiées (choix pour permettre l'action du client par email) → à sécuriser.
- **Réinitialisation de mot de passe sans vérification par email** (pas de jeton de validation).
- **CORS ouvert (`*`)** et **secrets par défaut** : configuration de démonstration, à durcir en production.
- **Statut « Annulé »** géré côté interface mais pas encore dans la liste blanche serveur.
- **Pas de tests automatisés** ni de pipeline CI/CD ; pas de paiement en ligne réel.

**Visuels :** liste à puces sobre, éventuellement avec un code couleur de criticité.

**À dire :** « La rigueur scientifique impose de présenter aussi les limites — et
j'ai d'ailleurs réalisé un audit de mon propre code. La principale concerne la
sécurité : certains points d'accès liés aux devis ne sont pas authentifiés, ce
qui constitue une vulnérabilité de type IDOR. C'était un compromis assumé pour
permettre au client d'agir via son email sans compte, mais c'est clairement un
point à corriger. De même, la réinitialisation de mot de passe mériterait une
vérification par email, et la configuration CORS et les secrets sont en mode
démonstration. Identifier ces limites précisément, c'est déjà la première étape
pour les traiter. »

**Mots-clés :** auto-audit · IDOR · durcissement production · honnêteté scientifique · dette technique identifiée.

---

## Diapositive 22 — Perspectives & Conclusion

**Contenu — Perspectives :**
- **Sécurité :** authentifier tous les endpoints de devis (espace client lié au compte), jeton de réinitialisation par email, expiration/rotation des JWT, CORS restreint.
- **Paiement en ligne** réel (intégration d'une passerelle).
- **Notifications** (email/SMS) sur changement de statut.
- **Tests automatisés + CI/CD** ; conteneurisation (Docker).
- **Application mobile** (l'API REST est déjà prête à la consommer).
- **Tableaux de bord analytiques** avancés (prévisions de ventes).

**Conclusion :**
- Une plateforme **unifiée, complète et cohérente** répondant à la problématique.
- Mise en œuvre maîtrisée de concepts de génie logiciel : **architecture en couches, REST, JWT, RBAC, ORM, intégration IA**.
- Un socle **évolutif** prêt pour une industrialisation.

**Visuels :** feuille de route (roadmap) en frise + une phrase de conclusion forte.

**À dire :** « Pour conclure, ce projet aboutit à une plateforme unifiée et
cohérente qui répond pleinement à la problématique posée. Il m'a permis de mettre
en œuvre, de bout en bout, des concepts essentiels du génie logiciel :
l'architecture en couches, les API REST, l'authentification par jeton, le
contrôle d'accès par rôles, la persistance par ORM et l'intégration d'un service
d'intelligence artificielle. Les perspectives sont nombreuses — au premier rang
desquelles le durcissement de la sécurité, le paiement en ligne et une
déclinaison mobile, facilitée par le fait que l'API REST est déjà disponible. Je
vous remercie de votre attention et je suis à votre disposition pour vos
questions. »

**Mots-clés :** plateforme unifiée · maîtrise du génie logiciel · socle évolutif · roadmap · ouverture.

---

# B. SCRIPT ORAL COMPLET — 15 à 20 minutes

> Français académique naturel. À adapter à ton débit. Les `[Diapo X]` indiquent
> le changement de diapositive. Durée cible ≈ 17 minutes de parole + démo.

**[Diapo 1 — Introduction]**
« Monsieur le Président, Mesdames et Messieurs les membres du jury, je vous
remercie de votre présence. Je suis honoré de vous présenter mon projet de fin
d'études de Master 2, intitulé *Chalet Mobile*. Il s'agit d'une plateforme web
complète, à la fois vitrine commerciale et outil de gestion interne, destinée à
une entreprise de vente de chalets préfabriqués. »

**[Diapo 2 — Plan]**
« Ma présentation s'articule en cinq temps : d'abord le cadrage — contexte,
problématique et objectifs ; ensuite la conception — architecture, base de
données et modélisation UML ; puis la réalisation technique et la sécurité ; une
démonstration des fonctionnalités clés ; et enfin un bilan critique avec les
limites et les perspectives d'évolution. »

**[Diapo 3 — Contexte]**
« Commençons par le contexte. Le marché des chalets préfabriqués, mobiles ou
fixes, connaît un essor en Algérie : habitation, location saisonnière, bureaux
modulaires. Une entreprise de ce secteur fait face à un double besoin : exposer
son offre à un large public d'une part, et accompagner chaque client tout au long
d'un cycle de vente particulièrement long d'autre part. Car vendre un chalet,
ce n'est pas vendre un produit standard sur étagère : il y a une phase de devis,
souvent une visite, plusieurs semaines de fabrication, une livraison, puis un
paiement généralement échelonné. Le contexte est par ailleurs spécifiquement
algérien : 58 wilayas, une clientèle francophone, et des montants en dinars. »

**[Diapo 4 — Problématique]**
« De ce contexte découle ma problématique. Comment concevoir une plateforme
unique capable de digitaliser l'intégralité de ce parcours, depuis un visiteur
totalement anonyme qui découvre un modèle, jusqu'à un client dont on suit
précisément la construction et les versements ? Cette question soulève trois
défis techniques. Premièrement, unifier sur une même application la vitrine
publique et le back-office de gestion. Deuxièmement, garantir que chaque
acteur — visiteur, client, agent, administrateur — n'accède strictement qu'à ce
qui le concerne. Troisièmement, offrir au prospect une assistance immédiate,
disponible en permanence, sans mobiliser un commercial en continu. »

**[Diapo 5 — Objectifs]**
« Pour répondre à cette problématique, je me suis fixé un objectif général —
développer une application web full-stack unifiée — que j'ai décliné en six
objectifs spécifiques et mesurables : une vitrine avec catalogue géré
dynamiquement en base ; un simulateur de devis affichant un prix en temps réel ;
un CRM couvrant tout le pipeline commercial ; un contrôle d'accès rigoureux par
rôle ; un assistant conversationnel intelligent ; et, transversalement, une
architecture logicielle propre et sécurisée. »

**[Diapo 6 — Étude de l'existant]**
« Avant de concevoir, j'ai étudié l'existant. J'ai analysé trois familles de
solutions. Les simples sites vitrines exposent un catalogue mais n'offrent ni
devis dynamique ni suivi. Les plateformes e-commerce classiques sont pensées
pour des produits standardisés avec panier d'achat — un modèle inadapté à un
chalet sur-mesure, fabriqué en plusieurs semaines et payé par versements. Enfin,
les CRM génériques, comme Salesforce ou HubSpot, sont puissants mais coûteux,
complexes, et surtout déconnectés de la vitrine publique. Le constat est clair :
aucune solution n'unifie, pour ce métier précis, la vitrine, le simulateur
sur-mesure, le CRM spécialisé et l'assistant IA. C'est exactement ce vide que
mon projet vient combler. »

**[Diapo 7 — Solution proposée]**
« Ma solution est donc une plateforme web unique à deux faces. Le front-office,
public : vitrine, catalogue, simulateur, chatbot et espace de suivi pour le
client. Le back-office, interne : le CRM destiné aux agents et aux
administrateurs. Un choix d'architecture structurant : c'est le serveur Flask
lui-même qui sert à la fois l'API et les pages du site. Et toutes les données,
catalogue compris, résident dans la base MySQL, considérée comme l'unique source
de vérité. »

**[Diapo 8 — Architecture générale]**
« Sur le plan de l'architecture générale, j'ai retenu un modèle client-serveur,
mais à origine unique. Le serveur Flask expose l'API REST sous le préfixe slash
api, et sert également les fichiers statiques du site. Tout transite par une
seule origine, ce qui élimine les problèmes de CORS et simplifie radicalement le
déploiement. Le navigateur dialogue avec le serveur en JSON ;
l'authentification repose sur des jetons JWT ; et l'assistant IA est appelé
depuis le serveur, et non depuis le navigateur — un point important pour la
sécurité, sur lequel je reviendrai. »

**[Diapo 9 — Architecture logicielle détaillée]**
« Entrons maintenant dans le cœur de ma conception : une architecture
strictement en couches, que j'ai appliquée des deux côtés. Côté frontend, une
page ne réalise jamais d'appel réseau directement. Elle s'adresse à un objet
*service* dédié à son domaine métier — par exemple `QuoteService` pour les
devis. Ce service passe lui-même par un module unique, `api.js`, qui centralise
toute la communication réseau : il attache automatiquement le jeton JWT,
sérialise les données en JSON et gère les erreurs de façon homogène. Côté
backend, on retrouve la même rigueur : les routes, organisées en *Blueprints*
Flask, traitent le protocole HTTP et l'autorisation, tandis que les modèles
SQLAlchemy encapsulent l'accès aux données. L'intérêt de cette séparation est
double : la maintenabilité — je peux changer la base sans toucher aux pages — et
la testabilité. Le projet est par ailleurs organisé *par fonctionnalité* :
chaque domaine métier possède son propre dossier, ce qui facilite la navigation
et l'évolution du code. »

**[Diapo 10 — Technologies]**
« Mes choix technologiques ont tous été justifiés par la robustesse et la
pertinence. Côté serveur : Flask, micro-framework Python léger et éprouvé ;
SQLAlchemy comme ORM, pour dialoguer avec MySQL sans écrire de SQL à la main ; et
Flask-JWT-Extended pour l'authentification. Les mots de passe sont hachés avec
scrypt, jamais stockés en clair. L'assistant IA s'appuie sur l'API Groq et un
modèle Llama 3.3. Et côté frontend, un choix délibéré : du JavaScript pur, sans
framework ni chaîne de compilation. Ce choix démontre la maîtrise des
fondamentaux du web et produit une application légère, sans dépendances
lourdes — ce qui est aussi un gage de pérennité. »

**[Diapo 11 — UML cas d'utilisation]**
« J'ai modélisé le système en UML. Voici le diagramme de cas d'utilisation,
organisé autour de quatre acteurs en relation d'héritage : le client hérite des
cas du visiteur, l'agent de ceux du client, l'administrateur de ceux de l'agent.
Cette hiérarchie traduit fidèlement le modèle de droits cumulatifs que j'ai
implémenté. »

**[Diapo 12 — UML classes/séquence]**
« Le diagramme de classes reflète mon modèle de données : sept entités, dont la
classe centrale `QuoteRequest`, qui porte tout le cycle de vie d'une vente. J'ai
également produit des diagrammes de séquence pour les scénarios critiques,
notamment la soumission puis le traitement complet d'un devis, qui illustrent la
collaboration entre les couches. »

**[Diapo 13 — Base de données]**
« La persistance repose sur une base MySQL de sept tables. La table pivot est
`quote_requests` : elle ne stocke pas une simple demande, mais l'intégralité du
cycle de vie d'une affaire — statut commercial, informations de visite,
avancement de la construction en pourcentage, facture finale, et liste des
versements au format JSON. J'insiste sur un principe de conception : la base est
la source unique de vérité. L'application ne recrée ni ne supprime jamais les
tables, et l'amorçage des données par défaut est idempotent — relançable sans
risque de doublon ni d'écrasement. »

**[Diapo 14 — RBAC]**
« Le contrôle d'accès par rôles est l'un des piliers du projet. Quatre rôles, en
droits cumulatifs. Je veux mettre en avant un mécanisme précis : le circuit
d'approbation des agents. Quand une personne s'inscrit comme agent commercial,
son compte est créé avec le statut *en attente*, et elle ne peut pas se connecter
tant qu'un administrateur ne l'a pas validée. C'est une protection métier
essentielle : on ne laisse pas n'importe qui accéder au back-office. À l'inverse,
le client est approuvé automatiquement, pour une expérience fluide. »

**[Diapo 15 — Sécurité]**
« La sécurité est pensée à plusieurs niveaux. À la connexion, le serveur émet un
jeton JWT signé qui embarque le rôle de l'utilisateur. Pour chaque requête
sensible, un décorateur côté serveur, `role_required`, lit ce rôle directement
dans le jeton et autorise ou refuse l'accès. C'est un point capital : comme le
rôle est inscrit dans un jeton signé cryptographiquement, un utilisateur ne peut
pas usurper un rôle d'administrateur en bidouillant son navigateur. Les contrôles
côté frontend, eux, ne servent que le confort d'usage : la décision faisant
autorité est toujours rendue par le serveur. J'ajoute deux mesures : le hachage
des mots de passe avec scrypt, et la protection de la clé de l'API d'IA, qui ne
quitte jamais le serveur grâce à un proxy. »

**[Diapo 16 — Fonctionnalités]**
« Le système offre sept grandes familles de fonctionnalités, que je regroupe en
trois blocs : le bloc commercial public — catalogue, simulateur, chatbot ; le
bloc suivi client ; et le bloc gestion interne — le CRM, sa messagerie et
l'administration. »

**[Diapo 17 — Simulateur & IA]**
« Deux fonctionnalités méritent un éclairage particulier. D'abord le simulateur
de devis : le visiteur choisit un modèle, ou configure un chalet fixe selon sa
surface, ajoute des options classées par catégorie, et le prix se recalcule
instantanément. Au moment de la soumission, les options retenues sont figées
dans le devis au format JSON — ce qui garantit la traçabilité du prix même si le
catalogue évolue ensuite. Ensuite, l'assistant IA "Nour". Son originalité tient
à ceci : son prompt système est généré dynamiquement à partir du catalogue réel
en base. L'IA ne peut donc jamais inventer un prix ou un modèle inexistant ; elle
reste ancrée dans les données de l'entreprise. Et si le service d'IA est
indisponible, l'application bascule proprement sur des réponses locales. »

**[Diapo 18 — CRM]**
« Le CRM est le véritable cœur métier. Une affaire suit un cycle de vie complet,
porté par l'entité `quote_requests`. Après la création du devis, l'agent fait
progresser le dossier : il confirme la visite demandée par le client, renseigne
l'avancement de la construction, établit la facture, puis enregistre les
versements. Le système calcule automatiquement le solde restant et bascule le
dossier en *Payé* dès que le montant est couvert. L'administrateur supervise le
tout : il affecte les dossiers aux agents et suit le chiffre d'affaires via un
tableau de bord. »

**[Diapo 19 — Démonstration]**
« Je vous propose à présent une démonstration, en suivant le parcours réel. Je
pars d'un visiteur : je consulte le catalogue, je simule et soumets un devis,
j'interroge l'assistant. Puis je me connecte côté client pour suivre ma demande.
Je bascule ensuite côté agent pour traiter ce devis — changement de statut, suivi
de construction, enregistrement d'un versement. Et je termine côté
administrateur, où j'approuve un nouvel agent et consulte les statistiques. »
*(Réaliser la démo ; prévoir une vidéo de secours.)*

**[Diapo 20 — Résultats]**
« Quant aux résultats : j'ai abouti à une application pleinement fonctionnelle,
couvrant la totalité du parcours et déployable en une seule commande. Tous les
objectifs spécifiques fixés au départ ont été atteints. Le système compte sept
entités, six modules d'API, quatre rôles opérationnels, et il est peuplé de
données de test réalistes représentant des affaires à différents stades. Au-delà
du fonctionnel, je revendique la qualité architecturale : un code en couches,
documenté et pensé pour évoluer. »

**[Diapo 21 — Limites]**
« La rigueur scientifique impose de présenter aussi les limites — et j'ai
d'ailleurs conduit un audit de mon propre code. La principale concerne la
sécurité : certains points d'accès liés aux devis ne sont pas authentifiés, ce
qui constitue une vulnérabilité de type IDOR. C'était un compromis assumé pour
permettre au client d'agir via son email sans compte, mais c'est un point à
corriger en priorité. De même, la réinitialisation de mot de passe gagnerait à
être validée par email, et la configuration CORS et les secrets sont en mode
démonstration. Avoir identifié ces points avec précision, c'est déjà engager
leur correction. »

**[Diapo 22 — Perspectives & conclusion]**
« J'en viens aux perspectives et à la conclusion. Les évolutions prioritaires
sont : le durcissement de la sécurité — authentifier tous les endpoints de
devis, sécuriser la réinitialisation, restreindre le CORS ; l'intégration d'un
paiement en ligne réel ; des notifications par email ou SMS ; la mise en place de
tests automatisés et d'une chaîne CI/CD ; et une application mobile, d'autant
plus accessible que mon API REST est déjà prête à être consommée. En conclusion,
ce projet aboutit à une plateforme unifiée et cohérente qui répond pleinement à
la problématique. Il m'a permis de mettre en œuvre de bout en bout des concepts
fondamentaux du génie logiciel : architecture en couches, API REST,
authentification par jeton, contrôle d'accès par rôles, persistance par ORM et
intégration d'un service d'IA. Je vous remercie de votre attention et je me tiens
à votre disposition pour vos questions. »

---

# C. SCRIPT ORAL COURT — 10 minutes

> Version condensée : cadrage rapide, focus sur architecture / sécurité / valeur,
> démo resserrée. Diapos à enchaîner : 1, 3+4 (fusion), 5, 7, 8, 9, 14+15
> (fusion), 17, 18, 20, 21+22 (fusion).

**[Intro — Diapo 1]**
« Monsieur le Président, Mesdames et Messieurs du jury, je vous présente mon
projet de Master 2, *Chalet Mobile* : une plateforme web qui unifie la vente en
ligne de chalets préfabriqués et leur gestion interne via un CRM. »

**[Contexte + Problématique — Diapos 3-4]**
« Le contexte est celui d'une entreprise algérienne vendant des chalets mobiles
et fixes, avec un cycle de vente long : devis, visite, fabrication, livraison,
paiement échelonné. Ma problématique : comment digitaliser ce parcours complet,
du visiteur anonyme au client suivi, sur une plateforme unique, avec un contrôle
d'accès fin par rôle et une assistance permanente ? »

**[Objectifs — Diapo 5]**
« J'ai visé six objectifs : vitrine et catalogue dynamique, simulateur de devis
en temps réel, CRM complet, contrôle d'accès par rôles, assistant IA, et
architecture en couches sécurisée. »

**[Solution + Architecture — Diapos 7-8-9]**
« La solution est une plateforme à deux faces — front-office public et
back-office CRM — servie par un unique serveur Flask qui expose l'API et les
pages. L'architecture est strictement en couches : côté frontend, les pages
passent par des services puis par un module réseau unique ; côté backend, les
routes gèrent HTTP et autorisation, et les modèles gèrent les données. La base
MySQL est la source unique de vérité. »

**[Sécurité + RBAC — Diapos 14-15]**
« Quatre rôles en droits cumulatifs : visiteur, client, agent, administrateur.
Un agent ne peut se connecter qu'après approbation par un administrateur. La
sécurité repose sur des jetons JWT signés portant le rôle, vérifiés côté serveur
par un décorateur qui rend 403 en cas d'accès non autorisé : le rôle ne peut donc
pas être falsifié côté client. Mots de passe hachés avec scrypt, clé d'IA confinée
au serveur. »

**[Valeur : simulateur, IA, CRM — Diapos 17-18]**
« Trois fonctionnalités phares : le simulateur de devis, qui calcule un prix en
direct et fige les options en JSON pour la traçabilité ; l'assistant IA, dont le
prompt est construit à partir du catalogue réel, ce qui l'empêche d'inventer des
prix ; et le CRM, qui pilote tout le cycle de vie d'une affaire, jusqu'au calcul
automatique du solde et au passage en statut *Payé*. »

**[Démo express — Diapo 19]**
« Démonstration rapide : je simule un devis en visiteur, je le suis en client, je
le traite en agent, et je supervise en administrateur. »

**[Résultats + Limites + Conclusion — Diapos 20-21-22]**
« Tous les objectifs ont été atteints : application complète, sept entités,
quatre rôles, déploiement en une commande. J'ai aussi audité mes limites :
quelques endpoints non authentifiés (IDOR), réinitialisation de mot de passe à
sécuriser, configuration de démonstration. Les perspectives : durcissement de la
sécurité, paiement en ligne, notifications, tests et CI/CD, application mobile
facilitée par l'API REST existante. En conclusion, une plateforme unifiée et
évolutive, qui m'a permis de maîtriser concrètement les concepts clés du génie
logiciel. Je vous remercie. »

---

# D. QUESTIONS / RÉPONSES DU JURY

> Anticipe ces questions ; réponds avec calme, en t'appuyant sur des faits du
> code. Quand une faiblesse est pointée, **reconnais-la** puis **propose la
> correction** — c'est ce qu'un jury valorise.

### D.1 — Architecture & génie logiciel

**Q1. Pourquoi Flask plutôt que Django ou un framework Node.js (Express) ?**
R. « Flask est un micro-framework : il n'impose pas de structure rigide, ce qui
m'a permis de concevoir mon architecture en couches sur mesure et de comprendre
chaque brique, plutôt que d'hériter d'un cadre tout fait comme Django. C'est un
choix pédagogiquement formateur et techniquement adapté à la taille du projet.
J'ai conservé la rigueur via SQLAlchemy et une organisation en Blueprints. Node
aurait été pertinent aussi, mais l'écosystème Python me donnait un accès direct
à SQLAlchemy et à un code serveur très lisible. »

**Q2. Qu'apporte concrètement votre architecture en couches ?**
R. « Trois bénéfices. La *maintenabilité* : je peux modifier le schéma de la base
en ne touchant qu'aux modèles, sans impacter les pages. La *testabilité* : chaque
couche peut être testée isolément. Et la *cohérence* : tout appel réseau du
frontend passe par un point unique, `api.js`, donc l'authentification et la
gestion d'erreurs sont centralisées et homogènes. C'est l'application du principe
de séparation des responsabilités. »

**Q3. Pourquoi du JavaScript "vanilla" sans framework (React, Vue) ?**
R. « C'est un choix assumé. D'abord pédagogique : il démontre ma maîtrise des
fondamentaux — le DOM, fetch, les événements — sans m'abriter derrière un
framework. Ensuite technique : pas de chaîne de build, une application légère,
sans des centaines de dépendances à maintenir, ce qui réduit la surface
d'attaque et la dette technique. J'ai tout de même recréé une mini-architecture
propre : un store partagé, un loader de partiels HTML, et une couche de services.
Pour une montée en charge de l'interface, React deviendrait pertinent — c'est
d'ailleurs une perspective. »

**Q4. Pourquoi servir le frontend depuis Flask plutôt qu'un serveur web séparé ?**
R. « Pour l'origine unique. En servant l'API et les pages depuis le même domaine,
j'élimine les problèmes de CORS, je simplifie le déploiement à un seul processus,
et les chemins d'API restent relatifs. Pour une mise en production à plus grande
échelle, on placerait un serveur comme Nginx en frontal et Gunicorn pour Flask —
mais le principe d'origine unique resterait valable. »

### D.2 — Base de données

**Q5. Pourquoi stocker les options et les versements en JSON plutôt qu'en tables séparées ? N'est-ce pas une entorse à la normalisation ?**
R. « C'est un compromis réfléchi. Les options d'un devis et les versements sont
des données *satellites*, toujours lues avec leur devis parent et jamais
requêtées indépendamment. Le JSON évite des jointures supplémentaires et, surtout
pour les options, il agit comme un *snapshot* : le devis conserve le prix au
moment de la commande, même si le catalogue change ensuite — ce qui est crucial
pour la traçabilité commerciale et juridique. Cela dit, je reconnais la limite :
si demain je devais faire des analyses fines par option ou par versement,
normaliser ces données dans des tables dédiées deviendrait préférable. »

**Q6. Pourquoi MySQL et pas PostgreSQL ou NoSQL ?**
R. « MySQL/MariaDB est très répandu dans l'écosystème PHP/XAMPP local, ce qui
facilitait le développement et la démonstration. Mon modèle est fortement
relationnel — utilisateurs, devis, affectations — donc une base relationnelle
s'imposait face au NoSQL. PostgreSQL aurait été un choix tout aussi valable, voire
supérieur sur le support JSON ; la migration serait d'ailleurs simple grâce à
SQLAlchemy, qui abstrait le SQL. »

**Q7. Comment garantissez-vous l'intégrité des données ?**
R. « Par les contraintes de schéma : clé primaire, unicité de l'email,
non-nullité des champs obligatoires, type ENUM pour le rôle, et clés étrangères
vers la table `users`. J'ai aussi fait un choix de robustesse : l'application ne
détruit jamais les tables et l'amorçage est idempotent, ce qui protège les
données réelles. »

### D.3 — Sécurité (la zone la plus scrutée)

**Q8. Vous mentionnez un risque IDOR. Expliquez-le et dites comment le corriger.**
R. « IDOR signifie *Insecure Direct Object Reference*. Concrètement, certains
endpoints de devis — la mise à jour ou la demande de visite — ne sont pas
authentifiés : ils identifient le devis par son numéro. Un utilisateur qui
devinerait un numéro de devis pourrait donc agir dessus. C'était un compromis
délibéré pour permettre au client d'agir via son email sans créer de compte. Pour
corriger : lier chaque devis au compte client authentifié, exiger le JWT sur ces
endpoints, et vérifier côté serveur que le devis appartient bien à l'utilisateur
connecté. C'est ma priorité de sécurité numéro un, et je l'ai documentée dans mon
auto-audit. »

**Q9. Le JWT n'expire pas côté serveur. N'est-ce pas dangereux ?**
R. « Vous avez raison. Le jeton émis a une durée de vie de sept jours, mais la
configuration ne force pas d'expiration stricte. En production, j'ajouterais une
expiration courte sur le jeton d'accès, un mécanisme de *refresh token*, et
idéalement une liste de révocation pour invalider un jeton compromis. Pour une
démonstration académique locale, le risque est contenu, mais c'est un point de
durcissement clairement identifié. »

**Q10. Pourquoi le contrôle de rôle côté serveur est-il suffisant, alors que vous avez aussi des contrôles côté client ?**
R. « Parce que les contrôles côté client sont contournables : un utilisateur peut
modifier le JavaScript de son navigateur. Ils ne servent donc qu'à l'ergonomie —
masquer des liens, rediriger. La véritable barrière est le décorateur
`role_required` côté serveur, qui lit le rôle dans le jeton JWT signé
cryptographiquement et renvoie 403 si l'accès n'est pas autorisé. Comme le jeton
est signé avec une clé secrète serveur, son contenu ne peut pas être falsifié.
Le principe que j'applique est : *ne jamais faire confiance au client*. »

**Q11. Comment sont stockés les mots de passe ?**
R. « Ils ne sont jamais stockés en clair. J'utilise la fonction de Werkzeug qui
applique l'algorithme *scrypt*, une fonction de dérivation de clé conçue pour
être lente et coûteuse en mémoire, ce qui rend les attaques par force brute et
par tables précalculées très difficiles. Chaque mot de passe a son propre sel. »

**Q12. La réinitialisation de mot de passe semble permettre de changer le mot de passe de n'importe qui connaissant l'email. Confirmez-vous ?**
R. « Oui, et c'est une limite que j'ai identifiée. Actuellement, l'endpoint
réinitialise directement le mot de passe sans vérification de propriété de
l'email. La correction standard, que je propose, est l'envoi d'un jeton de
réinitialisation à usage unique et à durée limitée par email, et n'autoriser le
changement qu'avec ce jeton. »

**Q13. Le CORS est ouvert à toutes les origines. Pourquoi ?**
R. « C'est une configuration de développement, pour éviter les blocages pendant
les tests. En production, je restreindrais explicitement la liste des origines
autorisées au domaine de l'application. À noter que, grâce à l'origine unique
— Flask sert aussi le frontend — l'application n'a en réalité pas besoin d'un
CORS permissif en exploitation. »

### D.4 — Intelligence artificielle

**Q14. Comment fonctionne votre chatbot et pourquoi passer par un proxy serveur ?**
R. « Le chatbot, "Nour", est un proxy côté serveur vers l'API Groq, qui exécute
un modèle Llama 3.3. Deux raisons à ce choix de proxy. D'abord la *sécurité* : la
clé d'API reste sur le serveur et n'est jamais exposée dans le navigateur, où
n'importe qui pourrait la voler. Ensuite le *contrôle* : je construis le prompt
système côté serveur à partir du catalogue réel en base de données. Résultat,
l'IA répond uniquement sur la base de nos modèles et de nos prix réels — elle ne
peut pas *halluciner* un produit ou un tarif inexistant. Et si le service est
indisponible, l'application bascule proprement sur des réponses locales. »

**Q15. Comment évitez-vous les hallucinations de l'IA ?**
R. « Par l'ancrage contextuel : j'injecte le catalogue réel dans le prompt
système et je donne à l'IA une consigne explicite de ne jamais inventer de prix
ni de modèle, et de renvoyer vers un agent en cas de doute. C'est une forme
simple de *grounding* : la réponse est contrainte par des données vérifiées. »

### D.5 — Gestion de projet & méthode

**Q16. Avez-vous mis en place des tests automatisés ?**
R. « Je n'ai pas de suite de tests automatisés complète — c'est une limite
assumée et une perspective. J'ai réalisé des tests manuels et fonctionnels tout
au long du développement, et il existe des scripts de test de bout en bout. La
prochaine étape serait des tests unitaires sur les modèles et d'intégration sur
les routes, avec pytest, intégrés dans une chaîne CI/CD. »

**Q17. Comment déployez-vous l'application ?**
R. « En développement, un simple script lance le serveur et installe les
dépendances. Pour une vraie production, je conteneuriserais l'application avec
Docker — un conteneur pour Flask via Gunicorn, un pour MySQL — derrière un Nginx
en frontal, avec les secrets injectés par variables d'environnement. »

**Q18. Quelle a été la plus grande difficulté technique ?**
R. « La modélisation du cycle de vie complet d'une affaire dans une seule entité
cohérente : faire coexister le devis, la visite, la construction, la facturation
et les versements, avec des calculs automatiques comme le solde restant et le
passage en statut *Payé*, tout en gardant un code lisible. C'est là que mon
architecture en couches a été décisive. »

**Q19. En quoi votre solution est-elle meilleure qu'un CRM existant comme HubSpot ?**
R. « Elle n'est pas "meilleure" dans l'absolu — HubSpot est bien plus complet.
Mais elle est *spécialisée* et *unifiée* : elle réunit la vitrine publique, un
simulateur sur-mesure adapté au métier du chalet, et le suivi de construction,
ce qu'un CRM généraliste ne fait pas nativement. Elle est aussi sans coût de
licence et entièrement maîtrisée. Pour cette PME, c'est un avantage réel. »

**Q20. Si vous aviez plus de temps, que feriez-vous en priorité ?**
R. « Le durcissement de la sécurité — authentifier tous les endpoints de devis et
sécuriser la réinitialisation de mot de passe — puis l'intégration d'un paiement
en ligne et la mise en place de tests automatisés. Ce sont les trois chantiers
qui feraient passer le projet d'un prototype académique solide à une application
réellement industrialisable. »

---

# E. CONSEILS DE PRÉSENTATION

1. **Maîtrise le temps.** Répète à voix haute, chronomètre. Vise 17 min pour
   garder une marge. Connais ta version 10 min au cas où le jury te presse.
2. **Démonstration sécurisée.** Prépare une **vidéo de secours** de la démo
   (parcours visiteur → client → agent → admin). Une démo live qui plante est le
   risque numéro un — la vidéo te sauve.
3. **Connais ton code.** Le jury peut demander « montrez-moi où est implémenté le
   contrôle de rôle ». Sache pointer `utils/decorators.py` (`role_required`),
   `routes/auth_routes.py` (login + JWT), et `models/quote_request.py` (entité
   centrale).
4. **Assume tes limites.** Ne cache jamais une faiblesse. Le réflexe gagnant :
   « oui, c'est une limite, voici pourquoi ce choix a été fait, et voici comment
   je la corrigerais ». Ton auto-audit est un atout, pas un aveu.
5. **Parle métier ET technique.** Relie chaque choix technique à une valeur
   métier (ex. JSON des options → traçabilité du prix ; approbation agent →
   sécurité commerciale).
6. **Soigne le vocabulaire.** Emploie les termes exacts : *architecture en
   couches, RBAC, JWT, ORM, idempotent, IDOR, grounding, source de vérité*. Cela
   signale ta maîtrise à un jury de génie logiciel.
7. **Posture et regard.** Adresse-toi à tout le jury, pas seulement à ton
   encadreur. Reste calme face aux questions ; reformule si besoin avant de
   répondre.
8. **Prépare le matériel.** Teste le vidéoprojecteur, la résolution, le serveur
   local (MySQL démarré !), et garde le PowerPoint en **PDF de secours** sur une
   clé USB.
9. **Conclusion forte.** Termine sur la valeur du projet et son évolutivité, pas
   sur ses limites.
10. **Anticipe la question piège sécurité.** C'est le terrain où un jury de génie
    logiciel attaquera. Maîtrise parfaitement les réponses Q8 à Q13.

---

# F. POINTS FORTS À METTRE EN AVANT & POINTS FAIBLES À ANTICIPER

## F.1 — POINTS FORTS (à valoriser activement)

1. **Architecture en couches stricte et symétrique** (front ET back) — argument
   majeur devant un jury de génie logiciel. Le point d'accès réseau unique
   (`api.js`) et la séparation routes/modèles sont exemplaires.
2. **Couverture du cycle de vente complet** — peu de projets étudiants vont du
   visiteur anonyme jusqu'au suivi de construction, à la facturation et aux
   versements avec calcul automatique du solde. C'est la richesse fonctionnelle
   du projet.
3. **RBAC à 4 rôles avec workflow d'approbation des agents** — un vrai modèle de
   sécurité métier, pas un simple `if admin`.
4. **Sécurité par jeton signé, décision côté serveur** — la bonne pratique « ne
   jamais faire confiance au client » est correctement appliquée.
5. **Assistant IA *ancré* sur le catalogue réel via proxy serveur** — innovant,
   sécurisé (clé protégée) et anti-hallucination. Très valorisable.
6. **Catalogue 100 % dynamique en base** (modèles, options, avis administrables)
   — pas de données en dur, gérables par l'admin.
7. **Auto-audit de sécurité documenté** — démontre une maturité d'ingénieur et un
   recul critique rares au niveau étudiant.
8. **Choix techniques justifiés et cohérents** — chaque technologie répond à un
   besoin, sans sur-ingénierie.
9. **API REST réutilisable** — ouvre directement la voie à une application mobile.

> **Le trio à marteler devant le jury :** *architecture en couches propre* +
> *cycle de vente complet (CRM)* + *IA ancrée et sécurisée*.

## F.2 — POINTS FAIBLES & CRITIQUES POSSIBLES (à anticiper)

| Critique probable du jury | Gravité | Meilleure réponse |
|---------------------------|:------:|-------------------|
| **IDOR : endpoints de devis non authentifiés** | Élevée | Reconnaître + expliquer le compromis (action par email) + plan de correction (lier au compte, JWT, vérif. propriété). C'est ta priorité n°1. |
| **Réinitialisation de mot de passe non sécurisée** | Élevée | Reconnaître + proposer un jeton à usage unique limité dans le temps envoyé par email. |
| **JWT sans expiration stricte** | Moyenne | Expiration courte + refresh token + liste de révocation. |
| **CORS ouvert + secrets par défaut** | Moyenne | Config de démo ; en prod : origines restreintes (origine unique le permet) + secrets en variables d'environnement. |
| **Absence de tests automatisés / CI-CD** | Moyenne | Assumer comme perspective ; mentionner les tests manuels et e2e existants ; plan pytest + CI. |
| **Statut « Annulé » non géré côté serveur** | Faible | Incohérence mineure front/back identifiée ; correction = l'ajouter à la liste blanche serveur. |
| **JS vanilla : difficile à maintenir à grande échelle** | Faible | Choix pédagogique assumé ; migration React possible si l'UI grossit. |
| **JSON en base = non normalisé** | Faible | Compromis snapshot/performance justifié ; normalisation possible si besoin analytique. |
| **Pas de paiement en ligne réel** | Faible | Hors périmètre PFE ; perspective d'intégration d'une passerelle. |
| **Mono-langue (français en dur)** | Très faible | Internationalisation possible (i18n) en perspective. |

> **Règle d'or face aux critiques :** ne jamais se braquer. Schéma de réponse en
> 3 temps → **(1)** « Oui, c'est exact / c'est une limite. » **(2)** « Voici
> pourquoi ce choix a été fait dans le cadre du projet. » **(3)** « Voici
> précisément comment je le corrigerais. » Ce schéma transforme chaque faiblesse
> en démonstration de maîtrise.

---

## Annexe — Diagrammes UML recommandés à produire pour le mémoire/soutenance

1. **Diagramme de cas d'utilisation** (4 acteurs, héritage) — *indispensable*.
2. **Diagramme de classes** (7 entités + associations) — *indispensable*.
3. **Diagramme de séquence « Soumission et traitement d'un devis »** — *fortement recommandé* (montre le flux multi-couches et multi-rôles).
4. **Diagramme de séquence « Authentification JWT + contrôle de rôle »** — *recommandé* (valorise la sécurité).
5. **Diagramme d'activité « Cycle de vie d'une affaire / pipeline commercial »** — *recommandé* (montre les transitions de statut).
6. **Diagramme de déploiement** (Navigateur ↔ Flask ↔ MySQL ↔ API Groq) — *recommandé*.
7. **Modèle relationnel (MCD/MLD)** de la base — *indispensable*.

