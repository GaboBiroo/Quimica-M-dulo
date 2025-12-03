# -*- coding: utf-8 -*-
"""
Módulo de Química Orgânica
Suporte para compostos orgânicos, cadeias carbônicas e grupos funcionais
"""

class OrganicCompound:
    """Representa um composto orgânico"""
    
    def __init__(self, carbons, hydrogens, functional_groups=None):
        self.carbons = carbons
        self.hydrogens = hydrogens
        self.functional_groups = functional_groups or []
        self.bonds = []  # Lista de ligações (simples, dupla, tripla)
    
    def get_formula(self):
        """Retorna a fórmula molecular"""
        formula = f"C{self.carbons}" if self.carbons > 1 else "C"
        if self.hydrogens > 0:
            formula += f"H{self.hydrogens}" if self.hydrogens > 1 else "H"
        
        # Adicionar outros átomos dos grupos funcionais
        for group in self.functional_groups:
            if 'O' in group:
                formula += "O"
            if 'N' in group:
                formula += "N"
        
        return formula
    
    def get_name(self):
        """Retorna o nome IUPAC do composto"""
        # Prefixos para número de carbonos
        prefixes = {
            1: 'met', 2: 'et', 3: 'prop', 4: 'but', 5: 'pent',
            6: 'hex', 7: 'hept', 8: 'oct', 9: 'non', 10: 'dec'
        }
        
        base_name = prefixes.get(self.carbons, f'C{self.carbons}')
        
        # Determinar sufixo baseado em ligações e grupos funcionais
        if 'OH' in self.functional_groups:
            return f"{base_name}anol"
        elif 'CHO' in self.functional_groups:
            return f"{base_name}anal"
        elif 'COOH' in self.functional_groups:
            return f"ácido {base_name}anoico"
        elif 'NH2' in self.functional_groups:
            return f"{base_name}anamina"
        elif any(b == 'triple' for b in self.bonds):
            return f"{base_name}ino"
        elif any(b == 'double' for b in self.bonds):
            return f"{base_name}eno"
        else:
            return f"{base_name}ano"

# Funções auxiliares para criar compostos comuns
def create_alkane(n):
    """Cria um alcano (CnH2n+2)"""
    return OrganicCompound(carbons=n, hydrogens=2*n+2)

def create_alkene(n):
    """Cria um alceno (CnH2n)"""
    compound = OrganicCompound(carbons=n, hydrogens=2*n)
    compound.bonds = ['double']
    return compound

def create_alkyne(n):
    """Cria um alcino (CnH2n-2)"""
    compound = OrganicCompound(carbons=n, hydrogens=2*n-2)
    compound.bonds = ['triple']
    return compound

def create_alcohol(n):
    """Cria um álcool (CnH2n+1OH)"""
    compound = OrganicCompound(carbons=n, hydrogens=2*n+2)
    compound.functional_groups = ['OH']
    return compound

def create_aldehyde(n):
    """Cria um aldeído (CnH2nO)"""
    compound = OrganicCompound(carbons=n, hydrogens=2*n)
    compound.functional_groups = ['CHO']
    return compound

def create_carboxylic_acid(n):
    """Cria um ácido carboxílico (CnH2nO2)"""
    compound = OrganicCompound(carbons=n, hydrogens=2*n)
    compound.functional_groups = ['COOH']
    return compound

# Compostos orgânicos conhecidos
KNOWN_ORGANIC_COMPOUNDS = {
    'CH4': {'name': 'Metano', 'type': 'alcano', 'carbons': 1},
    'C2H6': {'name': 'Etano', 'type': 'alcano', 'carbons': 2},
    'C3H8': {'name': 'Propano', 'type': 'alcano', 'carbons': 3},
    'C4H10': {'name': 'Butano', 'type': 'alcano', 'carbons': 4},
    'C2H4': {'name': 'Eteno (Etileno)', 'type': 'alceno', 'carbons': 2},
    'C3H6': {'name': 'Propeno', 'type': 'alceno', 'carbons': 3},
    'C2H2': {'name': 'Etino (Acetileno)', 'type': 'alcino', 'carbons': 2},
    'CH3OH': {'name': 'Metanol', 'type': 'álcool', 'carbons': 1},
    'C2H5OH': {'name': 'Etanol', 'type': 'álcool', 'carbons': 2},
    'CH3CHO': {'name': 'Etanal (Acetaldeído)', 'type': 'aldeído', 'carbons': 2},
    'CH3COOH': {'name': 'Ácido Etanoico (Ácido Acético)', 'type': 'ácido carboxílico', 'carbons': 2},
    'C6H6': {'name': 'Benzeno', 'type': 'aromático', 'carbons': 6},
    'C6H12O6': {'name': 'Glicose', 'type': 'carboidrato', 'carbons': 6},
}

def get_organic_compound(formula):
    """Retorna informações sobre um composto orgânico conhecido"""
    return KNOWN_ORGANIC_COMPOUNDS.get(formula)
