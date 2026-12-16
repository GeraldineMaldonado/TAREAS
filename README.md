# TAREAS
TAREAS EN CLASE 
Proyecto Integrador: Juego del Ahorcado
Introducción
Este proyecto desarrolla el juego del ahorcado en Python, ejecutado en la consola. Su finalidad es aplicar lo aprendido en la asignatura: diseño de diagramas, estructuras lógicas, organización del código, programación funcional y control de versiones con GitHub.
Descripción del problema
Practicar vocabulario y ortografía con listas de palabras suele ser repetitivo. Se propone un juego sencillo que permita reforzar palabras de tecnología de forma entretenida, sin internet ni instalaciones complejas.
Alcance
El sistema permite jugar a una persona, con palabras aleatorias, seis intentos y la opción de repetir la partida. No incluye interfaz gráfica, usuarios ni base de datos.
Relación con los contenidos de la asignatura
Contenido	Aplicación en el juego
Diagramas y arquitectura	Casos de uso, diagrama de flujo y arquitectura por capas
Entorno y control de versiones	Python y repositorio en GitHub
Estructuras condicionales	Validar la letra y decidir si se gana o se pierde
Estructuras repetitivas	Turnos de la partida y opción de volver a jugar
Programación funcional	Funciones puras, all y expresiones generadoras
Cronograma
Semana	Actividad
1	Elección del programa y análisis del problema
2	Diagramas funcionales y arquitectura
3	Configuración del entorno y GitHub
4	Diagrama de flujo y primer avance del código
5	Condicionales y bucles
6	Validaciones y comentarios en el código
7	Programación funcional, pruebas y revisión
8	Entrega final, presentación y video
Explicación del sistema desarrollado
El programa elige una palabra al azar y muestra un guion por cada letra. En cada turno el jugador escribe una letra. El sistema comprueba que sea válida y no repetida; si está en la palabra, la revela, y si no, resta un intento y avanza el dibujo del ahorcado. La partida termina al completar la palabra o al agotar los seis intentos.
El código se organiza en tres partes: datos (palabras y dibujos), lógica (reglas del juego) e interfaz (entrada y salida por consola).
Reflexión sobre el impacto de la tecnología
La tecnología puede convertir una actividad de repaso en una experiencia interactiva y accesible. Con este programa buscamos un impacto positivo, aunque pequeño: apoyar la práctica de ortografía y vocabulario tecnológico. Funciona sin internet y no recoge datos personales.
También tiene límites: solo está en español, depende de tener un computador con Python y su interfaz de texto puede ser poco accesible para algunas personas. Como mejoras proponemos más categorías, una interfaz gráfica y compatibilidad probada con lectores de pantalla.
