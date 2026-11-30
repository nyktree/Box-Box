# Implantação acadêmica no PythonAnywhere

> Este guia mantém SQLite e é indicado para demonstração de baixo volume. Consulte também [limitações](limitations.md).

Substitua `SEU_USUARIO`, `URL_DO_REPOSITORIO` e os segredos pelos valores reais.

## 1. Antes de publicar

- Use uma conta PythonAnywhere e um repositório sem `db.sqlite3`, `.venv` ou segredos.
- Escolha uma versão de Python 3.12 ou superior disponível na aba **Web**.
- Gere uma chave secreta longa e exclusiva.
- Decida se carregará o seed; ele contém credenciais públicas de demonstração.

## 2. Obter o projeto

No console Bash:

```bash
git clone URL_DO_REPOSITORIO box-box
cd /home/SEU_USUARIO/box-box
```

Para repositório privado, configure autenticação ou envie um ZIP pela aba **Files**. Não envie um ambiente virtual criado no Windows.

## 3. Ambiente virtual

Use a mesma versão escolhida para a aplicação web. Exemplo:

```bash
cd /home/SEU_USUARIO/box-box
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se `python3.13` não existir, troque pelo executável oferecido pela plataforma.

## 4. Banco, estáticos e verificação

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py check
python manage.py test -v 2
```

Opcionalmente, carregue dados demonstrativos:

```bash
python manage.py seed_demo
```

O seed redefine as senhas dos usuários demonstrativos para `boxbox123` em cada execução. Não o use em uma instalação real sem compreender esse efeito.

## 5. Criar a aplicação

Na aba **Web**:

1. escolha **Add a new web app**;
2. confirme o domínio;
3. selecione **Manual configuration**;
4. escolha a mesma versão Python do virtualenv;
5. informe `/home/SEU_USUARIO/box-box/.venv` em **Virtualenv**.

## 6. WSGI e variáveis

Edite o arquivo WSGI da plataforma:

```python
import os
import sys

project_home = "/home/SEU_USUARIO/box-box"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

os.environ["DJANGO_SETTINGS_MODULE"] = "boxbox.settings"
os.environ["DJANGO_SECRET_KEY"] = "CHAVE-LONGA-E-ALEATORIA"
os.environ["DJANGO_DEBUG"] = "0"
os.environ["DJANGO_ALLOWED_HOSTS"] = "SEU_USUARIO.pythonanywhere.com"

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
```

Não publique a chave no Git. O projeto não carrega `.env` automaticamente; as variáveis precisam existir no processo WSGI, como no exemplo.

## 7. Arquivos estáticos

Na seção **Static files**:

| URL | Directory |
|---|---|
| `/static/` | `/home/SEU_USUARIO/box-box/staticfiles` |

Pressione **Reload** e abra `https://SEU_USUARIO.pythonanywhere.com`.

## 8. Checklist pós-implantação

- login abre sem erro;
- CSS, logo e favicon carregam;
- dashboard exige autenticação;
- cadastros e ordem persistem após reload;
- CSV e PDF são baixados;
- `DEBUG` está desligado;
- credenciais demonstrativas foram trocadas ou removidas.

## 9. Atualização segura

Antes, faça backup do banco pela aba **Files**. Depois:

```bash
cd /home/SEU_USUARIO/box-box
source .venv/bin/activate
git pull
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py check
python manage.py test -v 2
```

Se tudo passar, pressione **Reload**. Não execute `seed_demo` rotineiramente em uma base com dados reais.

## 10. Backup e restauração

O banco fica em `/home/SEU_USUARIO/box-box/db.sqlite3`. Pare alterações, baixe o arquivo e guarde cópias datadas. Para restaurar, preserve primeiro o banco atual, envie a cópia e recarregue a aplicação.

## 11. Diagnóstico

| Sintoma | Verificação |
|---|---|
| `DisallowedHost` | `DJANGO_ALLOWED_HOSTS` no WSGI |
| CSS ausente | `collectstatic` e mapeamento `/static/` |
| `ModuleNotFoundError` | virtualenv, versão Python e requirements |
| `no such table` | `python manage.py migrate` |
| erro 500 | **Error log** e **Server log** |
| mudança não aparece | **Reload**, cache e branch atualizado |
| banco bloqueado | concorrência SQLite; aguarde e reduza escritas simultâneas |

No plano gratuito, acompanhe a expiração indicada na aba Web e renove a aplicação quando solicitado.
