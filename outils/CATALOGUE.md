# Catalogue d’outils pour VOL LIBRE V2

Ce catalogue propose 57 outils, extensions ou fonctions, avec 29 dépôts GitHub référencés. Chaque fiche associe une capacité à une épreuve concrète. Une URL ne prouve ni installation, ni compatibilité avec la version de Blender du poste. La documentation peut viser une autre version. Vérifier celle du client et les droits des logiciels, des poids et des contenus séparément.

## Qualification du socle · M002

| Outils | Épreuve et résultat | Limite et solution de repli |
| --- | --- | --- |
| T01 | Blender 5.3.1, démarrage vierge hors ligne, rapport vérifié et sortie contrôlée. | Réserver le test à une instance jetable. Si une protection manque, conserver le contrôle documentaire. |
| T02, T03 | Support en translation et rotation, cinq instants entre deux clés. Contact local stable puis dérive imposée de 0,05 unité à mi-image détectée. | Retenus pour comparer les coordonnées. Les caches réels demandent un relevé dédié. |
| T04 | Courbe comparée à la translation évaluée, palier détecté et annulé. Une couche additive et une contrainte ont été mesurées ensemble et séparément aux cinq instants. | Contributions attendues de 0,25 et 0,125 unité. Retrouver les influences et le temps de chaque bande du projet avant de conclure. |
| T05 | Centre, déplacement à droite et signe de profondeur d’un point arrière contrôlés. | Conserver la projection avant compositing. Revoir les masques pour interpréter les cases. |
| T24 | Git 2.56.0 pour l’historique filtré et les copies de contrôle isolées. | La restauration concerne les documents et scripts suivis. Conserver les preuves privées à part. |
| T25 | Dépôt, droits et branche vérifiés. Comparer la révision lue après chaque envoi avec le commit local. | L’état de publication se vérifie dans Git. Conserver le commit local si le distant diverge. |
| T26 | Python 3.14.7 dans un environnement isolé sans paquet supplémentaire. | La bibliothèque standard suffit aux vérifications. Recréer l’environnement depuis le même interpréteur en cas de divergence. |
| T29 | FFmpeg et ffprobe 9.0.1, 1 853 horodatages, 31 images de contrôle, audio du master comparé au signal fourni. | Utiliser `-fps_mode passthrough`. Un pas régulier ne suffit pas à valider la sensation de mouvement. |

Les autres fiches restent des pistes à examiner selon le lot. MCP for Blender est désactivé pour ce protocole. Les liens renvoient à leurs éditeurs respectifs. Le dépôt ne redistribue ni outil tiers, ni poids, ni ressource.

## Sélection par mission

| Mission | Premier contrôle | Si le premier contrôle est insuffisant |
| --- | --- | --- |
| Chute et appuis | T02, T03 et T05 pour mesurer le corps et sa projection | T06 pour la proximité, T35 pour les vitesses |
| Doigts et tissus | T02 et T06 pour la séparation | T07 pour la topologie, T12 pour retrouver une pose |
| Caméra et cases | T05 et T29 pour le cadrage et le temps | T30 et T32 pour proposer des coupes et suivre des points |
| Visage | T02 et T05 pour situer les contrôleurs et leur visibilité | T48 sur données adaptées, avec contrôle humain |
| Véhicules | T02 pour le repère du support et T06 pour la surface | T40 pour une contre-mesure indépendante |
| Lumière | T43 pour la transformation d’affichage | T44 sur médias existants de même composition |
| Son et cadence | T03 et T29 pour l’horloge | T31, T36 et T37 pour les transitoires et la dérive |
| Fiabilité | T24, T25 et T26 pour isoler données et versions | T53 à T56 pour les tests et la charge |

Le socle résume les capacités à examiner en premier. Les outils ciblés répondent à un défaut établi. Les options nécessitent une étude préalable de leur environnement et de leurs droits. Les outils différés correspondent à une passe ultérieure. Aucun ajout n’est automatique. Pour tout résultat retenu, conserver le numéro, la révision, le test précis, la limite observée et le repli.

## Socle

### T01 · Blender en arrière-plan

**Astra** — Lancer un test indépendant hors des préférences utilisateur, sans chargement automatique de scripts.

**Épreuve** — Détecter les options disponibles et exiger le code retour attendu sur une scène jetable, sans sauvegarde.

[Documentation](https://docs.blender.org/manual/en/5.0/advanced/command_line/arguments.html)

### T02 · bpy et graphe de dépendances

**Animation** — Lire les déplacements évalués après parentage, contraintes et modificateurs.

**Épreuve** — Sur un enfant d’un support mobile, vérifier que le mouvement mondial et le mouvement local diffèrent comme prévu.

[Documentation](https://docs.blender.org/api/5.4/bpy.types.Depsgraph.html)

### T03 · Scene.frame_set et sous-images

**Contrôle** — Vérifier la continuité temporelle avant le changement de cadence.

**Épreuve** — Comparer deux clés et trois instants intermédiaires. Rechercher un pilote figé ou un cache qui ne suit pas le temps.

[Documentation](https://docs.blender.org/api/4.5/bpy.types.Scene.html)

### T04 · Courbes F-Curve

**Animation** — Localiser une tangente brusque, une interpolation constante ou une clé redondante.

**Épreuve** — Comparer la valeur de courbe à la transformation réellement évaluée. Inclure les actions superposées et les contraintes.

[Documentation](https://docs.blender.org/api/5.2/bpy.types.FCurve.html)

### T05 · Projection monde vers caméra

**Caméra** — Comparer la position du corps et des repères fixes en coordonnées écran normalisées.

**Épreuve** — Tester un point centré, un point déplacé et la profondeur devant la caméra. Vérifier séparément recadrage et composition des cases.

[Documentation](https://docs.blender.org/api/5.2/bpy_extras.object_utils.html)

### T24 · Git et worktrees

**Astra** — Séparer les propositions de scripts et le dernier état validé.

**Épreuve** — Vérifier l’identité de la racine, la branche, les différences préparées et la restauration dans un répertoire jetable. Ne pas dupliquer les médias.

[Documentation](https://git-scm.com/docs/git-worktree)

### T25 · GitHub et revues de changements

**Astra** — Partager la mémoire filtrée, les décisions et les modifications de scripts autorisées.

**Épreuve** — Vérifier le dépôt, sa visibilité, la liste des fichiers et l’identité des commits. Après publication autorisée, confirmer la révision distante.

[Documentation](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request)

### T26 · venv

**Outillage** — Séparer les dépendances externes de Python embarqué dans Blender.

**Épreuve** — Vérifier l’interpréteur, l’isolation des paquets et l’absence de changement dans les préférences globales.

[Documentation](https://docs.python.org/3/library/venv.html)

### T29 · FFmpeg et ffprobe

**Contrôle** — Lire les flux, le nombre d’images, les temps de présentation, le son et les répétitions exactes.

**Épreuve** — Décoder 53 à 83 incluses en mémoire ou vers une sortie nulle. Vérifier 31 images, dont 25 utiles de 56 à 80. Ne déduire aucune pose d’une empreinte.

[Dépôt GitHub](https://github.com/FFmpeg/FFmpeg) · [Documentation](https://ffmpeg.org/ffprobe.html)

## Ciblé

### T06 · BVHTree

**Mains** — Mesurer l’écart entre les doigts et le vitrage ou entre une semelle et un support.

**Épreuve** — Vérifier deux distances connues dans le même repère. Une proximité ne démontre ni charge ni pénétration.

[Documentation](https://docs.blender.org/api/current/mathutils.bvhtree.html)

### T07 · BMesh

**Costume** — Inspecter la connectivité du maillage, les arêtes et les zones à risque.

**Épreuve** — Distinguer une ouverture volontaire de vêtement d’un trou apparu en déformation. Ne pas modifier le maillage original.

[Documentation](https://docs.blender.org/api/main/bmesh.html)

### T08 · Motion Paths

**Animation** — Contrôler la trajectoire de la tête, du bassin ou d’un poignet.

**Épreuve** — Comparer les coordonnées à trois instants avec les valeurs du graphe. Réserver tout calcul de cache à une copie isolée autorisée.

[Documentation](https://docs.blender.org/manual/en/latest/animation/motion_paths.html)

### T09 · Éditeur NLA

**Animation** — Repérer les décalages de bandes, répétitions, influences et remappages déjà présents.

**Épreuve** — Sur deux bandes connues, vérifier le temps de l’action, le temps de scène et la sortie sans double conversion.

[Documentation](https://docs.blender.org/manual/en/5.0/editors/nla/sidebar.html)

### T10 · Suivi de marqueurs Blender

**Caméra** — Identifier une façade ou un bord stable sur la référence disponible.

**Épreuve** — Suivre un repère jusqu’à l’occultation, déclarer la perte et reprendre après la coupe sur un repère identifié.

[Documentation](https://docs.blender.org/manual/en/latest/movie_clip/tracking/clip/toolbar/track.html)

### T11 · Blender Asset Tracer

**Astra** — Repérer les dépendances avant de déplacer une copie du projet.

**Épreuve** — Recouper les chemins déclarés avec les médias, pilotes et caches réellement nécessaires. Un inventaire statique peut être incomplet.

[Documentation](https://projects.blender.org/blender/blender-asset-tracer)

### T12 · Bibliothèque de poses

**Mains** — Retrouver une pose de main approuvée puis contrôler son adaptation au plan.

**Épreuve** — Vérifier le côté gauche ou droit, les os sélectionnés et le raccourci de perspective sur une copie de travail.

[Documentation](https://docs.blender.org/manual/en/5.2/animation/armatures/posing/editing/pose_library.html)

### T27 · SQLite

**Outillage** — Mettre en cache des mesures locales par version, horloge et intervalle.

**Épreuve** — Prouver qu’une modification de scène, de réglage, de script ou de média invalide la bonne entrée. La base reste locale.

[Documentation](https://docs.python.org/fr/dev/library/sqlite3.html)

### T28 · nvidia-smi

**Outillage** — Mesurer la mémoire vidéo disponible sur les postes NVIDIA compatibles.

**Épreuve** — Vérifier le GPU réellement utilisé et distinguer l’occupation de la mémoire GPU de la RAM. Ne modifier aucun réglage.

[Documentation](https://docs.nvidia.com/deploy/nvidia-smi/)

### T30 · PySceneDetect

**Caméra** — Proposer des frontières de plans à partir des variations de la référence et de la V1.

**Épreuve** — Tester une coupe franche et une rotation rapide. Confronter les candidates aux bandes, aux masques et aux marqueurs avant toute conclusion.

[Dépôt GitHub](https://github.com/Breakthrough/PySceneDetect) · [Documentation](https://www.scenedetect.com/features/)

### T31 · PyAV

**Contrôle** — Associer les images décodées à leur temps exact dans un programme Python.

**Épreuve** — Comparer PTS multiplié par base de temps et temps retourné par ffprobe sur les mêmes images. Traiter les PTS absents explicitement.

[Dépôt GitHub](https://github.com/PyAV-Org/PyAV) · [Documentation](https://pyav.org/docs/stable/api/time.html)

### T32 · OpenCV

**Caméra** — Suivre des points visibles par flot optique et séparer mouvement de cadre et mouvement relatif.

**Épreuve** — Tester la cohérence aller-retour sur une fenêtre sans coupe. Réinitialiser aux occultations, signaler les pertes et exclure textes et logos.

[Dépôt GitHub](https://github.com/opencv/opencv) · [Documentation](https://docs.opencv.org/4.13.0/d4/dee/tutorial_optical_flow.html)

### T33 · MediaInfo

**Contrôle** — Comparer les métadonnées des pistes d’un film, d’un export et du comparatif.

**Épreuve** — Expliquer toute différence de cadence déclarée, de durée ou de piste par une inspection des horodatages réels.

[Dépôt GitHub](https://github.com/MediaArea/MediaInfo) · [Documentation](https://github.com/mediaarea/mediainfo)

### T34 · OpenTimelineIO

**Caméra** — Décrire pistes, plans, durées et transitions pour comparer deux montages.

**Épreuve** — Tester un aller-retour sur une coupe et un chevauchement. Conserver séparément les effets du compositeur non représentés.

[Dépôt GitHub](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) · [Documentation](https://opentimelineio.readthedocs.io/en/v0.18.0/)

### T35 · NumPy

**Animation** — Calculer positions, vitesses, quantiles et erreurs numériques sur des séries temporelles.

**Épreuve** — Vérifier une trajectoire connue, les unités et les instants irréguliers. Interdire les différences calculées à travers une coupe.

[Dépôt GitHub](https://github.com/numpy/numpy) · [Documentation](https://numpy.org/)

### T36 · SciPy

**Contrôle** — Comparer les rotations et recaler des événements audio par corrélation locale.

**Épreuve** — Récupérer le signe et la valeur d’un délai connu. Vérifier quatre fenêtres séparées, une ambiguïté périodique et un signal silencieux.

[Dépôt GitHub](https://github.com/scipy/scipy) · [Documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.correlation_lags.html)

### T37 · librosa

**Contrôle** — Proposer des transitoires sur la piste montée et situer les accents sonores.

**Épreuve** — Comparer la détection à un événement de temps connu. Conserver la fréquence d’échantillonnage réelle et expliciter le pas d’analyse.

[Dépôt GitHub](https://github.com/librosa/librosa) · [Documentation](https://librosa.org/doc/main/auto_tutorials/01-intro/05-onsets.html)

### T38 · SoundFile

**Contrôle** — Lire les échantillons de la bande locale par blocs.

**Épreuve** — Tester le codec disponible, le taux, la longueur et les canaux. Utiliser FFmpeg si le format n’est pas pris en charge.

[Dépôt GitHub](https://github.com/bastibe/python-soundfile) · [Documentation](https://python-soundfile.readthedocs.io/en/latest/_modules/soundfile.html)

### T39 · pyloudnorm

**Contrôle** — Comparer le niveau intégré de deux bandes correspondantes.

**Épreuve** — Vérifier le même intervalle et les mêmes canaux. Une mesure de niveau ne prouve pas une synchronisation correcte.

[Dépôt GitHub](https://github.com/csteinmetz1/pyloudnorm)

### T40 · Trimesh

**Ville** — Contre-vérifier la distance des pieds à des surfaces de support simples.

**Épreuve** — Tester sur une surface de référence et vérifier la convention de signe. Privilégier la distance non signée si la géométrie est ouverte.

[Dépôt GitHub](https://github.com/mikedh/trimesh) · [Documentation](https://trimesh.org/trimesh.proximity.html)

### T42 · scikit-image

**Lumière** — Repérer une régression locale sur deux images existantes d’une même composition.

**Épreuve** — Aligner le cadre et l’espace colorimétrique. Mesurer une région pertinente avec plage numérique explicite. Aucun score esthétique global.

[Dépôt GitHub](https://github.com/scikit-image/scikit-image) · [Documentation](https://scikit-image.org/docs/stable/api/skimage.metrics.html)

### T43 · OpenColorIO

**Lumière** — Identifier la transformation d’affichage, la vue et l’espace de travail.

**Épreuve** — Comparer les mêmes valeurs numériques sous la même configuration. Distinguer une conversion de niveaux d’un changement d’éclairage.

[Dépôt GitHub](https://github.com/AcademySoftwareFoundation/OpenColorIO) · [Documentation](https://opencolorio.readthedocs.io/en/main/)

### T44 · OpenImageIO

**Lumière** — Comparer numériquement des images de contrôle déjà disponibles, notamment des EXR.

**Épreuve** — Vérifier les canaux, le format, la précision et la région comparée. Sortie textuelle seulement. Ne fabriquer aucune image de différence.

[Dépôt GitHub](https://github.com/AcademySoftwareFoundation/OpenImageIO) · [Documentation](https://openimageio.readthedocs.io/en/latest/idiff.html)

### T51 · uv

**Outillage** — Reproduire un environnement de dépendances externes isolé et figé.

**Épreuve** — Contrôler interpréteur, version du fichier de verrouillage et reproductibilité hors ligne à partir des ressources validées. Aucun lancement distant implicite.

[Dépôt GitHub](https://github.com/astral-sh/uv) · [Documentation](https://docs.astral.sh/uv/reference/cli/)

### T52 · Ruff

**Outillage** — Relever erreurs et imports suspects dans les scripts produits.

**Épreuve** — Exécuter le contrôle en lecture seule sur les fichiers concernés. Toute correction du code est relue séparément.

[Dépôt GitHub](https://github.com/astral-sh/ruff) · [Documentation](https://docs.astral.sh/ruff/installation/)

### T53 · pytest

**Outillage** — Regrouper les essais des scripts de projection, de temps et de validation.

**Épreuve** — Exiger un cas qui réussit et un échec attendu sur données altérées. Vérifier que les tests n’ouvrent pas la scène de production.

[Dépôt GitHub](https://github.com/pytest-dev/pytest) · [Documentation](https://pytest.org/en/latest/getting-started.html)

### T54 · Hypothesis

**Outillage** — Tester les conversions temporelles sur de nombreux intervalles et origines.

**Épreuve** — Vérifier l’inclusion des bornes, la monotonie et les très petites plages. Conserver les contre-exemples minimaux pour les rejouer.

[Dépôt GitHub](https://github.com/HypothesisWorks/hypothesis) · [Documentation](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html)

### T55 · jsonschema

**Outillage** — Contrôler les rapports et les preuves avant leur enregistrement.

**Épreuve** — Refuser une validation sans version, sans test nommé ou avec un statut inconnu. Tester aussi un rapport conforme.

[Dépôt GitHub](https://github.com/python-jsonschema/jsonschema) · [Documentation](https://python-jsonschema.readthedocs.io/en/stable/)

### T56 · psutil

**Outillage** — Mesurer mémoire, disque et charge de chaque lot.

**Épreuve** — Comparer une mesure de repos et un lot léger déjà prévu. Réduire la concurrence en cas de pression. Aucune surveillance sans fin.

[Dépôt GitHub](https://github.com/giampaolo/psutil) · [Documentation](https://psutil.readthedocs.io/stable/index.html)

## Option

### T13 · Copy Global Transform

**Animation** — Préparer une continuité de pose lors d’un changement de parent.

**Épreuve** — Confirmer la disponibilité dans cette version de Blender. Tester la matrice monde avant et après sur un objet jetable.

[Documentation](https://docs.blender.org/manual/en/4.4/addons/animation/copy_global_transform.html)

### T14 · Corrective Shape Keys

**Costume** — Préparer une correction locale d’épaule, de nuque ou de paupière.

**Épreuve** — Vérifier le voisinage de la pose extrême, le retour au neutre et les autres utilisateurs du maillage avant toute adoption.

[Documentation](https://extensions.blender.org/add-ons/corrective-shape-keys/)

### T15 · 3D Print Toolbox

**Costume** — Repérer des intersections ou des géométries problématiques.

**Épreuve** — Éprouver les contrôles sur un exemple connu. Un vêtement ouvert peut être normal. Interdire le nettoyage automatique.

[Documentation](https://projects.blender.org/extensions/print3d_toolbox/wiki/Analyze)

### T41 · Open3D

**Ville** — Analyser de nombreuses distances et intersections de rayons quand le BVH natif ne suffit plus.

**Épreuve** — Comparer les résultats au BVH natif sur le même sous-ensemble. Refuser toute conclusion sur le volume d’une surface ouverte.

[Dépôt GitHub](https://github.com/isl-org/Open3D) · [Documentation](https://www.open3d.org/docs/latest/python_api/open3d.t.geometry.RaycastingScene.html)

### T46 · CoTracker3

**Animation** — Tester un suivi de points difficile à maintenir avec le flot optique classique.

**Épreuve** — Vérifier les droits, notamment la restriction non commerciale du dépôt, et les conditions des poids. Mesurer les pertes sur un passage annoté. Aucune récupération automatique.

[Dépôt GitHub](https://github.com/facebookresearch/co-tracker)

### T47 · SAM 2

**Caméra** — Séparer une silhouette du fond quand une mesure par points échoue.

**Épreuve** — Contrôler la silhouette à trois instants et réinitialiser à la coupe. Un masque ne fournit ni pose 3D ni contact. Poids soumis à validation.

[Dépôt GitHub](https://github.com/facebookresearch/sam2)

### T48 · MediaPipe Pose, Hand et Face

**Visages** — Proposer des repères anatomiques provisoires pour visages, mains et corps visibles.

**Épreuve** — Comparer manuellement sur un visage découvert et une main lisible. Rejeter toute attribution incertaine en cas de masque, gant ou forte stylisation.

[Dépôt GitHub](https://github.com/google-ai-edge/mediapipe) · [Documentation](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker)

### T49 · MCP for Blender

**Astra** — Étudier le dialogue direct entre Codex et une instance Blender jetable.

**Épreuve** — Vérifier version, transport strictement local, télémétrie coupée, accès minimaux et absence de captures. Le mode sécurisé autorise encore des écritures. Garder hors production sans autorisation.

[Dépôt GitHub](https://github.com/ahujasid/mcp-for-blender)

### T57 · pre-commit

**Outillage** — Regrouper des contrôles avant commit uniquement si le projet les adopte.

**Épreuve** — Auditer les hooks et leurs versions. Préférer des commandes explicites locales tant qu’une activation de hooks n’est pas autorisée.

[Dépôt GitHub](https://github.com/pre-commit/pre-commit) · [Documentation](https://pre-commit.com/)

## Différé

### T16 · LoopTools

**Costume** — Améliorer localement une boucle de sommets à la demande.

**Épreuve** — Comparer silhouette, UV, pondération et clés de forme. Toute modification de topologie exige une décision distincte.

[Documentation](https://extensions.blender.org/add-ons/looptools/)

### T17 · Rigify

**Animation** — Comprendre ou expérimenter un rig compatible avec un prototype séparé.

**Épreuve** — Identifier le rig existant et ses contrôleurs. Préserver les actions et interdire une régénération sur le personnage livré.

[Documentation](https://docs.blender.org/manual/en/5.3/addons/rigify/basics.html)

### T18 · Animation Layers

**Animation** — Isoler une correction gestuelle si la solution native est insuffisante.

**Épreuve** — Vérifier auteur, licence et compatibilité. Tester la désactivation de la couche et le retour exact à la base.

[Documentation](https://talhershko.wordpress.com/)

### T19 · Auto-Rig Pro

**Animation** — Étudier un transfert de mouvement uniquement si la licence et le besoin sont confirmés.

**Épreuve** — Contrôler proportions, axes, appuis et poses extrêmes sur un doublon. Aucun achat ni changement du rig livré.

[Documentation](https://www.lucky3d.fr/tools_auto_rig_pro.php)

### T20 · Node Wrangler

**Lumière** — Analyser les connexions de textures et les réseaux de matériaux.

**Épreuve** — Identifier les canaux couleur et données, puis comparer les connexions sans lancer de prévisualisation ni écraser un matériau partagé.

[Documentation](https://docs.blender.org/manual/en/latest/addons/node_wrangler.html)

### T21 · Poly Haven

**Ville** — Rechercher une ressource de décor ou un environnement si la passe artistique est ouverte.

**Épreuve** — Séparer licence de la ressource et conditions du connecteur. Vérifier échelle, poids et droits avant téléchargement.

[Documentation](https://polyhaven.com/plugins/blender)

### T22 · BlenderKit / Blendkit

**Ville** — Examiner les ressources de ville et matériaux en cas de besoin confirmé.

**Épreuve** — Vérifier conditions pour la ressource précise, coût, dépendances et taille. Aucun compte ou téléchargement automatique.

[Documentation](https://www.blendkit.com/plans/pricing/)

### T23 · Blender Kitsu

**Astra** — Étudier un suivi de production par plans si l’équipe se développe.

**Épreuve** — Établir le besoin d’un service et la politique d’hébergement. Conserver Git comme référence tant que le besoin manque.

[Documentation](https://studio.blender.org/tools/addons/addons_readme)

### T45 · Colour Science

**Lumière** — Quantifier les écarts de couleur locaux après harmonisation des espaces.

**Épreuve** — Sur des aplats existants, vérifier la conversion vers Lab et le blanc de référence. Une couleur identique doit donner un écart nul.

[Dépôt GitHub](https://github.com/colour-science/colour) · [Documentation](https://colour.readthedocs.io/en/latest/generated/colour.difference.delta_E_CIE2000.html)

### T50 · Material Maker

**Lumière** — Étudier des matériaux procéduraux reproductibles pour la future passe de surfaces.

**Épreuve** — Évaluer échelle, répétitions et convention des canaux avant toute production de textures. Aucun export dans cette initialisation.

[Dépôt GitHub](https://github.com/RodZill4/material-maker)

## Lectures complémentaires

[Repères faciaux](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) · [Repères de main](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) · [Filtres FFmpeg](https://ffmpeg.org/ffmpeg-filters.html) · [Rotations avec SciPy](https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Slerp.html) · [Licence de CoTracker](https://github.com/facebookresearch/co-tracker/blob/main/LICENSE.md) · [Contrôle des éléments indexés](https://git-scm.com/docs/git-diff.html) · [Règles d’exclusion Git](https://git-scm.com/docs/gitignore)
