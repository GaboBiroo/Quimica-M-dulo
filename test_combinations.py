"""
Script de Teste - Validação de Combinações de Elementos
Testa todas as combinações possíveis e identifica erros
"""

import requests
import json

BASE_URL = "http://localhost:5000"

# Elementos para testar
test_elements = [
    ('H', 'O'),   # Água
    ('Na', 'Cl'), # Sal
    ('C', 'O'),   # CO/CO2
    ('Fe', 'O'),  # Óxido de ferro
    ('Ca', 'O'),  # Óxido de cálcio
    ('Mg', 'O'),  # Óxido de magnésio
    ('Al', 'O'),  # Óxido de alumínio
    ('Cu', 'O'),  # Óxido de cobre
    ('Zn', 'O'),  # Óxido de zinco
    ('Ag', 'Cl'), # Cloreto de prata
    ('K', 'Cl'),  # Cloreto de potássio
    ('Li', 'F'),  # Fluoreto de lítio
    ('N', 'H'),   # Amônia
    ('S', 'O'),   # SO2/SO3
    ('P', 'O'),   # P2O5
]

def test_combination(elem1, elem2):
    """Testa uma combinação de elementos"""
    try:
        response = requests.post(
            f"{BASE_URL}/api/combine",
            json={"element1": elem1, "element2": elem2},
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            if 'error' in data:
                return False, f"Erro: {data['error']}"
            else:
                formula = data.get('formula', 'N/A')
                name = data.get('name', 'N/A')
                return True, f"✓ {formula} - {name}"
        else:
            return False, f"HTTP {response.status_code}"
    except Exception as e:
        return False, f"Exceção: {str(e)}"

def main():
    print("=" * 60)
    print("TESTE DE COMBINAÇÕES DE ELEMENTOS")
    print("=" * 60)
    print()
    
    success_count = 0
    fail_count = 0
    results = []
    
    for elem1, elem2 in test_elements:
        print(f"Testando {elem1} + {elem2}...", end=" ")
        success, message = test_combination(elem1, elem2)
        
        if success:
            print(f"✓ {message}")
            success_count += 1
        else:
            print(f"✗ {message}")
            fail_count += 1
            results.append(f"{elem1} + {elem2}: {message}")
        
    print()
    print("=" * 60)
    print(f"RESULTADOS: {success_count} sucessos, {fail_count} falhas")
    print("=" * 60)
    
    if results:
        print("\nERROS ENCONTRADOS:")
        for result in results:
            print(f"  - {result}")
    else:
        print("\n✓ TODAS AS COMBINAÇÕES FUNCIONARAM!")

if __name__ == "__main__":
    main()
