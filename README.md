# 🧪 Visualizador de Estruturas Químicas

<div align="center">

![Módulo Logo](https://img.shields.io/badge/Centro_Universitário-Módulo-00A859?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**Aplicação web interativa para visualização de estruturas atômicas e moleculares**

[Demo](#) • [Documentação](#funcionalidades) • [Instalação](#instalação)

</div>

---

## 📋 Sobre o Projeto

Projeto acadêmico desenvolvido para o **Centro Universitário Módulo** que permite aos estudantes explorar a tabela periódica de forma interativa, visualizar estruturas atômicas em 2D e combinar elementos para formar compostos químicos.

### 🎯 Objetivos

- Facilitar o aprendizado de química através de visualizações interativas
- Demonstrar ligações químicas (iônicas e covalentes)
- Fornecer informações biomédicas e farmacêuticas sobre compostos
- Criar uma ferramenta educacional acessível e gratuita

---

## ✨ Funcionalidades

### 🔬 Tabela Periódica Interativa
- ✅ Todos os 118 elementos químicos
- ✅ Categorização por grupos (metais, não-metais, gases nobres, etc.)
- ✅ Informações detalhadas de cada elemento
- ✅ Design responsivo e moderno

### ⚛️ Visualização Atômica 2D
- ✅ Animação das camadas eletrônicas
- ✅ Representação visual da distribuição de elétrons
- ✅ Cores personalizadas por categoria de elemento
- ✅ Zoom ajustável para elementos com muitas camadas

### 🧬 Combinação de Elementos
- ✅ Sistema inteligente de combinação química
- ✅ Identificação automática do tipo de ligação
- ✅ Visualização 2D de moléculas formadas
- ✅ Mais de 600 compostos conhecidos no banco de dados

### 💊 Dados Biomédicos
- ✅ Informações farmacêuticas de compostos
- ✅ Aplicações biomédicas
- ✅ Exemplos de uso na medicina
- ✅ Base de dados com 300+ compostos farmacêuticos

---

## 🚀 Tecnologias

### Backend
- **Python 3.10+**
- **Flask 3.0.0** - Framework web
- **JSON** - Armazenamento de dados

### Frontend
- **HTML5/CSS3** - Estrutura e estilo
- **JavaScript (Vanilla)** - Interatividade
- **Canvas API** - Animações 2D
- **Google Fonts** - Tipografia

### Design
- **Tema Branco** com paleta Módulo
- **Animações suaves** com partículas interativas
- **Responsivo** para desktop e mobile

---

## 📦 Instalação

### Pré-requisitos
- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/projeto-quimica.git
cd projeto-quimica
```

2. **Crie um ambiente virtual** (recomendado)
```bash
python -m venv venv
```

3. **Ative o ambiente virtual**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Instale as dependências**
```bash
pip install -r requirements.txt
```

5. **Execute a aplicação**
```bash
python app.py
```

6. **Acesse no navegador**
```
http://localhost:5000
```

---

## 🌐 Deploy

### PythonAnywhere (Gratuito)

1. Crie uma conta em [pythonanywhere.com](https://www.pythonanywhere.com)
2. Faça upload dos arquivos ou clone via Git
3. Configure a aplicação web apontando para `app.py`
4. Instale as dependências: `pip install --user -r requirements.txt`
5. Recarregue a aplicação

**URL final:** `seuusuario.pythonanywhere.com`

Veja o guia completo em [`DEPLOY.md`](DEPLOY.md)

---

## 📁 Estrutura do Projeto

```
projeto-quimica/
├── app.py                      # Servidor Flask principal (rotas e APIs)
├── periodic_table.py           # Engine de leitura e dados estruturais da tabela periódica
├── chemistry_engine.py         # Algoritmo de cruzamento e identificação de ligações químicas
├── requirements.txt            # Dependências Python (Flask e Werkzeug)
├── README.md                   # Este arquivo de documentação
├── DEPLOY.md                   # Instruções passo a passo para deploy no PythonAnywhere
├── GIT-COMANDOS.md              # Lista de comandos úteis para controle de versão
├── .gitignore                  # Arquivos ignorados pelo Git
│
├── templates/
│   └── index.html             # Template HTML principal do painel interativo
│
├── static/
│   ├── css/
│   │   ├── styles.css         # Estilos da tabela periódica e interface
│   │   └── canvas-ampliado.css # Estilos para visualização ampliada do átomo
│   │
│   └── js/
│       ├── app.js             # Lógica e controle de requisições AJAX
│       ├── visualizer.js      # Algoritmo de renderização 2D no Canvas HTML5
│       ├── particles.js       # Efeito visual de partículas no background
│       ├── history.js         # Manipulação de combinações anteriores salvas
│       └── share.js           # Funções de compartilhamento de compostos
│
└── Base de Dados & Scripts de Carga (Raiz):
    ├── all_compounds.json          # 2.7MB de compostos químicos binários estruturados
    ├── final_600_complete.json     # Compostos categorizados por uso farmacêutico e biomédico
    ├── expand_to_600.py            # Script para expansão da base de combinações
    ├── generate_elements.py        # Geração de dados de elementos com propriedades estendidas
    ├── organic_chemistry.py        # Regras de ligações e nomenclatura para química orgânica
    └── test_combinations.py        # Script de testes unitários locais para a lógica de combinação
```

---

## 🎓 Autor

**Gabriel H. Rodrigues**
- Curso: Análise e Desenvolvimento de Sistemas (ADS)
- Instituição: Centro Universitário Módulo
- Localização: Caraguatatuba, SP

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 🙏 Agradecimentos

- **Centro Universitário Módulo** - Apoio institucional
- **Professores do curso ADS** - Orientação acadêmica
- **Comunidade Open Source** - Ferramentas e bibliotecas

---

## 📞 Contato

Para dúvidas, sugestões ou contribuições:

- 📧 Email: [Gabrielhrodrigues8@gmail.com]
- 🐙 GitHub: [https://github.com/GaboBiroo]

---

<div align="center">

**Desenvolvido com ❤️ para educação em química**

⭐ Se este projeto foi útil, considere dar uma estrela!

</div>
