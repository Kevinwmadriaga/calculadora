Generador de Números Pseudoaleatorios y Pruebas de Aleatoriedad

Este proyecto implementa generadores de números pseudoaleatorios y pruebas estadísticas para evaluar su aleatoriedad.
La interfaz gráfica está construida con Tkinter y CustomTkinter.

Características

Generadores de números pseudoaleatorios:

Cuadrados Medios

Productos Medios

Multiplicador Constante

Pruebas estadísticas incluidas:

Prueba de Medias → Usa un test Z para evaluar la media.

Prueba de Varianza → Basada en Chi².

Prueba de Uniformidad → Usa Chi² y muestra histograma + KDE.

Funciones extra:

Exportación de resultados a .txt

Visualización gráfica con Matplotlib

Modo claro/oscuro configurable con customtkinter

Requisitos

Asegúrate de tener instalado Python 3.8+.
Instala las dependencias con:

pip install customtkinter numpy scipy matplotlib

Ejecución

Ejecuta el programa principal desde la terminal:

python main.py


Se abrirá el Menú Principal, donde podrás elegir el método de generación.

Interfaz

Menú principal: selección de generador.

Ventana del generador: ingresar semillas y cantidad de números → generar secuencia.

Botones de prueba: abrir las pruebas estadísticas con los datos generados.

Pruebas: muestran resultados detallados y permiten exportar a .txt.

Ejemplo de flujo:

Selecciona Cuadrados Medios.

Ingresa una semilla y cantidad de números.

Haz clic en Generar.

Luego selecciona Prueba de Medias, Varianza o Uniformidad.

Estructura del Proyecto
.
├── main.py                # Código principal (generadores + pruebas + GUI)
├── prueba_medias.txt      # Resultados exportados de prueba de medias (ejemplo)
├── prueba_varianza.txt    # Resultados exportados de prueba de varianza (ejemplo)
├── prueba_uniformidad.txt # Resultados exportados de prueba de uniformidad (ejemplo)
└── README.md              # Este archivo

Métodos de Generación
Cuadrados Medios

Eleva al cuadrado la semilla, toma los dígitos centrales y genera el siguiente número.

Productos Medios

Multiplica dos semillas iniciales, toma los dígitos centrales y genera el siguiente número.

Multiplicador Constante

Multiplica la semilla por una constante y toma los dígitos centrales.

Pruebas de Aleatoriedad
-Prueba de Medias

Evalúa si la media muestral ≈ 0.5.

-Prueba de Varianza

Evalúa si la varianza ≈ 1/12.

-Prueba de Uniformidad

Evalúa si los números siguen una distribución uniforme en (0,1).
Incluye histograma con línea esperada y KDE.
