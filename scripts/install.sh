#!/bin/bash
set -e

echo "=== Installation de Lunux ==="

# 1. Rendre les commandes exécutables et les installer dans le système
chmod +x scripts/MAJ scripts/securite
sudo cp scripts/MAJ /usr/local/bin/MAJ
sudo cp scripts/securite /usr/local/bin/securite

# 2. Copier les applications et la config GUI
sudo mkdir -p /opt/lunux/apps /opt/lunux/gui
sudo cp -r apps/* /opt/lunux/apps/
sudo cp -r gui/* /opt/lunux/gui/

echo "[OK] Lunux installé !"
echo "Commandes disponibles dans le terminal : MAJ et sudo securite"
