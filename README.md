# 🍰 Receitas Django

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Licença](https://img.shields.io/badge/licença-MIT-green)
![Nível](https://img.shields.io/badge/nível-iniciante-e5536b)

> Um livro de receitas feito com **Django** para aprender programação web na prática.
> Este projeto é uma adaptação do **“Fliperama Django”** da apostila **“Construindo o Fliperama Django”**, usando o tema **🍰 Receitas** (tema 3 da lista de temas).

<!-- Dica: tire um print da página inicial, salve em docs/preview.png e descomente a linha abaixo -->
<!-- ![Prévia do Receitas Django](docs/preview.png) -->

---

## ✨ O que o site faz

- 🍰 **Lista as receitas** em cartões, com tipo, tempo, porções e selo de Rápida, Média ou Demorada
- 🔎 **Abre a página de cada receita** com os ingredientes
- 📖 **Mostra e esconde o modo de preparo** direto no navegador
- ✅ **Conta quantas vezes a receita foi feita** com o botão “Fiz esta receita” (e guarda no banco de dados)
- ➕ **Cadastra receitas novas**, com um formulário que confere as respostas
- 🎟️ **Conta quantas vezes** você abriu o livro de receitas (usando a sessão)

---

## 🔄 Do Fliperama para as Receitas

| No Fliperama (apostila) | Nas Receitas (este projeto) |
|---|---|
| App `jogos` | App `receitas` |
| Model `Jogo` | Model `Receita` |
| Lista de escolha `GENEROS` | Lista de escolha `TIPOS` (doce, salgado, bebida) |
| Contador `estrelas` | Contador `vezes_feita` |
| View `dar_estrela` | View `fiz_receita` |
| Minijogo de cliques (JS) | Botão que mostra/esconde o modo de preparo (JS) |
| Validação: 1 a 8 jogadores | Validação: porções de 1 a 20 e nome único |
| Tema neon roxo/azul | Tema de cozinha: creme, morango e chocolate |

---

## 🧱 Bases tecnológicas praticadas

| Base | Onde aparece no projeto |
|---|---|
| **Renderização de HTML** | `render()` transforma templates em páginas |
| **Templates e estilização** | `base.html`, `home.html` e `style.css` (tema de cozinha) |
| **Componentes** | `_card.html` e `_menu.html`, usados com `{% include %}` |
| **Estados** | Banco de dados (receitas e contador), sessão (entradas) e variável JavaScript (`aberto`) |
| **Roteamento e navegação** | `urls.py`, rotas com parâmetro, `{% url %}`, menu e links |
| **Eventos** | Botão “Mostrar modo de preparo” em JavaScript e botão “Fiz esta receita” (POST) |
| **Formulários e validação** | `ReceitaForm` com regras `clean_nome` e `clean_porcoes` |

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10 ou superior
- [Django](https://www.djangoproject.com/) 5.x
- HTML, CSS e JavaScript puros (sem frameworks de front-end)
- SQLite (já vem com o Django)

---

## 🚀 Como rodar o projeto

> Antes de começar, confira se o Python está instalado: abra o terminal e digite `python --version`. Precisa ser 3.10 ou mais novo.
> No Windows, use o **terminal do VS Code (PowerShell)** ou o **CMD**, sempre **dentro da pasta do projeto**.

```bash
# 1. Clone o repositório
git clone https://github.com/leidydanyrocha11-cmyk/Receitas-Django.git
cd Receitas-Django

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# Windows (CMD):
venv\Scripts\activate
# Linux ou Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Crie o banco de dados
python manage.py migrate

# 5. (Opcional) Carregue algumas receitas de exemplo
python manage.py loaddata exemplos

# 6. (Opcional) Crie um usuário para entrar no painel /admin
python manage.py createsuperuser

# 7. Abra o livro de receitas!
python manage.py runserver
```

Abra **http://127.0.0.1:8000** no navegador. 🎉
Para desligar o servidor, aperte **Ctrl + C** no terminal.

> Se você pulou o passo 5, a página inicial começa vazia. Cadastre receitas em **/nova/** ou pelo painel **/admin/**.

> ⚠️ No PowerShell, se aparecer um erro dizendo que a execução de scripts está desabilitada ao ativar o venv, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e tente de novo. Ou use o CMD.

---

## 🗺️ Rotas do site

| Endereço | O que mostra | Apelido (`name`) |
|---|---|---|
| `/` | Lista de receitas | `home` |
| `/receita/<id>/` | Detalhes de uma receita | `detalhe` |
| `/receita/<id>/fiz/` | Soma +1 em “vezes feita” (somente POST) | `fiz` |
| `/nova/` | Formulário de cadastro | `cadastrar` |
| `/admin/` | Painel de administração | — |

---

## 🧪 Testando

### Formulário (http://127.0.0.1:8000/nova/)

| O que digitar | O que deve acontecer |
|---|---|
| Tudo vazio | Erros de campo obrigatório |
| Nome: `A` | “O nome precisa ter pelo menos 2 letras.” |
| Nome de uma receita que já existe (ex.: `brigadeiro`) | “Essa receita já está no livro!” |
| Porções: `0` | “A receita precisa render pelo menos 1 porção.” |
| Porções: `25` | “O máximo é 20 porções.” |
| Nome: `Pipoca Doce`, tipo: Doce, tempo: `15`, porções: `4`, ingredientes e modo de preparo preenchidos | ✅ Sucesso! Você vai direto para a página da receita |

### Página de uma receita

| O que fazer | O que deve acontecer |
|---|---|
| Clicar em **📖 Mostrar modo de preparo** | O passo a passo aparece e o botão vira “📕 Esconder modo de preparo” |
| Clicar de novo | O modo de preparo some |
| Clicar em **✅ Fiz esta receita** 2 vezes | O contador vai para “feita 2 vezes”, e o cartão na página inicial também mostra isso |

---

## 📁 Estrutura do projeto

```
Receitas-Django/
├── manage.py
├── requirements.txt
├── livroreceitas/           # configurações do projeto
│   ├── settings.py
│   └── urls.py
└── receitas/                # app principal
    ├── models.py            # model Receita
    ├── views.py             # home, detalhe, fiz_receita, cadastrar
    ├── urls.py              # rotas do app
    ├── forms.py             # ReceitaForm e validações
    ├── admin.py
    ├── migrations/          # plano de criação da tabela no banco
    ├── fixtures/
    │   └── exemplos.json    # receitas de exemplo (loaddata)
    ├── templates/receitas/
    │   ├── base.html
    │   ├── home.html
    │   ├── detalhe.html
    │   ├── cadastrar.html
    │   ├── _card.html       # componente: cartão da receita
    │   └── _menu.html       # componente: menu
    └── static/receitas/
        ├── style.css
        └── app.js           # mostrar/esconder modo de preparo
```

---

## 🐞 Se algo deu errado

| Sintoma | Provável causa |
|---|---|
| `No module named 'django'` | O ambiente virtual não está ativado (falta o `(venv)` no começo da linha) ou faltou o `pip install -r requirements.txt`. |
| `no such table: receitas_receita` | Faltou rodar `python manage.py migrate`. |
| `TemplateDoesNotExist` | Confira a pasta `receitas/templates/receitas/` e se `'receitas'` está em `INSTALLED_APPS`. |
| A página aparece sem cores | Confira `receitas/static/receitas/style.css` e reinicie o servidor. |
| `NoReverseMatch` | O apelido usado em `{% url '...' %}` não existe em `urls.py`. |
| Erro 403 CSRF | Faltou o `{% csrf_token %}` dentro do `<form>`. |
| O botão do modo de preparo não reage | Aperte **F12**, abra o **Console** e veja se o `app.js` carregou. |

---

## 🚀 Desafios para continuar

- [ ] **Mais feitas:** mostrar as receitas da mais feita para a menos feita (`order_by('-vezes_feita')`)
- [ ] **Apagar receita:** rota com POST usando `receita.delete()`
- [ ] **Busca por ingrediente:** filtrar com `ingredientes__icontains`
- [ ] **Filtro por tipo:** links no menu para Doce, Salgado e Bebida
- [ ] **Novo componente:** um `_botao.html` reutilizável
- [ ] **Calculadora de porções:** em JavaScript, dobrar ou dividir a receita

---

## 🤝 Como contribuir

1. Faça um *fork* do projeto
2. Crie uma branch: `git checkout -b minha-melhoria`
3. Faça o commit: `git commit -m "Adiciona minha melhoria"`
4. Envie para o GitHub: `git push origin minha-melhoria`
5. Abra um *Pull Request*

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

Feito com 🧡 e Django, baseado na apostila “Construindo o Fliperama Django”.
