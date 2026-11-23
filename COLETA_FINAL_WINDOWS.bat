@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Coletando evidencias do TCC 2 a partir da pasta do projeto...
python -m scripts.coletar_evidencias_tcc
if errorlevel 1 echo ATENCAO: houve falha na coleta ou nos testes. Consulte os logs em evidencias_tcc2.
echo.
echo Acesse a pasta evidencias_tcc2 para encontrar os registros.
pause
