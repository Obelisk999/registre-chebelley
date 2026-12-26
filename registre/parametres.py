# ============================================================
#  FICHIER À MODIFIER SELON TES BESOINS
#  - SERVICES : les services affichés sur les tablettes, par étage
#  - NOTE     : le rappel affiché avec le transport
# ============================================================
DESTINATION = "Chebelley"
FICHIER = "registre_chebelley"  # début du nom des fichiers téléchargés
HOPITAL = "AL SHIFA"

SERVICES = {
    "Étage 0": [
        "Couloir étage 0",
        "Urgences",
        "Pharmacie",
        "Cantine",
        "Imagerie",
        "Hall principal d’accueil",
        "Consultation",
    ],
    "Étage 1": [
        "Couloir étage 1",
        "Services pédiatriques",
        "Oncologie (chambres)",
        "Stérilisation",
        "Cardiologie",
        "Administration",
        "Oncologie consultation",
        "Laboratoire",
        "Medico-Chirurgie",
    ],
    "Étage 2": [
        "Couloir étage 2",
        "Service Chirurgie",
        "VIP 1",
        "VIP 2",
        "VIP 3",
    ],
}

NOTE = (
    "Après avoir payé les frais de dépôt, le chauffeur récupère la facture de paiement auprès de la caissière "
    "de Chebelley, puis la remet à la caissière de l’ADP. Conserver tous les justificatifs."
)
