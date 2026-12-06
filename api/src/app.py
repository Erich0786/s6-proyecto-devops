import os
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos administrativos
DOCUMENTOS = [
    {"id": 1, "titulo": "Manual de Procedimientos Administrativos v2.1", "categoria": "Normativa", "estado": "Vigente"},
    {"id": 2, "titulo": "Protocolo de Seguridad Operacional 2026", "categoria": "Seguridad", "estado": "Vigente"},
    {"id": 3, "titulo": "Política de Control de Versiones Documentales", "categoria": "Gestión", "estado": "Vigente"},
    {"id": 4, "titulo": "Guía de Inducción Unidad Administrativa", "categoria": "Recursos Humanos", "estado": "En revisión"}
]

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        "status": "healthy",
        "service": "api-catalogo-documentos",
        "environment": os.getenv("APP_ENV", "local")
    }), 200

@app.route('/api/documentos', methods=['GET'])
def get_documentos():
    return jsonify({
        "total": len(DOCUMENTOS),
        "documentos": DOCUMENTOS
    }), 200

if __name__ == '__main__':
    port = int(os.getenv("API_PORT", 5000))
    app.run(host='0.0.0.0', port=port)