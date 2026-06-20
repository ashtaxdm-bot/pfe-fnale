# Banque complète de questions du jury — Projet « Chalet Mobile » (Master 2)

> Document exhaustif : toutes les questions qu'un jury de génie logiciel peut poser,
> classées par thème, avec une réponse modèle pour chacune. Les réponses sont ancrées
> sur le code réel du projet (Flask + SQLAlchemy + JWT + MySQL + vanilla JS + proxy Groq).
>
> **Règle d'or face à toute critique :** (1) « Oui, c'est exact / c'est une limite. »
> (2) « Voici pourquoi ce choix a été fait. » (3) « Voici comment je le corrigerais. »
>
> Ce fichier complète la section D de `SOUTENANCE_MASTER2.md` (qui contient déjà 20 Q/R).
> Ici : ~70 questions, dont beaucoup de questions *pièges* et *de creusement*.

---

## SOMMAIRE
1. [Questions générales & cadrage](#1-questions-générales--cadrage)
2. [Contexte, problématique, objectifs](#2-contexte-problématique-objectifs)
3. [Étude de l'existant & valeur](#3-étude-de-lexistant--valeur)
4. [Architecture logicielle](#4-architecture-logicielle)
5. [Choix technologiques](#5-choix-technologiques)
6. [Base de données & modélisation](#6-base-de-données--modélisation)
7. [UML & conception](#7-uml--conception)
8. [Sécurité (zone la plus scrutée)](#8-sécurité-zone-la-plus-scrutée)
9. [RBAC & rôles](#9-rbac--rôles)
10. [Intelligence artificielle (chatbot)](#10-intelligence-artificielle-chatbot)
11. [Simulateur de devis](#11-simulateur-de-devis)
12. [CRM & logique métier](#12-crm--logique-métier)
13. [Frontend & UX](#13-frontend--ux)
14. [Tests, qualité, déploiement](#14-tests-qualité-déploiement)
15. [Gestion de projet & contribution personnelle](#15-gestion-de-projet--contribution-personnelle)
16. [Questions pièges & déstabilisantes](#16-questions-pièges--déstabilisantes)

---

## 1. Questions générales & cadrage

**Q1. Présentez votre projet en une phrase.**
R. « Chalet Mobile est une plateforme web full-stack qui unifie la vitrine commerciale,
un simulateur de devis sur-mesure, un assistant IA et un CRM complet, pour digitaliser
tout le parcours de vente d'une entreprise algérienne de chalets préfabriqués — du
visiteur anonyme jusqu'au paiement échelonné final. »

**Q2. À qui s'adresse votre application ? Qui sont les utilisateurs finaux ?**
R. « Quatre acteurs. Côté externe : le *visiteur* anonyme qui découvre et demande un
devis, et le *client* enregistré qui suit sa commande. Côté interne : l'*agent*
commercial qui gère le pipeline de vente, et l'*administrateur* qui supervise tout
(utilisateurs, catalogue, revenus). »

**Q3. Pourquoi avoir choisi ce sujet ?**
R. « Il combine une vraie complexité métier — un cycle de vente long et atypique, qui ne
rentre pas dans un modèle e-commerce classique — et toute la palette du génie logiciel :
architecture en couches, REST, authentification, contrôle d'accès, ORM, et intégration
d'IA. C'est un sujet qui permet de démontrer des compétences techniques larges sur un cas
concret et utile. »

**Q4. Quelle est la partie dont vous êtes le plus fier ?**
R. « Le CRM qui porte tout le cycle de vie d'une affaire dans une entité cohérente, avec
des calculs automatiques (solde restant, bascule en statut *Payé*), et l'assistant IA
*ancré* sur le catalogue réel qui ne peut pas inventer de prix. Le trio que je
revendique : architecture en couches propre, cycle de vente complet, IA sécurisée. »

**Q5. Combien de temps avez-vous mis ? Comment vous êtes-vous organisé ?**
R. « J'ai procédé par incréments : d'abord le socle (modèles de données + authentification
JWT), puis la vitrine et le simulateur, ensuite le CRM côté agent, puis l'administration et
enfin l'IA. À chaque étape, je testais manuellement le parcours de bout en bout avant de
passer à la couche suivante. »

---

## 2. Contexte, problématique, objectifs

**Q6. Quelle est exactement votre problématique ?**
R. « Comment concevoir une plateforme *unique* capable de digitaliser l'intégralité d'un
parcours de vente long — du visiteur anonyme au client suivi en construction — tout en
garantissant que chaque acteur n'accède qu'à ce qui le concerne, et en offrant une
assistance disponible en permanence ? »

**Q7. Qu'est-ce qui rend ce cycle de vente "long" et spécifique ?**
R. « Un chalet n'est pas un produit sur étagère : il y a une phase de devis sur-mesure,
souvent une visite physique, plusieurs semaines de fabrication, une livraison, puis un
paiement *échelonné* en plusieurs versements. Un panier e-commerce classique ne sait pas
modéliser ça. »

**Q8. Vos objectifs étaient-ils mesurables ? Comment savez-vous qu'ils sont atteints ?**
R. « Oui : six objectifs spécifiques, chacun vérifiable. Catalogue dynamique → géré en
base et administrable. Simulateur → prix recalculé en direct. CRM → pipeline complet
fonctionnel jusqu'au versement. RBAC → 4 rôles testés avec 403 sur accès non autorisé.
IA → réponses ancrées sur le catalogue. Architecture → séparation stricte routes/modèles.
Chacun est démontrable en live. »

**Q9. Le projet répond-il à un besoin réel ou est-ce purement académique ?**
R. « Le besoin est réel : une PME du secteur a effectivement besoin d'exposer son
catalogue, capter des prospects et suivre chaque vente. Le projet est un prototype
académique solide mais pensé pour répondre à ce besoin concret ; il reste à durcir pour
une mise en production réelle (sécurité, paiement). »

---

## 3. Étude de l'existant & valeur

**Q10. Pourquoi ne pas avoir simplement utilisé WordPress + un plugin CRM ?**
R. « WordPress aurait donné la vitrine, mais pas le simulateur sur-mesure spécifique au
métier ni le suivi de construction par pourcentage et les versements. J'aurais empilé des
plugins hétérogènes, mal intégrés, difficiles à maîtriser et à sécuriser. Développer sur
mesure m'a donné une cohérence totale et m'a surtout permis de démontrer mes compétences
d'ingénieur, ce qui est l'objet d'un PFE. »

**Q11. En quoi votre solution est-elle meilleure qu'un CRM existant comme HubSpot/Salesforce ?**
R. « Elle n'est pas "meilleure" dans l'absolu — ces outils sont bien plus complets. Mais
elle est *spécialisée* et *unifiée* : elle réunit la vitrine publique, un simulateur
adapté au chalet, et le suivi de construction, ce qu'un CRM généraliste ne fait pas
nativement. Elle est aussi sans coût de licence et entièrement maîtrisée — un avantage
réel pour une PME. »

**Q12. Avez-vous un avantage concurrentiel défendable ?**
R. « L'intégration verticale : vitrine + simulateur sur-mesure + CRM + IA ancrée, sur une
seule plateforme, pour un métier précis. C'est l'unification qui crée la valeur, plus que
chaque brique prise isolément. »

---

## 4. Architecture logicielle

**Q13. Décrivez l'architecture globale de votre application.**
R. « Un modèle client-serveur à *origine unique* : le serveur Flask sert à la fois l'API
REST sous `/api/*` et les fichiers statiques du frontend (`www/`). Le navigateur dialogue
en JSON, l'authentification passe par JWT, la persistance par MySQL, et l'IA via un proxy
serveur vers Groq. »

**Q14. Décrivez votre architecture en couches, couche par couche.**
R. « Cinq couches. (1) Présentation : pages HTML. (2) Services JS : un objet par domaine
(authService, quoteService…). (3) Accès réseau : `api.js`, point unique qui injecte le JWT
et parse le JSON. (4) Routes Flask (Blueprints) : HTTP + autorisation via `@role_required`.
(5) Modèles SQLAlchemy : accès aux données. Règle stricte : une page n'appelle jamais
`fetch()` directement. »

**Q15. Quel est le bénéfice concret d'avoir un point d'accès réseau unique (`api.js`) ?**
R. « La *centralisation transversale* : l'injection du jeton JWT, la gestion d'erreurs et
le parsing JSON sont écrits une seule fois. Si je change la façon d'authentifier, je
modifie un seul fichier. Cela évite la duplication et garantit un comportement homogène
sur toute l'application. »

**Q16. Qu'est-ce qu'un Blueprint Flask et pourquoi en utilisez-vous ?**
R. « Un Blueprint est un module qui regroupe un ensemble de routes liées à un domaine
— auth, quotes, contact, internal, catalog, chat. Il permet de découper l'API en modules
cohérents, enregistrés dans l'application principale. J'en ai six, ce qui reflète mon
organisation par fonctionnalité. »

**Q17. Votre architecture respecte-t-elle un patron connu (MVC, MVT, layered) ?**
R. « C'est une architecture *en couches* (layered) avec une saveur MVC côté backend : les
modèles SQLAlchemy = M, les routes/Blueprints = contrôleurs, et la vue est côté client en
JS. Je n'utilise pas de templating serveur (pas de Jinja pour les pages), car le frontend
est une SPA-like en vanilla JS qui consomme l'API REST. »

**Q18. Comment vos couches communiquent-elles ? Y a-t-il un couplage fort ?**
R. « Le couplage est volontairement faible et unidirectionnel : la présentation dépend des
services, les services de `api.js`, et côté serveur les routes dépendent des modèles —
jamais l'inverse. Une couche basse ne connaît pas la couche haute. C'est le principe
d'inversion des dépendances appliqué simplement. »

**Q19. Que se passe-t-il si je veux ajouter une nouvelle fonctionnalité, par exemple un module de SAV ?**
R. « Je crée un nouveau Blueprint `sav_routes.py`, un modèle `sav_ticket.py`, un service
front `savService.js` et une page `features/sav/`. L'organisation feature-based fait que
j'ajoute des fichiers sans toucher à l'existant — c'est le principe ouvert/fermé. »

---

## 5. Choix technologiques

**Q20. Pourquoi Flask plutôt que Django ou Express (Node.js) ?**
R. « Flask est un micro-framework : il n'impose pas de structure rigide, ce qui m'a permis
de concevoir mon architecture en couches sur mesure et de comprendre chaque brique, plutôt
que d'hériter d'un cadre tout fait. Django aurait apporté un admin et un ORM intégrés mais
m'aurait caché les mécanismes. Express/Node était pertinent aussi, mais l'écosystème
Python me donnait SQLAlchemy et un code serveur très lisible. »

**Q21. Flask n'est-il pas trop limité / pas "production-ready" ?**
R. « Flask seul est un serveur de développement, mais en production on le sert via
*Gunicorn* (serveur WSGI) derrière *Nginx*. Flask est utilisé par de grandes entreprises ;
ce n'est pas une limite du framework mais une question de configuration de déploiement,
que j'ai identifiée dans mes perspectives. »

**Q22. Pourquoi du JavaScript "vanilla" sans React/Vue ?**
R. « Choix assumé, pédagogique et technique. Pédagogique : il démontre ma maîtrise des
fondamentaux — DOM, fetch, événements — sans m'abriter derrière un framework. Technique :
pas de chaîne de build, application légère, pas de centaines de dépendances, donc moins de
surface d'attaque et de dette technique. J'ai tout de même recréé une mini-architecture
propre : store partagé, loader de partiels HTML, couche de services. Pour une UI très
riche, React deviendrait pertinent — c'est une perspective. »

**Q23. N'est-ce pas un risque de maintenabilité, le JS vanilla, à grande échelle ?**
R. « Si l'interface grossissait fortement, oui : un framework apporterait la composantisation
et la réactivité. Mais à l'échelle de ce projet, mon découpage en services et en partiels
réutilisables (navbar/footer inclus dynamiquement) suffit à garder le code organisé. La
migration vers React reste ouverte car la logique métier est côté serveur. »

**Q24. Pourquoi un ORM (SQLAlchemy) plutôt que du SQL direct ?**
R. « L'ORM me fait manipuler des objets Python plutôt que des chaînes SQL, ce qui réduit
les erreurs, protège nativement contre l'injection SQL (requêtes paramétrées), et rend le
code portable : je pourrais migrer de MySQL vers PostgreSQL en changeant surtout la chaîne
de connexion. Le coût est une légère abstraction, acceptable ici. »

**Q25. Pourquoi Groq/Llama et pas l'API OpenAI (ChatGPT) ?**
R. « Groq offre une inférence très rapide sur des modèles open-weight comme Llama 3.3 70B,
souvent avec un coût d'accès plus favorable. Mais mon architecture est *agnostique* : le
chatbot passe par un proxy serveur, donc changer de fournisseur d'IA ne demande que de
modifier l'appel côté serveur, sans toucher au frontend. »

---

## 6. Base de données & modélisation

**Q26. Décrivez votre schéma de base de données.**
R. « Sept tables dans `chalet_mobile_db` (MySQL utf8mb4) : `users` (identité + rôle +
statut), `quote_requests` (entité pivot du CRM), `contact_messages`, `internal_messages`,
`catalog_models`, `catalog_options`, `testimonials`. Les clés étrangères pointent vers
`users` (agent assigné, émetteur/destinataire des messages). »

**Q27. Pourquoi stocker les options et versements en JSON plutôt qu'en tables séparées ? N'est-ce pas une entorse à la normalisation ?**
R. « Compromis réfléchi. Ce sont des données *satellites*, toujours lues avec leur devis
parent et jamais requêtées indépendamment. Le JSON évite des jointures et, pour les
options, agit comme un *snapshot* : le devis garde le prix au moment de la commande même si
le catalogue change ensuite — crucial pour la traçabilité commerciale et juridique. Limite
reconnue : pour des analyses fines par option, des tables dédiées seraient préférables. »

**Q28. Quel est le degré de normalisation de votre base ? Êtes-vous en 3NF ?**
R. « Les tables relationnelles principales (`users`, catalogues) sont en 3NF. Les champs
JSON (`options`, `versements`) sont une *dénormalisation volontaire* pour le snapshot et la
performance de lecture. C'est un compromis classique : on dénormalise sciemment des données
satellites en lecture-jointe pour éviter des jointures et figer un état. »

**Q29. Pourquoi MySQL et pas PostgreSQL ou du NoSQL ?**
R. « MySQL/MariaDB est très répandu en local (XAMPP), ce qui facilitait dev et démo. Mon
modèle est fortement relationnel — utilisateurs, devis, affectations — donc le relationnel
s'imposait face au NoSQL. PostgreSQL aurait été tout aussi valable, voire supérieur sur le
JSON ; la migration serait simple grâce à SQLAlchemy. »

**Q30. Comment garantissez-vous l'intégrité des données ?**
R. « Par les contraintes de schéma : clé primaire, email *unique*, non-nullité des champs
obligatoires, ENUM pour le rôle, clés étrangères vers `users`. Et un choix de robustesse :
l'application ne détruit jamais les tables, l'amorçage (seed) est *idempotent* — relançable
sans doublon ni écrasement. »

**Q31. Qu'est-ce qu'un "seed idempotent" et pourquoi est-ce important ?**
R. « C'est un amorçage qui vérifie l'existence avant de créer : il ne réinsère pas un compte
admin ou une option déjà présents. Important parce que l'app peut redémarrer plusieurs fois
sans dupliquer ni écraser les données réelles. C'est pourquoi `/reset-db` est volontairement
désactivé : MySQL est la *source de vérité*, on ne la détruit jamais. »

**Q32. Que se passe-t-il si la base est indisponible au démarrage ?**
R. « L'application applique un principe *fail-fast* : elle refuse de démarrer si MySQL est
inatteignable, plutôt que de basculer silencieusement sur une base de secours (pas de
fallback SQLite). Cela garantit qu'on ne travaille jamais par erreur sur une fausse source
de données. »

**Q33. Comment gérez-vous les migrations de schéma ?**
R. « Actuellement, le schéma est créé via `create(checkfirst=True)` pour les tables
récentes et un dump SQL de référence (`chalet_mobile_dump.sql`). Pour un vrai cycle de vie
en production, j'intégrerais *Alembic* (l'outil de migration de SQLAlchemy) pour versionner
les évolutions de schéma — c'est une perspective. »

---

## 7. UML & conception

**Q34. Quels diagrammes UML avez-vous produits ?**
R. « Les indispensables : cas d'utilisation (4 acteurs en héritage), diagramme de classes
(7 entités + associations), et le modèle relationnel. Recommandés : des diagrammes de
séquence pour les scénarios critiques (soumission/traitement d'un devis ; authentification
JWT + contrôle de rôle), un diagramme d'activité pour le pipeline commercial, et un
diagramme de déploiement (Navigateur ↔ Flask ↔ MySQL ↔ Groq). »

**Q35. Pourquoi l'héritage d'acteurs dans votre diagramme de cas d'utilisation ?**
R. « Parce que mes droits sont *cumulatifs* : le client fait tout ce que fait le visiteur,
plus le suivi ; l'agent tout ce que fait le client, plus la gestion ; l'admin tout ce que
fait l'agent, plus l'administration. L'héritage d'acteurs traduit fidèlement ce modèle de
droits en pyramide. »

**Q36. Quelle est la classe centrale de votre diagramme de classes et pourquoi ?**
R. « `QuoteRequest`. Elle porte tout le cycle de vie d'une affaire : la demande, le statut
du pipeline, les infos de visite, le suivi de construction (%), la facture et les
versements. C'est l'entité pivot autour de laquelle gravite toute la logique métier. »

**Q37. Décrivez le diagramme de séquence d'une soumission de devis.**
R. « Visiteur → page `simulate-quote.html` (calcul du total) → `quoteService.submit()` →
`api.js` (POST `/api/quotes/submit`) → route Flask → modèle `QuoteRequest` → INSERT MySQL,
avec `status = Nouveau`. Puis côté agent : GET de la liste → consultation → PUT status →
PUT construction → PUT facture → POST versement, chaque étape traversant les mêmes
couches. »

---

## 8. Sécurité (zone la plus scrutée)

**Q38. Comment fonctionne votre authentification ?**
R. « À la connexion, le serveur vérifie l'email et le mot de passe (haché scrypt), puis
émet un *jeton JWT signé* contenant le rôle, l'email et le nom, valable 7 jours. Le
frontend le stocke et `api.js` l'attache en en-tête `Authorization: Bearer …` à chaque
requête. Le serveur vérifie la signature et lit le rôle à chaque appel protégé. »

**Q39. Qu'est-ce qu'un JWT exactement et pourquoi est-il sûr ?**
R. « Un JSON Web Token est composé d'un en-tête, d'une charge utile (les *claims*, dont le
rôle) et d'une *signature* calculée avec une clé secrète serveur. Le client ne peut pas
modifier le rôle : tout changement invalide la signature, que le serveur recalcule. Le
contenu est lisible mais *infalsifiable* sans la clé. »

**Q40. Vous mentionnez un risque IDOR. Expliquez-le et dites comment le corriger.**
R. « IDOR = *Insecure Direct Object Reference*. Certains endpoints de devis — mise à jour,
demande de visite, message client — ne sont pas authentifiés et identifient le devis par
son numéro. Quelqu'un qui devine un numéro pourrait agir dessus. C'était un compromis
assumé pour permettre au client d'agir via son email sans compte. Correction : lier chaque
devis au compte client authentifié, exiger le JWT sur ces endpoints, et vérifier côté
serveur que le devis appartient bien à l'utilisateur connecté. C'est ma priorité n°1. »

**Q41. Le JWT n'expire pas strictement côté serveur. N'est-ce pas dangereux ?**
R. « Vous avez raison. Le jeton émis dure 7 jours mais la config ne force pas d'expiration
stricte. En production : expiration courte sur le jeton d'accès, mécanisme de *refresh
token*, et liste de révocation pour invalider un jeton compromis. Risque contenu pour une
démo locale, mais point de durcissement identifié. »

**Q42. Pourquoi le contrôle de rôle côté serveur suffit-il, alors que vous avez aussi des contrôles côté client ?**
R. « Parce que les contrôles côté client sont *contournables* : on peut modifier le JS du
navigateur. Ils ne servent qu'à l'ergonomie (masquer des liens, rediriger). La vraie
barrière est le décorateur `@role_required` côté serveur, qui lit le rôle dans le JWT signé
et renvoie 403 si non autorisé. Mon principe : *ne jamais faire confiance au client*. »

**Q43. Comment sont stockés les mots de passe ?**
R. « Jamais en clair. J'utilise Werkzeug avec l'algorithme *scrypt*, une fonction de
dérivation de clé lente et coûteuse en mémoire, ce qui rend la force brute et les tables
précalculées (rainbow tables) très difficiles. Chaque mot de passe a son propre *sel*. »

**Q44. Quelle est la différence entre hachage et chiffrement ? Pourquoi hacher et pas chiffrer ?**
R. « Le chiffrement est *réversible* avec une clé ; le hachage est *à sens unique*. Pour un
mot de passe, on ne veut jamais pouvoir le retrouver, même en cas de fuite de la base : on
stocke donc une empreinte. À la connexion, on hache la saisie et on compare les empreintes.
Scrypt ajoute la lenteur volontaire pour ralentir les attaques. »

**Q45. Votre réinitialisation de mot de passe permet de changer celui de n'importe qui connaissant l'email. Confirmez-vous ?**
R. « Oui, et c'est une limite identifiée. L'endpoint réinitialise directement sans vérifier
la propriété de l'email. Correction standard : envoyer un *jeton de réinitialisation à usage
unique et à durée limitée* par email, et n'autoriser le changement qu'avec ce jeton. »

**Q46. Le CORS est ouvert à toutes les origines. Pourquoi ?**
R. « Configuration de développement, pour éviter les blocages en test. En production : liste
blanche d'origines restreinte au domaine. À noter : grâce à l'origine unique (Flask sert
aussi le frontend), l'app n'a en réalité pas besoin d'un CORS permissif en exploitation. »

**Q47. Êtes-vous protégé contre l'injection SQL ?**
R. « Oui, structurellement : je passe par SQLAlchemy, qui utilise des *requêtes
paramétrées*. Je ne construis jamais de SQL par concaténation de chaînes utilisateur. C'est
l'un des avantages sécurité de l'ORM. »

**Q48. Êtes-vous protégé contre les attaques XSS et CSRF ?**
R. « XSS : le risque vient de l'injection de contenu utilisateur dans le DOM ; je dois
veiller à échapper/assainir les contenus affichés. CSRF : le risque est réduit car
j'authentifie par *jeton dans un en-tête* (Bearer), pas par cookie de session
automatiquement envoyé — un site tiers ne peut pas forger une requête authentifiée. Un
durcissement complet (CSP, sanitization systématique) fait partie des perspectives. »

**Q49. Que se passe-t-il si quelqu'un vole le JWT d'un utilisateur ?**
R. « Il pourrait usurper la session jusqu'à expiration du jeton — d'où l'importance d'une
expiration courte et d'un refresh token, qui limitent la fenêtre. En production j'ajouterais
HTTPS obligatoire (le jeton ne transite jamais en clair) et une liste de révocation. »

**Q50. Les secrets (clés) sont-ils en dur dans le code ?**
R. « Il y a des valeurs de *repli* par défaut dans la config pour faciliter la démo, mais
les vraies valeurs sont censées venir du fichier `.env` (via python-dotenv) et la clé Groq
y est confinée côté serveur. En production, tous les secrets viendraient exclusivement de
variables d'environnement, jamais du dépôt de code. »

---

## 9. RBAC & rôles

**Q51. Qu'est-ce que le RBAC et comment l'avez-vous implémenté ?**
R. « RBAC = *Role-Based Access Control*. Quatre rôles (visiteur, client, agent, admin) en
droits cumulatifs. Implémentation en deux endroits : côté serveur (faisant autorité) un
décorateur `@role_required(*roles)` qui lit le rôle dans le JWT et renvoie 403 si interdit ;
côté frontend, des gardes de route et un masquage de liens via des attributs `data-role`,
uniquement pour l'ergonomie. »

**Q52. Pourquoi un agent doit-il être approuvé par un admin ?**
R. « C'est une mesure de sécurité *métier*. Le back-office donne accès à toutes les
affaires, les factures, les clients. On ne peut pas laisser n'importe qui s'auto-inscrire
comme agent et y accéder. À l'inscription, un agent est créé avec le statut `pending` et ne
peut pas se connecter (login renvoie 403, « compte en attente d'approbation ») tant qu'un
admin ne l'a pas approuvé. Le client, lui, est approuvé automatiquement. »

**Q53. Un client peut-il voir les données d'un autre client ?**
R. « Pas via l'interface officielle : les endpoints de listing et de gestion sont protégés
par `@role_required` (agent/admin) et renvoient 403 à un client. La seule réserve est la
faiblesse IDOR sur les endpoints de devis ouverts, que j'ai documentée et que je
corrigerais en liant le devis au compte. »

**Q54. Comment empêchez-vous un client de s'envoyer des messages à un autre client ?**
R. « C'est vérifié côté serveur : un client ne peut messager que des membres du staff
(`receiver.role in (admin, agent)`), et sa liste de contacts ne montre que le personnel
approuvé. La règle est appliquée au backend, pas seulement masquée à l'écran. »

**Q55. Le rôle est-il dans la base ou seulement dans le JWT ?**
R. « Les deux, et c'est cohérent : la *vérité* est en base (`users.role`, type ENUM), et le
rôle est *copié* dans le JWT à la connexion pour éviter de relire la base à chaque requête.
Comme le jeton est signé, ce rôle embarqué est fiable le temps de sa validité. »

---

## 10. Intelligence artificielle (chatbot)

**Q56. Comment fonctionne votre chatbot et pourquoi passer par un proxy serveur ?**
R. « "Nour" est un proxy côté serveur vers l'API Groq (modèle Llama 3.3). Deux raisons au
proxy. Sécurité : la clé d'API reste sur le serveur, jamais exposée au navigateur où elle
pourrait être volée. Contrôle : je construis le *prompt système* côté serveur à partir du
catalogue réel en base, donc l'IA répond uniquement sur nos modèles et prix réels. Si le
service est indisponible, l'app bascule proprement sur des réponses locales. »

**Q57. Comment évitez-vous les hallucinations de l'IA ?**
R. « Par *ancrage contextuel* (grounding) : j'injecte le catalogue réel dans le prompt
système et je donne la consigne explicite de ne jamais inventer de prix ni de modèle, et de
renvoyer vers un agent en cas de doute. La réponse est ainsi contrainte par des données
vérifiées. »

**Q58. Est-ce de l'IA "intégrée" ou juste un appel à une API externe ? Où est votre apport ?**
R. « C'est une *intégration* maîtrisée, pas un simple appel. Mon apport est triple : le
proxy sécurisé qui protège la clé ; la génération dynamique du prompt système à partir de la
base, qui transforme un modèle générique en assistant spécialisé anti-hallucination ; et le
*fallback* gracieux. Je n'ai pas entraîné de modèle — ce n'était pas l'objet — mais j'ai
conçu toute l'orchestration autour. »

**Q59. Que se passe-t-il si Groq tombe en panne ou si la clé est invalide ?**
R. « L'endpoint renvoie quand même un code 200 avec une réponse de repli, et le frontend
affiche des réponses locales préenregistrées. L'utilisateur n'est jamais bloqué par une
panne de l'IA — c'est de la dégradation gracieuse. »

**Q60. Pourriez-vous remplacer Groq par un autre fournisseur facilement ?**
R. « Oui, en une seule couche : seul l'appel côté serveur dans `chat_routes.py` change. Le
frontend, qui parle à mon endpoint `/api/chat`, n'est pas impacté. C'est tout l'intérêt du
proxy : il découple le frontend du fournisseur d'IA. »

---

## 11. Simulateur de devis

**Q61. Comment le prix est-il calculé dans le simulateur ?**
R. « Soit on part d'un *modèle* du catalogue avec son prix de base, soit d'un chalet *fixe*
sur-mesure dont le prix dépend de la surface. On y ajoute des options catégorisées
(fenêtres, portes, sécurité, sanitaire, électroménager, finitions), chacune avec son prix
en DA. Le total est recalculé en temps réel dans le navigateur à chaque sélection. »

**Q62. Le calcul du prix se fait côté client. N'est-ce pas un risque de manipulation ?**
R. « Le calcul *affiché* est côté client pour la réactivité. Pour la fiabilité, l'idéal —
et c'est une amélioration — est de *recalculer/valider le total côté serveur* à la
soumission, à partir des prix en base, pour qu'un utilisateur ne puisse pas forger un prix
truqué. Aujourd'hui le devis fige les options choisies en JSON, ce qui donne la traçabilité,
mais la validation serveur du total est un durcissement pertinent. »

**Q63. Pourquoi figer les options en JSON dans le devis ?**
R. « Pour la traçabilité : c'est un *snapshot*. Le devis conserve le nom et le prix des
options au moment de la commande, même si l'admin modifie ou supprime ces options dans le
catalogue plus tard. Le client et l'agent voient toujours ce qui a réellement été commandé
et facturé. »

**Q64. Un visiteur peut soumettre un devis sans compte. Pourquoi ce choix ?**
R. « Pour réduire la friction commerciale : exiger un compte avant le premier devis ferait
fuir des prospects. Le devis crée une opportunité (`status = Nouveau`) que l'agent traite
ensuite. Le revers est la faiblesse IDOR sur les actions ultérieures par email, que je
corrigerais en proposant la création de compte au moment du suivi. »

---

## 12. CRM & logique métier

**Q65. Décrivez le cycle de vie complet d'une affaire dans votre CRM.**
R. « Devis créé (*Nouveau*) → l'agent *Contacte* → le client *demande une visite*, l'agent
la *confirme* (*Visite programmée*) → *En construction* avec suivi du pourcentage, dates
prévues et réelles → facture finale émise → *versements* successifs enregistrés → quand le
total est couvert, bascule automatique en *Payé* → *Livré* / *Fermé*. Tout est porté par
l'entité `quote_requests`. »

**Q66. Comment gérez-vous le calcul du solde et le passage en statut "Payé" ?**
R. « À chaque versement, le serveur additionne les montants versés (`montant_verse`) et les
compare au montant de la facture finale. Quand le total est atteint, `paiement_complet`
passe à vrai et le statut bascule en *Payé*. Le solde restant est donc calculé
automatiquement, pas saisi à la main, ce qui évite les erreurs. »

**Q67. Que se passe-t-il en cas de versement en trop ou de montant négatif ?**
R. « Le cas nominal est couvert. Pour la robustesse, j'ajouterais des validations serveur
explicites : refuser un montant négatif, et signaler/plafonner un dépassement du solde. Ce
sont des règles de gestion à durcir — point d'amélioration honnête. »

**Q68. Le statut "Annulé" : est-il bien géré ?**
R. « C'est une incohérence mineure que j'ai identifiée : l'interface de annulation côté
client utilise « Annulé », mais ce statut n'est pas dans la liste blanche des statuts
autorisés côté serveur. La correction est simple : l'ajouter à la liste blanche backend pour
aligner front et back. »

**Q69. Comment un admin supervise-t-il l'activité commerciale ?**
R. « Via le tableau de bord (`/dashboard-stats`) : totaux, *chiffre d'affaires* (total et
sur affaires fermées), répartition du pipeline par statut, agents en attente d'approbation,
messages de contact non lus. Il peut aussi *affecter* un devis à un agent précis. »

**Q70. Comment les messages du client sont-ils rattachés à son devis ?**
R. « Actuellement, le message client est ajouté dans le champ `agent_note` du devis
identifié par l'email du client, plutôt que dans une table dédiée. C'est un raccourci
fonctionnel que je reconnais ; une table de messages liée au devis serait plus propre et
permettrait un vrai fil de discussion — c'est une amélioration. »

---

## 13. Frontend & UX

**Q71. Comment gérez-vous la session utilisateur côté navigateur ?**
R. « Le JWT est stocké (clé `cm_token`) en localStorage/sessionStorage. La session est
synchronisée entre les onglets via `BroadcastChannel` : se connecter ou se déconnecter dans
un onglet se répercute partout. `api.js` lit ce jeton et l'attache à chaque requête. »

**Q72. Comment évitez-vous de répéter la navbar et le footer sur chaque page ?**
R. « Par un *loader de partiels HTML* (`include.js`) : les fragments communs (navbar,
footer) sont chargés et injectés dynamiquement, et la navbar s'adapte au rôle via les
attributs `data-role`. J'évite ainsi la duplication sans moteur de templates. »

**Q73. Comment gérez-vous l'état partagé côté frontend sans framework ?**
R. « Avec un petit *store* en mémoire (`AppState`) : un objet centralisé qui détient l'état
applicatif léger. C'est une version minimaliste du pattern de store qu'on trouve dans Redux,
recréée à la main. »

**Q74. Votre application est-elle responsive / accessible sur mobile ?**
R. « L'interface est en HTML/CSS responsive. Une vraie *app mobile native* est une
perspective — facilitée par le fait que toute la logique passe par une API REST, déjà
consommable par une application mobile sans rien changer au backend. »

---

## 14. Tests, qualité, déploiement

**Q75. Avez-vous mis en place des tests automatisés ?**
R. « Pas de suite automatisée complète — limite assumée et perspective. J'ai fait des tests
manuels et fonctionnels de bout en bout tout au long du développement. La prochaine étape :
des tests unitaires sur les modèles et d'intégration sur les routes avec *pytest*, intégrés
dans une CI/CD. »

**Q76. Comment garantissez-vous la qualité de votre code sans tests automatisés ?**
R. « Par l'architecture : la séparation en couches limite la propagation des bugs, le point
d'accès réseau unique homogénéise la gestion d'erreurs, et l'organisation feature-based rend
chaque module isolé et compréhensible. J'ai aussi mené un *auto-audit* de sécurité
documenté. Mais je reconnais que des tests automatisés sont indispensables pour
industrialiser. »

**Q77. Comment déployez-vous l'application ?**
R. « En développement, le script `LANCER.bat` installe les dépendances et lance le serveur.
Pour la production, je conteneuriserais avec Docker — un conteneur Flask via Gunicorn, un
conteneur MySQL — derrière Nginx, avec les secrets injectés par variables d'environnement,
et HTTPS. »

**Q78. Votre application supporte-t-elle la montée en charge (scalabilité) ?**
R. « L'architecture s'y prête : l'API REST est *stateless* grâce au JWT (pas de session
serveur), donc on peut répliquer le serveur Flask derrière un répartiteur de charge. Le
goulot serait la base ; on y ajouterait des réplicas en lecture et du cache. Pour le PFE,
ce n'était pas dimensionné pour la haute charge, mais le socle le permet. »

**Q79. Y a-t-il de la journalisation (logs) et de la supervision ?**
R. « Il y a une journalisation serveur basique (`server.log`). En production, j'ajouterais
des logs structurés, une rotation, et un outil de supervision (métriques, alertes). C'est
une perspective d'industrialisation. »

---

## 15. Gestion de projet & contribution personnelle

**Q80. Quelle a été la plus grande difficulté technique ?**
R. « Modéliser le cycle de vie complet d'une affaire dans une entité cohérente : faire
coexister devis, visite, construction, facturation et versements, avec des calculs
automatiques (solde, passage en *Payé*), tout en gardant un code lisible. C'est là que
l'architecture en couches a été décisive. »

**Q81. Qu'avez-vous appris de ce projet ?**
R. « À concevoir une architecture cohérente de bout en bout, à appliquer concrètement la
sécurité (JWT, RBAC, hachage), à intégrer un service d'IA de façon maîtrisée, et surtout à
porter un *regard critique* sur mon propre travail via un auto-audit. J'ai compris que
reconnaître et documenter ses limites fait partie du métier d'ingénieur. »

**Q82. Quelle est votre contribution personnelle exacte ? Qu'avez-vous réutilisé ?**
R. « J'ai conçu l'architecture, le modèle de données, l'API, le RBAC et l'orchestration de
l'IA. Je me suis appuyé sur des briques standard et éprouvées — Flask, SQLAlchemy,
Flask-JWT-Extended, l'API Groq — ce qui est une bonne pratique d'ingénierie (ne pas
réinventer la roue), mais l'assemblage, la conception en couches et la logique métier sont
mon travail. »

**Q83. Si c'était à refaire, que changeriez-vous ?**
R. « Je sécuriserais dès le départ tous les endpoints de devis (pas de compromis IDOR), je
mettrais en place les tests automatisés en parallèle du développement plutôt qu'à la fin, et
je validerais le calcul des prix côté serveur. Ce sont les trois choses qui rapprocheraient
le plus le projet d'un standard de production. »

**Q84. Si vous aviez plus de temps, quelle serait votre priorité ?**
R. « Le durcissement de la sécurité — authentifier tous les endpoints de devis et sécuriser
la réinitialisation de mot de passe — puis le paiement en ligne et les tests automatisés.
Ces trois chantiers feraient passer le projet d'un prototype académique solide à une
application industrialisable. »

---

## 16. Questions pièges & déstabilisantes

**Q85. « Finalement, votre projet n'est qu'un CRUD avec une jolie interface, non ? »**
R. « Je comprends la remarque, mais ce serait réducteur. Au-delà du CRUD, il y a un *modèle
de cycle de vie métier* avec des transitions de statut et des calculs automatiques (solde,
passage en Payé), un *contrôle d'accès à 4 rôles* avec workflow d'approbation, une *sécurité
par jeton signé*, et une *intégration d'IA ancrée*. La valeur est dans l'orchestration de
ces mécanismes, pas dans les opérations de base. »

**Q86. « Pourquoi devrais-je vous faire confiance sur la sécurité alors que votre app a une faille IDOR ? »**
R. « Justement parce que je l'ai *trouvée moi-même* et documentée dans un auto-audit, avec
le plan de correction. Un développeur qui ignore ses failles est plus dangereux que celui
qui les connaît et les priorise. Le compromis était assumé pour la démo (action client par
email), et je sais exactement comment le corriger : JWT + vérification de propriété. »

**Q87. « Votre IA, c'est juste un appel à ChatGPT déguisé. Où est l'ingénierie ? »**
R. « L'ingénierie n'est pas dans le modèle, qui est externe, mais dans son *encadrement* :
le proxy qui protège la clé, le prompt système généré dynamiquement depuis la base qui
empêche les hallucinations, et le fallback gracieux. Transformer un modèle généraliste en
assistant commercial fiable et sécurisé, c'est précisément le travail d'intégration. »

**Q88. « Pourquoi n'avez-vous pas utilisé un framework moderne ? Votre stack semble datée. »**
R. « Flask, SQLAlchemy et JWT ne sont pas datés : ce sont des standards matures et largement
utilisés en production. Le vanilla JS est un choix *pédagogique* assumé pour démontrer la
maîtrise des fondamentaux. Un framework front se justifierait pour une UI très riche, et
c'est une perspective claire — mais ajouter de la complexité sans besoin serait de la
sur-ingénierie. »

**Q89. « Que se passe-t-il concrètement si je modifie mon rôle "client" en "admin" dans le navigateur ? »**
R. « Rien d'exploitable. Le rôle affiché côté client ne sert qu'à l'affichage. Dès que vous
appelez un endpoint protégé, le serveur lit le rôle *dans le JWT signé*, pas dans votre
navigateur. Comme vous ne pouvez pas re-signer le jeton sans la clé secrète serveur, votre
faux rôle est ignoré et vous recevez un 403. »

**Q90. « Votre projet est-il réellement utilisable en production demain ? »**
R. « Non, et je l'assume : c'est un prototype académique abouti, pas un produit durci. Il
manque l'authentification de tous les endpoints, la sécurisation du reset de mot de passe,
HTTPS, des tests automatisés et un paiement réel. Mais le *socle architectural* est sain et
prêt à recevoir ces durcissements — j'ai d'ailleurs cartographié précisément le chemin vers
la production dans mes perspectives. »

**Q91. « Vous parlez de "source de vérité". Et si deux agents modifient le même devis en même temps ? »**
R. « Bonne question : c'est un problème de concurrence. Aujourd'hui, la dernière écriture
gagne. Pour bien faire, j'ajouterais un *verrouillage optimiste* — un champ de version ou le
champ `updated_at` vérifié avant écriture — pour détecter et refuser une modification basée
sur une version périmée. C'est un durcissement transactionnel pertinent. »

**Q92. « Combien d'utilisateurs simultanés votre application supporte-t-elle ? »**
R. « Je ne l'ai pas testée en charge — ce n'était pas l'objectif du PFE. Mais l'API étant
*stateless* grâce au JWT, la montée en charge horizontale est possible : plusieurs instances
Flask derrière un répartiteur, et de la mise à l'échelle base (réplicas lecture, cache).
L'architecture ne bloque pas la scalabilité. »

**Q93. « Si je débranche internet, votre application fonctionne-t-elle ? »**
R. « Le cœur oui : Flask et MySQL sont locaux, donc le catalogue, le simulateur, le CRM et
l'authentification fonctionnent hors-ligne. Seul l'assistant IA, qui appelle l'API Groq
externe, nécessite internet — et même là, le fallback local prend le relais. La dépendance
externe est isolée à une seule fonctionnalité non critique. »

**Q94. « Quelle est la limite de votre modèle de données que vous corrigeriez en premier ? »**
R. « Le rattachement des messages client via le champ `agent_note` plutôt qu'une table
dédiée, et le stockage JSON des versements si je devais faire de l'analyse financière fine.
Je créerais une table `messages` liée au devis et une table `versements` normalisée, tout en
gardant le snapshot JSON des options pour la traçabilité. »

**Q95. « Pourquoi le jury devrait-il valider ce travail ? »**
R. « Parce qu'il démontre, sur un cas métier réel et complet, la maîtrise de l'ensemble de
la chaîne du génie logiciel : conception en couches, modélisation, API REST, sécurité par
jeton et RBAC, persistance par ORM, intégration d'IA, *et* un recul critique matérialisé par
un auto-audit. C'est un projet cohérent, fonctionnel de bout en bout, et honnête sur ses
limites comme sur ses perspectives. »

---

## ANNEXE — Où pointer dans le code si le jury demande « montrez-moi »

| Le jury demande… | Fichier à ouvrir |
|---|---|
| Le contrôle de rôle / RBAC | `backend/utils/decorators.py` (`@role_required`) |
| La connexion + génération du JWT | `backend/routes/auth_routes.py` (login) |
| L'entité centrale du CRM | `backend/models/quote_request.py` |
| L'approbation des agents | `backend/routes/auth_routes.py` (`/agents/{id}/approve`) |
| Le pipeline / statuts / versements | `backend/routes/quote_routes.py` |
| Le proxy IA + prompt depuis la base | `backend/routes/chat_routes.py` |
| Le point d'accès réseau unique | `www/shared/core/api.js` |
| La garde de route + navbar par rôle | `www/shared/core/auth.js` |
| Le simulateur de devis | `www/features/quote/simulate-quote.html` + `quoteService.js` |
| Le seed idempotent / fail-fast DB | `backend/app.py` + `backend/config.py` |

---

> **Conseil final :** pour chaque réponse, relie le *technique* à la *valeur métier*
> (ex. JSON des options → traçabilité du prix ; approbation agent → sécurité commerciale ;
> proxy IA → clé protégée + anti-hallucination). Un jury de génie logiciel valorise autant
> la lucidité que la performance : assume tes limites avec un plan de correction.
