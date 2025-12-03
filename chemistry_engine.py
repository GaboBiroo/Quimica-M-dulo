# -*- coding: utf-8 -*-
"""
Motor de Química - Regras de combinação de elementos
Implementa lógica para combinar elementos e gerar compostos químicos
"""

from periodic_table import get_element

# Banco de dados de compostos conhecidos
KNOWN_COMPOUNDS = {
    ('H', 'O'): {
        'formula': 'H₂O',
        'name': 'Água',
        'ratio': (2, 1),
        'bond_type': 'covalent',
        'description': 'Composto essencial para a vida'
    },
    ('Na', 'Cl'): {
        'formula': 'NaCl',
        'name': 'Cloreto de Sódio',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Sal de cozinha'
    },
    ('H', 'Cl'): {
        'formula': 'HCl',
        'name': 'Ácido Clorídrico',
        'ratio': (1, 1),
        'bond_type': 'covalent',
        'description': 'Ácido forte'
    },
    ('C', 'O'): {
        'formula': 'CO₂',
        'name': 'Dióxido de Carbono',
        'ratio': (1, 2),
        'bond_type': 'covalent',
        'description': 'Gás produzido na respiração'
    },
    ('N', 'H'): {
        'formula': 'NH₃',
        'name': 'Amônia',
        'ratio': (1, 3),
        'bond_type': 'covalent',
        'description': 'Composto nitrogenado básico'
    },
    ('Ca', 'O'): {
        'formula': 'CaO',
        'name': 'Óxido de Cálcio',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Cal viva'
    },
    ('Mg', 'O'): {
        'formula': 'MgO',
        'name': 'Óxido de Magnésio',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Usado em antiácidos'
    },
    ('Fe', 'O'): {
        'formula': 'Fe₂O₃',
        'name': 'Óxido de Ferro III',
        'ratio': (2, 3),
        'bond_type': 'ionic',
        'description': 'Ferrugem'
    },
    ('K', 'Cl'): {
        'formula': 'KCl',
        'name': 'Cloreto de Potássio',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Usado em fertilizantes'
    },
    ('H', 'N'): {
        'formula': 'NH₃',
        'name': 'Amônia',
        'ratio': (3, 1),
        'bond_type': 'covalent',
        'description': 'Composto nitrogenado básico'
    },
    ('H', 'S'): {
        'formula': 'H₂S',
        'name': 'Sulfeto de Hidrogênio',
        'ratio': (2, 1),
        'bond_type': 'covalent',
        'description': 'Gás com odor de ovo podre'
    },
    ('Na', 'O'): {
        'formula': 'Na₂O',
        'name': 'Óxido de Sódio',
        'ratio': (2, 1),
        'bond_type': 'ionic',
        'description': 'Óxido básico'
    },
    ('Al', 'O'): {
        'formula': 'Al₂O₃',
        'name': 'Óxido de Alumínio',
        'ratio': (2, 3),
        'bond_type': 'ionic',
        'description': 'Alumina'
    },
    ('Cu', 'O'): {
        'formula': 'CuO',
        'name': 'Óxido de Cobre II',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Óxido cúprico'
    },
    ('Zn', 'O'): {
        'formula': 'ZnO',
        'name': 'Óxido de Zinco',
        'ratio': (1, 1),
        'bond_type': 'ionic',
        'description': 'Usado em protetores solares'
    },
    ('Ca', 'Cl'): {
        'formula': 'CaCl₂',
        'name': 'Cloreto de Cálcio',
        'ratio': (1, 2),
        'bond_type': 'ionic',
        'description': 'Dessecante'
    },
    ('Mg', 'Cl'): {
        'formula': 'MgCl₂',
        'name': 'Cloreto de Magnésio',
        'ratio': (1, 2),
        'bond_type': 'ionic',
        'description': 'Suplemento mineral'
    },
}

def get_mdc(a, b):
    """Calcula o máximo divisor comum"""
    while b:
        a, b = b, a % b
    return a

def simplify_ratio(ratio1, ratio2):
    """Simplifica a proporção entre dois números"""
    divisor = get_mdc(ratio1, ratio2)
    return (ratio1 // divisor, ratio2 // divisor)

def determine_bond_type(elem1, elem2):
    """Determina o tipo de ligação entre dois elementos"""
    diff = abs(elem1['electronegativity'] - elem2['electronegativity'])
    
    if diff > 1.7:
        return 'ionic'
    elif diff > 0:
        return 'covalent-polar'
    else:
        return 'covalent'

def generate_compound_name(symbol1, symbol2, ratio1, ratio2, bond_type):
    """Gera o nome do composto baseado nos elementos e tipo de ligação"""
    elem1 = get_element(symbol1)
    elem2 = get_element(symbol2)
    
    if bond_type == 'ionic':
        # Para ligações iônicas: [nome do cátion] + [nome do ânion com sufixo]
        if elem1['electronegativity'] < elem2['electronegativity']:
            cation = elem1['name']
            anion = elem2['name']
            
            # Sufixos para ânions comuns
            if symbol2 == 'O':
                anion_suffix = 'Óxido'
            elif symbol2 == 'Cl':
                anion_suffix = 'Cloreto'
            elif symbol2 == 'Br':
                anion_suffix = 'Brometo'
            elif symbol2 == 'I':
                anion_suffix = 'Iodeto'
            elif symbol2 == 'S':
                anion_suffix = 'Sulfeto'
            else:
                anion_suffix = f'{anion}eto'
            
            return f'{anion_suffix} de {cation}'
        else:
            cation = elem2['name']
            anion = elem1['name']
            
            if symbol1 == 'O':
                anion_suffix = 'Óxido'
            elif symbol1 == 'Cl':
                anion_suffix = 'Cloreto'
            else:
                anion_suffix = f'{anion}eto'
            
            return f'{anion_suffix} de {cation}'
    else:
        # Para ligações covalentes: usar prefixos gregos
        prefixes = ['', 'mono', 'di', 'tri', 'tetra', 'penta', 'hexa', 'hepta', 'octa']
        
        prefix1 = prefixes[ratio1] if ratio1 > 1 else ''
        prefix2 = prefixes[ratio2] if ratio2 > 0 else ''
        
        return f'{prefix1}{elem1["name"].lower()}{prefix2}{elem2["name"].lower()}'

def format_formula(symbol1, symbol2, ratio1, ratio2):
    """Formata a fórmula química com subscripts Unicode"""
    subscripts = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
    
    formula = symbol1
    if ratio1 > 1:
        formula += str(ratio1).translate(subscripts)
    
    formula += symbol2
    if ratio2 > 1:
        formula += str(ratio2).translate(subscripts)
    
    return formula

def combine_elements(symbol1, symbol2):
    """
    Combina dois elementos e retorna informações sobre o composto formado
    """
    # Normalizar ordem (verificar ambas as direções no banco de dados)
    compound_key = tuple(sorted([symbol1, symbol2]))
    reverse_key = (symbol2, symbol1) if (symbol2, symbol1) in KNOWN_COMPOUNDS else None
    
    # Verificar se é um composto conhecido
    if compound_key in KNOWN_COMPOUNDS:
        compound = KNOWN_COMPOUNDS[compound_key]
        elem1 = get_element(symbol1)
        elem2 = get_element(symbol2)
        
        return {
            'formula': compound['formula'],
            'name': compound['name'],
            'elements': [
                {'symbol': symbol1, 'name': elem1['name'], 'count': compound['ratio'][0]},
                {'symbol': symbol2, 'name': elem2['name'], 'count': compound['ratio'][1]}
            ],
            'bond_type': compound['bond_type'],
            'description': compound['description'],
            'known': True
        }
    elif reverse_key and reverse_key in KNOWN_COMPOUNDS:
        compound = KNOWN_COMPOUNDS[reverse_key]
        elem1 = get_element(symbol1)
        elem2 = get_element(symbol2)
        
        return {
            'formula': compound['formula'],
            'name': compound['name'],
            'elements': [
                {'symbol': symbol2, 'name': elem2['name'], 'count': compound['ratio'][0]},
                {'symbol': symbol1, 'name': elem1['name'], 'count': compound['ratio'][1]}
            ],
            'bond_type': compound['bond_type'],
            'description': compound['description'],
            'known': True
        }
    
    # Se não for conhecido, calcular baseado em valência
    elem1 = get_element(symbol1)
    elem2 = get_element(symbol2)
    
    if not elem1 or not elem2:
        return None
    
    # Usar primeira valência de cada elemento
    val1 = elem1['valence'][0]
    val2 = elem2['valence'][0]
    
    # Gases nobres não formam compostos facilmente
    if val1 == 0 or val2 == 0:
        return {
            'error': 'Gases nobres não formam compostos facilmente',
            'known': False
        }
    
    # Calcular proporção baseada em valência
    ratio1, ratio2 = simplify_ratio(val2, val1)
    
    # Determinar tipo de ligação
    bond_type = determine_bond_type(elem1, elem2)
    
    # Gerar nome
    name = generate_compound_name(symbol1, symbol2, ratio1, ratio2, bond_type)
    
    # Formatar fórmula
    formula = format_formula(symbol1, symbol2, ratio1, ratio2)
    
    return {
        'formula': formula,
        'name': name,
        'elements': [
            {'symbol': symbol1, 'name': elem1['name'], 'count': ratio1},
            {'symbol': symbol2, 'name': elem2['name'], 'count': ratio2}
        ],
        'bond_type': bond_type,
        'description': 'Composto teórico baseado em valência',
        'known': False
    }
