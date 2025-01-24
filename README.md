# Proyecto Flask

Este proyecto está construido con **Flask**, un microframework de Python para desarrollar aplicaciones web. A continuación, se incluyen las instrucciones esenciales para configurar y ejecutar el entorno de desarrollo.

---

## Requisitos previos

Antes de empezar, asegúrate de tener instalado:

- **Python 3.9.6**
- **pip3** (gestor de paquetes de Python)

---

## Instalación

Sigue los pasos a continuación para configurar el proyecto en tu máquina local.

### 1. Clona el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd <NOMBRE_DEL_REPOSITORIO>
```

### 2. Crea y activa el entorno virtual

Desde la raíz del proyecto:

- Crear el entorno virtual:

```bash
python3.9 -m venv env
```

- Activar el entorno virtual:
  - En macOS/Linux:
  ```
  source venv/bin/activate
  ```
  - En Windows:
  ```bash
  .\venv\Scripts\activate
  ```

### 3. Instala las dependencias

Instala las dependencias necesarias desde el archivo requirements.txt:

```
pip3 install -r requirements.txt
```

### 4. Ejecuta la aplicación

Inicia el servidor Flask con el siguiente comando:

```
python app.py
```
