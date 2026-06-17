
# Arquitectura y Desafíos Actuales

**Estudiante:** Andrew Vilcacundo y Alejandro Moreira


## Introducción
Esta práctica tiene como objetivo diseñar, implementar, ejecutar y comparar dos enfoques distintos para la creación de APIs REST:
1. **Contenedores con Docker**: Empaquetando un microservicio en Python (Flask).
2. **Serverless (FaaS)**: Creando una función local simulada con el Serverless Framework (Node.js).



## 1. Parte 1: Microservicio con Docker

### 1.1. Código de la Aplicación (`app.py`)
Implementamos una API REST en Python utilizando el micro-framework **Flask**. Configuramos el endpoint principal `/hello` y una redirección en la raíz `/` para una mejor experiencia de usuario.

```python
from flask import Flask, request, jsonify, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get('name', 'andrewvilcacundo')
    return redirect(url_for('hello', name=name))

@app.route('/hello')
def hello():
    name = request.args.get('name', 'andrewvilcacundo')
    return jsonify({
        "message": f"Hola {name} desde Docker"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

### 1.2. Configuración del Contenedor (`Dockerfile`)
Definimos las instrucciones para construir la imagen del contenedor basándonos en la imagen ligera de Python:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

### 1.3. Construcción y Ejecución
Para compilar y ejecutar el contenedor, se utilizaron los siguientes comandos:

```bash
# Construir la imagen
docker build -t hello-api .

# Ejecutar el contenedor
docker run -p 5000:5000 hello-api
```




### 1.4. Subir la Imagen a Docker Hub
Para disponibilizar la imagen de forma pública en Docker Hub, se ejecutan los siguientes comandos (reemplaza `<tu-usuario>` por tu usuario real de Docker Hub):

```bash
# Iniciar sesión
docker login

# Etiquetar la imagen local
docker tag hello-api <tu-usuario>/hello-api:latest

# Subir la imagen
docker push <tu-usuario>/hello-api:latest
```

---

## 2. Parte 2: Función Serverless Local

### 2.1. Configuración del Proyecto (`serverless.yml`)
Configuramos el Serverless Framework utilizando el proveedor de AWS y el plugin `serverless-offline` para emular localmente el comportamiento de AWS Lambda y API Gateway.

```yaml
service: serverless-api

provider:
  name: aws
  runtime: nodejs18.x
  region: us-east-1

plugins:
  - serverless-offline

functions:
  hello:
    handler: handler.hello
    events:
      - http:
          path: hello
          method: get
          cors: true
```

### 2.2. Implementación de la Función (`handler.js`)
La función en Node.js extrae los parámetros de consulta `name` del evento y retorna la respuesta con formato JSON compatible con API Gateway.

```javascript
'use strict';

module.exports.hello = async (event) => {
  const queryParams = event.queryStringParameters || {};
  const name = queryParams.name || 'andrewvilcacundo';

  return {
    statusCode: 200,
    headers: {
      'Content-Type': 'application/json',
      'Access-Control-Allow-Origin': '*'
    },
    body: JSON.stringify({
      message: `Hola {name} desde Serverless`
    }),
  };
};
```

### 2.3. Ejecución Local
Para arrancar el entorno serverless de forma local:

```bash
cd serverless-api
npm run dev
```
