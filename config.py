"""
Configuración global: colores, tokens, rutas, funciones de config.
"""

import os
import json
from pathlib import Path

# ── Configuración Telegram ─────────────────────────────────────────────────────
TELEGRAM_TOKEN   = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")
CONFIG_FILE = Path(__file__).parent / "asistqr_config.json"

def cargar_config():
    """Carga configuración desde archivo JSON (excluido de git)."""
    global TELEGRAM_TOKEN, TELEGRAM_CHAT_ID
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                cfg = json.load(f)
                TELEGRAM_TOKEN = cfg.get("token", TELEGRAM_TOKEN)
                TELEGRAM_CHAT_ID = cfg.get("chat_id", TELEGRAM_CHAT_ID)
        except Exception:
            pass

def guardar_config():
    """Guarda configuración en archivo JSON."""
    try:
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump({"token": TELEGRAM_TOKEN, "chat_id": TELEGRAM_CHAT_ID}, f, indent=2)
    except Exception:
        pass

# ── Paleta de colores ──────────────────────────────────────────────────────────
COLORS = {
    "bg":        "#F5F7FA",
    "sidebar":   "#1A2340",
    "sidebar_h": "#253358",
    "accent":    "#3B82F6",
    "accent2":   "#10B981",
    "danger":    "#EF4444",
    "warn":      "#F59E0B",
    "white":     "#FFFFFF",
    "card":      "#FFFFFF",
    "border":    "#E2E8F0",
    "text":      "#1E293B",
    "text2":     "#64748B",
    "text_sid":  "#CBD5E1",
    "text_sid_a":"#FFFFFF",
    "presente":  "#DCFCE7",
    "presente_t":"#166534",
    "tarde":     "#FEF9C3",
    "tarde_t":   "#854D0E",
    "ausente":   "#FEE2E2",
    "ausente_t": "#991B1B",
}

# Alias corto para compatibilidad
C = COLORS
