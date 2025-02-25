@echo off
setlocal enabledelayedexpansion

echo =======================================
echo    Browser Use CLI - Installation Test 
echo =======================================

:: Step 1: Check prerequisites
echo.
echo Step 1: Checking prerequisites...
python browser_use_starter/verify_setup.py
if %ERRORLEVEL% neq 0 (
    echo.
    echo Prerequisite check failed. Please fix the issues before continuing.
    echo See TESTING.md for detailed instructions.
    exit /b 1
)

:: Step 2: Install package if needed
echo.
echo Step 2: Installing package...
where uv >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo Using uv to install package...
    uv pip install -e .
) else (
    echo Using pip to install package...
    pip install -e .
)

if %ERRORLEVEL% neq 0 (
    echo Failed to install package.
    exit /b 1
) else (
    echo Package installed successfully.
)

:: Step 3: Run browser test
echo.
echo Step 3: Running browser test...
python browser_use_starter/test_browser.py
if %ERRORLEVEL% neq 0 (
    echo.
    echo Browser test failed. See error messages above.
    exit /b 1
)

:: Step 4: Run a simple task with the agent
echo.
echo Step 4: Running a simple task with the agent...
echo This will open a browser and perform a simple search.
echo Press Ctrl+C to skip this step if needed.
echo.
pause

echo Running agent with a simple task...
python browser_use_starter/agent.py "Go to google.com and search for 'browser automation test'"
if %ERRORLEVEL% neq 0 (
    echo.
    echo Agent test failed. See error messages above.
    exit /b 1
)

:: Final summary
echo.
echo =======================================
echo    Installation Test Complete!         
echo =======================================
echo.
echo All tests passed successfully!
echo You can now use the Browser Use CLI tool.
echo Try running: browser-task "Your task here"

exit /b 0 