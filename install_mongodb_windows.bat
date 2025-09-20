@echo off
echo ========================================
echo MongoDB Installation Script for Windows
echo ========================================
echo.

echo Checking if MongoDB is already installed...
mongod --version >nul 2>&1
if %errorlevel% == 0 (
    echo ✅ MongoDB is already installed!
    echo.
    echo Starting MongoDB service...
    net start MongoDB
    if %errorlevel% == 0 (
        echo ✅ MongoDB service started successfully!
        echo.
        echo Testing connection...
        python test_local_mongodb.py
    ) else (
        echo ❌ Failed to start MongoDB service
        echo Please run this script as Administrator
    )
    goto :end
)

echo MongoDB is not installed. Starting installation process...
echo.

echo Step 1: Download MongoDB Community Server
echo =========================================
echo Please download MongoDB Community Server from:
echo https://www.mongodb.com/try/download/community
echo.
echo Choose:
echo - Version: Latest (7.0.x)
echo - Package: MSI
echo - Platform: Windows
echo.
pause

echo.
echo Step 2: Installation Instructions
echo =================================
echo 1. Run the downloaded MSI file
echo 2. Choose "Complete" installation
echo 3. Check "Install MongoDB as a Service"
echo 4. Check "Run service as Network Service user"
echo 5. Check "Install MongoDB Compass" (optional GUI tool)
echo 6. Complete the installation
echo.
pause

echo.
echo Step 3: Verify Installation
echo ===========================
echo After installation, run this script again to test the connection.
echo.

echo Step 4: Manual Setup (if needed)
echo ================================
echo If MongoDB doesn't start automatically:
echo 1. Open Command Prompt as Administrator
echo 2. Run: net start MongoDB
echo 3. Or create data directory: mkdir C:\data\db
echo 4. Start manually: mongod --dbpath C:\data\db
echo.

echo Alternative: Use MongoDB Atlas (Cloud)
echo =====================================
echo If you prefer cloud database:
echo 1. Go to https://cloud.mongodb.com/
echo 2. Create free account
echo 3. Create cluster
echo 4. Run: python test_mongodb_connection.py
echo.

:end
echo.
echo Press any key to exit...
pause >nul


