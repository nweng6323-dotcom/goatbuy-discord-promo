# GoatBuy Discord promotion

Publie le même embed GoatBuy sur un webhook Discord toutes les 3 heures, avec lancement manuel possible. Le projet utilise uniquement Python standard et GitHub Actions.

## Installation

1. Ajoutez ce projet à un dépôt GitHub. Le dépôt doit être **public** pour que Discord puisse charger les images depuis les URL `raw.githubusercontent.com`.
2. Dans **Settings → Secrets and variables → Actions**, créez le secret `DISCORD_WEBHOOK_URL` avec l’URL du webhook du salon Discord.
3. Dans **Actions**, activez les workflows si GitHub le demande. Le workflow `GoatBuy promotion` se lance à `37 */3 * * *` (UTC) et peut aussi être lancé avec **Run workflow**.

Le webhook est lu uniquement depuis l’environnement GitHub Actions. Le script ne l’affiche pas dans les logs. Les images du dépôt sont utilisées comme avatar (`assets/avatar.png`) et bannière (`assets/banner.webp`). Discord récupère ces images via les URL brutes du dépôt.

## Vérification locale

Avec Python 3, lancez `python send_promo.py --dry-run`. Cette commande affiche le JSON exact sans contacter Discord. Pour générer les URL d’images localement, définissez `GITHUB_REPOSITORY` (par exemple `proprietaire/mon-depot`) et `GITHUB_REF_NAME` (par exemple `main`), ou `ASSET_BASE_URL` pour un hébergement public alternatif.

Pour publier manuellement depuis votre machine, définissez `DISCORD_WEBHOOK_URL` dans l’environnement puis lancez `python send_promo.py`. Une réponse Discord 2xx confirme la publication; les erreurs HTTP, réseau et configuration font échouer le script avec un message sans URL secrète.

## Contenu fixe

- -30 % automatiquement dès la création d’un compte
- 380 € de coupons disponibles
- Livraison à 10 €/kg
- [Inscription GoatBuy](https://goatbuyeu.com/)

Les horaires planifiés GitHub Actions sont en UTC. La minute 37 évite le début d’heure, où GitHub peut retarder ou supprimer des exécutions planifiées. Le démarrage à l’heure exacte n’est pas garanti.
