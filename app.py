"""
MegaAIHub - Smart expense tracking with receipt scanning
Built with AI Trend App Builder
"""

from flask import Flask, render_template, jsonify, request
import os
from datetime import datetime

app = Flask(____name____)

@app.route('/')
def home():
    return jsonify({
        'app': 'MegaAIHub',
        'description': 'Smart expense tracking with receipt scanning',
        'status': 'running',
        'built_at': '2026-02-14 09:00:16'
    })

@app.route('/api/trend')
def get_trend():
    return jsonify({
        'topic': 'AI Expense Tracker',
        'keywords': ["finance AI","receipt scanner","budget"]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
