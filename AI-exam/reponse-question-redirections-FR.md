# Réponse : Redirections HTTP → HTTPS pour pommelienthijs.verborgh.org

## La configuration ne fonctionne pas correctement

La tentative de configuration des redirections HTTP vers HTTPS pour le domaine `pommelienthijs.verborgh.org` présente trois problèmes majeurs qui empêchent son bon fonctionnement.

## 1. Boucle de redirection infinie

L'analyse des requêtes réseau révèle une **boucle de redirection** :

1. Le navigateur demande `http://pommelienthijs.verborgh.org/`
2. Une redirection 307 pointe vers `https://pommelienthijs.verborgh.org/`
3. Le serveur HTTPS redirige à nouveau vers `http://pommelienthijs.verborgh.org/` (307)
4. Retour à l'étape 1 → boucle infinie

Cette boucle empêche complètement l'accès au site. Le serveur HTTPS devrait servir le contenu du site, pas rediriger vers HTTP.

## 2. Mauvais code de statut HTTP

Le serveur utilise le code **302 Found** pour la redirection finale, ce qui est inapproprié pour une redirection HTTP → HTTPS permanente.

**Code utilisé :** 302 Found (redirection temporaire)  
**Code attendu :** 301 Moved Permanently

### Justification

- Le code **301** indique une redirection **permanente**, ce qui est approprié pour une migration HTTP → HTTPS définitive
- Le code **302** indique une redirection **temporaire**, ce qui signale aux navigateurs et moteurs de recherche que le changement n'est pas permanent
- Conséquences du 302 :
  - Les navigateurs ne mettent pas la redirection en cache
  - Chaque visite nécessite une requête supplémentaire au serveur
  - Impact négatif sur les performances
  - Mauvais pour le référencement (SEO)

Une alternative moderne serait le code **308 Permanent Redirect**, qui préserve strictement la méthode HTTP (GET reste GET, POST reste POST).

## 3. Destination incorrecte

La redirection pointe vers `https://localhost:3000/` au lieu de `https://pommelienthijs.verborgh.org/`.

**Problème :** `localhost:3000` est une adresse de développement local qui :
- N'est accessible que depuis la machine du développeur
- Est inaccessible depuis Internet
- Indique une erreur de configuration où l'URL de développement n'a pas été remplacée par l'URL de production

## Conclusion

**La redirection ne fonctionne pas.** Pour corriger la configuration, il faudrait :

1. **Éliminer la boucle** : configurer le serveur HTTPS pour servir le site au lieu de rediriger vers HTTP
2. **Utiliser le bon code** : remplacer le 302 par un 301 Moved Permanently
3. **Corriger la destination** : rediriger vers `https://pommelienthijs.verborgh.org/` au lieu de `localhost:3000`

Une configuration correcte devrait ressembler à :
```
http://pommelienthijs.verborgh.org/
  → 301 Moved Permanently
  → Location: https://pommelienthijs.verborgh.org/
```

Idéalement, on ajouterait aussi l'en-tête `Strict-Transport-Security` (HSTS) pour forcer HTTPS lors des futures visites.