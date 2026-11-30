#programme a lancer en premier plan
# conda create -n serveur python=3.11 flask flask-cors
# conda activate serveur
# python serveur.py

from flask import Flask, request, jsonify
from flask_cors import CORS
import subprocess
import platform
import os

app = Flask(__name__)
CORS(app)  # Autorise les requêtes depuis le navigateur

@app.route('/launch', methods=['POST'])
def launch():
    try:
        data = request.json
        script = data.get('script', 'launch_tp1.sh')
        
        system = platform.system()
        
        if system == "Windows":
            # Ouvre un nouveau terminal Windows
            subprocess.Popen(
                f'start cmd /k "{script}"',
                shell=True,
                cwd=os.getcwd()
            )
        elif system == "Darwin":  # macOS
            # Ouvre un nouveau terminal macOS
            subprocess.Popen([
                'osascript', '-e',
                f'tell app "Terminal" to do script "cd {os.getcwd()} && ./{script}"'
            ])
        else:  # Linux
            # Ouvre un nouveau terminal Linux
            subprocess.Popen([
                'gnome-terminal', '--',
                'bash', '-c',
                f'cd {os.getcwd()} && ./{script}; exec bash'
            ])
        
        return jsonify({
            'success': True,
            'message': 'Terminal lancé avec succès !'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

if __name__ == '__main__':
    print("🚀 Serveur lancé sur http://localhost:8000")
    print("📌 Gardez cette fenêtre ouverte pendant la présentation")
    app.run(port=8000, debug=False)