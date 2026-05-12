"""
╔══════════════════════════════════════════════════════╗
║  PROFILE MANAGER — Salmverse · Influence TN         ║
╚══════════════════════════════════════════════════════╝
"""

import os
import json
import hashlib
import base64
import bcrypt
from datetime import datetime

_ROOT         = os.path.dirname(os.path.abspath(__file__))
_PROFILES_DIR = os.path.join(_ROOT, "data", "profiles")
_AVATARS_DIR  = os.path.join(_ROOT, "assets", "avatars")
_USERS_JSON   = os.path.join(_ROOT, "data", "users.json")

os.makedirs(_PROFILES_DIR, exist_ok=True)
os.makedirs(_AVATARS_DIR,  exist_ok=True)


# ── Helpers ─────────────────────────────────────────────────────

def _profile_path(username: str) -> str:
    safe = username.strip().lower().replace(" ", "_")
    return os.path.join(_PROFILES_DIR, f"{safe}.json")


def _read_users_json() -> dict:
    if os.path.exists(_USERS_JSON):
        with open(_USERS_JSON, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def _write_users_json(data: dict) -> None:
    with open(_USERS_JSON, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _bcrypt_hash(password: str) -> str:
    """Génère un hash bcrypt identique au format de users.json."""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8")


def _bcrypt_verify(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
    except Exception:
        return False


# ── Lecture profil ───────────────────────────────────────────────

def get_profile(username: str) -> dict:
    path = _profile_path(username)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    # Récupère l'email depuis users.json si disponible
    users = _read_users_json()
    email = users.get(username, {}).get("email", "")
    return {
        "username":     username,
        "display_name": username,
        "email":        email,
        "phone":        "",
        "bio":          "",
        "avatar_b64":   None,
        "created_at":   datetime.now().isoformat(),
        "updated_at":   datetime.now().isoformat(),
    }


def get_avatar_b64(username: str) -> str | None:
    return get_profile(username).get("avatar_b64")


# ── Écriture profil ──────────────────────────────────────────────

def save_profile(username: str, updates: dict) -> tuple[bool, str]:
    try:
        profile = get_profile(username)
        allowed = {"display_name", "email", "phone", "bio", "avatar_b64"}
        for k, v in updates.items():
            if k in allowed:
                profile[k] = v
        profile["updated_at"] = datetime.now().isoformat()
        with open(_profile_path(username), "w", encoding="utf-8") as f:
            json.dump(profile, f, ensure_ascii=False, indent=2)
        return True, "Profil mis à jour avec succès"
    except Exception as e:
        return False, f"Erreur lors de la sauvegarde : {e}"


def save_avatar(username: str, image_bytes: bytes, mime_type: str = "image/jpeg") -> tuple[bool, str]:
    try:
        b64      = base64.b64encode(image_bytes).decode("utf-8")
        data_url = f"data:{mime_type};base64,{b64}"
        return save_profile(username, {"avatar_b64": data_url})
    except Exception as e:
        return False, f"Erreur avatar : {e}"


# ── Changement de mot de passe ───────────────────────────────────

def change_password(
    username: str,
    old_password: str,
    new_password: str,
    confirm_password: str,
) -> tuple[bool, str]:
    """
    Valide l'ancien mot de passe via users.json (bcrypt),
    puis met à jour le hash dans users.json.
    """
    # ── Validations basiques
    if not old_password or not new_password or not confirm_password:
        return False, "Tous les champs sont obligatoires."
    if new_password != confirm_password:
        return False, "Les mots de passe ne correspondent pas."
    if len(new_password) < 8:
        return False, "Le mot de passe doit contenir au moins 8 caractères."
    if new_password == old_password:
        return False, "Le nouveau mot de passe doit être différent de l'ancien."

    # ── Lecture users.json
    users = _read_users_json()
    if username not in users:
        return False, f"Utilisateur '{username}' introuvable dans users.json."

    stored_hash = users[username].get("password", "")

    # ── Vérification ancien mot de passe
    if not _bcrypt_verify(old_password, stored_hash):
        return False, "Ancien mot de passe incorrect."

    # ── Mise à jour hash dans users.json
    try:
        users[username]["password"] = _bcrypt_hash(new_password)
        _write_users_json(users)
    except Exception as e:
        return False, f"Erreur lors de la mise à jour de users.json : {e}"

    return True, "Mot de passe modifié avec succès"


# ── Validation téléphone tunisien ────────────────────────────────

def validate_phone(phone: str) -> tuple[bool, str]:
    import re
    phone = phone.strip().replace(" ", "").replace("-", "")
    if not phone:
        return True, phone
    pattern = r"^(\+216|00216|216)?[2-9]\d{7}$"
    if re.match(pattern, phone):
        return True, phone
    return False, "Numéro invalide (format attendu : +216 XX XXX XXX)"