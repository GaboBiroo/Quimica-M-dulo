# 🧪 Visualizador de Estruturas Químicas

<div align="center">

![Módulo Logo](https://img.shields.io/badge/Centro_Universitário-Módulo-00A859?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3+-000000?style=for-the-badge&logo=flask&logoColor=white)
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
- **Flask 2.3** - Framework web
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
├── app.py                      # Aplicação Flask principal
├── periodic_table.py           # Dados da tabela periódica
├── chemistry_engine.py         # Lógica de combinação química
├── requirements.txt            # Dependências Python
├── README.md                   # Este arquivo
├── DEPLOY.md                   # Guia de deploy
├── .gitignore                  # Arquivos ignorados pelo Git
│
├── templates/
│   └── index.html             # Template HTML principal
│
├── static/
│   ├── css/
│   │   ├── styles.css         # Estilos principais
│   │   └── canvas-ampliado.css # Estilos do canvas
│   │
│   └── js/
│       ├── app.js             # Lógica principal
│       ├── visualizer.js      # Visualizações 2D
│       ├── particles.js       # Animação de fundo
│       ├── history.js         # Histórico de combinações
│       └── share.js           # Compartilhamento
│
└── data/
    ├── compounds.json         # Base de compostos
    └── biomedical.json        # Dados biomédicos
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

- 📧 Email: [seu-email@exemplo.com]
- 💼 LinkedIn: [seu-linkedin]
- 🐙 GitHub: [seu-github]

---

<div align="center">

**Desenvolvido com ❤️ para educação em química**

⭐ Se este projeto foi útil, considere dar uma estrela!

</div>
