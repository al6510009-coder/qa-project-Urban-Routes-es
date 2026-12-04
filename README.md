Aquí tienes el contenido completo para tu archivo **README.md**, basado en tu proyecto Urban Routes y en el código de `main.py` y `data.py`.

# Proyecto de pruebas automatizadas – Urban Routes

## Descripción del proyecto

Este proyecto consiste en la automatización de pruebas de la aplicación web Urban Routes utilizando Python y Selenium.

El objetivo es verificar el funcionamiento del proceso de solicitud de un taxi, desde la selección de las direcciones de origen y destino hasta la confirmación del pedido.

Las pruebas automatizan diferentes acciones dentro de la aplicación, como seleccionar la tarifa Comfort, registrar un número de teléfono, introducir un código de confirmación, agregar una tarjeta bancaria, escribir un mensaje para el conductor, solicitar artículos adicionales y confirmar la solicitud del taxi.

## Tecnologías y técnicas utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar las pruebas automatizadas.
- **Selenium WebDriver:** herramienta utilizada para interactuar con los elementos de la aplicación web y automatizar las acciones del usuario.
- **Pytest:** framework utilizado para organizar y ejecutar los casos de prueba.
- **Chrome WebDriver:** navegador utilizado para ejecutar las pruebas automatizadas.
- **Localizadores:** se utilizan ID, CSS Selectors, Class Name y XPath para identificar los elementos de la página.
- **Esperas explícitas:** se utiliza WebDriverWait junto con expected_conditions para esperar a que los elementos estén visibles, disponibles o sean interactivos.
- **Page Object Model (POM):** se utiliza la clase UrbanRoutesPage para organizar los localizadores y métodos que interactúan con la aplicación.
- **Registro de rendimiento de Chrome:** se utiliza para recuperar el código de confirmación del teléfono mediante la función retrieve_phone_code().

## Estructura del proyecto

- `main.py`: contiene los localizadores, métodos de interacción y casos de prueba automatizados.
- `data.py`: contiene la URL de la aplicación y los datos utilizados durante las pruebas.
- `README.md`: contiene la descripción del proyecto y las instrucciones para ejecutar las pruebas.

## Instrucciones para ejecutar las pruebas

### 1. Requisitos previos

Antes de ejecutar las pruebas, es necesario tener instalado:

- Python 3.
- Google Chrome.
- PyCharm o una terminal para ejecutar los comandos.

### 2. Instalar las dependencias

Abrir la terminal del proyecto y ejecutar:

```
pip install pytest selenium
```

### 3. Configurar los datos

Verificar que el archivo data.py contenga la URL de Urban Routes y los datos necesarios para ejecutar las pruebas:

- URL de la aplicación.
- Dirección de origen.
- Dirección de destino.
- Número de teléfono.
- Datos de la tarjeta bancaria.
- Mensaje para el conductor.

### 4. Ejecutar todas las pruebas

Desde la terminal, ubicada en la carpeta principal del proyecto, ejecutar:


pytest main.py


### 5. Ejecutar una prueba específica

Para ejecutar un caso de prueba individual, utilizar:

```
pytest main.py::TestUrbanRoutes::test_set_route
```

Se puede reemplazar test_set_route por el nombre de cualquier otro método de prueba de la clase TestUrbanRoutes.

### 6. Verificar los resultados

Al finalizar la ejecución, Pytest mostrará en la terminal el resultado de las pruebas:

- `PASSED`: la prueba se ejecutó correctamente.
- `FAILED`: la prueba presentó un error.

Los resultados permiten identificar si las funcionalidades automatizadas se ejecutan según lo esperado.

**Importante:** guarda el archivo con el nombre README.md en la carpeta principal del proyecto, al mismo nivel que main.py y data.py.