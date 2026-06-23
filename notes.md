python -m venv myenv
myenv\Scripts\activate
(myenv) ---> deactivate

pip install fastapi
pip install uvicorn

uvicorn main:app 
uvicorn main:app --reload