@echo off
rem Ajusta PATH apenas nesta sessao do terminal
set NODE_HOME=C:\dev\node\node-v22.17.1-win-x64
set PYTHON_HOME=C:\dev\python\python-3.11.1
set GIT_HOME=C:\dev\git\Git
set MYSQL_HOME=C:\dev\mysql\mysql-9.3.0-winx64

set PATH=%NODE_HOME%;%PYTHON_HOME%;%PYTHON_HOME%\Scripts;%GIT_HOME%\cmd;%MYSQL_HOME%\bin;%PATH%

rem Cache de modelos Hugging Face fora do repo (Topico 05)
set HF_HOME=C:\dev\hf-cache

echo Ambiente configurado:
python --version
node --version
npm --version
git --version