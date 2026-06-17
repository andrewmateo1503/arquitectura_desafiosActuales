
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


## 3. Parte 3: Respuestas a Preguntas de Análisis

### 3.1. ¿Qué fue más rápido de implementar y desplegar?
* **Implementación:** El desarrollo con **Docker** fue ligeramente más rápido en cuanto a la estructura del código, ya que sigue el modelo clásico de un servidor web tradicional con Flask en Python.
* **Despliegue:** **Serverless** es sustancialmente más rápido para desplegar en entornos de producción reales. Con Serverless Framework, un solo comando (`serverless deploy`) empaqueta el código, crea las directivas de seguridad e interconecta de manera automatizada la función (Lambda) y el punto de acceso (API Gateway) en la nube. Con Docker, desplegar requiere configurar manualmente balanceadores de carga, repositorios de contenedores y servicios orquestados (como ECS o Kubernetes), demandando mucho más tiempo.

### 3.2. ¿Qué complejidad encontraste en cada tecnología?
* **Complejidad en Docker:**
  * Configuración y depuración del entorno en el `Dockerfile` (administración de imágenes base, compatibilidad de ejecutables y dependencias).
  * Configuración del mapeo de puertos de red entre la máquina local y el contenedor (`-p 5000:5000`).
* **Complejidad en Serverless:**
  * Curva de aprendizaje para adaptarse al paradigma orientado a eventos (procesar la estructura específica del objeto `event` y formular respuestas HTTP estructuradas).
  * Dependencia de herramientas locales adicionales como `serverless-offline` para simular la nube localmente sin costos.

### 3.3. ¿Qué arquitectura recomendarías para una aplicación con picos de alto volumen de tráfico?
Se recomienda una **Arquitectura Serverless (FaaS)** para aplicaciones que experimentan picos de tráfico altamente variables e impredecibles.

**Justificación:**
1. **Escalabilidad Horizontal Automática e Instantánea:** La nube escala el número de ejecuciones de la función en milisegundos para responder a cada solicitud entrante sin necesidad de aprovisionar infraestructura manual.
2. **Optimización de Costos:** No hay servidores encendidos en reposo cobrando costes fijos. Se paga únicamente por los milisegundos de procesamiento consumidos.
3. **Mantenimiento Operacional Reducido:** El proveedor de nube se encarga de la alta disponibilidad y parches de seguridad del sistema operativo.
```
