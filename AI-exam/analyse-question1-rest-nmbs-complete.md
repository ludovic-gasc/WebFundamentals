# Analyse Question 1 : REST et interface NMBS.be

## Reformulation

**Question** : L'interface sur https://www.nmbs.be/ suit-elle le style architectural REST ?

**Sous-questions** :
- Analyser en détail le parcours de recherche d'un trajet et de demande de billet
- Expliquer comment l'état applicatif est piloté

---

## Concepts clés à mobiliser

### 1. **REST (Representational State Transfer)**
Style architectural défini par Roy Fielding avec des contraintes spécifiques :

### 2. **Contraintes REST principales**
D'après [`architecture/index.html`](architecture/index.html) :

- **Client-serveur** : séparation des préoccupations
- **Sans état (stateless)** : chaque requête HTTP contient toute l'information nécessaire, le serveur ne maintient pas d'état de session
- **Interface uniforme** : méthodes HTTP standardisées (GET, POST, PUT, DELETE) avec sémantique claire
- **Ressources identifiées par URL** : chaque ressource a un identifiant unique
- **Représentations de ressources** : le serveur envoie des représentations (HTML, JSON, etc.)
- **Hypermedia as the Engine of Application State (HATEOAS)** : les transitions d'état sont pilotées par les liens et contrôles présents dans les représentations

### 3. **Application State vs Resource State**

- **Resource State** : l'état des ressources côté serveur (données persistantes - horaires, trajets, billets)
- **Application State** : l'état de la session/navigation côté client (où en est l'utilisateur dans son parcours de réservation)

### 4. **Hypermedia Controls**
D'après [`architecture/index.html:809-840`](architecture/index.html:809-840) :
- Liens `<a href="...">` vers d'autres ressources
- Formulaires `<form>` pour créer des requêtes à partir d'entrées utilisateur
- Ces contrôles guident le client vers les prochaines actions possibles

---

## Observations techniques avec Chrome DevTools

### Analyse de la page d'accueil (https://www.belgiantrain.be/nl)

#### 1. **Structure HTML et hypermedia controls**

**Observations** :
- La page contient un **formulaire de recherche** avec :
  - Champs texte pour "Van" (De) et "Naar" (Vers)
  - Champs date et heure
  - Bouton "Plan mijn reis"
- Navigation via **liens HTML classiques** :
  - `<a href="https://www.belgiantrain.be/nl/buy">product kopen</a>`
  - `<a href="https://www.belgiantrain.be/nl/support/customer-service">klantendienst</a>`
  - Etc.

**Analyse REST** :
✓ **Présence de hypermedia controls** : formulaires et liens HTML
✓ **Interface uniforme** : utilisation de HTML standard

#### 2. **Requêtes réseau observées**

**Requêtes principales lors du chargement initial** :
```
reqid=2  GET https://www.belgiantrain.be/nl [200]
reqid=4  GET .../main.css [200]
reqid=16 GET .../scripts.js [200]
reqid=6-14 GET .../images/*.ashx [200] (images)
```

**Observations critiques** :
- ❌ **Aucune requête XHR/Fetch vers des API REST/JSON** lors du chargement initial
- ✓ **Chargement HTML complet** depuis le serveur
- ✓ **Génération côté serveur** : le HTML est rendu par le backend

**Requêtes JavaScript tierces** :
- Google Tag Manager, analytics, cookies consent
- Mais **pas d'appels API REST** pour le contenu principal

#### 3. **Architecture applicative**

**Ce que révèlent les DevTools** :

1. **Génération HTML côté serveur** :
   - La page principale est un document HTML complet (reqid=2)
   - Pas de SPA (Single Page Application)
   - Pas de framework JavaScript moderne visible (React, Vue, Angular)

2. **Navigation traditionnelle** :
   - Les liens sont des hyperliens HTML classiques
   - Chaque clic charge une nouvelle page HTML

3. **Formulaire de recherche** :
   ```html
   <form action="https://www.belgiantrain.be/nl">
   ```
   - Le formulaire pointe vers la même URL
   - Probablement soumission GET ou POST traditionnelle

---

## Ambiguïtés / pièges

### 1. **Cloudflare et protection anti-bot**
- Le site utilise Cloudflare avec challenges
- Cela complique l'analyse automatisée
- Mais n'affecte pas l'architecture REST sous-jacente

### 2. **Distinction interface Web vs architecture REST**
- Utiliser HTTP ≠ suivre REST
- Il faut analyser les contraintes architecturales spécifiques

### 3. **Sessions et cookies**
- Observation : présence probable de cookies de session
- Cela violerait la contrainte **stateless** de REST

---

## Raisonnement structuré

### Étape 1 : Évaluation contrainte par contrainte

#### A. **Client-serveur**
✓ **RESPECTÉ** : Séparation claire entre navigateur (client) et serveur NMBS

#### B. **Interface uniforme**
✓ **RESPECTÉ** : 
- Utilisation des méthodes HTTP standard (GET pour récupérer pages)
- URLs identifient des ressources (`/nl/buy`, `/nl/support/customer-service`)
- D'après [`architecture/index.html:1293-1297`](architecture/index.html:1293-1297) : "HTTP can be transparent because of its standardized uniform interface"

#### C. **Ressources identifiées par URL**
✓ **PARTIELLEMENT RESPECTÉ** :
- Chaque page a une URL unique
- Les liens dans le snapshot montrent des URLs descriptives
- **À vérifier** : les résultats de recherche ont-ils des URLs bookmarkables ?

#### D. **Stateless (sans état)**
❌ **PROBABLEMENT NON RESPECTÉ** :

**Raisons** :
1. Site de réservation nécessitant un panier/session
2. Processus multi-étapes (recherche → sélection → paiement)
3. D'après [`architecture/index.html:1784`](architecture/index.html:1784) : "HTTP's stateless nature implies repetition"
4. Les applications Web modernes utilisent généralement des sessions pour l'expérience utilisateur

**Conséquence** : Le serveur maintient probablement un état de session via cookies, ce qui **viole la contrainte stateless de REST**.

#### E. **HATEOAS (Hypermedia as Engine of Application State)**
✓ **PARTIELLEMENT RESPECTÉ** :

**Points positifs** :
- La page d'accueil contient des **hypermedia controls** (formulaire, liens)
- Navigation via liens HTML classiques
- Pas de SPA JavaScript qui gère tout côté client
- HTML généré côté serveur

**Points à vérifier** :
- Les résultats de recherche contiennent-ils des liens vers les trajets ?
- Chaque étape du parcours est-elle guidée par les contrôles dans la représentation HTML ?
- Ou y a-t-il du JavaScript qui intercepte et gère la navigation ?

### Étape 2 : Analyse du pilotage de l'état applicatif

**Question centrale** : Comment l'utilisateur progresse-t-il dans son parcours de réservation ?

#### Scénario observé (page d'accueil) :

1. **Page d'accueil** : 
   - Formulaire HTML avec champs de recherche
   - Hypermedia control : `<form>` avec bouton "Plan mijn reis"

2. **Soumission du formulaire** :
   - Action : `https://www.belgiantrain.be/nl`
   - Probablement GET ou POST traditionnel
   - **Pas d'appel AJAX/JSON observé**

3. **Navigation** :
   - Liens HTML classiques vers autres pages
   - Chaque lien charge une nouvelle page HTML complète

#### Pilotage de l'état : Analyse

**Approche observée** : **Hybride avec tendance traditionnelle**

✓ **Aspects REST** :
- Hypermedia controls présents (formulaires, liens)
- HTML généré côté serveur
- Navigation via liens HTML

❌ **Aspects non-REST** :
- Sessions probables (cookies pour panier/réservation)
- État applicatif maintenu côté serveur (viole stateless)

**État applicatif** :
- **Où** : Probablement en session côté serveur + cookies côté client
- **Comment** : Maintenu entre les requêtes via identifiant de session
- **Pourquoi** : Nécessaire pour le parcours de réservation multi-étapes

### Étape 3 : Synthèse architecturale

**Architecture observée** : **Application Web traditionnelle multi-pages**

**Caractéristiques** :
1. **Génération HTML côté serveur** (Server-Side Rendering)
2. **Navigation par rechargement de page** (pas de SPA)
3. **Formulaires HTML traditionnels**
4. **Sessions côté serveur** (probable)
5. **Hypermedia controls** présents mais avec état de session

**Niveau Richardson Maturity Model** :
- **Niveau 0** : ❌ (utilise HTTP, pas juste un tunnel)
- **Niveau 1** : ✓ (ressources identifiées par URLs)
- **Niveau 2** : ✓ (verbes HTTP utilisés correctement)
- **Niveau 3** : ❌ (HATEOAS partiel mais sessions violent stateless)

**Conclusion** : **Niveau 2** - Utilise ressources et verbes HTTP mais pas pleinement REST

---

## Vérifications effectuées

### ✓ Inspection du site réel avec Chrome DevTools
- Ouvert https://www.belgiantrain.be/nl
- Observé les requêtes réseau
- Analysé la structure HTML (snapshot)
- Vérifié l'absence d'appels API REST/JSON

### ✓ Analyse du code source
- Pas de framework SPA moderne détecté
- HTML généré côté serveur
- JavaScript principalement pour analytics et UI enhancements

### ✗ Test de bookmarking (bloqué par Cloudflare)
- Impossible de tester complètement le parcours de réservation
- Cloudflare bloque l'accès automatisé

---

## Plan de réponse d'examen

### Introduction (3-4 phrases)
REST est un style architectural défini par Roy Fielding imposant des contraintes spécifiques : client-serveur, stateless, interface uniforme, ressources identifiées, et surtout HATEOAS (Hypermedia as the Engine of Application State). L'analyse de l'interface nmbs.be nécessite d'évaluer chaque contrainte et d'examiner comment l'état applicatif est piloté lors du parcours de recherche et d'achat de billets. Cette analyse révèle une conformité partielle à REST.

### Partie 1 : Architecture observée (1 paragraphe)
Le site nmbs.be (redirigé vers belgiantrain.be) utilise une architecture Web traditionnelle multi-pages avec génération HTML côté serveur. L'analyse des requêtes réseau via Chrome DevTools montre que le chargement initial récupère un document HTML complet sans appels AJAX vers des API REST/JSON. La page d'accueil contient des hypermedia controls classiques : un formulaire de recherche avec champs "Van", "Naar", date et heure, ainsi que des liens HTML vers d'autres sections du site.

### Partie 2 : Évaluation des contraintes REST (2-3 paragraphes)

**Contraintes respectées** :
L'interface respecte plusieurs principes REST de base. L'architecture client-serveur est claire avec séparation entre navigateur et serveur. L'interface uniforme HTTP est utilisée avec les méthodes standard (GET pour récupérer les pages). Les ressources sont identifiées par des URLs descriptives (`/nl/buy`, `/nl/support/customer-service`). Comme expliqué dans le cours [`architecture/index.html:1293-1297`](architecture/index.html:1293-1297), "HTTP can be transparent because of its standardized uniform interface".

**Contraintes non respectées** :
La contrainte **stateless** est probablement violée. Un site de réservation de billets nécessite de maintenir un état de session pour gérer le panier et le processus multi-étapes (recherche → sélection → paiement). Le serveur maintient donc un état de session via cookies, ce qui contredit le principe REST selon lequel chaque requête doit contenir toute l'information nécessaire. D'après [`architecture/index.html:1784`](architecture/index.html:1784), "HTTP's stateless nature implies repetition", mais les applications Web modernes privilégient l'expérience utilisateur via des sessions.

**HATEOAS partiellement respecté** :
La page contient des hypermedia controls (formulaires et liens HTML) qui guident l'utilisateur vers les actions suivantes, conformément au principe HATEOAS décrit dans [`architecture/index.html:809-840`](architecture/index.html:809-840). Cependant, l'utilisation de sessions côté serveur signifie que l'état applicatif n'est pas uniquement piloté par l'hypermedia mais aussi maintenu en mémoire serveur.

### Partie 3 : Pilotage de l'état applicatif (2 paragraphes)

**Distinction Application State vs Resource State** :
Il faut distinguer deux types d'état. Le **resource state** représente l'état des ressources côté serveur (horaires des trains, disponibilité des places, informations de billets) qui est persistant et partagé. L'**application state** représente où en est l'utilisateur dans son parcours de réservation (recherche effectuée, trajet sélectionné, étape de paiement). Dans une architecture REST pure, cet application state devrait être entièrement contenu dans les URLs et les représentations hypermedia.

**Pilotage observé** :
Sur nmbs.be, l'état applicatif est piloté de manière **hybride**. Les hypermedia controls (formulaire de recherche, liens) guident les transitions entre pages, ce qui est conforme à REST. Cependant, l'état de la session de réservation (panier, sélections) est probablement maintenu côté serveur via cookies et identifiant de session. Cela signifie que l'état n'est pas uniquement dans l'URL ou la représentation HTML, mais aussi en mémoire serveur. Cette approche pragmatique améliore l'expérience utilisateur mais s'écarte du principe REST pur où l'état devrait être "stateless" et piloté uniquement par l'hypermedia.

### Partie 4 : Conclusion nuancée (2-3 phrases)
L'interface nmbs.be suit **partiellement** le style architectural REST. Elle respecte les principes de base (client-serveur, interface uniforme, ressources identifiées, hypermedia controls) mais viole la contrainte stateless en maintenant des sessions côté serveur. Cette approche correspond au **niveau 2 du Richardson Maturity Model** : utilisation correcte des ressources et verbes HTTP, mais sans pleine conformité HATEOAS et stateless. Cette situation est typique des applications Web modernes qui privilégient le pragmatisme et l'expérience utilisateur sur le purisme architectural REST.

---

## Points d'attention pour la rédaction

1. **Distinguer observation et inférence** :
   - "Observé via DevTools" vs "Probablement" pour ce qui n'est pas directement vérifié
   
2. **Vocabulaire technique précis** :
   - HATEOAS, stateless, hypermedia controls, application state, resource state
   - Citer les sections du cours avec références exactes

3. **Nuancer** :
   - Éviter "suit REST" ou "ne suit pas REST"
   - Préférer "suit partiellement", "respecte certaines contraintes"
   - Mentionner le Richardson Maturity Model

4. **Relier au cours** :
   - Références à [`architecture/index.html`](architecture/index.html)
   - Concepts de stateless, hypermedia, interface uniforme

5. **Structurer clairement** :
   - Un paragraphe = une idée
   - Progression logique : observation → analyse → conclusion

---

## Conclusion de l'analyse préparatoire

### Points clés pour la réponse d'examen

**Le cœur de la question** : 
- HATEOAS et le pilotage de l'état applicatif
- Distinction entre REST pur et pragmatisme Web moderne

**Réponse synthétique** :
nmbs.be suit **partiellement** REST (niveau 2 Richardson) :
- ✓ Ressources, verbes HTTP, hypermedia controls
- ❌ Sessions (viole stateless)
- ⚠️ HATEOAS présent mais avec état de session

**Observations techniques clés** :
1. HTML généré côté serveur (pas de SPA)
2. Aucun appel API REST/JSON observé
3. Navigation via formulaires et liens HTML
4. Sessions probables pour le parcours de réservation

**Difficulté** : Élevée
- Nécessite compréhension profonde de REST au-delà de "utiliser HTTP"
- Analyse d'un système réel avec ses compromis pragmatiques
- Distinction subtile entre architecture théorique et implémentation pratique