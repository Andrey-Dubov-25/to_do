from fastapi import FastAPI

from routes import router


app = FastAPI(
    title='To-Do API',
    description='API для управления задачами',
    version='0.1.0'
)

app.include_router(router)

@app.get('/')
def root():
    return {
        'message': 'Добро пожаловать в To-Do API! Для просмотра документации '
        'перейдите на /docs'
    }