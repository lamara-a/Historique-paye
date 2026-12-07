# Gestion de Solde & Travail — Application Android (KivyMD + SQLite)

Ce paquet contient votre code KivyMD corrigé et complété (`main.py` + `mise_jr_db.kv`) ainsi que la configuration Buildozer pour compiler votre fichier `.apk`.

## Corrections apportées automatiquement
- Ajout de `import sys` et fermeture propre sur l'écran `Login`.
- Completion des écrans manquants dans `.kv` (`RegisterPage`, `ColonnesPage`, `SuccesPage`, `DateretourPage`, `CreatedbPage`, `RecherchePage`, `SupprimerPage`, `BanquePage`, `AfficheurPage`).
- Ajout des colonnes `Date_de_departs` et `Date_de_retour` dans `CREATE TABLE compte`.
- Implémentation complète de `SupprimerPage`, `BanquePage.affiche_ts` et `ColonnesPage.supprimer_col`.

## Compiler l'APK via GitHub Actions
1. Extrayez l'archive zip et publiez-la sur un dépôt GitHub.
2. Ouvrez l'onglet **Actions** et exécutez **Build Android APK**.
3. Téléchargez l'artefact `gestion-solde-apk`.

## Compiler localement (Linux / WSL2)
```bash
pip install buildozer cython==0.29.36
buildozer android debug
```
Le fichier généré sera dans `bin/gestionsolde-1.0.0-arm64-v8a_armeabi-v7a-debug.apk`.
