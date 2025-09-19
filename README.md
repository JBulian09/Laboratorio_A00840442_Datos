# Laboratorio_A00840442_Datos
Carga de datos con Pandas
Qué tengo que hacer?
Preparación de ambiente para el Análisis de Datos en Python
Crear entorno virtual e instalar Jupyter Lab siguiendo ps siguientes pasos o similares dependiendo del sistema:
#Actualizar pip (gestor para instalar paquetes de python)
python3 -m pip install --upgrade pip

#Crear entorno virtual (venv) de Python
Un entorno virtual es un directorio que contiene una instalación de Python con librerías específicas requeridas por una aplicación.
Se recomienda crear uno al desarrollar una aplicación.
Antes de crearlo, en Ubuntu es necesario primero instalar el módulo venv (ajustar comando de acuerdo a su versión instalada de python)
En MacOS no es necesario instalarlo
       python3 --version  
       sudo apt install python3.10-venv     #En mi caso tengo verisón 3.10
Pasos:
1) Moverse al directorio donde se desea crear el entorno virtual
    cd directorio
2) Crear el entorno virtual en la carpeta indicada
   python3 -m venv .venv       
3)Activar el entorno virtual 
    source .venv/bin/activate
4) Congelar dependencias para compartir
   pip freeze > requirements.txt

Para desactivar el entorno virtual se escribe en el directorio correspondiente deactivate

Instalar librerías en este entorno virtual
#librerías para análisis de datos
    pip install pandas seaborn matplotlib

#Instalar ambiente de desarrollo Jupyter Lab
 JupyterLab es un ambiente más moderno que Jupyter Notebook para análisis de datos
    pip install jupyterlab
Para ejecutarlo en consola:
   jupyter lab
 Abrirá una pestaña en el navegador, o bien, copiar la dirección que se indica en consola en una pestaña del navegador:
http://localhost:888/lab/..... 

Actividad
Crea un notebook en JupyterLab y explora el uso básico de pandas.  Incluye al inicio el título de la actividad, tu nombre y matrícula.   LecturaDatos-Pandas-1.ipynbDownload LecturaDatos-Pandas-1.ipynb
Importa pandas
Lee el archivo .csv usando la función read_csv
Observa las primeras líneas usando la función head
Obtén diferentes combinaciones de columnas y datos.
Revisa los datos obtenidos por la función  describe
Considerando el material de apoyo.Introduccion-TiposDatos.pdfDownload Introduccion-TiposDatos.pdf
Agrega para cada variable del titanic su tipo (cuantitativa/cualitativa), subtipo, y en que rangos se encuentran.
Entrega el notebook (archivo con extensión ipynb) y el pdf

Sube tu notebook a tu repositorio LaboratorioMatricula en github. Comparte la liga para acceder al mismo.