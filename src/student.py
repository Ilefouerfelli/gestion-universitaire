def create_student(name, email, phone=None):
    """Crée un étudiant après validation et normalisation des champs."""
    if not name or not name.strip():
        raise ValueError("Le nom est obligatoire.")
    if not email or not email.strip():
        raise ValueError("L'adresse e-mail est obligatoire.")
    normalized_email = email.strip().lower()
    if "@" not in normalized_email:
        raise ValueError("L'adresse e-mail est invalide.")
    return {
        "name": name.strip(),
        "email": normalized_email,
        "phone": phone.strip() if phone and phone.strip() else None
    }