# Dossier Amarillo · validación local

16 de diciembre de 2026. La portada está en `/es/` y `/en/`. Yellow Airline tiene una URL de detalle por idioma. `/`, `?lang=es|en` y las antiguas rutas de categorías siguen siendo puntos de entrada.

## Decisiones

- La portada ordena el recorrido como perfil, Yellow Airline, experiencia, archivo de otros proyectos, competencias, sobre mí/formación y contacto. La navegación ofrece destinos a proyectos, experiencia, formación y contacto. Yellow Airline se etiqueta como proyecto personal; el caso de estudio separa la lectura técnica de la presentación para selección. Sus fuentes están fijadas a la revisión [`45a4b15`](https://github.com/KikolasDEV/yellow-airline/tree/45a4b151d936e1dd777ee5356d39767a370393e5). Las 69 pruebas documentadas pertenecen a Yellow Airline.
- Se mantiene el renderizado en Django. Las plantillas entregan contenido, enlaces, formularios y documentos sin JavaScript. El script añade preferencia de tema explícita, menú plegable y copiado del correo.
- El acento ámbar vincula la identidad con el apellido. `myportfolio/static/css/portfolio.css` define los tokens y componentes comunes; `sections.css` y `case-study.css` contienen las composiciones específicas. Geist y JetBrains Mono se sirven localmente, con sus licencias.

## Comprobaciones

| Comprobación | Resultado |
|---|---|
| Django | `python manage.py test projects.tests`: 10 pruebas superadas y comprobación del sistema sin incidencias. Incluye rutas, idiomas, SEO, descargas y respuestas del formulario. SMTP simulado: éxito, cero mensajes aceptados, excepción y validación de campos. |
| Navegación y contenido | La suite comprueba que las anclas de navegación existen, el orden de secciones es el esperado y los dos cursos de Python aparecen por separado con 2024. |
| Estáticos | `collectstatic` en un directorio temporal: los 12 recursos principales recopilados coincidieron byte por byte con sus fuentes. `node --check` pasó para `portfolio.js`. No hay pipeline de tipado o lint de frontend configurado en este proyecto. |
| Navegador | 16 capturas: portada ES y detalle EN, a 320, 390, 768 y 1440 px, en claro y oscuro. Sin desbordamiento horizontal en esa matriz. En móvil la captura destacada pasó de 348 × 861 a 350 × 242 px a un ancho de 390 px. |
| Interacciones | Se verificaron los dos PDF mediante descargas reales, el contenido del portapapeles, cambio de idioma, persistencia del tema tras recargar, enlace de salto, apertura y cierre de menú con teclado y devolución del foco con Escape. Las cuatro páginas conservaron la navegación móvil sin JS. |
| Espaciado y header | La separación entre el retrato y el texto de «De la escena a la pantalla» es de 20 px a 390 px. La cabecera sticky se comprobó en ambas páginas; las anclas no quedan bajo el header y el menú móvil conserva apertura, cierre y foco. |
| Refinamiento de diciembre | A 320, 390, 768 y 1440 px, la página no presenta desbordamiento horizontal; en móvil los logos de TypeScript, React y Python permanecen visibles. La navegación de cuatro destinos apunta a secciones existentes; en 320 px, al elegir Formación con el menú abierto, este se cierra y el título queda debajo de la cabecera sticky. |
| Accesibilidad | Lighthouse: 100/100 en las ocho combinaciones previas de páginas, temas y configuraciones de escritorio/móvil. Tras los últimos cambios, portada ES y caso EN vuelven a obtener 100/100 en accesibilidad, buenas prácticas y SEO, en escritorio y móvil; Agentic Browsing obtuvo 100 en móvil (n/a en escritorio para la portada). No se realizó una sesión con lector de pantalla ni se certifica conformidad WCAG completa. |
| Enlaces y contenido | Portadas, detalles, sitemap y robots respondieron HTTP 200. LinkedIn limitó la comprobación automática (HTTP 999). Se contrastaron datos profesionales con los CV locales; no se encontró carta de presentación para cotejarla. |
| Datos variables | Se retiraron disponibilidad, modalidad, movilidad e idiomas de la página mientras no se confirmen como vigentes. |

## Rendimiento

LCP en segundos, una traza local con caché fría por celda. Escritorio: 1440 × 900. Móvil: 390 × 844, Fast 4G y CPU ×4.

| Página | Escritorio claro | Escritorio oscuro | Móvil claro | Móvil oscuro |
|---|---:|---:|---:|---:|
| Portada ES | 0,364 | 0,343 | 2,146 | 2,204 |
| Caso EN | 0,339 | 0,249 | 1,811 | 1,271 |

CLS fue 0,00 en las ocho cargas. En una prueba adicional con CPU ×4, el evento de interacción más largo observado al usar el menú móvil, Escape y el acceso a proyectos duró 96 ms. Es una muestra de laboratorio, no INP de usuarios reales. No se verificaron rendimiento en producción ni entrega de correo a un buzón real.

Los informes de Lighthouse se guardaron fuera del repositorio en `%LOCALAPPDATA%\Temp\opencode\portfolio-audit-8000-final\` y `%LOCALAPPDATA%\Temp\opencode\portfolio-audit-final\`; las capturas incluyen `%LOCALAPPDATA%\Temp\opencode\refine-{home,case}-*.jpeg`.
