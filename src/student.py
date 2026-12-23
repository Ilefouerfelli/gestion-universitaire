def create_student(name, email):
    """Crée et retourne un étudiant après vérification des champs obligatoires."""
    if not name or not name.strip():
        raise ValueError("Le nom est obligatoire.")
    if not email or not email.strip():
        raise ValueError("L'adresse e-mail est obligatoire.")
    return {
        "name": name.strip(),
        "email": email.strip()
    }