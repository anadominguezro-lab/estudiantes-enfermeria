// Datos del libro en el que se basa la app y textos de la página «Sobre esta app».
// Los textos HTML van entre comillas invertidas y se pueden editar como los de content-*.js.
window.LIBRO = {
  titulo: "La rotación en Atención Primaria",
  subtitulo: "Guía práctica para estudiantes de enfermería",
  autora: "Ana Domínguez Rodríguez",
  autoraDescripcion: "Enfermera de familia en atención primaria",
  edicion: "Primera edición: diciembre de 2026",
  isbn: "978-84-09-95552-7",
  depositoLegal: "M-30074-2026",
  contacto: "guiarotacionap@gmail.com",
  aviso: "Material docente. No sustituye a los protocolos vigentes de cada centro ni a las guías de práctica clínica en vigor. Dosis, cifras y calendarios son referencias de estudio: confírmalos siempre con el documento oficial en vigor.",
  comoUsar: `
<p>Hay cifras que esta app no cierra: una dosis, un umbral, una edad o un intervalo que cambia de una comunidad a otra, de un laboratorio a otro o de una guía a la siguiente. Donde ocurre, el texto lo dice, explica <em>de qué</em> depende y remite al documento que manda. No es una cautela de trámite ni un hueco sin rellenar: una cifra de esas aprendida de memoria es un error esperando el día en que el material se quede viejo y tú sigas acordándote.</p>
<p>Lo que sí encontrarás cerrado es todo lo demás: la técnica, la secuencia, el razonamiento y los criterios que no dependen del sitio. Eso no cambia de un centro a otro.</p>
<h3>Los cuatro avisos</h3>
<p>Se distinguen por el símbolo y por el marco, nunca solo por el color, para que funcionen igual impresos en blanco y negro.</p>
<div class="callout alerta"><span class="lbl">Alerta</span> Algo que puede hacer daño si se hace mal, o una señal que obliga a avisar o a derivar sin esperar.</div>
<div class="callout truco"><span class="lbl">Consejo</span> Lo que se aprende con los años y no está en los protocolos: la forma de decir algo, el gesto que evita un problema, la regla para no dejarse nada.</div>
<div class="callout verifica"><span class="lbl">Comprueba en el centro</span> Aquí hay una cifra, una pauta o un circuito que depende de dónde estés o del año en que leas. La etiqueta de cada recuadro te dice de qué depende exactamente.</div>
<div class="callout pregunta"><span class="lbl">Para pensar</span> Una pregunta para llevarle a tu tutora, o para mirar tú durante la rotación. No tiene respuesta aquí a propósito.</div>
<h3>Lo que puedes hacer en la app</h3>
<ul>
<li><strong>Guía.</strong> Nueve bloques, en el orden de la rotación. Al final de cada tema marca «He leído este tema» y el tubo de ese bloque se llena en la portada.</li>
<li><strong>Figuras.</strong> Tócalas para verlas a pantalla completa y ampliarlas.</li>
<li><strong>Checklist.</strong> Lo que se espera que hayas observado o hecho al terminar, con su nivel: O (observar), A (hacer acompañada) o S (hacer con supervisión indirecta). Márcala tú; la evaluación la hace tu tutora. «Exportar para firma» prepara una hoja para imprimir o guardar en PDF.</li>
<li><strong>Buscar.</strong> Encuentra cualquier palabra en todos los temas, sin necesidad de tildes.</li>
<li><strong>Sin conexión.</strong> Instálala en la pantalla de inicio (los pasos para iPhone y Android están más abajo) y ábrela una vez con conexión: después funciona sin datos.</li>
<li><strong>Imprimir.</strong> Cada tema se imprime limpio, en blanco y negro.</li>
<li><strong>Tu progreso es privado.</strong> Lo que marcas se guarda solo en tu teléfono. No hay cuentas ni servidor.</li>
</ul>
`,
  fuentes: `
<p>Las fuentes que sostienen este libro son, en su mayoría, guías de práctica clínica y documentos de sociedades científicas que se actualizan con regularidad. Por eso se citan por su nombre y organismo y no por una edición concreta: consulta siempre la versión vigente en el momento en que leas esto.</p>
<p>En la app, las fuentes de cada bloque aparecen al final de cada uno de sus temas, en «Fuentes de este bloque».</p>
`,
  declaracionIA: `
<p>En la elaboración de esta obra se han utilizado herramientas de inteligencia artificial generativa. Dejarlo por escrito me parece parte de la honestidad que le pido a cualquier material docente, y además es un dato que algunos registros y plataformas de publicación solicitan de forma expresa.</p>
<h4>Qué he hecho yo</h4>
<p>La iniciativa, el enfoque y la estructura del libro son míos. He decidido qué bloques lo componen, en qué orden, con qué profundidad y con qué criterio clínico. Parte del contenido —los capítulos de procesos crónicos y de heridas— procede de materiales docentes que yo había redactado previamente para las estudiantes que rotan conmigo.</p>
<p>He revisado y validado todo el contenido clínico, una por una las afirmaciones, las cifras, las escalas y las figuras, y he decidido qué se quedaba, qué se corregía y qué se eliminaba. Las decisiones sobre qué es seguro enseñar y cómo enseñarlo son mías, y la responsabilidad sobre el contenido final también.</p>
<h4>En qué me ha ayudado la inteligencia artificial</h4>
<p>He trabajado con un asistente conversacional (Claude, de Anthropic) como ayuda de redacción y de edición. Concretamente: redactar borradores de los capítulos a partir de mis indicaciones, reorganizar en temas más breves los materiales que yo ya tenía escritos, unificar el estilo y el formato de todo el conjunto, contrastar el contenido clínico con las guías vigentes y señalarme contradicciones, cifras dudosas y erratas, y preparar las figuras del modo que se explica a continuación. Cada corrección propuesta la he revisado y decidido yo.</p>
<p>Las figuras siguen dos caminos. Tres están dibujadas íntegramente por ordenador a partir de datos: el algoritmo de soporte vital básico, las curvas de espirometría y la gráfica de percentiles. Las demás parten de ilustraciones generadas con Gemini, de Google, a partir de descripciones escritas para este libro; sobre ellas se han dibujado después los rótulos, las marcas y las líneas que exigen precisión clínica, como los nombres de las venas del brazo, la colocación de los electrodos del electrocardiograma, las zonas de punción, los puntos de exploración con monofilamento, las capas del vendaje o los puntos de apoyo de las zonas de presión. Las imágenes de partida se han revisado y seleccionado una a una, y se han descartado y vuelto a pedir todas las que no representaban bien la técnica.</p>
<h4>Qué no ha hecho</h4>
<p>Ninguna herramienta de inteligencia artificial figura como autora, porque no lo es: no asume responsabilidad sobre el contenido. Tampoco se ha utilizado para decidir qué es correcto clínicamente. Cuando el texto recoge una cifra, una dosis o un criterio, procede de las fuentes recogidas en la bibliografía y ha sido contrastado por mí.</p>
<p>Esta obra no contiene datos de pacientes reales. En ningún momento se ha introducido en ninguna herramienta información clínica identificable de ninguna persona.</p>
`
};
