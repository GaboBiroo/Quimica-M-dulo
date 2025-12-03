# 🚀 Comandos Git - Guia Rápido

## 📋 Primeiro Deploy (Subir para GitHub)

Abra o PowerShell/Terminal na pasta do projeto:

```bash
cd "C:\Users\Usuario\Desktop\Projeto Quimica"
```

Execute os comandos na ordem:

```bash
# 1. Inicializar Git
git init

# 2. Adicionar todos os arquivos
git add .

# 3. Fazer primeiro commit
git commit -m "Initial commit - Visualizador de Estruturas Químicas"

# 4. Conectar com GitHub
# ⚠️ SUBSTITUA: seu-usuario e nome-do-repositorio
git remote add origin https://github.com/seu-usuario/nome-do-repositorio.git

# 5. Renomear branch para main
git branch -M main

# 6. Enviar para GitHub
git push -u origin main
```

---

## 🔄 Atualizações Futuras

Quando fizer mudanças no código:

```bash
# 1. Ver o que mudou
git status

# 2. Adicionar mudanças
git add .

# 3. Fazer commit com mensagem descritiva
git commit -m "Descrição do que mudou"

# 4. Enviar para GitHub
git push
```

---

## 📝 Exemplos de Mensagens de Commit

Boas práticas:

```bash
git commit -m "Adiciona visualização 3D de moléculas"
git commit -m "Corrige erro na combinação de elementos"
git commit -m "Atualiza README com instruções de instalação"
git commit -m "Melhora performance da animação"
```

---

## ⚠️ Antes de Começar

### 1. Criar Repositório no GitHub

1. Acesse [github.com](https://github.com)
2. Clique em **"New repository"** (botão verde)
3. Preencha:
   - **Nome:** `visualizador-quimico` ou `projeto-quimica`
   - **Descrição:** "Visualizador interativo de estruturas químicas"
   - **Público**
   - **NÃO** marque "Add README" (já temos)
4. Clique em **"Create repository"**
5. **Copie a URL** que aparece (exemplo: `https://github.com/seu-usuario/projeto-quimica.git`)

### 2. Configurar Git (primeira vez)

Se nunca usou Git antes:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu-email@exemplo.com"
```

---

## 🆘 Resolução de Problemas

### Erro: "git não é reconhecido"

**Solução:** Instale o Git
1. Baixe: [git-scm.com/download/win](https://git-scm.com/download/win)
2. Instale com opções padrão
3. Reinicie o PowerShell

### Erro: "remote origin already exists"

**Solução:**
```bash
git remote remove origin
git remote add origin https://github.com/seu-usuario/repo.git
```

### Erro ao fazer push (autenticação)

**Solução:** Use Personal Access Token
1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Marque: `repo` (todas as opções)
4. Copie o token
5. Use como senha quando pedir

---

## ✅ Checklist

Antes de executar os comandos:

- [ ] Git instalado
- [ ] Repositório criado no GitHub
- [ ] URL do repositório copiada
- [ ] Git configurado (nome e email)
- [ ] Terminal aberto na pasta do projeto

---

## 📞 Precisa de Ajuda?

Se tiver algum erro:
1. Copie a mensagem de erro completa
2. Me mostre para eu te ajudar!

**Boa sorte! 🚀**
