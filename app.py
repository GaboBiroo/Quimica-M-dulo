# -*- coding: utf-8 -*-
"""
Aplicação Flask - Visualizador de Estruturas Químicas
Servidor web para visualização de elementos e combinações químicas
Com dados biomédicos e farmacêuticos integrados
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from periodic_table import get_element, get_all_elements
from chemistry_engine import combine_elements
import json
import os

app = Flask(__name__)
CORS(app)

# Carregar dados biomédicos
BIOMEDICAL_DATA = {}
ALL_COMPOUNDS = {}
DETAILED_COMPOUNDS = {}

def load_biomedical_data():
    """Carrega todos os dados biomédicos dos arquivos JSON"""
    global BIOMEDICAL_DATA, ALL_COMPOUNDS, DETAILED_COMPOUNDS
    
    try:
        # Carregar elementos biomédicos
        from complete_elements_bio import COMPLETE_ELEMENT_DATA
        BIOMEDICAL_DATA = COMPLETE_ELEMENT_DATA
        print(f"[OK] Carregados {len(BIOMEDICAL_DATA)} elementos com dados biomedicos")
    except Exception as e:
        print(f"[AVISO] Erro ao carregar elementos biomedicos: {e}")
    
    try:
        # Carregar compostos binários
        if os.path.exists('all_compounds.json'):
            with open('all_compounds.json', 'r', encoding='utf-8') as f:
                ALL_COMPOUNDS = json.load(f)
            print(f"[OK] Carregados {len(ALL_COMPOUNDS)} compostos binarios")
    except Exception as e:
        print(f"[AVISO] Erro ao carregar compostos binarios: {e}")
    
    try:
        # Carregar compostos detalhados
        if os.path.exists('final_600_complete.json'):
            with open('final_600_complete.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                DETAILED_COMPOUNDS = {
                    'pharma': data.get('pharma', {}),
                    'bio': data.get('bio', {})
                }
            pharma_count = len(DETAILED_COMPOUNDS['pharma'])
            bio_count = len(DETAILED_COMPOUNDS['bio'])
            print(f"[OK] Carregados {pharma_count + bio_count} compostos detalhados")
            print(f"  - Farmaceuticos: {pharma_count}")
            print(f"  - Biomedicos: {bio_count}")
    except Exception as e:
        print(f"[AVISO] Erro ao carregar compostos detalhados: {e}")

# Carregar dados na inicialização
load_biomedical_data()

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/api/elements', methods=['GET'])
def get_elements():
    """Retorna todos os elementos da tabela periódica"""
    elements = get_all_elements()
    return jsonify(elements)

@app.route('/api/element/<symbol>', methods=['GET'])
def get_element_info(symbol):
    """Retorna informações de um elemento específico"""
    element = get_element(symbol)
    if element:
        return jsonify(element)
    else:
        return jsonify({'error': 'Elemento não encontrado'}), 404

@app.route('/api/combine', methods=['POST'])
def combine():
    """Combina dois elementos e retorna o composto formado"""
    data = request.get_json()
    
    if not data or 'element1' not in data or 'element2' not in data:
        return jsonify({'error': 'Elementos não especificados'}), 400
    
    symbol1 = data['element1']
    symbol2 = data['element2']
    
    # Verificar se os elementos existem
    elem1 = get_element(symbol1)
    elem2 = get_element(symbol2)
    
    if not elem1 or not elem2:
        return jsonify({'error': 'Um ou mais elementos não encontrados'}), 404
    
    # Combinar elementos
    result = combine_elements(symbol1, symbol2)
    
    if result:
        # Adicionar dados biomédicos se disponíveis
        formula = result.get('formula', '')
        if formula:
            biomedical = get_compound_biomedical(formula)
            if biomedical:
                result['biomedical'] = biomedical
        return jsonify(result)
    else:
        return jsonify({'error': 'Não foi possível combinar os elementos'}), 400

@app.route('/api/element/<symbol>/biomedical', methods=['GET'])
def get_element_biomedical(symbol):
    """Retorna dados biomédicos de um elemento"""
    if symbol in BIOMEDICAL_DATA:
        element_data = BIOMEDICAL_DATA[symbol]
        return jsonify({
            'symbol': symbol,
            'name': element_data.get('name', ''),
            'group': element_data.get('group', ''),
            'pharma_use': element_data.get('pharma', ''),
            'bio_use': element_data.get('bio', ''),
            'examples': element_data.get('examples', [])
        })
    else:
        return jsonify({'error': 'Dados biomédicos não encontrados'}), 404

@app.route('/api/compound/<formula>/biomedical', methods=['GET'])
def get_compound_biomedical_endpoint(formula):
    """Retorna dados biomédicos de um composto"""
    biomedical = get_compound_biomedical(formula)
    if biomedical:
        return jsonify(biomedical)
    else:
        return jsonify({'error': 'Dados biomédicos não encontrados'}), 404

def get_compound_biomedical(formula):
    """Função auxiliar para buscar dados biomédicos de um composto"""
    # Verificar se é composto detalhado (farmacêutico ou biomédico)
    if formula in DETAILED_COMPOUNDS.get('pharma', {}):
        compound = DETAILED_COMPOUNDS['pharma'][formula]
        return {
            'detailed': True,
            'priority': 'pharma',
            **compound
        }
    
    if formula in DETAILED_COMPOUNDS.get('bio', {}):
        compound = DETAILED_COMPOUNDS['bio'][formula]
        return {
            'detailed': True,
            'priority': 'bio',
            **compound
        }
    
    # Verificar compostos binários básicos
    if formula in ALL_COMPOUNDS:
        compound = ALL_COMPOUNDS[formula]
        return {
            'detailed': False,
            'name': compound.get('name', ''),
            'formula': formula,
            'elements': compound.get('elements', []),
            'uses': compound.get('uses', []),
            'examples': compound.get('examples', [])
        }
    
    return None

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Retorna estatísticas do banco de dados"""
    return jsonify({
        'elements': len(BIOMEDICAL_DATA),
        'compounds_total': len(ALL_COMPOUNDS),
        'compounds_detailed': len(DETAILED_COMPOUNDS.get('pharma', {})) + len(DETAILED_COMPOUNDS.get('bio', {})),
        'pharma_detailed': len(DETAILED_COMPOUNDS.get('pharma', {})),
        'bio_detailed': len(DETAILED_COMPOUNDS.get('bio', {}))
    })

if __name__ == '__main__':
    print("=" * 60)
    print("VISUALIZADOR DE ESTRUTURAS QUIMICAS")
    print("=" * 60)
    print("Servidor iniciado em: http://localhost:5000")
    print("Pressione Ctrl+C para encerrar")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
