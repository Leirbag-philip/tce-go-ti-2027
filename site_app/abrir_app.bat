@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo =================================================================
echo   TCE-GO TI 2027 — Command Center (PWA Offline)
echo   Iniciando servidor local em http://localhost:8765
echo   Dica: no Chrome/Edge, clique no icone de "Instalar app" na URL!
echo   Para encerrar, feche esta janela preta.
echo =================================================================
echo.
where python >nul 2>nul
if %errorlevel%==0 (
  start "" "http://localhost:8765/index.html"
  python -m http.server 8765
) else (
  echo Python nao encontrado — abrindo index.html diretamente...
  start "" "%~dp0index.html"
)
