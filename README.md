# VOL LIBRE V2

Le premier contrôle porte sur le moment où les doigts quittent la façade. Sur la base Accord, la coupe intermédiaire SH095 isole la prise qui cède. La conserver dans l’analyse du passage du dernier appui à la chute.

## Reprendre en deux minutes

1. Lire [l’état](memoire/ETAT.json), les [décisions en vigueur](memoire/DECISIONS.md) et la première entrée du [journal](memoire/JOURNAL.md). Comparer l’identifiant du jalon et la révision Git avec le dernier relevé privé.
2. Choisir le [contrôle](memoire/CONTROLES.md), retrouver la [fenêtre et les segments du montage](memoire/PLANS.md) puis les [acquis à protéger](memoire/ACQUIS.md). Les alias de version renvoient à un inventaire local.
3. Vérifier la correspondance des sources et la cadence. Appliquer les [règles de collaboration](AGENTS.md). Ouvrir seulement les fiches du [catalogue](outils/CATALOGUE.md) utiles au lot.

## Exécuter les contrôles

Depuis la racine, avec Python 3.11 ou ultérieur et sa bibliothèque standard, exécuter `python -B outils/verifier.py`. Le code de sortie vaut zéro quand toutes les épreuves demandées réussissent. Les options se combinent.

| Option | Condition | Mesure |
| --- | --- | --- |
| `--reference CHEMIN` | Définir `VOL_LIBRE_REF_SHA256` dans le processus à partir de la fiche privée vérifiée. FFmpeg et ffprobe doivent être accessibles. | Identité avant décodage, horodatage de la source, continuité de la plage 53–83 et répétitions exactes. |
| `--blender BINAIRE` | Utiliser un exécutable local vérifié. Le script crée une session vierge en arrière-plan, hors ligne et avec exécution automatique désactivée. | Support mobile, glissement injecté, courbe, sous-images et projection sur des données synthétiques en mémoire. |

La mémoire publique contient les résultats synthétiques et les mesures partageables. Les fichiers sources, leurs empreintes, les journaux d’exécution et la correspondance des chemins restent sur le poste. Une validation artistique s’applique à une version et au passage réellement observé.
