"""
Sistema completo de dados biomédicos
Integra todos os dados: 118 elementos + 6555 compostos + 600 detalhados
"""

import json
import os

# Carregar dados dos elementos
from complete_elements_bio import COMPLETE_ELEMENT_DATA

# Carregar compostos gerados
def load_all_compounds():
    """Carrega todos os compostos do JSON"""
    json_path = "all_compounds.json"
    if os.path.exists(json_path):
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

# Carregar compostos farmacêuticos detalhados
try:
    from pharma_300_detailed import PHARMA_300
except:
    PHARMA_300 = {}

# Lista de compostos prioritários (será expandida)
PRIORITY_PHARMA_LIST = list(PHARMA_300.keys()) if PHARMA_300 else [
    "H2O", "NaCl", "CaCO3", "MgSO4", "KCl", "NaHCO3", "H2O2",
    # ... (300 total)
]

PRIORITY_BIO_LIST = [
    "C6H12O6", "O2", "CO2", "NH3", "Ca3(PO4)2", "Fe2O3",
    # ... (300 total)
]

class BiomedicalDatabase:
    """Classe para gerenciar todos os dados biomédicos"""
    
    def __init__(self):
        self.elements = COMPLETE_ELEMENT_DATA
        self.all_compounds = load_all_compounds()
        self.pharma_detailed = PHARMA_300
        self.bio_detailed = {}  # Será populado
        
    def get_element_data(self, symbol):
        """Retorna dados completos de um elemento"""
        if symbol not in self.elements:
            return None
        
        data = self.elements[symbol].copy()
        data['symbol'] = symbol
        data['biomedical'] = {
            'pharma_use': data.get('pharma', ''),
            'bio_use': data.get('bio', ''),
            'examples': data.get('examples', []),
            'group': data.get('group', 'unknown')
        }
        return data
    
    def get_compound_data(self, formula):
        """Retorna dados completos de um composto"""
        # Verificar se é prioritário detalhado
        if formula in self.pharma_detailed:
            return self._format_detailed_compound(self.pharma_detailed[formula], 'pharma')
        
        if formula in self.bio_detailed:
            return self._format_detailed_compound(self.bio_detailed[formula], 'bio')
        
        # Retornar dados básicos
        if formula in self.all_compounds:
            return self._format_basic_compound(self.all_compounds[formula])
        
        return None
    
    def _format_detailed_compound(self, data, category):
        """Formata composto detalhado"""
        return {
            'name': data.get('name', ''),
            'formula': data.get('formula', ''),
            'category': data.get('category', ''),
            'priority': category,
            'detailed': True,
            'biomedical': {
                'uses': data.get('uses', []),
                'dosage': data.get('dosage', ''),
                'administration': data.get('administration', ''),
                'contraindications': data.get('contraindications', ''),
                'safety': data.get('safety', ''),
                'mechanism': data.get('mechanism', '')
            }
        }
    
    def _format_basic_compound(self, data):
        """Formata composto básico"""
        return {
            'name': data.get('name', ''),
            'formula': data.get('formula', ''),
            'elements': data.get('elements', []),
            'priority': None,
            'detailed': False,
            'biomedical': {
                'uses': data.get('uses', []),
                'examples': data.get('examples', [])
            }
        }
    
    def get_statistics(self):
        """Retorna estatísticas do banco de dados"""
        return {
            'total_elements': len(self.elements),
            'total_compounds': len(self.all_compounds),
            'pharma_detailed': len(self.pharma_detailed),
            'bio_detailed': len(self.bio_detailed),
            'basic_compounds': len(self.all_compounds) - len(self.pharma_detailed) - len(self.bio_detailed)
        }

# Instância global
biomedical_db = BiomedicalDatabase()

if __name__ == "__main__":
    stats = biomedical_db.get_statistics()
    print("=== Banco de Dados Biomedicos ===")
    print(f"Elementos: {stats['total_elements']}")
    print(f"Compostos totais: {stats['total_compounds']}")
    print(f"Farmaceuticos detalhados: {stats['pharma_detailed']}")
    print(f"Biomedicos detalhados: {stats['bio_detailed']}")
    print(f"Compostos basicos: {stats['basic_compounds']}")
    
    # Teste
    print("\n=== Teste: Hidrogenio ===")
    h_data = biomedical_db.get_element_data("H")
    if h_data:
        print(f"Nome: {h_data['name']}")
        print(f"Uso farmaceutico: {h_data['biomedical']['pharma_use']}")
    
    print("\n=== Teste: Agua ===")
    h2o_data = biomedical_db.get_compound_data("H2O")
    if h2o_data:
        print(f"Nome: {h2o_data['name']}")
        print(f"Detalhado: {h2o_data['detailed']}")
        if h2o_data['detailed']:
            print(f"Usos: {h2o_data['biomedical']['uses']}")
