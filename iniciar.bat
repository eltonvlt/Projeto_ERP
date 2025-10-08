@echo off
echo ========================================
echo    Sistema ERP - Gerenciamento Empresarial
echo    Desenvolvido em Python + Flask
echo    Interface em Português Brasileiro
echo ========================================
echo.
echo Iniciando sistema...
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERRO: Python não encontrado!
    echo Por favor, instale Python 3.7 ou superior.
    pause
    exit /b 1
)

REM Instalar dependências se necessário
echo Verificando dependências...
pip install -r requirements.txt

REM Executar aplicação
echo.
echo Iniciando servidor...
echo Acesse: http://localhost:5000
echo Para parar: Ctrl+C
echo.
python app.py

pause
