# Hola Mundo DevOps

Proyecto académico de Electiva II: práctica de entrega continua. Aplicación web en Python y Flask con una página principal y un endpoint de estado.

## Requisitos
- Python 3.12 recomendado para ejecución local.
- Docker Desktop en modo contenedores Linux para construir y ejecutar la imagen.

## Ejecución local (PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Abrir http://localhost:8080. El endpoint `/health` devuelve JSON.

## Pruebas locales

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Docker

```powershell
docker build -t hola-mundo-devops:latest .
docker run --rm -p 8080:8080 --name hola-mundo-devops hola-mundo-devops:latest
```

Detener la ejecución local antes de usar Docker para evitar un conflicto en el puerto 8080. Para publicar la imagen, crear un repositorio público en Docker Hub y etiquetar y subir la imagen con el nombre de usuario propio. No se incluyen credenciales ni se ha publicado una imagen con una cuenta ajena.

La práctica se realiza manualmente. El profesor solicita entregar la URL de la imagen publicada en Docker Hub.
