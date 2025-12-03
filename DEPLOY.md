# 🚀 Guia de Deploy - PythonAnywhere

Este guia mostra como fazer o deploy gratuito da aplicação no PythonAnywhere.

---

## 📋 Pré-requisitos

- ✅ Conta no GitHub (já criada)
- ✅ Projeto no GitHub (você vai criar agora)
- ✅ Conta no PythonAnywhere (gratuita)

---

## 1️⃣ Subir para o GitHub

### Passo 1: Criar Repositório no GitHub

1. Acesse [github.com](https://github.com)
2. Clique em **"New repository"** (botão verde)
3. Preencha:
   - **Repository name:** `projeto-quimica` ou `visualizador-quimico`
   - **Description:** "Visualizador interativo de estruturas químicas"
   - **Public** (para ser acessível)
   - ✅ **Add README** - Deixe desmarcado (já temos um)
4. Clique em **"Create repository"**

### Passo 2: Subir Código

Abra o terminal/PowerShell na pasta do projeto:

```bash
cd "C:\Users\Usuario\Desktop\Projeto Quimica"
```

Execute os comandos:

```bash
# Inicializar Git
git init

# Adicionar todos os arquivos
git add .

# Fazer primeiro commit
git commit -m "Initial commit - Visualizador de Estruturas Químicas"

# Conectar com GitHub (substitua SEU-USUARIO e NOME-REPO)
git remote add origin https://github.com/SEU-USUARIO/NOME-REPO.git

# Enviar para GitHub
git branch -M main
git push -u origin main
```

**✅ Pronto! Código no GitHub!**

---

## 2️⃣ Deploy no PythonAnywhere

### Passo 1: Criar Conta

1. Acesse [pythonanywhere.com](https://www.pythonanywhere.com)
2. Clique em **"Start running Python online"**
3. Escolha **"Create a Beginner account"** (gratuito)
4. Preencha seus dados e crie a conta

### Passo 2: Clonar Repositório

1. No PythonAnywhere, vá em **"Consoles"**
2. Clique em **"Bash"** para abrir um terminal
3. Execute:

```bash
# Clonar seu repositório (substitua a URL)
git clone https://github.com/SEU-USUARIO/projeto-quimica.git

# Entrar na pasta
cd projeto-quimica

# Instalar dependências
pip3 install --user -r requirements.txt
```

### Passo 3: Configurar Web App

1. Vá em **"Web"** (menu superior)
2. Clique em **"Add a new web app"**
3. Clique em **"Next"** (aceitar o domínio gratuito)
4. Escolha **"Manual configuration"**
5. Selecione **"Python 3.10"**
6. Clique em **"Next"**

### Passo 4: Configurar WSGI

1. Na página Web, role até **"Code"**
2. Clique no link do **"WSGI configuration file"**
3. **Delete todo o conteúdo** e cole:

```python
import sys
import os

# Adicionar pasta do projeto ao path
project_home = '/home/SEUUSUARIO/projeto-quimica'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Importar aplicação Flask
from app import app as application
```

**⚠️ IMPORTANTE:** Substitua `SEUUSUARIO` pelo seu usuário do PythonAnywhere!

4. Clique em **"Save"** (botão verde no topo)

### Passo 5: Configurar Diretórios

Volte para a página **"Web"** e configure:

1. **Source code:**
   ```
   /home/SEUUSUARIO/projeto-quimica
   ```

2. **Working directory:**
   ```
   /home/SEUUSUARIO/projeto-quimica
   ```

3. Clique em **"Reload SEUUSUARIO.pythonanywhere.com"** (botão verde grande)

### Passo 6: Testar

1. Clique no link do seu site: `SEUUSUARIO.pythonanywhere.com`
2. ✅ **Funcionou!** Seu projeto está no ar!

---

## 🔄 Atualizando o Projeto

Quando fizer mudanças no código:

### No seu computador:
```bash
git add .
git commit -m "Descrição da mudança"
git push
```

### No PythonAnywhere (Bash console):
```bash
cd projeto-quimica
git pull
```

Depois clique em **"Reload"** na página Web.

---

## 🐛 Resolução de Problemas

### Erro 404 ou página em branco?

1. Vá em **"Web"** → **"Error log"**
2. Veja o erro no final do arquivo
3. Geralmente é:
   - Caminho errado no WSGI
   - Dependências não instaladas
   - Erro no código Python

### Erro de importação?

```bash
cd projeto-quimica
pip3 install --user -r requirements.txt
```

### Site não atualiza?

1. Clique em **"Reload"** (botão verde)
2. Limpe cache do navegador (Ctrl+F5)

---

## 📊 Monitoramento

### Ver logs de erro:
**Web** → **Error log**

### Ver logs de acesso:
**Web** → **Access log**

### Uso de recursos:
**Account** → **CPU usage**

---

## 🎯 Dicas Importantes

✅ **Domínio personalizado:** Plano pago ($5/mês)
✅ **HTTPS:** Já incluído automaticamente
✅ **Backup:** Sempre mantenha código no GitHub
✅ **Limite:** 512 MB de espaço (suficiente para este projeto)

---

## 📞 Suporte

- 📚 [Documentação PythonAnywhere](https://help.pythonanywhere.com/)
- 💬 [Fórum de Ajuda](https://www.pythonanywhere.com/forums/)
- 📧 [Suporte](https://www.pythonanywhere.com/contact/)

---

## ✅ Checklist Final

- [ ] Código no GitHub
- [ ] Conta PythonAnywhere criada
- [ ] Repositório clonado
- [ ] Dependências instaladas
- [ ] Web app configurada
- [ ] WSGI configurado
- [ ] Site funcionando
- [ ] URL compartilhada com alunos

---

**🎉 Parabéns! Seu projeto está no ar e acessível para todos os alunos!**
