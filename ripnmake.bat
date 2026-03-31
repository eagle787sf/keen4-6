@echo off

cd keen4-6\static

echo Generating dummy data files...
python make_dummy.py
echo.

echo Converting data files to .OBJ ...
call make.bat

cd ..\..
