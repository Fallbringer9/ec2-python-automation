# EC2 Listing avec Python et boto3

Ce projet est un script Python simple permettant de lister les instances EC2 d’un compte AWS. Il a été réalisé comme un exercice pratique d’automatisation cloud afin de comprendre comment Python peut interagir avec AWS via la librairie boto3, sans dépasser un niveau de complexité inutile.

L’objectif est volontairement limité à de la lecture d’information (read-only) afin de rester parfaitement maîtrisable et explicable. Le script ne modifie aucune ressource AWS.

---

Le script utilise boto3, le SDK officiel AWS pour Python. Boto3 permet d’appeler les API AWS depuis du code Python, exactement comme l’AWS CLI, mais sous forme de script automatisé.

L’accès au compte AWS se fait via un profil IAM configuré localement sur la machine (et non via le compte root). Le profil actif est défini via AWS CLI, par exemple en exportant la variable d’environnement AWS_PROFILE avant l’exécution du script.

---

Le script effectue les actions suivantes :

- se connecte au service EC2 via boto3
- appelle l’API describe_instances
- récupère la liste des instances EC2 présentes dans le compte et la région
- parcourt la structure retournée par AWS (listes et dictionnaires imbriqués)
- extrait les informations utiles pour chaque instance
- affiche ces informations de manière lisible

Les informations affichées pour chaque instance sont :
- l’Instance ID (identifiant technique obligatoire fourni par AWS)
- le nom de l’instance si un tag Name est présent
- le type d’instance
- l’état de l’instance (running, stopped, etc.)
- l’adresse IP publique si elle existe
- la zone de disponibilité

Les tags sont des métadonnées optionnelles ajoutées par l’utilisateur. Le nom d’une instance EC2 n’est pas un champ natif AWS, mais un tag facultatif. Si aucun tag Name n’est défini, le script affiche une valeur par défaut.

---

Si aucune instance EC2 n’est présente dans la région configurée, le script affiche explicitement un message indiquant qu’aucune instance n’a été trouvée. Ce comportement permet d’éviter un silence ambigu et correspond à un cas réel en environnement cloud.

---

Structure du projet :

- main.py : script Python principal
- environnement Python isolé (.env)
- dépendance principale : boto3

---

Exécution du script :

- s’assurer que le profil AWS IAM correct est actif (par exemple via export AWS_PROFILE=admin-bootstrap)
- lancer le script avec la commande python main.py

Le script affiche alors la liste des instances EC2 visibles dans le compte et la région configurée, ou un message indiquant qu’aucune instance n’est présente.