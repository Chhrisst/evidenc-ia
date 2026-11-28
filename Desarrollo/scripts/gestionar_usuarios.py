#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script Administrativo: Gestión de Usuarios y Restablecimiento de Contraseñas
Compatible con Base de Datos Local (SQLite) y Producción (Oracle Cloud VPS / PostgreSQL)
"""

import sys
import os
import argparse
import bcrypt
import subprocess

try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# Ruta clave SSH por defecto
SSH_KEY_PATH = r"C:\Users\Christ\Documents\Servers\Oracle Cloud\Keys\Private Key\ssh-key-2026-09-24.key"
VPS_HOST = "ubuntu@150.136.172.213"
LOCAL_DB_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "webapp", "data", "app_data.db"))

def hash_password(password: str) -> str:
    pwd_bytes = password.encode('utf-8')[:72]
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(pwd_bytes, salt).decode('utf-8')

# ==============================================================================
# GESTIÓN EN BASE DE DATOS LOCAL (SQLite)
# ==============================================================================
def listar_local():
    import sqlite3
    if not os.path.exists(LOCAL_DB_PATH):
        print(f"[!] Base de datos local no encontrada en: {LOCAL_DB_PATH}")
        return
    con = sqlite3.connect(LOCAL_DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT id, nombre, username, email, plan, tokens_restantes, created_at FROM users")
    filas = cur.fetchall()
    con.close()

    print("\n--- USUARIOS EN BASE DE DATOS LOCAL (SQLite) ---")
    print(f"{'ID':<4} | {'Nombre':<22} | {'Username':<16} | {'Email':<30} | {'Plan':<8} | {'Tokens':<10}")
    print("-" * 105)
    for f in filas:
        u_name = f[2] if f[2] else "-"
        print(f"{f[0]:<4} | {f[1]:<22} | {u_name:<16} | {f[3]:<30} | {f[4]:<8} | {f[5]:<10}")
    print("-" * 105)

def resetear_local(identificador: str, nueva_pass: str):
    import sqlite3
    if not os.path.exists(LOCAL_DB_PATH):
        print(f"[!] Base de datos local no encontrada en: {LOCAL_DB_PATH}")
        return False
    h = hash_password(nueva_pass)
    con = sqlite3.connect(LOCAL_DB_PATH)
    cur = con.cursor()
    cur.execute(
        "UPDATE users SET password_hash = ? WHERE username = ? OR email = ?",
        (h, identificador, identificador)
    )
    afectados = cur.rowcount
    con.commit()
    con.close()
    if afectados > 0:
        print(f"[✓] LOCAL: Contraseña actualizada con éxito para '{identificador}' -> '{nueva_pass}'")
        return True
    else:
        print(f"[!] LOCAL: No se encontró ningún usuario con username o email '{identificador}'.")
        return False

# ==============================================================================
# GESTIÓN EN SERVIDOR NUBE (Oracle Cloud VPS / PostgreSQL capstone_db)
# ==============================================================================
def listar_remoto(key_path=SSH_KEY_PATH):
    cmd = [
        "ssh", "-i", key_path,
        "-o", "StrictHostKeyChecking=accept-new",
        VPS_HOST,
        'docker exec capstone_db psql -U admin_capstone -d capstone_documentos -c "SELECT id, nombre, username, email, plan, tokens_restantes, created_at FROM users;"'
    ]
    print("\n--- USUARIOS EN PRODUCCIÓN (Oracle VPS PostgreSQL) ---")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0:
        print(res.stdout)
    else:
        print(f"[!] Error conectando al servidor: {res.stderr}")

def resetear_remoto(identificador: str, nueva_pass: str, key_path=SSH_KEY_PATH):
    h = hash_password(nueva_pass)
    # Escapar comillas en la consulta SQL
    sql = f"UPDATE users SET password_hash = '{h}' WHERE username = '{identificador}' OR email = '{identificador}';"
    cmd = [
        "ssh", "-i", key_path,
        "-o", "StrictHostKeyChecking=accept-new",
        VPS_HOST,
        f'docker exec capstone_db psql -U admin_capstone -d capstone_documentos -c "{sql}"'
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode == 0 and "UPDATE 1" in res.stdout:
        print(f"[✓] PRODUCCIÓN (VPS): Contraseña actualizada con éxito para '{identificador}' -> '{nueva_pass}'")
        return True
    elif res.returncode == 0 and "UPDATE 0" in res.stdout:
        print(f"[!] PRODUCCIÓN (VPS): No se encontró ningún usuario con username o email '{identificador}'.")
        return False
    else:
        print(f"[!] Error al ejecutar reset remoto: {res.stderr or res.stdout}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Gestor de Usuarios y Contraseñas - Plataforma Capstone")
    parser.add_argument("--listar", action="store_true", help="Listar usuarios registrados")
    parser.add_argument("--prod", action="store_true", help="Operar sobre el servidor de producción VPS (por defecto opera local)")
    parser.add_argument("--reset", type=str, help="Username o Email del usuario cuya contraseña se desea cambiar")
    parser.add_argument("--password", type=str, help="Nueva contraseña a asignar")
    parser.add_argument("--key", type=str, default=SSH_KEY_PATH, help="Ruta de la clave privada SSH para el VPS")

    args = parser.parse_args()

    if args.listar:
        if args.prod:
            listar_remoto(args.key)
        else:
            listar_local()
    elif args.reset:
        if not args.password:
            print("[!] Debes especificar la nueva contraseña con el parámetro --password <nueva_clave>")
            sys.exit(1)
        if args.prod:
            resetear_remoto(args.reset, args.password, args.key)
        else:
            resetear_local(args.reset, args.password)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
