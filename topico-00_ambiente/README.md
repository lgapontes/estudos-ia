# Comandos úteis

## Virtual Env Python
```
call scripts\ambiente.bat
pip install virtualenvwrapper-win
mkvirtualenv estudos-ia
workon estudos-ia
python -m pip install --upgrade pip
```

## npm pelo JFrog
```
npm config get registry
rem Deve mostrar https://jfrog.petrobras.dev.br/artifactory/api/npm/npm-group-all/
rem NAO defina "prefix": o global fica na propria pasta do Node (C:\dev\node\node-v22.17.1-win-x64),
rem que ja esta no PATH. Cada versao do Node tem seu proprio global.
npm config get prefix
rem Deve mostrar C:\dev\node\node-v22.17.1-win-x64
```

## Banco MySQL e usuário
```
start "mysql" "%MYSQL_HOME%\bin\mysqld.exe" --defaults-file=C:\dev\mysql\my.ini --console

mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS estudos_ia CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;"

mysql -u root -p -e "CREATE USER IF NOT EXISTS 'app'@'localhost' IDENTIFIED BY 'troque_esta_senha'; GRANT ALL ON estudos_ia.* TO 'app'@'localhost';"
```