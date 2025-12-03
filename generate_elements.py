# -*- coding: utf-8 -*-
"""
Script para gerar dados completos da tabela periódica (118 elementos)
"""

def generate_complete_periodic_table():
    """Gera dicionário com todos os 118 elementos"""
    
    # Dados completos dos 118 elementos
    elements_data = [
        # Período 1
        (1, 'H', 'Hidrogênio', 1.008, [1], 2.20, [1], 1, 1, 'non-metal'),
        (2, 'He', 'Hélio', 4.003, [0], 0, [2], 18, 1, 'noble-gas'),
        
        # Período 2
        (3, 'Li', 'Lítio', 6.941, [1], 0.98, [2, 1], 1, 2, 'alkali-metal'),
        (4, 'Be', 'Berílio', 9.012, [2], 1.57, [2, 2], 2, 2, 'alkaline-earth-metal'),
        (5, 'B', 'Boro', 10.811, [3], 2.04, [2, 3], 13, 2, 'metalloid'),
        (6, 'C', 'Carbono', 12.011, [4, 2], 2.55, [2, 4], 14, 2, 'non-metal'),
        (7, 'N', 'Nitrogênio', 14.007, [3, 5], 3.04, [2, 5], 15, 2, 'non-metal'),
        (8, 'O', 'Oxigênio', 15.999, [2], 3.44, [2, 6], 16, 2, 'non-metal'),
        (9, 'F', 'Flúor', 18.998, [1], 3.98, [2, 7], 17, 2, 'halogen'),
        (10, 'Ne', 'Neônio', 20.180, [0], 0, [2, 8], 18, 2, 'noble-gas'),
        
        # Período 3
        (11, 'Na', 'Sódio', 22.990, [1], 0.93, [2, 8, 1], 1, 3, 'alkali-metal'),
        (12, 'Mg', 'Magnésio', 24.305, [2], 1.31, [2, 8, 2], 2, 3, 'alkaline-earth-metal'),
        (13, 'Al', 'Alumínio', 26.982, [3], 1.61, [2, 8, 3], 13, 3, 'post-transition-metal'),
        (14, 'Si', 'Silício', 28.086, [4], 1.90, [2, 8, 4], 14, 3, 'metalloid'),
        (15, 'P', 'Fósforo', 30.974, [3, 5], 2.19, [2, 8, 5], 15, 3, 'non-metal'),
        (16, 'S', 'Enxofre', 32.065, [2, 4, 6], 2.58, [2, 8, 6], 16, 3, 'non-metal'),
        (17, 'Cl', 'Cloro', 35.453, [1, 3, 5, 7], 3.16, [2, 8, 7], 17, 3, 'halogen'),
        (18, 'Ar', 'Argônio', 39.948, [0], 0, [2, 8, 8], 18, 3, 'noble-gas'),
        
        # Período 4
        (19, 'K', 'Potássio', 39.098, [1], 0.82, [2, 8, 8, 1], 1, 4, 'alkali-metal'),
        (20, 'Ca', 'Cálcio', 40.078, [2], 1.00, [2, 8, 8, 2], 2, 4, 'alkaline-earth-metal'),
        (21, 'Sc', 'Escândio', 44.956, [3], 1.36, [2, 8, 9, 2], 3, 4, 'transition-metal'),
        (22, 'Ti', 'Titânio', 47.867, [4, 3], 1.54, [2, 8, 10, 2], 4, 4, 'transition-metal'),
        (23, 'V', 'Vanádio', 50.942, [5, 4, 3, 2], 1.63, [2, 8, 11, 2], 5, 4, 'transition-metal'),
        (24, 'Cr', 'Cromo', 51.996, [6, 3, 2], 1.66, [2, 8, 13, 1], 6, 4, 'transition-metal'),
        (25, 'Mn', 'Manganês', 54.938, [7, 4, 2], 1.55, [2, 8, 13, 2], 7, 4, 'transition-metal'),
        (26, 'Fe', 'Ferro', 55.845, [3, 2], 1.83, [2, 8, 14, 2], 8, 4, 'transition-metal'),
        (27, 'Co', 'Cobalto', 58.933, [3, 2], 1.88, [2, 8, 15, 2], 9, 4, 'transition-metal'),
        (28, 'Ni', 'Níquel', 58.693, [2, 3], 1.91, [2, 8, 16, 2], 10, 4, 'transition-metal'),
        (29, 'Cu', 'Cobre', 63.546, [2, 1], 1.90, [2, 8, 18, 1], 11, 4, 'transition-metal'),
        (30, 'Zn', 'Zinco', 65.38, [2], 1.65, [2, 8, 18, 2], 12, 4, 'transition-metal'),
        (31, 'Ga', 'Gálio', 69.723, [3], 1.81, [2, 8, 18, 3], 13, 4, 'post-transition-metal'),
        (32, 'Ge', 'Germânio', 72.64, [4], 2.01, [2, 8, 18, 4], 14, 4, 'metalloid'),
        (33, 'As', 'Arsênio', 74.922, [5, 3], 2.18, [2, 8, 18, 5], 15, 4, 'metalloid'),
        (34, 'Se', 'Selênio', 78.96, [6, 4, 2], 2.55, [2, 8, 18, 6], 16, 4, 'non-metal'),
        (35, 'Br', 'Bromo', 79.904, [1, 3, 5, 7], 2.96, [2, 8, 18, 7], 17, 4, 'halogen'),
        (36, 'Kr', 'Criptônio', 83.798, [0], 3.00, [2, 8, 18, 8], 18, 4, 'noble-gas'),
        
        # Período 5
        (37, 'Rb', 'Rubídio', 85.468, [1], 0.82, [2, 8, 18, 8, 1], 1, 5, 'alkali-metal'),
        (38, 'Sr', 'Estrôncio', 87.62, [2], 0.95, [2, 8, 18, 8, 2], 2, 5, 'alkaline-earth-metal'),
        (39, 'Y', 'Ítrio', 88.906, [3], 1.22, [2, 8, 18, 9, 2], 3, 5, 'transition-metal'),
        (40, 'Zr', 'Zircônio', 91.224, [4], 1.33, [2, 8, 18, 10, 2], 4, 5, 'transition-metal'),
        (41, 'Nb', 'Nióbio', 92.906, [5, 3], 1.6, [2, 8, 18, 12, 1], 5, 5, 'transition-metal'),
        (42, 'Mo', 'Molibdênio', 95.96, [6, 4], 2.16, [2, 8, 18, 13, 1], 6, 5, 'transition-metal'),
        (43, 'Tc', 'Tecnécio', 98, [7, 4], 1.9, [2, 8, 18, 13, 2], 7, 5, 'transition-metal'),
        (44, 'Ru', 'Rutênio', 101.07, [4, 3], 2.2, [2, 8, 18, 15, 1], 8, 5, 'transition-metal'),
        (45, 'Rh', 'Ródio', 102.906, [3], 2.28, [2, 8, 18, 16, 1], 9, 5, 'transition-metal'),
        (46, 'Pd', 'Paládio', 106.42, [4, 2], 2.20, [2, 8, 18, 18], 10, 5, 'transition-metal'),
        (47, 'Ag', 'Prata', 107.868, [1], 1.93, [2, 8, 18, 18, 1], 11, 5, 'transition-metal'),
        (48, 'Cd', 'Cádmio', 112.411, [2], 1.69, [2, 8, 18, 18, 2], 12, 5, 'transition-metal'),
        (49, 'In', 'Índio', 114.818, [3], 1.78, [2, 8, 18, 18, 3], 13, 5, 'post-transition-metal'),
        (50, 'Sn', 'Estanho', 118.710, [4, 2], 1.96, [2, 8, 18, 18, 4], 14, 5, 'post-transition-metal'),
        (51, 'Sb', 'Antimônio', 121.760, [5, 3], 2.05, [2, 8, 18, 18, 5], 15, 5, 'metalloid'),
        (52, 'Te', 'Telúrio', 127.60, [6, 4, 2], 2.1, [2, 8, 18, 18, 6], 16, 5, 'metalloid'),
        (53, 'I', 'Iodo', 126.904, [7, 5, 1], 2.66, [2, 8, 18, 18, 7], 17, 5, 'halogen'),
        (54, 'Xe', 'Xenônio', 131.293, [0], 2.60, [2, 8, 18, 18, 8], 18, 5, 'noble-gas'),
        
        # Período 6
        (55, 'Cs', 'Césio', 132.905, [1], 0.79, [2, 8, 18, 18, 8, 1], 1, 6, 'alkali-metal'),
        (56, 'Ba', 'Bário', 137.327, [2], 0.89, [2, 8, 18, 18, 8, 2], 2, 6, 'alkaline-earth-metal'),
        
        # Lantanídeos (57-71)
        (57, 'La', 'Lantânio', 138.905, [3], 1.10, [2, 8, 18, 18, 9, 2], 3, 6, 'lanthanide'),
        (58, 'Ce', 'Cério', 140.116, [4, 3], 1.12, [2, 8, 18, 19, 9, 2], 3, 6, 'lanthanide'),
        (59, 'Pr', 'Praseodímio', 140.908, [3], 1.13, [2, 8, 18, 21, 8, 2], 3, 6, 'lanthanide'),
        (60, 'Nd', 'Neodímio', 144.242, [3], 1.14, [2, 8, 18, 22, 8, 2], 3, 6, 'lanthanide'),
        (61, 'Pm', 'Promécio', 145, [3], 1.13, [2, 8, 18, 23, 8, 2], 3, 6, 'lanthanide'),
        (62, 'Sm', 'Samário', 150.36, [3, 2], 1.17, [2, 8, 18, 24, 8, 2], 3, 6, 'lanthanide'),
        (63, 'Eu', 'Európio', 151.964, [3, 2], 1.2, [2, 8, 18, 25, 8, 2], 3, 6, 'lanthanide'),
        (64, 'Gd', 'Gadolínio', 157.25, [3], 1.20, [2, 8, 18, 25, 9, 2], 3, 6, 'lanthanide'),
        (65, 'Tb', 'Térbio', 158.925, [3], 1.1, [2, 8, 18, 27, 8, 2], 3, 6, 'lanthanide'),
        (66, 'Dy', 'Disprósio', 162.500, [3], 1.22, [2, 8, 18, 28, 8, 2], 3, 6, 'lanthanide'),
        (67, 'Ho', 'Hólmio', 164.930, [3], 1.23, [2, 8, 18, 29, 8, 2], 3, 6, 'lanthanide'),
        (68, 'Er', 'Érbio', 167.259, [3], 1.24, [2, 8, 18, 30, 8, 2], 3, 6, 'lanthanide'),
        (69, 'Tm', 'Túlio', 168.934, [3], 1.25, [2, 8, 18, 31, 8, 2], 3, 6, 'lanthanide'),
        (70, 'Yb', 'Itérbio', 173.054, [3, 2], 1.1, [2, 8, 18, 32, 8, 2], 3, 6, 'lanthanide'),
        (71, 'Lu', 'Lutécio', 174.967, [3], 1.27, [2, 8, 18, 32, 9, 2], 3, 6, 'lanthanide'),
        
        (72, 'Hf', 'Háfnio', 178.49, [4], 1.3, [2, 8, 18, 32, 10, 2], 4, 6, 'transition-metal'),
        (73, 'Ta', 'Tântalo', 180.948, [5], 1.5, [2, 8, 18, 32, 11, 2], 5, 6, 'transition-metal'),
        (74, 'W', 'Tungstênio', 183.84, [6, 4], 2.36, [2, 8, 18, 32, 12, 2], 6, 6, 'transition-metal'),
        (75, 'Re', 'Rênio', 186.207, [7, 4], 1.9, [2, 8, 18, 32, 13, 2], 7, 6, 'transition-metal'),
        (76, 'Os', 'Ósmio', 190.23, [4], 2.2, [2, 8, 18, 32, 14, 2], 8, 6, 'transition-metal'),
        (77, 'Ir', 'Irídio', 192.217, [4, 3], 2.20, [2, 8, 18, 32, 15, 2], 9, 6, 'transition-metal'),
        (78, 'Pt', 'Platina', 195.084, [4, 2], 2.28, [2, 8, 18, 32, 17, 1], 10, 6, 'transition-metal'),
        (79, 'Au', 'Ouro', 196.967, [3, 1], 2.54, [2, 8, 18, 32, 18, 1], 11, 6, 'transition-metal'),
        (80, 'Hg', 'Mercúrio', 200.59, [2, 1], 2.00, [2, 8, 18, 32, 18, 2], 12, 6, 'transition-metal'),
        (81, 'Tl', 'Tálio', 204.383, [3, 1], 1.62, [2, 8, 18, 32, 18, 3], 13, 6, 'post-transition-metal'),
        (82, 'Pb', 'Chumbo', 207.2, [4, 2], 2.33, [2, 8, 18, 32, 18, 4], 14, 6, 'post-transition-metal'),
        (83, 'Bi', 'Bismuto', 208.980, [5, 3], 2.02, [2, 8, 18, 32, 18, 5], 15, 6, 'post-transition-metal'),
        (84, 'Po', 'Polônio', 209, [4, 2], 2.0, [2, 8, 18, 32, 18, 6], 16, 6, 'metalloid'),
        (85, 'At', 'Astato', 210, [1], 2.2, [2, 8, 18, 32, 18, 7], 17, 6, 'halogen'),
        (86, 'Rn', 'Radônio', 222, [0], 0, [2, 8, 18, 32, 18, 8], 18, 6, 'noble-gas'),
        
        # Período 7
        (87, 'Fr', 'Frâncio', 223, [1], 0.7, [2, 8, 18, 32, 18, 8, 1], 1, 7, 'alkali-metal'),
        (88, 'Ra', 'Rádio', 226, [2], 0.9, [2, 8, 18, 32, 18, 8, 2], 2, 7, 'alkaline-earth-metal'),
        
        # Actinídeos (89-103)
        (89, 'Ac', 'Actínio', 227, [3], 1.1, [2, 8, 18, 32, 18, 9, 2], 3, 7, 'actinide'),
        (90, 'Th', 'Tório', 232.038, [4], 1.3, [2, 8, 18, 32, 18, 10, 2], 3, 7, 'actinide'),
        (91, 'Pa', 'Protactínio', 231.036, [5, 4], 1.5, [2, 8, 18, 32, 20, 9, 2], 3, 7, 'actinide'),
        (92, 'U', 'Urânio', 238.029, [6, 4], 1.38, [2, 8, 18, 32, 21, 9, 2], 3, 7, 'actinide'),
        (93, 'Np', 'Netúnio', 237, [5], 1.36, [2, 8, 18, 32, 22, 9, 2], 3, 7, 'actinide'),
        (94, 'Pu', 'Plutônio', 244, [4], 1.28, [2, 8, 18, 32, 24, 8, 2], 3, 7, 'actinide'),
        (95, 'Am', 'Amerício', 243, [3], 1.3, [2, 8, 18, 32, 25, 8, 2], 3, 7, 'actinide'),
        (96, 'Cm', 'Cúrio', 247, [3], 1.3, [2, 8, 18, 32, 25, 9, 2], 3, 7, 'actinide'),
        (97, 'Bk', 'Berquélio', 247, [3], 1.3, [2, 8, 18, 32, 27, 8, 2], 3, 7, 'actinide'),
        (98, 'Cf', 'Califórnio', 251, [3], 1.3, [2, 8, 18, 32, 28, 8, 2], 3, 7, 'actinide'),
        (99, 'Es', 'Einstênio', 252, [3], 1.3, [2, 8, 18, 32, 29, 8, 2], 3, 7, 'actinide'),
        (100, 'Fm', 'Férmio', 257, [3], 1.3, [2, 8, 18, 32, 30, 8, 2], 3, 7, 'actinide'),
        (101, 'Md', 'Mendelévio', 258, [3], 1.3, [2, 8, 18, 32, 31, 8, 2], 3, 7, 'actinide'),
        (102, 'No', 'Nobélio', 259, [2], 1.3, [2, 8, 18, 32, 32, 8, 2], 3, 7, 'actinide'),
        (103, 'Lr', 'Laurêncio', 262, [3], 1.3, [2, 8, 18, 32, 32, 8, 3], 3, 7, 'actinide'),
        
        (104, 'Rf', 'Rutherfórdio', 267, [4], 0, [2, 8, 18, 32, 32, 10, 2], 4, 7, 'transition-metal'),
        (105, 'Db', 'Dúbnio', 268, [5], 0, [2, 8, 18, 32, 32, 11, 2], 5, 7, 'transition-metal'),
        (106, 'Sg', 'Seabórgio', 271, [6], 0, [2, 8, 18, 32, 32, 12, 2], 6, 7, 'transition-metal'),
        (107, 'Bh', 'Bóhrio', 272, [7], 0, [2, 8, 18, 32, 32, 13, 2], 7, 7, 'transition-metal'),
        (108, 'Hs', 'Hássio', 270, [8], 0, [2, 8, 18, 32, 32, 14, 2], 8, 7, 'transition-metal'),
        (109, 'Mt', 'Meitnério', 276, [9], 0, [2, 8, 18, 32, 32, 15, 2], 9, 7, 'transition-metal'),
        (110, 'Ds', 'Darmstádtio', 281, [10], 0, [2, 8, 18, 32, 32, 16, 2], 10, 7, 'transition-metal'),
        (111, 'Rg', 'Roentgênio', 280, [11], 0, [2, 8, 18, 32, 32, 17, 2], 11, 7, 'transition-metal'),
        (112, 'Cn', 'Copernício', 285, [2], 0, [2, 8, 18, 32, 32, 18, 2], 12, 7, 'transition-metal'),
        (113, 'Nh', 'Nihônio', 284, [3], 0, [2, 8, 18, 32, 32, 18, 3], 13, 7, 'post-transition-metal'),
        (114, 'Fl', 'Fleróvio', 289, [4], 0, [2, 8, 18, 32, 32, 18, 4], 14, 7, 'post-transition-metal'),
        (115, 'Mc', 'Moscóvio', 288, [3], 0, [2, 8, 18, 32, 32, 18, 5], 15, 7, 'post-transition-metal'),
        (116, 'Lv', 'Livermório', 293, [4], 0, [2, 8, 18, 32, 32, 18, 6], 16, 7, 'post-transition-metal'),
        (117, 'Ts', 'Tenessino', 294, [1], 0, [2, 8, 18, 32, 32, 18, 7], 17, 7, 'halogen'),
        (118, 'Og', 'Oganessônio', 294, [0], 0, [2, 8, 18, 32, 32, 18, 8], 18, 7, 'noble-gas'),
    ]
    
    # Converter para dicionário
    elements = {}
    for data in elements_data:
        number, symbol, name, mass, valence, eneg, electrons, group, period, category = data
        elements[symbol] = {
            'number': number,
            'name': name,
            'symbol': symbol,
            'mass': mass,
            'valence': valence,
            'electronegativity': eneg,
            'electrons': electrons,
            'group': group,
            'period': period,
            'category': category
        }
    
    return elements

# Gerar e imprimir código Python
if __name__ == '__main__':
    elements = generate_complete_periodic_table()
    print(f"# Total de elementos: {len(elements)}")
    print(f"# Elementos: {', '.join(sorted(elements.keys(), key=lambda x: elements[x]['number']))}")
