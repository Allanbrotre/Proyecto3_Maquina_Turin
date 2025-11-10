1. Proyecto: Simulador de Máquina de Turing



Este proyecto es un simulador visual de una Máquina de Turing desarrollado en Python, cumpliendo con los requisitos del curso Lenguaje Formales y Autómatas. El simulador permite al usuario ingresar una cadena de entrada, seleccionar una de las máquinas de Turing predefinidas y observar la simulación paso a paso o de forma automática.



La interfaz gráfica, construida con tkinter, muestra la cinta, el cabezal de lectura/escritura y el estado actual de la máquina en tiempo real.



2. Características 


 * Interfaz Gráfica Sencilla: Visualización clara de la cinta (infinita), el cabezal y el estado actual.

	* Doble Modo de Ejecución: El usuario puede ejecutar la simulación paso a paso o de forma automática

	* Evaluación de Expresiones Regulares: Incluye 5 máquinas de Turing diseñadas para reconocer lenguajes definidos por las siguientes expresiones:


	1. (a|b)*abb
	2.0*1*
	3.(ab)*
	4.1(01)*0
	5.(a+b)*a(a+b)*

	Al finalizar la simulación, el programa indica si la cadena fue aceptada o rechazada


3. Requisitos

Para ejecutar el simulador, solo necesitas:

* Python 3.13.9 o superiores ( para saber si tiene python puede usar este comando en su terminal python --version) 

* Tkinter (generalmente viene preinstalado con Python)



4. Instrucciones de instalación y ejecución 


Como el proyecto esta escrito en Python puro sin dependencias externas (más allá de tkinter), no requiere instalación.


	1. Clone o descargar el repositorio desde Git
	2. Asegurate de tener los dos archivos principales en la misma carpeta: 
		* Maquina_Turin.py
		* main_gui.py


 	3. Abre una terminal o consola, navega a la carpeta del proyecto
	4. Ejecuta el archivo main_gui.py usando python 

		python main_gui.py


5. Como usar el simulador


	1. Ingresar Cadena: Escribe la cadena que deseas evaluar en el campo Cadena de 	Entrada.

	2. Seleccionar Máquina: Elige la expresión regular que quieres usar para evaluar la cadena en el menú desplegable Exp. Regular.

	3. Ejecutar:

		* Ejecutar (Auto): Inicia la simulación automática. Verás los pasos correr hasta que la máquina llegue a un estado de aceptación o rechazo.

		* Paso a Paso: Ejecuta un solo paso de la simulación. El botón se reactivará para que puedas seguir presionándolo y avanzar a tu propio ritmo.

		* Reset: Limpia la simulación actual y la pantalla, preparándola para una nueva entrada.

	







