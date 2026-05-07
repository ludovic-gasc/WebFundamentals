# **Examen Web Development – Prénom Nom**

Année académique 2025–2026 – prof. dr. ir. Ruben Verborgh  
*Examen blanc, première session – jeudi 7 mai 2026 à 10h*

## **Consignes**

* Ceci est ton **document d’examen personnel**.  
* Il est interdit d’en partager le contenu ou l’URL avec des tiers.  
* Une **connexion Internet stable** est requise pendant toute la durée de l’examen.  
* Une connexion par câble est fortement recommandée.  
* Si la connexion est malgré tout interrompue, contacte immédiatement  
  le professeur **par téléphone**.  
* Utilise **un seul appareil électronique** pour consulter la salle virtuelle, ce document et le Web.  
* Des écrans supplémentaires connectés à cet appareil sont autorisés, mais tous les autres appareils sont interdits.  
* Dans les salles d’examen virtuelles, une **webcam** doit toujours être activée,  
  et tu dois rester visible en permanence.  
* Demande l’autorisation du surveillant d’examen en cas de nécessité urgente de quitter la salle.  
* Pendant toute la durée de l’examen, seule la communication  
  avec le **professeur responsable et le surveillant d’examen** est autorisée.  
* Le surveillant d’examen n’est joignable que via la fonction de chat personnel.  
* Le surveillant peut, à son tour, contacter le professeur.  
* **La communication avec d’autres personnes est interdite**, par quelque canal que ce soit.  
* L’enregistrement de tout ou partie de cet examen est interdit, quel qu’en soit le moyen.  
* À l’exception des activités de communication, **l’usage du Web** est autorisé,  
  y compris les supports de cours de l’unité d’enseignement et les notes personnelles (même hors ligne).  
* Cette autorisation vaut aussi pour l’usage d’outils comme curl et l’IA générative.

## **Déroulement**

1. ## Ouvre ton **document d’examen individuel** que tu as reçu par e-mail.

2. ## Connecte-toi **10 minutes à l’avance** dans la salle d’examen virtuelle reçue par e-mail.

* Active ta caméra, mais coupe ton microphone.

3. ## **Ferme ton application de messagerie** et tous les autres logiciels de communication.

4. ## Le professeur annonce le **début** de l’examen.

5. ## Le professeur vérifie ton identité à l’aide de ta **carte d’étudiant**.

6. ## Tu reçois un **accès en lecture et en écriture** à ton document d’examen individuel.

7. ## Le professeur **passe en revue** les consignes, le déroulement et les questions d’examen.

8. ## Tu disposes d’un maximum de **2 heures** pour compléter ton document.

9. ## Lorsque tu as **terminé**, préviens le surveillant d’examen via un message de chat personnel.

10. Lorsque le professeur est disponible, tu es invité dans une salle individuelle  
    dans laquelle l’examen est revu **oralement**.  
    1. Le professeur peut te demander de donner des explications orales.  
    2. Le professeur peut éventuellement poser quelques petites questions complémentaires.  
    3. Après cela, le document d’examen est rendu **inaccessible**.  

11. Après la **fin** de la partie orale, tu quittes la salle individuelle et l’examen se termine.

# **Question 1**

**L’interface sur https://www.nmbs.be/ suit-elle le style architectural REST ?**

**Discute en détail.**  
**Étudie en particulier le parcours permettant de rechercher un trajet en train et de demander un billet pour celui-ci.**  
**Comment l’état applicatif est-il piloté ?**

# **Espace de réponse 1**

# **Question 2**

**Comment un serveur proxy doit-il réagir à une requête HTTP contenant l’en-tête suivant ?**

Accept: application/ld+json;q=1,application/n-quads;q=0.9555

# **Espace de réponse 2**

# **Question 3**

**Quelqu’un a essayé de configurer des redirections de HTTP vers HTTPS**  
**pour le site web du domaine pommelienthijs.verborgh.org.**

**Pourquoi cela fonctionne-t-il (ou non) ?**  
**Le bon code de statut (3xx) est-il utilisé ?**

# **Espace de réponse 3**

# **Question 4**

**Le 1er mai 2023, le Ministre-Président flamand de l’époque a publié ce tweet :**

*Image intégrée dans le document source.*

**Discute de l’utilisation de la technologie pour diffuser ce message dans le contexte du Web.**  
**Relie à cette discussion au moins 3 des termes suivants (lorsqu’ils sont pertinents) :**

* **Linked Data**  
* **décentralisé / décentralisation**  
* **universalité**  
* **neutralité du Net**  
* **REST**  
* **URL**  
* **innovation sans permission**  
* **hypermedia**

# **Espace de réponse 4**

# **Question 5**

**Le Web contient-il davantage de ressources, de représentations, de contrôles hypermédia, d’URL, de DOM ou d’adresses IP ?**  
**Classe-les en top trois.**

**Les représentations peuvent-elles avoir des URL ?**

# **Espace de réponse 5**

## **Analyse du document**

### **Nature du document**

Le document est un **examen de Web Development** en néerlandais, structuré en deux parties :

* une partie **organisationnelle** avec les consignes et le déroulement ;
* une partie **contenu** avec **5 questions ouvertes** demandant des réponses argumentées.

Le niveau attendu est clairement **conceptuel et analytique**, pas seulement descriptif. Les formulations comme **“Bespreek in detail”** et les références explicites à des notions du cours montrent qu’il faut mobiliser les concepts théoriques vus dans les chapitres du cours local.

### **Thèmes évalués**

Les 5 questions couvrent plusieurs axes centraux du cours :

* **REST et état applicatif** ;
* **négociation de contenu HTTP** ;
* **redirections HTTP/HTTPS et codes de statut 3xx** ;
* **Web comme système sociotechnique** ;
* **modèle conceptuel du Web** : ressources, représentations, URL, hypermédia, DOM, IP.

### **Analyse question par question**

#### **Question 1 — REST et interface de [nmbs.be](https://www.nmbs.be/)**

Cette question évalue la compréhension de [`REST`](https://en.wikipedia.org/wiki/REST), de l’**état applicatif** et du rôle de l’**hypermedia**.

Points à traiter :

* distinguer **interface Web visible** et **style architectural REST** ;
* analyser le flow de recherche d’un trajet puis de demande/achat d’un billet ;
* déterminer si les transitions d’état sont pilotées :
  * par des **liens et formulaires présents dans les représentations** ;
  * ou par une logique client préprogrammée en JavaScript.
* expliquer la différence entre :
  * **application state** ;
  * **resource state**.

Le point central probable est : **dans quelle mesure l’application est guidée par l’hypermedia** plutôt que par une logique procédurale codée côté client.

#### **Question 2 — Header [`Accept`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Accept) et proxy**

Cette question porte sur la **négociation de contenu HTTP**.

Le header indique une préférence :

* [`application/ld+json`](https://www.w3.org/TR/json-ld11/) avec qualité `q=1`
* [`application/n-quads`](https://www.w3.org/TR/n-quads/) avec qualité `q=0.9555`

Le proxy doit en principe :

* respecter les préférences du client ;
* privilégier le type ayant le **plus haut facteur de qualité** ;
* transmettre ou sélectionner la représentation appropriée ;
* éventuellement renvoyer une erreur si aucune représentation acceptable n’est disponible.

La subtilité possible est le rôle exact du proxy :
* simple transfert ;
* proxy avec cache ;
* ou intermédiaire capable de sélection de représentation.

#### **Question 3 — Redirection de HTTP vers HTTPS**

Cette question teste la compréhension de :

* HTTP vs HTTPS ;
* établissement de connexion ;
* redirection ;
* portée réelle des codes 3xx.

Point conceptuel important :

* une redirection HTTP → HTTPS suppose qu’une connexion HTTP initiale ait bien pu être établie ;
* il faut donc distinguer :
  * **résolution DNS** ;
  * **connexion TCP** ;
  * **échange HTTP** ;
  * puis redirection éventuelle vers HTTPS.

La question “Pourquoi cela fonctionne (ou non) ?” suggère qu’il faut peut-être expliquer qu’on **ne peut pas corriger certains problèmes de sécurité uniquement via une redirection**, car l’accès initial en HTTP reste vulnérable.

Il faudra aussi discuter quel code 3xx est approprié :
* [`301`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/301),
* [`302`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/302),
* [`307`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/307),
* [`308`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/308).

#### **Question 4 — Diffusion d’un message politique via une plateforme sociale**

Cette question est plus **réflexive** et relie technologie et société.

Il faut discuter la diffusion du message dans le contexte du Web, en mobilisant au moins 3 notions parmi :

* Linked Data
* décentralisation
* universalité
* neutralité du Net
* REST
* URL
* innovation sans permission
* hypermedia

Il ne s’agit probablement pas d’une simple définition des termes, mais d’une **mise en relation** :
* rôle d’une plateforme centralisée ;
* dépendance à une infrastructure privée ;
* accessibilité du message ;
* partage via URL ;
* potentiel de réutilisation ;
* différence entre un Web ouvert et une plateforme fermée.

#### **Question 5 — Ressources, représentations, hypermedia controls, URL, DOM, IP**

Cette question teste la **modélisation conceptuelle du Web**.

Il faut classer ce qui existe en plus grand nombre. Cela demande de bien distinguer :

* **ressources** : entités identifiées conceptuellement ;
* **représentations** : encodages concrets d’une ressource ;
* **hypermedia controls** : liens, formulaires, contrôles d’action ;
* **URL** : identifiants ;
* **DOMs** : structures en mémoire dérivées de documents ;
* **adresses IP** : identifiants réseau.

La deuxième sous-question — “Les représentations peuvent-elles avoir des URL ?” — est très révélatrice :
* il faut distinguer l’URL d’une **ressource** de l’URL d’une **représentation spécifique** ;
* il peut exister des cas où une représentation est elle-même adressable, mais conceptuellement il faut rester précis sur ce que l’URL identifie.

### **Difficulté relative estimée**

Ordre probable de difficulté :

1. **Question 2** — la plus technique mais la plus ciblée.
2. **Question 3** — assez précise si les mécanismes HTTP/HTTPS sont bien compris.
3. **Question 5** — conceptuelle mais structurée.
4. **Question 1** — demande une analyse approfondie d’un site réel à travers REST.
5. **Question 4** — la plus ouverte, exige un raisonnement clair et bien relié aux concepts.

### **Stratégie recommandée pour répondre**

Pour bien répondre à cet examen, il faudra s’appuyer sur les sections du cours local liées à :

* [`architecture/index.html`](architecture/index.html)
* [`browsers/index.html`](browsers/index.html)
* [`decentralization/index.html`](decentralization/index.html)

et probablement aussi sur les autres chapitres liés à HTTP, Web architecture et hypermédia.

La bonne méthode sera :

1. identifier pour chaque question les **concepts exacts** ;
2. retrouver dans le cours local les passages pertinents ;
3. rédiger une réponse :
   * précise ;
   * conceptuellement correcte ;
   * argumentée ;
   * concise mais suffisamment détaillée.

### **Conclusion**

Le document est cohérent avec un examen de compréhension avancée du Web.  
Il ne cherche pas à vérifier une mémorisation superficielle, mais la capacité à :

* distinguer les niveaux d’abstraction ;
* relier architecture, protocoles et interfaces ;
* analyser des cas concrets à la lumière des principes fondamentaux du Web.