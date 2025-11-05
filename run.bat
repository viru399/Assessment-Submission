 @echo off
 pytest -v -s .\testCases\test_successfull_login.py
 pytest -v -s .\testCases\test_Failed_Login.py
 pytest -v -s .\testCases\test_data_fetched.py
 pause
