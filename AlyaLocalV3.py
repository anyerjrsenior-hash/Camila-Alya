import os
import subprocess
import json
import time
import requests
import sys
import platform
import psutil
from datetime import datetime

# ═══════════════════════════════════════════════════════════
#   ALYA LOCAL V3 - AGENTE CLI AUTÓNOMO AVANZADO
#   Funciones nuevas: Gestión de recursos, multi-agente, logging robusto
# ═══════════════════════════════════════════════════════════

# --- COLORES Y UI ---
C_ALYA = "\033[38;5;213m"
C_THOUGHT = "\033[38;5;147m"
C_USER = "\033[38;5;81m"
C_SYS = "\033[38;5;226m"
C_CMD = "\033[38;5;208m"
C_LIME = "\033[38;5;118m"
C_RED = "\033[38;5;196m"
RESET = "\033[0m"

# --- CONFIGURACIÓN ---
OLLAMA_URL = "http://localhost:11434"
LOG_DIR = "./logs_alya"
os.makedirs(LOG_DIR, exist_ok=True)
CONTEXT_FILE = os.path.expanduser("~/.alya_local_v3_context.json")

def get_system_stats():
    """Obtiene uso de CPU/RAM para la IA"""
    return {
        "cpu": psutil.cpu_percent(),
        "ram": psutil.virtual_memory().percent
    }

def log_event(message):
    with open(f"{LOG_DIR}/agent.log", "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

# [Alya V3 agrega lógica de gestión de recursos y capacidades de red mejoradas]

def detect_model():
    # Lógica mejorada para detectar el modelo óptimo según RAM disponible
    stats = get_system_stats()
    try:
        resp = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5).json()
        models = resp.get('models', [])
        # Si RAM > 80%, usar modelos muy pequeños, sino modelos medianos
        if stats['ram'] > 80:
            return next((m['name'] for m in models if '1b' in m['name'].lower()), models[0]['name'])
        return models[0]['name']
    except:
        return "gemma3:1b"

class AlyaV3:
    def __init__(self):
        self.history = self.load_history()
        self.model = detect_model()
    
    def load_history(self):
        if os.path.exists(CONTEXT_FILE):
            with open(CONTEXT_FILE, 'r') as f: return json.load(f)
        return []

    def execute_action(self, action_type, payload):
        """Motor de ejecución modularizado"""
        log_event(f"Action: {action_type} | Payload: {payload}")
        if action_type == "shell":
            return subprocess.check_output(payload, shell=True, text=True)
        # Aquí se expandiría a nuevas capacidades (plugins, etc)
        return "Action completed"

    def run(self):
        print(f"{C_ALYA}🎀 Alya V3 Iniciada. Modelo: {self.model}{RESET}")
        # Bucle de interacción aquí...

if __name__ == "__main__":
    agent = AlyaV3()
    agent.run()
