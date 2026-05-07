# Cadena más larga

## Información general

Este proyecto contiene un programa desarrollado en Python que solicita al usuario cinco palabras y devuelve la cadena más larga.

La funcionalidad principal se encuentra en el archivo `mychar.py`, donde se define la función `cadena_mas_larga(lista_cadenas)`. Esta función recibe una lista de cadenas de texto y devuelve la cadena con mayor longitud.

En caso de que varias cadenas tengan la misma longitud máxima, el programa devuelve la primera según orden alfabético.

El programa también valida las entradas recibidas. Si la entrada no es una lista o alguno de sus elementos no es una cadena de texto, se lanza un error de tipo `TypeError`.

Además, el proyecto incluye un archivo `test.py` con pruebas unitarias desarrolladas mediante `unittest`, donde se comprueba el comportamiento del programa ante entradas válidas, entradas vacías, empates de longitud, símbolos, números, mayúsculas, minúsculas, entradas no válidas y datos aleatorios.

## Tecnologías utilizadas

| Tecnología | Descripción |
|---|---|
| Python 3.x | Lenguaje utilizado para desarrollar el programa. |
| unittest | Framework de pruebas incluido en Python, utilizado para validar el funcionamiento de `cadena_mas_larga`. |
| random | Módulo utilizado en las pruebas para generar datos aleatorios. |
| string | Módulo utilizado en las pruebas para generar cadenas aleatorias. |
| Git | Sistema de control de versiones utilizado para gestionar los cambios del proyecto. |
| GitHub | Plataforma utilizada para alojar el repositorio remoto. |

## Guía de despliegue

### 1. Descargar el proyecto

El proyecto puede descargarse desde GitHub mediante el siguiente comando:

```bash
git clone URL_DEL_REPOSITORIO
```

### 2. Acceder a la carpeta del proyecto

```bash
cd NOMBRE_CARPETA_DEL_PROYECTO
```

### 3. Comprobar la versión de Python

Antes de ejecutar el programa, se debe comprobar que Python está instalado:

```bash
python --version
```

### 4. Ejecutar el programa

El programa principal se ejecuta desde el archivo `mychar.py`:

```bash
python mychar.py
```

Durante la ejecución, el programa solicitará al usuario cinco palabras y mostrará por pantalla cuál es la cadena más larga.

### 5. Ejecutar las pruebas

Las pruebas unitarias pueden ejecutarse con el siguiente comando:

```bash
python -m unittest test.py
```

También puede ejecutarse directamente el archivo de pruebas:

```bash
python test.py
```

## Tabla de trazabilidad

| Versión | Fecha | Descripción de cambios |
|---|---|---|
| 0.1.0 | 07/05/2026 | Incorporación inicial del archivo `mychar.py` con la función `cadena_mas_larga`. |
| 0.1.1 | 07/05/2026 | Incorporación del archivo `test.py` con pruebas unitarias mediante `unittest`. |
| 0.1.2 | 07/05/2026 | Creación del fichero `README.md` con información técnica, guía de despliegue, trazabilidad y checklist de seguridad. |
| 0.2.0 | 07/05/2026 | Configuración de firma GPG para verificación de identidad en commits. |

## Checklist de seguridad

| Archivo o carpeta | Decisión | Razón técnica |
|---|---|---|
| `__pycache__/` | Ignorar | Carpeta generada automáticamente por Python al ejecutar el programa o las pruebas. No forma parte del código fuente. |
| `*.pyc` | Ignorar | Archivos compilados generados automáticamente por Python. Se pueden regenerar y no es necesario almacenarlos en el repositorio. |
| `.venv/` | Ignorar | Carpeta de entorno virtual local. Depende del equipo de desarrollo y puede ocupar espacio innecesario. |
| `venv/` | Ignorar | Carpeta habitual de entorno virtual. No debe subirse porque sus dependencias pueden instalarse de nuevo en otro equipo. |
| `env/` | Ignorar | Carpeta alternativa de entorno virtual. No forma parte del código fuente del programa. |
| `*.log` | Ignorar | Archivos de registro o depuración. Pueden contener información interna de ejecución o errores. |
| `*.sqlite3` | Ignorar | Ficheros de base de datos local o volátil que no deben formar parte del código fuente. |
| `.env` | Proteger / no subir | Puede contener variables de entorno, claves, tokens o credenciales sensibles. |
| Credenciales o claves privadas | Proteger / no subir | Su publicación supondría un riesgo de seguridad para el proyecto y para los servicios asociados. |