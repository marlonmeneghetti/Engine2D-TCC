@echo off
setlocal
chcp 65001 >nul
cd /d "%~dp0"
echo ==========================================================
echo  TCC 2 - Suite com Pygame real + casos-limite + imagens
 echo ==========================================================
python -c "import pygame; print('Pygame instalado:', pygame.version.ver)" 
if errorlevel 1 (
  echo.
  echo O Pygame nao foi localizado neste Python.
  echo Instalando dependencias registradas no requirements.txt...
  python -m pip install -r requirements.txt
  if errorlevel 1 goto falha
)
python -m scripts.validacao_completa_tcc
if errorlevel 1 goto falha
 echo.
echo VALIDACAO EXECUTADA. Veja a pasta evidencias_tcc2.
 echo Um arquivo ZIP de evidencias tambem foi criado.
start "" "%CD%\evidencias_tcc2"
pause
exit /b 0
:falha
echo.
echo A validacao nao foi concluida completamente. Nao apague os logs.
echo Veja a pasta evidencias_tcc2 e envie o ZIP gerado.
pause
exit /b 1
