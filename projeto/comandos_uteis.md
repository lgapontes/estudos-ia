# Comandos Úteis

## Configuração de VM no Python

### Instalar Virtual Env
```
pip install virtualenvwrapper-win
```

### Criar Virtual Env
```
mkvirtualenv projeto
```

### Trabalhar com Virtual Env no projeto
```
workon projeto
```

### Excluir Virtual Env
```
rmvirtualenv projeto
```

### PIP

Configurar no C:\Users\XBWZ\AppData\Roaming\pip\pip.ini

```
[global]
index-url = https://jfrog.petrobras.dev.br/artifactory/api/pypi/pypi-group-all/simple
trusted-host = jfrog.petrobras.dev.br
```

### Site para configuração rede Petrobras
```
https://petrobrasbr.sharepoint.com/teams/Comunidades-de-interesse-552/SitePages/Uso-do-JFROG.aspx?csf=1&web=1&e=4CT5IK&CID=7fc6d989-5095-4a6d-85eb-6067dff11a27
```

## Trabalhar com NPM e NodeJS

Para trabalhar com Node e NPM locais na pasta `c:\dev\` sempre é necessário informar no prompt o local para o PATH com o comando abaixo:
```
PATH=%PATH%;C:\dev\node\node-v24.20.0-win-x64
```