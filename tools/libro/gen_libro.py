"""Genera libro.js: datos del libro, «Cómo usar esta app», nota sobre las fuentes y declaración de uso de IA."""
import json, sys
SP, APP = sys.argv[1], sys.argv[2]
ia = open(SP + '/libro/ia.html', encoding='utf-8').read().strip()
fuentes_intro = open(SP + '/libro/fuentes_intro.html', encoding='utf-8').read().strip()

# Adaptado de «Cómo leer este libro» (p. 4 del libro). Cambios: «libro» -> «app/material» y lista de uso de la app.
como_usar = '''<p>Hay cifras que esta app no cierra: una dosis, un umbral, una edad o un intervalo que cambia de una comunidad a otra, de un laboratorio a otro o de una guía a la siguiente. Donde ocurre, el texto lo dice, explica <em>de qué</em> depende y remite al documento que manda. No es una cautela de trámite ni un hueco sin rellenar: una cifra de esas aprendida de memoria es un error esperando el día en que el material se quede viejo y tú sigas acordándote.</p>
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
<li><strong>Sin conexión.</strong> Instálala en la pantalla de inicio y ábrela una vez con conexión: después funciona sin datos.</li>
<li><strong>Imprimir.</strong> Cada tema se imprime limpio, en blanco y negro.</li>
<li><strong>Tu progreso es privado.</strong> Lo que marcas se guarda solo en tu teléfono. No hay cuentas ni servidor.</li>
</ul>'''

fuentes = fuentes_intro and ('<p>' + fuentes_intro + '</p>\n<p>En la app, las fuentes de cada bloque aparecen al final de cada uno de sus temas, en «Fuentes de este bloque».</p>')

libro = {
    'titulo': 'La rotación en Atención Primaria',
    'subtitulo': 'Guía práctica para estudiantes de enfermería',
    'autora': 'Ana Domínguez Rodríguez',
    'autoraDescripcion': 'Enfermera de familia en atención primaria',
    'edicion': 'Primera edición: diciembre de 2026',
    'isbn': '978-84-09-95552-7',
    'depositoLegal': 'M-30074-2026',
    'aviso': 'Material docente. No sustituye a los protocolos vigentes de cada centro ni a las guías de práctica clínica en vigor. Dosis, cifras y calendarios son referencias de estudio: confírmalos siempre con el documento oficial en vigor.',
}


def tpl(s):
    return s.replace('\\', '\\\\').replace('`', '\\`').replace('${', '\\${')


out = ['// Datos del libro en el que se basa la app y textos de la página «Sobre esta app».',
       '// Los textos HTML van entre comillas invertidas y se pueden editar como los de content-*.js.',
       'window.LIBRO = {']
for k, v in libro.items():
    out.append('  %s: %s,' % (k, json.dumps(v, ensure_ascii=False)))
out.append('  comoUsar: `\n' + tpl(como_usar) + '\n`,')
out.append('  fuentes: `\n' + tpl(fuentes) + '\n`,')
out.append('  declaracionIA: `\n' + tpl(ia) + '\n`')
out.append('};')
open(APP + '/libro.js', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('libro.js escrito')
