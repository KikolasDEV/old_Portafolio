# AGENTS.md — KikolasDEV

Este archivo recoge el contexto permanente del portfolio, el perfil profesional que debe comunicar y las reglas de diseño e implementación. Leerlo antes de tocar plantillas, estilos, contenido profesional, rutas o recursos visuales.

## 1. Proyecto y propósito

- Portfolio profesional personal de José Francisco González Amarillo, conocido como **Kiko Amarillo / KikolasDEV**.
- El sitio está construido con **Django y plantillas renderizadas en servidor**, HTML, CSS y JavaScript progresivo. Respetar esta arquitectura; no migrar a otro framework, añadir un CMS ni introducir dependencias sin una necesidad demostrable.
- La web sirve dos recorridos complementarios:
  - **Recruiters y RRHH:** entender el perfil, la experiencia, el CV, la disponibilidad y cómo contactar con el mínimo de fricción.
  - **Developers, Engineering Managers y CTOs:** comprobar proyectos, decisiones técnicas, arquitectura, código, pruebas y límites de la evidencia.
- La prioridad es transmitir profesionalidad, criterio técnico, experiencia y personalidad con ejemplos verificables; no parecer una plantilla de portfolio ni una interfaz generada automáticamente.

## 2. Contexto profesional que se puede comunicar

Utilizar este contexto en la web y materiales del portfolio, manteniendo consistencia con los CV maestros en español e inglés:

- **Perfil:** Full Stack Developer; foco de frontend respaldado por experiencia con APIs, persistencia y lógica de backend. Especialización y método: **AI-Assisted Software Engineering**, con responsabilidad humana sobre requisitos, arquitectura, revisión, pruebas y entrega.
- **Nombre profesional:** José Francisco González Amarillo; Kiko Amarillo; marca KikolasDEV. Base: Jerez de la Frontera, España.
- **Experiencia en DYPAI:** Full Stack Developer, septiembre de 2024–diciembre de 2025. Trabajo descrito en los materiales: interfaces y componentes React; endpoints REST con Flask/FastAPI; MongoDB; almacenamiento de imágenes en AWS S3; apoyo de GPT/v0 en diseño e implementación; coordinación con Notion y control de cambios con GitHub/Fork.
- **Abaco Developments:** prácticas FCT en desarrollo de software, abril–junio de 2024; Python y FlySpeed SQL. Identificarlo siempre como prácticas, no como empleo equivalente a DYPAI.
- **Formación:** Desarrollo de Aplicaciones Multiplataforma (DAM), IES Vista Alegre, 2022–2024; Desarrollo de Aplicaciones Web (DAW), Ilerna Online, 2025–2026; programa presentado en el CV como Máster en Desarrollo con IA, BIG School, julio–septiembre de 2026; grado en Arte Dramático, ESAD de Sevilla, 2015–2019. Formación complementaria de Java, MySQL, Docker, Python y Django cuando resulte pertinente.
- **Stack a agrupar por evidencia y área:** frontend —JavaScript, TypeScript, React, Next.js, Angular, HTML/CSS, Tailwind—; backend —Node.js, Java/Spring Boot, Python, Django, Flask/FastAPI—; datos —PostgreSQL, MySQL, MongoDB—; testing/calidad —Vitest, Playwright, GitHub Actions—; cloud/entrega —AWS S3, Docker, Vercel—; desarrollo asistido por IA —Claude Code, OpenCode, GitHub Copilot, agentes, MCPs, skills y Spec-Driven Development (SDD).
- **Aprendizaje, no experiencia laboral:** Unity y Unreal Engine.
- **Trayectoria distintiva:** los estudios de Arte Dramático son un dato personal/profesional relevante para explicar la sensibilidad visual y narrativa; no presentarlos como formación informática.
- **Datos variables:** disponibilidad inmediata, movilidad geográfica, presencial/híbrido, permiso B e idiomas (español nativo e inglés avanzado) aparecen en los materiales revisados, pero pueden caducar. Confirmar con el CV vigente o con el usuario antes de publicarlos como actuales.
- **No inventar:** porcentajes de conocimiento, métricas de negocio, impactos, número de usuarios, resultados de pagos reales, certificaciones, nivel técnico no evidenciado ni experiencia profesional con herramientas usadas solo en formación o proyectos personales.

### Fuentes públicas y recursos

- Portfolio local: rutas bilingües `/es/` y `/en/`; compatibilidad con `/` y `?lang=es|en`.
- Contacto público: `kikoamarillo94@gmail.com`.
- GitHub: <https://github.com/KikolasDEV>
- LinkedIn: <https://www.linkedin.com/in/kikoamarillo/>
- CV maestro español: `myportfolio/static/CV_Maestro.pdf`.
- CV maestro inglés: `myportfolio/static/CV_Maestro_EN.pdf`.
- Yellow Airline: repositorio <https://github.com/KikolasDEV/yellow-airline>; demo <https://yellow-airline-next.vercel.app/>.
- Otros proyectos personales/formativos: `recetas-prueba-tecnica`, `blog-capstone-project`, `PasswordManager` y `java-2901`, bajo el GitHub indicado. Etiquetar su naturaleza correctamente; no llamarlos encargos profesionales.
- No se encontró una carta de presentación en el repositorio durante la auditoría. No reconstruir ni atribuirle contenido sin recibirla.

## 3. Yellow Airline: evidencia y límites

El caso de estudio es la principal evidencia de ingeniería, no solo una ficha de producto. Verificarlo antes de cada edición en el repositorio y las ejecuciones de CI; documentar la revisión consultada.

- La revisión contrastada durante el diseño fue `45a4b151d936e1dd777ee5356d39767a370393e5`. No asumir que esa revisión seguirá siendo la más reciente.
- Aplicación modular en `web/`: Next.js, React, TypeScript, Prisma y PostgreSQL.
- Explicar el problema concreto de concurrencia: transacciones/bloqueo de fila y restricciones únicas protegen la asignación de plazas.
- Explicar autenticación/autorización y Stripe solo en la medida que el código y pruebas vigentes lo respalden: cookies protegidas, propiedad de pedidos, idempotencia, webhooks firmados y comprobación de importe/estado.
- El recuento contrastado fue **69 pruebas documentadas: 21 unitarias, 32 de integración y 16 E2E**. Las de concurrencia usan PostgreSQL real; Stripe se simula en CI y los recorridos Playwright interceptan API. Diferenciar estos niveles de prueba.
- La demo no realiza cargos reales ni emite billetes válidos. La disponibilidad de la portada pública no prueba qué SHA está desplegado ni el funcionamiento del checkout.
- Existe una revisión de pull requests con Claude configurada; su existencia no significa que la revisión haya pasado. La lógica de sugerencias de destinos no debe llamarse IA si el código solo prioriza o filtra datos.
- Usar capturas reales de la aplicación con texto alternativo descriptivo; no fabricar mockups o métricas que parezcan resultados reales.

## 4. Identidad visual aprobada

- Dirección actual: **Dossier Amarillo** — composición editorial, minimalismo técnico y tono profesional, con tratamiento de producto digital premium.
- El acento ámbar es deliberado y relaciona la identidad con el apellido. **No cambiar la paleta** global ni local sin petición explícita.
- Mantener composición equilibrada, tipografía clara, espacios intencionales, jerarquía editorial y secciones con ritmo variado. No reducir toda la página a tarjetas idénticas.
- Evitar estética genérica de IA, exceso de gradientes, glassmorphism, glow, sombras pesadas, animaciones de exhibición, badges repetidos y colecciones de logos sin una función.
- Los logos de tecnologías solo se añaden cuando mejoran el reconocimiento o la lectura. Acompañarlos siempre de nombre textual; iconos puramente decorativos tienen `alt=""`/`aria-hidden`.
- Usar Geist para lectura y títulos; JetBrains Mono únicamente para anotaciones técnicas. Preferir fuentes locales del proyecto y fallbacks; no añadir peticiones externas sin motivo.
- El portfolio ya ofrece tema claro/oscuro con preferencia del sistema y persistencia de selección. Mantener paridad funcional, contraste y validación en ambos.
- Los cambios de diseño son graduales: primero corregir fricción/espaciado; no rehacer la identidad aprobada ni volver a la paleta anterior de forma automática.

## 5. Design system y layout

- Tokens semánticos centralizados en `myportfolio/static/css/portfolio.css`: backgrounds/surfaces, texto, muted, acento, estados, bordes, radios, tipografía, espaciado y breakpoints.
- Usar múltiplos de 4/8 px, `clamp()` con moderación, Grid/Flexbox y anchuras de lectura apropiadas.
- Enfoque mobile-first; comprobar como mínimo móvil estrecho (320/390 px), tablet (768 px) y escritorio (1440 px). Revisar ampliación y reflujo.
- Componentes base coherentes: header, enlaces/CTAs, campos, estados, figuras con pie, experiencia y casos de estudio. Evitar abstracciones que compliquen la revisión de contenido.
- Las imágenes declaran dimensiones para evitar CLS; respetar aspect ratio con `height:auto`, tamaños adecuados y `loading=lazy` solo cuando no sean contenido principal.
- El header es sticky, permanece en el flujo normal y no debe tapar anchors, foco, menú móvil ni contenido al abrir/cerrar.

## 6. Arquitectura de información y UX

- Navegación: marca con vuelta al inicio, proyectos, experiencia/contacto, selector accesible ES/EN y tema. En móvil, menú operable con teclado, Escape y foco visible.
- Hero: nombre profesional, Full Stack Developer, especialización en AI-assisted engineering, experiencia respaldada, disponibilidad vigente, CTA de proyectos, CV y enlaces de contacto/sociales. Fotografía equilibrada, no protagonista por encima de la evidencia.
- Portada: resumen destacado de Yellow Airline y acceso claro a su caso de estudio; después experiencia profesional, otros repositorios, competencias, formación/sobre mí y contacto.
- Yellow Airline tiene detalle bilingüe independiente. Incluir producto, capturas, stack, evolución, problemas/soluciones, concurrencia, seguridad, Stripe, testing, CI y método de IA solo con evidencia.
- Otros proyectos se priorizan y etiquetan por relevancia y naturaleza: trabajo profesional, personal, prueba técnica o formativo. Evitar filtros/carruseles sin utilidad.
- Competencias: frontend, backend, bases de datos, cloud/DevOps, testing/calidad y desarrollo asistido por IA. No usar barras subjetivas o porcentajes de dominio.
- Formación compacta. El contacto ofrece correo, LinkedIn, GitHub, CV localizado y copia de email con feedback accesible. Mantener el formulario solo si funciona y ofrece una alternativa directa.
- Mensajes de error, carga, éxito y vacío deben describir el estado real; no anunciar envío si el backend no aceptó el mensaje.

## 7. Accesibilidad, rendimiento y SEO

- Objetivo **WCAG 2.2 AA**: HTML semántico, una jerarquía correcta de encabezados, navegación completa por teclado, foco perceptible y no oculto, etiquetas asociadas, nombre accesible que incluya el texto visible, áreas de interacción suficientes, texto alternativo útil y `prefers-reduced-motion`.
- Objetivos de contraste: 4,5:1 para texto normal y 3:1 para texto grande y componentes cuando aplique. Validar light y dark. Auditorías automáticas complementan, no sustituyen, revisión manual/lector de pantalla.
- Rendimiento objetivo: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1. Distinguir resultados de laboratorio y datos reales de usuarios; no afirmar INP real sin datos de campo.
- Priorizar imágenes y fuentes locales optimizadas, layout estable, lazy loading selectivo y JavaScript mínimo.
- Cada idioma y página importante tiene metadatos propios, canonical, Open Graph y `hreflang` correctos. Mantener sitemap y robots coherentes con rutas que devuelven contenido útil.
- No fijar un dominio público distinto del confirmado. Revisar enlaces externos, CV y rutas locales tras modificar el dominio o URL.

## 8. Reglas de implementación y seguridad

- Mantener cambios pequeños, consistentes con Django y fáciles de revisar; no introducir dependencias o migraciones innecesarias.
- El contenido, enlaces, CV y formularios principales deben funcionar con progressive enhancement y HTML del servidor, sin requerir JavaScript para navegar o leer.
- En formularios conservar CSRF, validar en servidor, mantener la entrada si falla, asociar errores al control y dar alternativa `mailto:`. No enviar correos reales en pruebas.
- No registrar ni exponer datos personales del formulario o secretos.
- No cambiar el valor local de `DEBUG` en `settings.py`.
- No usar ni inspeccionar secretos de `.env`; nunca copiarlos a pruebas, documentación, capturas o commits.
- No modificar ni incluir `myportfolio/db.sqlite3`, `__pycache__`, `*.pyc`, datos locales, salidas de `collectstatic` o capturas de pruebas dentro de commits.
- Conservar cualquier trabajo del usuario ajeno a la tarea. Antes de staging, revisar estado, diff y lista exacta de archivos.

## 9. Flujo de trabajo visual y Spec-Driven

Para una mejora amplia, mantener estas fases y validar cada bloque:

1. **Auditoría:** arquitectura, plantillas/CSS/JS, contenido, rutas y pruebas; identificar qué se conserva y qué necesita evidencia.
2. **Dirección artística:** comparar conceptos adecuados al contexto, justificar decisiones y conservar la identidad validada.
3. **Design system:** tokens semánticos, paleta aprobada, tipografía, escalas, temas, estados y componentes base.
4. **Layout, navbar y hero:** validar escritorio/tablet/móvil, idioma, temas, teclado y encaje del contenido antes de avanzar.
5. **Yellow Airline:** caso de estudio técnico con afirmaciones y capturas verificables.
6. **Resto de secciones:** experiencia, proyectos, stack, formación y contacto; separar hechos, formación y aprendizaje.
7. **Auditoría final:** capturas de navegador, responsive, ambos temas, WCAG manual y automatizada, rendimiento, enlaces, CV, SEO, tests y límites.

Para ajustes menores, no reabrir fases que no sean necesarias. Confirmar el problema con captura/medición, corregirlo de forma mínima y volver a revisar resoluciones, idioma y temas afectados.

## 10. Idiomas, Git y entrega

- La identidad visual y estructura deben ser equivalentes en español e inglés. Traducir con naturalidad, no palabra por palabra cuando resulte torpe.
- Al tocar i18n, cambiar solo textos, rutas/selector y recursos dependientes del idioma; comprobar formularios, CV ES/EN, meta, canonical y alternates.
- Crear commits pequeños, coherentes y separados por área funcional o visual, tras verificar el staging.
- **Nunca hacer push salvo que el usuario lo solicite explícitamente.**
- No incluir cambios locales ajenos ni reescribir historial. No descartar ni restaurar cambios existentes sin autorización.
- Al entregar, informar de commits, pruebas/capturas realmente ejecutadas y limitaciones; si solicita vista previa, proporcionar la URL local y dejar claro el estado del servidor.
