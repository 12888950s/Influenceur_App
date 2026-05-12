"""
╔══════════════════════════════════════════════════════╗
║  PAGE PROFIL — Salmverse · Influence TN             ║
║  Modifier infos · Avatar · Téléphone · Mot de passe ║
╚══════════════════════════════════════════════════════╝
"""

import streamlit as st
import os
import sys

# Ajouter le dossier racine au path
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _ROOT)

from auth import is_logged_in, current_user, logout
from profile_manager import (
    get_profile, save_profile, save_avatar,
    change_password, validate_phone
)

# ── Garde : doit être connecté ───────────────────────────────────
if not is_logged_in():
    st.switch_page("main_app.py")
    st.stop()

# ── CSS Salmverse injecté directement (même thème) ───────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700;800&display=swap');


/* ── Reset & base ──────────────────────────────────── */
html, body, [data-testid="stAppViewContainer"] {
    background: #0f0717 !important;
    font-family: 'Sora', sans-serif;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a0b22 0%, #250e2c 60%, #1a0b22 100%) !important;
    border-right: 1px solid rgba(246,165,192,0.15);
}
/* ── Section titles (INFORMATIONS, RÉCAPITULATIF, etc.) ── */
.section-label {
    font-family: 'Sora', sans-serif;
    font-size: 14.5px;
    font-weight: 700;
    color: #f6a5c0;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 16px 0 12px 0;
    display: flex;
    align-items: center;
    gap: 6px;
    opacity: 0.85;
}

/* ── Tab labels ── */
[data-testid="stTabs"] [data-baseweb="tab"] {
    font-family: 'Sora', sans-serif !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    color: #9d85b6 !important;
    padding: 8px 14px !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    color: #f6a5c0 !important;
    font-size: 12px !important;
}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    background: #f6a5c0 !important;
    height: 2px !important;
}
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    gap: 2px !important;
    border-bottom: 1px solid rgba(131,122,182,0.2) !important;
}
/* ── Hide Profil page from Streamlit's auto sidebar nav ── */
[data-testid="stSidebarNav"] a[href*="05_profil"],
[data-testid="stSidebarNav"] li:has(a[href*="05_profil"]) {
    display: none !important;
}
/* ── Section card glassmorphism ─────────────────────── */
.profile-card {
    background: linear-gradient(135deg,
        rgba(37,14,44,0.85) 0%,
        rgba(131,122,182,0.12) 100%);
    border: 1px solid rgba(246,165,192,0.22);
    border-radius: 18px;
    padding: 28px 30px;
    margin-bottom: 22px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.06);
    position: relative;
    overflow: hidden;
}
.profile-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #837ab6, #cc8db3, #f6a5c0);
    border-radius: 18px 18px 0 0;
}

/* ── Avatar circle ──────────────────────────────────── */
.avatar-wrapper {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 12px;
    margin-bottom: 20px;
}
.avatar-circle {
    width: 110px;
    height: 110px;
    border-radius: 50%;
    border: 3px solid rgba(246,165,192,0.5);
    box-shadow: 0 0 0 6px rgba(246,165,192,0.08), 0 8px 24px rgba(0,0,0,0.5);
    object-fit: cover;
    background: linear-gradient(135deg, #250e2c, #837ab6);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 42px;
    color: #f6a5c0;
    font-weight: 700;
    overflow: hidden;
}
.avatar-initials {
    width: 110px;
    height: 110px;
    border-radius: 50%;
    border: 3px solid rgba(246,165,192,0.5);
    box-shadow: 0 0 0 6px rgba(246,165,192,0.08), 0 8px 24px rgba(0,0,0,0.5);
    background: linear-gradient(135deg, #250e2c 0%, #837ab6 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 42px;
    color: #f6a5c0;
    font-weight: 700;
    font-family: 'Sora', sans-serif;
    margin: 0 auto;
}

/* ── Section title ──────────────────────────────────── */
.section-title {
    font-family: 'Sora', sans-serif;
    font-size: 15px;
    font-weight: 700;
    color: #f6a5c0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* ── Page hero banner ───────────────────────────────── */
.profile-hero {
    background: linear-gradient(135deg,
        rgba(37,14,44,0.9) 0%,
        rgba(131,122,182,0.25) 50%,
        rgba(204,141,179,0.15) 100%);
    border: 1px solid rgba(246,165,192,0.2);
    border-radius: 18px;
    padding: 28px 32px;
    margin-bottom: 26px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
    position: relative;
    overflow: hidden;
}
.profile-hero::after {
    content: '◈';
    position: absolute;
    right: 24px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 80px;
    color: rgba(246,165,192,0.07);
    pointer-events: none;
}

/* ── Success / error pills ──────────────────────────── */
.pill-success {
    background: rgba(16,185,129,0.15);
    border: 1px solid rgba(16,185,129,0.35);
    color: #4ade80;
    border-radius: 50px;
    padding: 6px 16px;
    font-size: 13px;
    font-weight: 600;
    display: inline-block;
    margin-top: 8px;
}
.pill-error {
    background: rgba(239,68,68,0.15);
    border: 1px solid rgba(239,68,68,0.35);
    color: #f87171;
    border-radius: 50px;
    padding: 6px 16px;
    font-size: 13px;
    font-weight: 600;
    display: inline-block;
    margin-top: 8px;
}

/* ── Streamlit widget overrides ─────────────────────── */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background: rgba(37,14,44,0.7) !important;
    border: 1px solid rgba(131,122,182,0.35) !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Sora', sans-serif !important;
    transition: border-color .2s;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: rgba(246,165,192,0.7) !important;
    box-shadow: 0 0 0 3px rgba(246,165,192,0.1) !important;
}
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label {
    color: #c4b5fd !important;
    font-family: 'Sora', sans-serif !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
button[kind="primary"], [data-testid="baseButton-primary"] {
    background: linear-gradient(135deg, #837ab6 0%, #cc8db3 100%) !important;
    border: none !important;
    border-radius: 10px !important;
    color: #ffffff !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: 0.03em;
    transition: opacity .2s, transform .15s;
}
button[kind="primary"]:hover {
    opacity: 0.88;
    transform: translateY(-1px);
}
button[kind="secondary"], [data-testid="baseButton-secondary"] {
    background: rgba(131,122,182,0.15) !important;
    border: 1px solid rgba(131,122,182,0.4) !important;
    border-radius: 10px !important;
    color: #c4b5fd !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
}
[data-testid="stFileUploader"] {
    background: rgba(37,14,44,0.5) !important;
    border: 1.5px dashed rgba(204,141,179,0.4) !important;
    border-radius: 12px !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    color: #9d85b6 !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    color: #f6a5c0 !important;
    border-bottom-color: #f6a5c0 !important;
}
[data-testid="stTabs"] [data-baseweb="tab-highlight"] {
    background: #f6a5c0 !important;
}

/* ── Sidebar (reprise du thème global) ─────────────── */
[data-testid="stSidebar"] .sidebar-logo-wrapper {
    background: linear-gradient(160deg, rgba(255,255,255,0.18) 0%, rgba(246,165,192,0.12) 100%);
    border: 1.5px solid rgba(246,165,192,0.35);
    border-radius: 14px;
    padding: 14px 12px;
    margin-bottom: 14px;
    text-align: center;
    box-shadow: 0 4px 15px rgba(0,0,0,0.3);
}
.user-avatar {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: linear-gradient(135deg, #837ab6, #cc8db3);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 15px;
    font-weight: 700;
    color: #fff;
    flex-shrink: 0;
}
</style>
""", unsafe_allow_html=True)

# ── Helpers ─────────────────────────────────────────────────────

username = current_user()

def _load_profile_state():
    """Charge le profil en session si pas déjà chargé."""
    if "profile_data" not in st.session_state:
        st.session_state["profile_data"] = get_profile(username)

def _refresh_profile():
    st.session_state["profile_data"] = get_profile(username)

_load_profile_state()
profile = st.session_state["profile_data"]


# ═══════════════════════════════════════════════════════
#  SIDEBAR (identique au reste de l'app)
# ═══════════════════════════════════════════════════════

with st.sidebar:
    _ROOT_ASSETS = os.path.join(_ROOT, "assets")
    logo_path    = os.path.join(_ROOT_ASSETS, "logo_horizontal.svg")
    if os.path.exists(logo_path):
        with open(logo_path, "r", encoding="utf-8") as f:
            svg_content = f.read()
        st.markdown(f"""
        <div class="sidebar-logo-wrapper">
          <div style="width:100%;max-width:180px;margin:0 auto;">{svg_content}</div>
        </div>""", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="sidebar-logo-wrapper">
          <div style="font-size:22px;color:#f6a5c0">✨</div>
          <div style="font-family:'Sora',sans-serif;font-size:14px;font-weight:700;
                      color:#ffffff;margin-top:2px">Influence TN</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("---")

    _uname = current_user()
    avatar_b64 = profile.get("avatar_b64")

    if avatar_b64:
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:10px;padding:6px 2px;margin-bottom:4px">'
            f'<img src="{avatar_b64}" style="width:36px;height:36px;border-radius:50%;'
            f'object-fit:cover;border:2px solid rgba(246,165,192,0.5)">'
            f'<div>'
            f'<div style="font-size:13px;font-weight:700;color:#ffffff">'
            f'{profile.get("display_name", _uname)}</div>'
            f'<div style="font-size:10px;color:#cc8db3">🟢 Connecté</div>'
            f'</div></div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:10px;padding:6px 2px;margin-bottom:4px">'
            f'<div class="user-avatar">{_uname[0].upper()}</div>'
            f'<div>'
            f'<div style="font-size:13px;font-weight:700;color:#ffffff">'
            f'{profile.get("display_name", _uname)}</div>'
            f'<div style="font-size:10px;color:#cc8db3">🟢 Connecté</div>'
            f'</div></div>',
            unsafe_allow_html=True,
        )

    col_back, col_out = st.sidebar.columns(2)
    with col_back:
        if st.button("🏠 Accueil", use_container_width=True, key="sidebar_home"):
            st.switch_page("main_app.py")
    with col_out:
        if st.button("🚪 Se déconnecter", use_container_width=True, key="sidebar_logout"):
            logout()

    st.markdown("---")
    st.markdown(
        '<div style="font-size:11px;color:#9d85b6;text-align:center;line-height:1.8">'
        '📡 Instagram · TikTok · YouTube<br>'
        '<span style="color:#cc8db3">© 2025 Salmverse</span></div>',
        unsafe_allow_html=True,
    )


# ═══════════════════════════════════════════════════════
#  HERO BANNER
# ═══════════════════════════════════════════════════════

# Replace the entire hero banner st.markdown block:

display_name = profile.get("display_name") or username
avatar_b64   = profile.get("avatar_b64")

# Build meta line safely — only non-empty fields
_meta_items = []
if profile.get("phone"): _meta_items.append(f'📞 {profile["phone"]}')
if profile.get("email"): _meta_items.append(f'📧 {profile["email"]}')
_meta_line = (
    f'<div style="font-size:11px;color:#9d85b6;margin-top:5px">'
    + "&nbsp;&nbsp;".join(_meta_items)
    + '</div>'
) if _meta_items else ""

_avatar_html = (
    f'<img src="{avatar_b64}" style="width:78px;height:78px;border-radius:50%;'
    f'object-fit:cover;border:3px solid rgba(246,165,192,0.55);'
    f'box-shadow:0 0 0 6px rgba(246,165,192,0.08)">'
    if avatar_b64 else
    f'<div class="avatar-initials" style="width:78px;height:78px;font-size:30px">'
    f'{display_name[0].upper()}</div>'
)

st.markdown(f"""
<div class="profile-hero">
  <div style="display:flex;align-items:center;gap:22px;flex-wrap:wrap">
    {_avatar_html}
    <div>
      <div style="font-family:'Sora',sans-serif;font-size:24px;font-weight:800;
                  color:#ffffff;line-height:1.2">{display_name}</div>
      <div style="font-size:12px;color:#cc8db3;margin-top:3px">@{username}</div>
      {_meta_line}
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════
#  TABS
# ═══════════════════════════════════════════════════════

tab_info, tab_avatar, tab_password = st.tabs([
    "✏️  Informations",
    "🖼️  Photo de profil",
    "🔒  Mot de passe",
])


# ───────────────────────────────────────────────────────
#  TAB 1 — INFORMATIONS
# ───────────────────────────────────────────────────────

with tab_info:

    st.markdown(
        '<p style="font-family:\'Sora\',sans-serif;font-size:11px;font-weight:700;'
        'color:#f6a5c0;text-transform:uppercase;letter-spacing:.09em;margin:18px 0 14px">',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="section-label">✏️ Informations personnelles</div>',
            unsafe_allow_html=True)

    col_l, col_r = st.columns(2)
    with col_l:
        new_display = st.text_input(
            "Nom d'affichage",
            value=profile.get("display_name", username),
            placeholder="Votre nom affiché…",
            key="inp_display_name",
        )
        new_phone = st.text_input(
            "📞 Téléphone",
            value=profile.get("phone", ""),
            placeholder="+216 XX XXX XXX",
            key="inp_phone",
        )
    with col_r:
        new_email = st.text_input(
            "📧 E-mail",
            value=profile.get("email", ""),
            placeholder="exemple@email.com",
            key="inp_email",
        )
        new_bio = st.text_area(
            "📝 Bio",
            value=profile.get("bio", ""),
            placeholder="Quelques mots sur vous…",
            height=107,
            key="inp_bio",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("💾 Enregistrer", type="primary", use_container_width=True, key="btn_save_info"):
        phone_ok, phone_clean = validate_phone(new_phone)
        if not phone_ok:
            st.markdown(f'<div class="pill-error">❌ {phone_clean}</div>', unsafe_allow_html=True)
        elif not new_display.strip():
            st.markdown('<div class="pill-error">❌ Le nom d\'affichage ne peut pas être vide.</div>',
                        unsafe_allow_html=True)
        else:
            ok, msg = save_profile(username, {
                "display_name": new_display.strip(),
                "email":        new_email.strip(),
                "phone":        phone_clean,
                "bio":          new_bio.strip(),
            })
            if ok:
                st.markdown(f'<div class="pill-success">✓ {msg}</div>', unsafe_allow_html=True)
                _refresh_profile()
                st.rerun()
            else:
                st.markdown(f'<div class="pill-error">❌ {msg}</div>', unsafe_allow_html=True)

    # ── Récapitulatif ──────────────────────────────────
    st.divider()

    _p = st.session_state["profile_data"]

    def _info_row(icon, label, value):
        val_html = (
            f'<span style="color:#ffffff;font-weight:600;font-size:12px">{value}</span>'
            if value else
            '<span style="color:#4b4b6b;font-style:italic;font-size:12px">Non renseigné</span>'
        )
        st.markdown(
            f'<div style="display:flex;align-items:center;gap:10px;'
            f'padding:7px 12px;border-radius:8px;margin-bottom:4px;'
            f'background:rgba(131,122,182,0.07);border:1px solid rgba(131,122,182,0.12)">'
            f'<span style="font-size:13px;width:20px;text-align:center">{icon}</span>'
            f'<span style="font-size:11px;color:#9d85b6;width:100px;flex-shrink:0">{label}</span>'
            f'{val_html}</div>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="section-label">📋 Récapitulatif</div>',
            unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    _info_row("👤", "Nom affiché",  _p.get("display_name"))
    _info_row("📧", "E-mail",       _p.get("email"))
    _info_row("📞", "Téléphone",    _p.get("phone"))

    if _p.get("bio"):
        st.markdown(
            f'<div style="background:rgba(131,122,182,0.07);'
            f'border:1px solid rgba(131,122,182,0.12);border-radius:8px;'
            f'padding:8px 12px;margin-top:4px;font-size:12px;color:#c4b5fd;line-height:1.7">'
            f'📝 {_p["bio"]}</div>',
            unsafe_allow_html=True,
        )

    if _p.get("updated_at"):
        st.markdown(
            f'<div style="font-size:10px;color:#4b4b6b;margin-top:10px;text-align:right">'
            f'Mis à jour le {_p["updated_at"][:19].replace("T", " à ")}</div>',
            unsafe_allow_html=True,
        )


# ───────────────────────────────────────────────────────
#  TAB 2 — PHOTO DE PROFIL
# ───────────────────────────────────────────────────────

with tab_avatar:

    st.markdown('<div class="section-label">🖼️ Photo de profil</div>',
            unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col_preview, col_upload = st.columns([1, 2])

    with col_preview:
        st.markdown(
            '<p style="font-size:11px;color:#9d85b6;font-weight:600;margin-bottom:8px">Aperçu actuel</p>',
            unsafe_allow_html=True,
        )
        current_avatar = st.session_state["profile_data"].get("avatar_b64")
        _dn = st.session_state["profile_data"].get("display_name") or username
        if current_avatar:
            st.markdown(
                f'<div style="text-align:center;margin:8px 0">'
                f'<img src="{current_avatar}" '
                f'style="width:120px;height:120px;border-radius:50%;object-fit:cover;'
                f'border:3px solid rgba(246,165,192,0.55);'
                f'box-shadow:0 0 0 8px rgba(246,165,192,0.08),0 8px 24px rgba(0,0,0,0.5)">'
                f'</div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f'<div style="text-align:center;margin:8px 0">'
                f'<div class="avatar-initials">{_dn[0].upper()}</div>'
                f'<div style="font-size:11px;color:#9d85b6;margin-top:8px">Aucune photo</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with col_upload:
        st.markdown(
            '<p style="font-size:11px;color:#9d85b6;font-weight:600;margin-bottom:8px">Nouvelle photo</p>',
            unsafe_allow_html=True,
        )
        uploaded = st.file_uploader(
            "Glissez une image (JPG, PNG — max 5 Mo)",
            type=["jpg", "jpeg", "png", "webp"],
            key="avatar_uploader",
            label_visibility="collapsed",
        )

        if uploaded:
            file_size_mb = uploaded.size / (1024 * 1024)
            if file_size_mb > 5:
                st.markdown(
                    '<div class="pill-error">❌ Fichier trop lourd (max 5 Mo).</div>',
                    unsafe_allow_html=True,
                )
            else:
                img_bytes = uploaded.read()
                mime      = uploaded.type or "image/jpeg"
                import base64 as _b64
                preview_b64 = _b64.b64encode(img_bytes).decode("utf-8")
                st.markdown(
                    f'<div style="margin:10px 0 6px;display:flex;align-items:center;gap:12px">'
                    f'<img src="data:{mime};base64,{preview_b64}" '
                    f'style="width:70px;height:70px;border-radius:50%;object-fit:cover;'
                    f'border:2px solid rgba(246,165,192,0.5)">'
                    f'<span style="font-size:11px;color:#9d85b6">Aperçu</span></div>',
                    unsafe_allow_html=True,
                )
                if st.button("✅ Définir comme photo", type="primary",
                             use_container_width=True, key="btn_save_avatar"):
                    ok, msg = save_avatar(username, img_bytes, mime)
                    if ok:
                        st.markdown(
                            '<div class="pill-success">✓ Photo mise à jour !</div>',
                            unsafe_allow_html=True,
                        )
                        _refresh_profile()
                        st.rerun()
                    else:
                        st.markdown(f'<div class="pill-error">❌ {msg}</div>',
                                    unsafe_allow_html=True)

    if st.session_state["profile_data"].get("avatar_b64"):
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Supprimer la photo de profil", key="btn_del_avatar"):
            ok, msg = save_profile(username, {"avatar_b64": None})
            if ok:
                st.markdown(
                    '<div class="pill-success">✓ Photo supprimée.</div>',
                    unsafe_allow_html=True,
                )
                _refresh_profile()
                st.rerun()

    st.divider()
    st.markdown(
        '<div style="font-size:11px;color:#6b7280;line-height:1.9">'
        '💡 <strong style="color:#9d85b6">Conseils</strong> — '
        'Format carré · JPG / PNG / WEBP · Max 5 Mo</div>',
        unsafe_allow_html=True,
    )


# ───────────────────────────────────────────────────────
#  TAB 3 — MOT DE PASSE
# ───────────────────────────────────────────────────────

with tab_password:

    st.markdown('<div class="section-label">🔒 Changer le mot de passe</div>',
            unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col_pw1, col_pw2 = st.columns(2)
    with col_pw1:
        old_pw  = st.text_input("Ancien mot de passe",      type="password", key="inp_old_pw")
        new_pw  = st.text_input("Nouveau mot de passe",     type="password", key="inp_new_pw")
        conf_pw = st.text_input("Confirmer le nouveau MDP", type="password", key="inp_conf_pw")

    with col_pw2:
        st.markdown(
    '<p style="font-size:10px;color:#6b7280;font-weight:600;'
    'text-transform:uppercase;letter-spacing:0.08em;margin-bottom:8px">'
    'Force du mot de passe</p>',
    unsafe_allow_html=True,
)
        if new_pw:
            checks = [
                (len(new_pw) >= 8,                                              "8+ caractères"),
                (any(c.isupper() for c in new_pw),                             "Majuscule"),
                (any(c.isdigit() for c in new_pw),                             "Chiffre"),
                (any(c in "!@#$%^&*()-_=+[]{}|;:',.<>?/`~" for c in new_pw), "Caractère spécial"),
                (len(new_pw) >= 12,                                             "12+ caractères"),
            ]
            score     = sum(ok for ok, _ in checks)
            colors    = ["#f87171", "#fb923c", "#facc15", "#4ade80", "#22c55e"]
            labels    = ["Très faible", "Faible", "Moyen", "Fort", "Très fort"]
            bar_color = colors[min(score - 1, 4)] if score > 0 else "#374151"
            bar_label = labels[min(score - 1, 4)] if score > 0 else "—"
            bar_pct   = int(score / 5 * 100)
            rows_html = "".join(
                f'<div style="font-size:11px;color:{"#4ade80" if ok else "#6b7280"};margin:2px 0">'
                f'{"✓" if ok else "○"} {label}</div>'
                for ok, label in checks
            )
            st.markdown(f"""
            <div style="margin:4px 0 10px">
              <div style="height:6px;background:rgba(255,255,255,0.08);
                          border-radius:99px;overflow:hidden;margin-bottom:6px">
                <div style="height:100%;width:{bar_pct}%;background:{bar_color};
                            border-radius:99px"></div>
              </div>
              <div style="font-size:11px;color:{bar_color};font-weight:600;
                          margin-bottom:8px">{bar_label}</div>
              {rows_html}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(
                '<div style="font-size:11px;color:#4b4b6b">Entrez un mot de passe…</div>',
                unsafe_allow_html=True,
            )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button("🔒 Changer le mot de passe", type="primary",
                 use_container_width=True, key="btn_change_pw"):
        ok, msg = change_password(username, old_pw, new_pw, conf_pw)
        if ok:
            st.markdown(f'<div class="pill-success">✓ {msg}</div>', unsafe_allow_html=True)
            st.balloons()
        else:
            st.markdown(f'<div class="pill-error">❌ {msg}</div>', unsafe_allow_html=True)

    st.divider()
    st.markdown(
        '<div style="font-size:11px;color:#6b7280;line-height:1.9">'
        '🛡️ <strong style="color:#9d85b6">Sécurité</strong> — '
        'Min. 8 caractères · Mélangez lettres, chiffres et symboles</div>',
        unsafe_allow_html=True,
    )
# ── Footer ─────────────────────────────────────────────
st.divider()
st.markdown(
    '<p style="color:#c4b5fd;font-size:12px;text-align:center;margin:0">'
    '© 2025 <strong style="color:#ffffff">Salmverse</strong> — Plateforme de Classification des Influenceurs Tunisiens</p>',
    unsafe_allow_html=True,
)