// Contenido de la guía. Fuente: «La rotación en Atención Primaria. Guía práctica para estudiantes
// de enfermería», de Ana Domínguez Rodríguez (ISBN 978-84-09-95552-7).
// Cada tema es HTML dentro de comillas invertidas. Para cambiar un texto, edítalo aquí y sube la
// versión de la caché en sw.js. No cambies los id de bloques ni de temas: el progreso depende de ellos.
window.BLOQUES = window.BLOQUES || [];

window.BLOQUES.push({
  id: "heridas",
  n: 8,
  tapon: "rosa",
  color: "#B4527A",
  titulo: "Heridas y curas",
  sub: "Heridas crónicas, úlceras y exploración del pie diabético. Se cura todas las semanas de la rotación.",
  semana: "Todas las semanas",
  imagen: "./img/bloque-8.jpg",
  fuentes: [
    { area: "Heridas crónicas y pie diabético", refs: [
      "Grupo Nacional para el Estudio y Asesoramiento en Úlceras por Presión y Heridas Crónicas (GNEAUPP). Documento técnico n.º II: clasificación-categorización de las lesiones relacionadas con la dependencia.",
      "European Pressure Ulcer Advisory Panel, National Pressure Injury Advisory Panel y Pan Pacific Pressure Injury Alliance. Prevention and Treatment of Pressure Ulcers/Injuries: Clinical Practice Guideline.",
      "Conferencia Nacional de Consenso sobre las Úlceras de la Extremidad Inferior (CONUEI). Documento de consenso.",
      "Martín-Rubio I, et al. Dispositivos oscilométricos frente a Doppler arterial en la medida del índice tobillo-brazo. Medicina Clínica, 2024.",
      "Comparación de dos oscilómetros automáticos frente al método tradicional con sonda Doppler en la determinación del índice tobillo-brazo. Atención Primaria Práctica, 2019.",
      "International Working Group on the Diabetic Foot (IWGDF). Guidelines on the prevention and management of diabetes-related foot disease.",
      "International Wound Infection Institute (IWII). Wound Infection in Clinical Practice. Documento de consenso.",
      "Murphy C, Atkin L, Swanson T, et al. Defying hard-to-heal wounds with an early antibiofilm intervention strategy: wound hygiene. Documento de consenso internacional. Journal of Wound Care.",
      "Schultz GS, et al. Wound bed preparation: a systematic approach to wound management. Wound Repair and Regeneration, 2003. Origen del esquema TIME.",
      "European Wound Management Association (EWMA). Documentos de posicionamiento sobre la preparación del lecho de la herida.",
    ] },
  ],
  temas: [

  { id:"her-1", titulo:"Heridas · Conceptos generales, ambiente húmedo y biofilm", min:4, html:`
<h3>Conceptos generales de herida crónica</h3>
<h4>Definición y fisiopatología</h4>
<p>Una herida crónica es aquella que no sigue el proceso normal de cicatrización en un tiempo esperado (generalmente &gt; 4-6 semanas), o que recidiva con frecuencia. Su mantenimiento obedece a factores locales y sistémicos que perpetúan el estado inflamatorio.</p>
<h4>Fases de la cicatrización (y por qué se bloquean)</h4>
<div class="tbl-scroll"><table>
<tr><th>Fase</th><th>Qué ocurre y qué puede bloquearlo</th></tr>
<tr><td><strong>Hemostasia</strong></td><td>Vasoconstricción, activación plaquetaria. Se interrumpe en coagulopatías o uso de anticoagulantes.</td></tr>
<tr><td><strong>Inflamación</strong></td><td>Limpieza de debris y bacterias. Se cronifica si hay infección, biofilm o isquemia.</td></tr>
<tr><td><strong>Proliferación</strong></td><td>Formación de tejido de granulación y epitelización. Bloqueada por hipoxia tisular, desnutrición o corticoides.</td></tr>
<tr><td><strong>Remodelación</strong></td><td>Maduración del colágeno (hasta 2 años). Alterada en diabetes, envejecimiento, tabaco.</td></tr>
</table></div>
<h4>Principios del ambiente húmedo (TIME)</h4>
<p>El paradigma de cuidado de heridas crónicas se articula en el acrónimo TIME, propuesto por Schultz y colaboradores en 2003 y difundido por la European Wound Management Association (EWMA):</p>
<div class="callout alerta"><span class="lbl">T — Tissue (tejido no viable)</span> Desbridamiento del tejido necrótico, esfacelado o desvitalizado. El tejido muerto sustenta biofilm e impide la granulación.</div>
<div class="callout truco"><span class="lbl">I — Infection/Inflammation (infección / inflamación)</span> Control de la carga bacteriana. Distinguir contaminación → colonización → infección local → infección invasiva. El biofilm es el principal obstáculo.</div>
<div class="callout truco"><span class="lbl">M — Moisture (humedad)</span> Mantener equilibrio de exudado: ni exceso (maceración) ni defecto (desecación). Elección del apósito según nivel de exudado.</div>
<div class="callout truco"><span class="lbl">E — Edge (bordes / epitelización)</span> Estimular la migración epitelial desde los bordes. Bordes socavados, rodados o callosos indican estancamiento.</div>
<h4>Biofilm: el enemigo silencioso</h4>
<p>El biofilm es una comunidad de microorganismos embebidos en una matriz extracelular que les confiere alta resistencia a antibióticos y antisépticos. Presente en torno al 78% de las heridas crónicas. No hay ninguna prueba que lo confirme en consulta: se sospecha ante una herida que no avanza pese a un tratamiento correcto, con tejido de granulación friable, exudado persistente y una película que se rehace sobre el lecho poco después de limpiarlo.</p>
<p>Ante esa sospecha, la regla de actuación que sostienen los consensos internacionales es la higiene de la herida: cuatro pasos que se repiten en cada cura hasta el cierre. No es un tratamiento que se aplique una vez, sino una rutina, porque el biofilm vuelve a formarse en torno a 24 horas: cuenta más la repetición que la intensidad de una cura aislada.</p>
<ul>
<li>Limpiar. La herida y la piel de alrededor, en cada cura. Sobre el lecho, solución con tensioactivo o antiséptico; en la piel perilesional, toda la zona que cubría el apósito, con un margen de 10 a 20 cm desde los bordes.</li>
<li>Desbridar. Es el paso que rompe el biofilm: ningún antiséptico lo atraviesa si antes no se desorganiza. Cortante, mecánico, enzimático o autolítico, según el lecho, el dolor y la competencia de quien lo hace. Desbridar abre además una ventana en la que los antimicrobianos tópicos son más eficaces.</li>
<li>Reavivar los bordes. Retirar el callo, la hiperqueratosis y el borde rodado o despegado, donde el biofilm también se aloja, para que el epitelio pueda migrar.</li>
<li>Cubrir. Apósito que controle el exudado y, mientras se sospeche biofilm o haya signos de infección local, con antimicrobiano (plata, cadexómero yodado, polihexanida). Revisar a las dos semanas y retirarlo si la herida ha mejorado.</li>
</ul>
<div class="callout truco"><span class="lbl">El ABCD de la cura</span> Para no dejarse nada: A de antiséptico, B de biocida mecánico (el desbridamiento), C de control del exudado y D de dispersante (el tensioactivo de la limpieza). Cuatro letras para los cuatro frentes.</div>
<p>Los antibióticos sistémicos no tratan el biofilm: se reservan para la infección que sobrepasa los bordes de la herida, la que da síntomas generales o la úlcera que alcanza el hueso. Una herida crónica sin esos signos no se trata con antibiótico oral.</p>
<figure class="fig"><img src="./img/fig-12.jpg" alt="Esquema TIME para la preparación del lecho de la herida." width="1534" height="531" loading="lazy" decoding="async"><figcaption><strong>Figura 12.</strong> Esquema TIME para la preparación del lecho de la herida.</figcaption></figure>
` },

  { id:"her-2", titulo:"Heridas · Úlceras venosas", min:4, html:`
<h3>Úlceras venosas</h3>
<h4>Fisiopatología</h4>
<p>La insuficiencia venosa crónica (IVC) genera hipertensión venosa → extravasación de eritrocitos → depósito de hemosiderina → hiperpigmentación. La inflamación crónica deteriora el lecho capilar y genera la úlcera.</p>
<h4>Características clínicas</h4>
<div class="tbl-scroll"><table>
<tr><th>Característica</th><th>Descripción</th></tr>
<tr><td><strong>Localización</strong></td><td>Tercio inferior de la pierna, área maleolar interna</td></tr>
<tr><td><strong>Forma</strong></td><td>Irregular, bordes poco definidos, superficial</td></tr>
<tr><td><strong>Fondo</strong></td><td>Fibrina amarillenta, tejido de granulación rojo, exudado moderado-abundante</td></tr>
<tr><td><strong>Piel perilesional</strong></td><td>Lipodermatoesclerosis, eccema, hiperpigmentación, edema</td></tr>
<tr><td><strong>Dolor</strong></td><td>Moderado, mejora con elevación de MMII</td></tr>
<tr><td><strong>Pulsos</strong></td><td>Presentes (descartar componente arterial: ITB ≥ 0,80)</td></tr>
</table></div>
<h4>Evaluación: Índice Tobillo-Brazo (ITB)</h4>
<p>Imprescindible antes de aplicar terapia compresiva: no se pone una compresión sin saber el ITB.</p>
<p>Cómo se mide con Doppler:</p>
<ul>
<li>Tumbada en la camilla 10 minutos antes, en una sala templada, sin tabaco, cafeína ni ejercicio en la hora previa.</li>
<li>Presión sistólica en los dos brazos. Se queda la más alta: es el denominador.</li>
<li>Manguito justo por encima del maléolo. Con el Doppler se busca la tibial posterior y la pedia de cada pie, y se queda la más alta de ese tobillo: es el numerador de esa pierna.</li>
<li>ITB de cada pierna = presión más alta de ese tobillo ÷ presión braquial más alta.</li>
</ul>
<div class="tbl-scroll"><table>
<tr><th>ITB</th><th>Interpretación y conducta</th></tr>
<tr><td><strong>&gt; 1,30</strong></td><td>Resultado no fiable (arterias calcificadas). No decidir la compresión con este valor: índice dedo-brazo o valoración vascular.</td></tr>
<tr><td><strong>0,80 – 1,30</strong></td><td>Compresión terapéutica indicada.</td></tr>
<tr><td><strong>0,50 – 0,79</strong></td><td>Componente arterial: compresión reducida solo con indicación médica y seguimiento estrecho.</td></tr>
<tr><td><strong>&lt; 0,50</strong></td><td>Compresión CONTRAINDICADA. Derivación a cirugía vascular.</td></tr>
</table></div>
<h3>Aparatos automáticos de cuatro manguitos</h3>
<p>Ya hay equipos oscilométricos que colocan cuatro manguitos a la vez —los dos brazos y los dos tobillos— y dan el ITB de ambas piernas en unos minutos, sin sonda Doppler y sin entrenamiento específico. Resuelven las dos razones por las que el ITB no se hace de forma sistemática en primaria: el tiempo y la curva de aprendizaje.</p>
<p>Antes de fiarte del número conviene saber dos cosas. Los estudios que los comparan con el Doppler encuentran una especificidad alta, pero una concordancia variable, y los aparatos tienden a dar cifras más altas que el Doppler: pueden dejar pasar una arteriopatía. Y comparten la limitación de cualquier método basado en la presión: si la arteria está calcificada —diabetes, enfermedad renal crónica—, el valor sale falsamente alto o directamente no interpretable.</p>
<p>En la práctica valen para cribar y para seguir a una persona en el tiempo. Si el resultado sale normal pero la clínica o la exploración dicen otra cosa, repite con Doppler o deriva.</p>
<h4>Protocolo de tratamiento</h4>
<h4>Paso 1 — Limpieza</h4>
<p>Suero fisiológico a temperatura ambiente o agua corriente. Evitar antisépticos citotóxicos en lecho limpio (povidona en lecho granulante = daño epitelial).</p>
<h4>Paso 2 — Desbridamiento si procede</h4>
<ul>
<li>Autolítico: hidrogeles, hidrocoloides (lesiones con fibrina moderada)</li>
<li>Enzimático: colagenasa (tejido necrótico seco o mixto)</li>
<li>Mecánico / cortante: si urgencia o necrosis extensa</li>
</ul>
<h4>Paso 3 — Control del exudado y biofilm</h4>
<ul>
<li>Exudado moderado-alto: espumas de poliuretano, alginatos</li>
<li>Sospechar biofilm: PHMB, cadexómero yodado, plata en infección local</li>
</ul>
<h4>Paso 4 — Terapia compresiva (PIEDRA ANGULAR)</h4>
<p>Sin compresión no hay cicatrización en úlcera venosa. La compresión reduce la hipertensión venosa.</p>
<div class="tbl-scroll"><table>
<tr><th>Tipo</th><th>Indicación</th></tr>
<tr><td><strong>Sistema de 4 capas</strong></td><td>Gold standard. 40 mmHg tobillo. Alta eficacia.</td></tr>
<tr><td><strong>Venda de corta extensión</strong></td><td>Vendaje de corta extensión (baja elasticidad). Buena para pacientes activos.</td></tr>
<tr><td><strong>Sistema multicomponente de 2 vendas</strong></td><td>Venda de compresión y venda cohesiva que también comprime. Eficacia similar al de 4 capas; mantiene la presión varios días (cambio semanal). Menos grosor, mejor tolerancia.</td></tr>
<tr><td><strong>Media de compresión</strong></td><td>Mantenimiento tras cicatrización. Clase II-III.</td></tr>
</table></div>
<div class="callout truco"><span class="lbl">Clave clínica — recidiva</span> La tasa de recidiva de la úlcera venosa es del 60-70% sin media de compresión de mantenimiento. La educación del paciente sobre adherencia a la compresión es parte del tratamiento.</div>
<figure class="fig"><img src="./img/fig-13.jpg" alt="Vendaje multicomponente, de dentro afuera: apósito, almohadillado, venda de compresión y venda cohesiva." width="1319" height="1828" loading="lazy" decoding="async"><figcaption><strong>Figura 13.</strong> Vendaje multicomponente, de dentro afuera: apósito, almohadillado, venda de compresión y venda cohesiva.</figcaption></figure>
` },

  { id:"her-3", titulo:"Heridas · Lesiones relacionadas con la dependencia", min:5, html:`
<h3>De úlcera por presión a lesión relacionada con la dependencia</h3>
<p>Durante años, casi cualquier lesión que aparecía en una persona encamada o dependiente se registraba como úlcera por presión. No todas lo son, y no es un detalle de nomenclatura: el apósito no arregla lo que no se ha identificado. Una lesión causada por la orina no se resuelve cambiando de postura, y una lesión por roce no se resuelve con una superficie especial.</p>
<p>El GNEAUPP propuso otro marco, el de las lesiones cutáneas relacionadas con la dependencia: el daño que aparece en la piel y en los tejidos subyacentes de una persona que ha perdido autonomía. Dentro de ese marco, las lesiones se separan por el mecanismo que las produce.</p>
<ul>
<li><strong>Lesiones por presión (LPP).</strong> Presión mantenida, o presión combinada con cizalla. Aparecen sobre una prominencia ósea y tienen bordes definidos.</li>
<li><strong>Lesiones cutáneas asociadas a la humedad (LESCAH).</strong> Incontinencia, sudoración o exudado. En pliegues y en la zona perineal, con bordes difusos y piel macerada. La dermatitis asociada a la incontinencia es la más frecuente.</li>
<li><strong>Lesiones por roce o fricción.</strong> El deslizamiento de la piel contra una superficie: la sábana, el colchón, una férula. Erosión superficial, de bordes irregulares, sin prominencia ósea debajo.</li>
<li><strong>Desgarros cutáneos.</strong> Separación traumática de las capas de la piel en una piel frágil, casi siempre por un golpe o un arrastre. El GNEAUPP los incorporó a este marco en la última edición de su documento técnico.</li>
<li><strong>Lesiones combinadas o multicausales.</strong> Dos o más de los mecanismos anteriores a la vez. Son frecuentes, y son las que más cuesta identificar.</li>
</ul>
<div class="callout truco"><span class="lbl">Antes del apósito, el mecanismo</span> <p>Mira tres cosas: dónde está la lesión (¿hay una prominencia ósea debajo?), cómo son los bordes (definidos en la presión, difusos en la humedad) y cómo está la piel de alrededor (macerada y blanquecina cuando hay humedad).</p><p>De ahí sale el plan: cambiar la postura, controlar la humedad o proteger del roce. Si te equivocas de mecanismo, la lesión no cierra por muy bien elegido que esté el apósito.</p></div>
<h4>La lesión por presión</h4>
<p>Lesión localizada en la piel y/o tejidos subyacentes, generalmente sobre una prominencia ósea, resultado de presión o presión en combinación con fuerzas de cizalla. La isquemia tisular aparece con presiones &gt; 32 mmHg mantenidas &gt; 2 horas.</p>
<h4>Factores de riesgo — Escala Braden</h4>
<p>La escala de Braden evalúa 6 subescalas (percepción sensorial, humedad, actividad, movilidad, nutrición, fricción/cizalla). Puntuación ≤ 18 indica riesgo.</p>
<div class="tbl-scroll"><table>
<tr><th>Puntuación Braden</th><th>Conducta</th></tr>
<tr><td><strong>15-18</strong></td><td>Riesgo bajo → revisión cada 48h</td></tr>
<tr><td><strong>13-14</strong></td><td>Riesgo moderado → cambios posturales cada 2h, SEMP</td></tr>
<tr><td><strong>10-12</strong></td><td>Riesgo alto → protocolo intensivo de prevención</td></tr>
<tr><td><strong>≤ 9</strong></td><td>Riesgo muy alto → máxima alerta, superficies dinámicas</td></tr>
</table></div>
<h4>Categorías de la lesión por presión</h4>
<div class="tbl-scroll"><table>
<tr><th>Categoría</th><th>Descripción</th><th>Característica clave</th></tr>
<tr><td><strong>Categoría I</strong></td><td>Eritema no blanqueable en piel intacta</td><td>Piel íntegra pero con enrojecimiento persistente. Sin pérdida de tejido.</td></tr>
<tr><td><strong>Categoría II</strong></td><td>Pérdida parcial del espesor dérmico</td><td>Úlcera superficial, lecho rojo-rosado. Puede presentarse como ampolla.</td></tr>
<tr><td><strong>Categoría III</strong></td><td>Pérdida total del espesor cutáneo</td><td>Tejido subcutáneo visible. No afecta fascia, hueso o tendón.</td></tr>
<tr><td><strong>Categoría IV</strong></td><td>Pérdida total de tejido, afectación profunda</td><td>Expone hueso, tendón o músculo. Riesgo de osteomielitis.</td></tr>
<tr><td><strong>No clasificable</strong></td><td>Profundidad desconocida</td><td>Cubierta por esfacelo o escara. Valorar tras desbridamiento.</td></tr>
<tr><td><strong>Lesión por presión en tejidos profundos</strong></td><td>Daño profundo bajo piel intacta</td><td>Decoloración rojo oscuro/morado en piel intacta. Puede evolucionar rápidamente.</td></tr>
</table></div>
<h4>Prevención — Las 5 P</h4>
<ul>
<li>Presión: cambios posturales cada 2h (decúbito) o 15' (sedestación)</li>
<li>Piel: valoración diaria, hidratación, control de la humedad (incontinencia)</li>
<li>Posicionamiento: alineación correcta, talones flotantes</li>
<li>Productos: superficies especiales de manejo de presión (SEMP) estáticas o dinámicas</li>
<li>Protocolo: nutrición, hidratación, educación al cuidador</li>
</ul>
<h4>Tratamiento local según la categoría</h4>
<div class="tbl-scroll"><table>
<tr><th>Categoría</th><th>Abordaje local</th></tr>
<tr><td><strong>Categoría I</strong></td><td>Apósito protector (film transparente, hidrocoloide fino). Aliviar presión. NO masajear.</td></tr>
<tr><td><strong>Categoría II</strong></td><td>Hidrofibra o espuma. Control de humedad. Desbridamiento si ampolla rota infectada.</td></tr>
<tr><td><strong>Categoría III-IV</strong></td><td>Desbridamiento previo. Apósito según fase: alginato/hidrofibra si exudado alto, espuma si moderado. Valorar TPN.</td></tr>
<tr><td><strong>No clasificable</strong></td><td>Mantener escara seca en talón sin signos de infección ("escara estable"). Si hay fluctuación: desbridar.</td></tr>
</table></div>
<figure class="fig"><img src="./img/fig-14.jpg" alt="Capas de la piel y categorías de la lesión por presión." width="1533" height="866" loading="lazy" decoding="async"><figcaption><strong>Figura 14.</strong> Capas de la piel y categorías de la lesión por presión.</figcaption></figure>
<figure class="fig"><img src="./img/fig-15.jpg" alt="Zonas de presión según la postura." width="1533" height="1328" loading="lazy" decoding="async"><figcaption><strong>Figura 15.</strong> Zonas de presión según la postura.</figcaption></figure>
` },

  { id:"her-4", titulo:"Heridas · Herida crónica compleja y pie diabético", min:4, html:`
<h3>Herida crónica compleja y pie diabético</h3>
<h4>Pie diabético — Definición y fisiopatología</h4>
<p>El pie diabético engloba las alteraciones que aparecen en el pie del paciente diabético, resultado de la combinación de neuropatía, enfermedad arterial periférica (EAP) e infección. Es la primera causa de amputación no traumática.</p>
<div class="tbl-scroll"><table>
<tr><th>Mecanismo</th><th>Consecuencia clínica</th></tr>
<tr><td><strong>Neuropatía sensorial</strong></td><td>Pérdida de la sensación protectora → traumatismos inadvertidos</td></tr>
<tr><td><strong>Neuropatía motora</strong></td><td>Atrofia de músculos intrínsecos → deformidades (dedos en garra)</td></tr>
<tr><td><strong>Neuropatía autonómica</strong></td><td>Piel seca, fisuras, anhidrosis → puerta de entrada para infección</td></tr>
<tr><td><strong>EAP</strong></td><td>Isquemia → mala perfusión → dificultad de cicatrización</td></tr>
<tr><td><strong>Inmunosupresión relativa</strong></td><td>Mayor susceptibilidad a infección, biofilm agresivo</td></tr>
</table></div>
<h4>Clasificación de Wagner</h4>
<div class="tbl-scroll"><table>
<tr><th>Grado</th><th>Descripción</th></tr>
<tr><td><strong>Grado 0</strong></td><td>Pie en riesgo. Sin úlcera activa. Deformidades, callos.</td></tr>
<tr><td><strong>Grado 1</strong></td><td>Úlcera superficial. No afecta tejido subcutáneo.</td></tr>
<tr><td><strong>Grado 2</strong></td><td>Úlcera profunda. Llega a tendón, ligamento o cápsula articular, sin absceso ni afectación ósea.</td></tr>
<tr><td><strong>Grado 3</strong></td><td>Úlcera profunda con osteomielitis o absceso.</td></tr>
<tr><td><strong>Grado 4</strong></td><td>Gangrena localizada (dedo, antepié).</td></tr>
<tr><td><strong>Grado 5</strong></td><td>Gangrena extensa. Amputación mayor necesaria.</td></tr>
</table></div>
<h4>Evaluación del pie diabético en consulta de enfermería</h4>
<ul>
<li>Exploración vascular: pulsos pedios y tibiales posteriores, ITB, tiempo de relleno capilar</li>
<li>Exploración neurológica: monofilamento 10g (Semmes-Weinstein), diapasón 128Hz, test del algodón</li>
<li>Exploración dermatológica: hidratación, fisuras, callos, onicomicosis, deformidades</li>
<li>Control glucémico: HbA1c, glucemia capilar</li>
<li>Educación terapéutica: inspección diaria del pie, calzado adecuado, higiene, consulta precoz</li>
</ul>
<div class="callout alerta"><span class="lbl">Señales de alarma — derivación urgente</span> Celulitis &gt; 2 cm, crepitación (gas), afectación articular, fiebre, glucemia descontrolada, úlcera Wagner ≥ 3. Derivar a urgencias hospitalarias.</div>
<h4>Herida crónica compleja — concepto y abordaje</h4>
<p>Se considera herida crónica compleja aquella con ≥ 1 de los siguientes criterios: más de 3 meses de evolución sin respuesta a tratamiento estándar, herida de difícil acceso o manejo, necesidad de terapias avanzadas, afectación de la calidad de vida del paciente.</p>
<h4>Terapias avanzadas a considerar (coordinadas con equipo referente)</h4>
<ul>
<li>TPN (Terapia de Presión Negativa): estimula granulación, reduce edema. Indicación: heridas cavitadas, pie diabético Wagner 2-3, postquirúrgicas.</li>
<li>Injertos biológicos / matrices dérmicas: en heridas sin progresión tras 4 semanas de tratamiento correcto.</li>
<li>Oxigenoterapia hiperbárica: isquemia crítica no revascularizable, osteomielitis refractaria.</li>
<li>Sevoflurano tópico: analgesia en curas de heridas complejas dolorosas (uso fuera de ficha técnica).</li>
</ul>
<figure class="fig"><img src="./img/fig-16.jpg" alt="Úlcera venosa, arterial y neuropática." width="1534" height="718" loading="lazy" decoding="async"><figcaption><strong>Figura 16.</strong> Úlcera venosa, arterial y neuropática.</figcaption></figure>
` },

  { id:"her-5", titulo:"Heridas · Productos y apósitos", min:4, html:`
<h3>Productos y apósitos — clasificación práctica</h3>
<h4>Selección del apósito: algoritmo básico</h4>
<p>La elección del apósito depende de 4 variables: nivel de exudado, presencia de infección/biofilm, estado del tejido (lecho) y estado de la piel perilesional.</p>
<div class="tbl-scroll"><table>
<tr><th>Situación clínica</th><th>Apósito de elección</th></tr>
<tr><td><strong>Exudado NULO / escaso</strong></td><td>Hidrogel, hidrocoloide fino, film de poliuretano</td></tr>
<tr><td><strong>Exudado MODERADO</strong></td><td>Espuma de poliuretano (con o sin borde adhesivo), hidrocoloide</td></tr>
<tr><td><strong>Exudado ALTO / muy alto</strong></td><td>Alginato cálcico, hidrofibra de carboximetilcelulosa, carbón activo si maloliente</td></tr>
<tr><td><strong>INFECCIÓN local confirmada</strong></td><td>Apósitos con plata (sulfadiazina argéntica, espuma con plata), cadexómero yodado, polihexanida</td></tr>
<tr><td><strong>BIOFILM sospechado</strong></td><td>Polihexanida, polihexanida con betaína, surfactantes, desbridamiento mecánico</td></tr>
<tr><td><strong>Tejido NECRÓTICO seco</strong></td><td>Hidrogel hidratante + oclusión, colagenasa enzimática</td></tr>
<tr><td><strong>Tejido FIBRINO-ESFACELADO</strong></td><td>Autolítico (hidrocoloide), desbridamiento cortante si urgencia</td></tr>
<tr><td><strong>GRANULACIÓN activa</strong></td><td>Espuma no adherente, hidrofibra. Evitar cambios frecuentes (&gt; 3-4 días).</td></tr>
<tr><td><strong>Fase de EPITELIZACIÓN</strong></td><td>Film transparente, silicona, hidrocoloide muy fino. Mínima frecuencia de cambio.</td></tr>
<tr><td><strong>Piel perilesional MACERADA</strong></td><td>Protección con crema barrera o pasta de óxido de zinc, film de poliuretano u otra crema barrera</td></tr>
<tr><td><strong>Cavidades / tunelizaciones</strong></td><td>Alginato en cinta, hidrofibra en cinta, espumas de relleno. NO taponar fuerte.</td></tr>
</table></div>
<h4>Fichas de productos habituales</h4>
<div class="tbl-scroll"><table>
<tr><th>Producto</th><th>Indicación principal</th><th>Notas clave</th></tr>
<tr><td><strong>Hidrogel amorfo</strong></td><td>Relleno, escara seca, autolisis</td><td>Mantener ocluido. Cambiar cada 1-3 días. No usar en infección activa sin antiséptico.</td></tr>
<tr><td><strong>Hidrocoloide</strong></td><td>Exudado bajo-moderado, epitelización</td><td>No dejar &gt;7 días. El cambio de color/olor del gel es normal, no infección.</td></tr>
<tr><td><strong>Espuma de poliuretano (con o sin silicona)</strong></td><td>Exudado moderado-alto, granulación</td><td>Silicona = no traumático. Cambiar cuando saturado o cada 3-7 días.</td></tr>
<tr><td><strong>Alginato cálcico</strong></td><td>Exudado alto, hemostasia</td><td>Requiere exudado para activarse. En seco → desecación.</td></tr>
<tr><td><strong>Hidrofibra de carboximetilcelulosa</strong></td><td>Exudado alto, cavidades</td><td>Fibras de CMC. Transforma el exudado en gel. Muy absorbente. Cinta para cavidades.</td></tr>
<tr><td><strong>Apósito con plata</strong></td><td>Infección local, biofilm bacteriano</td><td>Máx. 2-4 semanas continuas. Revisar necesidad. No en alergia a plata.</td></tr>
<tr><td><strong>Solución de polihexanida con betaína</strong></td><td>Limpieza, biofilm, inflamación crónica</td><td>Polihexanida + betaína. Irriga o en gasa impregnada. Muy buena tolerancia.</td></tr>
<tr><td><strong>Cadexómero yodado</strong></td><td>Exudado alto + infección / biofilm</td><td>Libera yodo de forma sostenida. Contraindicado en embarazo, tiroidopatía.</td></tr>
<tr><td><strong>Crema barrera o pasta de óxido de zinc</strong></td><td>Maceración de la piel perilesional</td><td>De <strong>base grasa</strong>. Se aplica <strong>solo en la piel perilesional, nunca en el lecho</strong>: aísla la piel del exudado y previene la maceración. Barrera física excelente.</td></tr>
<tr><td><strong>Loción secante de óxido de zinc (en spray)</strong></td><td>Lesiones muy exudativas</td><td>De <strong>base acuosa</strong>, muy líquida; se aplica en spray. Efecto astringente y secante: a diferencia de la anterior, <strong>sí puede aplicarse sobre el lecho</strong> de la úlcera. No son el mismo producto, aunque compartan principio activo y se confundan a menudo.</td></tr>
<tr><td><strong>Film de poliuretano</strong></td><td>Piel íntegra de riesgo, fijación IV, epitelización</td><td>Semipermeable. No absorbe exudado. No usar en heridas exudativas.</td></tr>
</table></div>
<h4>Frecuencia de cura: principio de mínima intervención</h4>
<p>La tendencia actual es reducir la frecuencia de cura al mínimo necesario. Cada cura es un trauma. Los apósitos modernos permiten intervalos de 3-7 días cuando el lecho lo permite.</p>
<ul>
<li>Aumentar frecuencia solo si: signos de infección, saturación del apósito, fiebre, dolor no controlado</li>
<li>Reducir frecuencia si: herida limpia, apósito no saturado, buena evolución</li>
</ul>
<div class="callout truco"><span class="lbl">Regla práctica</span> Si al retirar el apósito no hay cambios relevantes → el cambio fue innecesario. La herida que mejora no necesita que la "vigilemos" a diario.</div>
` },

  { id:"her-6", titulo:"Heridas · Evaluación y registro", min:4, html:`
<h4>Documentación mínima en cada valoración</h4>
<ul>
<li>Localización exacta (diagrama corporal si es posible)</li>
<li>Dimensiones: longitud x anchura (cm²) ± profundidad (cm)</li>
<li>Tipo de tejido en el lecho: % granulación / % fibrina / % necrosis</li>
<li>Estado de los bordes: regulares, irregulares, socavados, rodados, epitelizando</li>
<li>Exudado: cantidad (escaso/moderado/abundante) + aspecto (seroso/serohemático/purulento)</li>
<li>Piel perilesional: íntegra, macerada, eccema, hiperpigmentación</li>
<li>Signos locales de infección (NERDS): No healing, Exudate, Red friable, Debris, Smell</li>
<li>Signos de infección profunda (STONEES): Size, Temperature, Os, New satellite, Erythema, Exudate, Smell</li>
<li>Dolor: EVA / NRS antes y durante la cura</li>
<li>Apósito utilizado y frecuencia de cambio</li>
</ul>
<div class="callout truco"><span class="lbl">Fotografía clínica estandarizada</span> Incluir siempre regla métrica, misma distancia y ángulo. La imagen es parte de la historia clínica. Adjuntarla al registro de la cura.</div>
` },

  { id:"pie", titulo:"Pie diabético · Exploración del pie en la consulta", min:4, html:`
<h3>Por qué se explora</h3>
<p>La neuropatía diabética quita el aviso. Un pie insensible no nota la piedra dentro del zapato, ni la ampolla, ni la quemadura del brasero: la lesión aparece sin dolor y se descubre tarde. Por eso lo que se busca en la consulta no es el dolor, sino su ausencia, y se busca aunque la persona diga que nota los pies perfectamente.</p>
<p>Se explora al menos una vez al año en toda persona con diabetes, y con más frecuencia cuando ya hay sensibilidad perdida, arteriopatía, deformidad, una úlcera previa o una amputación. Son dos cosas distintas y se miran las dos: si el pie siente y si al pie le llega sangre.</p>
<h3>Monofilamento de 10 g (Semmes-Weinstein)</h3>
<p>Mide la sensibilidad a la presión. Es el instrumento más validado para detectar la pérdida de la sensación protectora.</p>
<ul>
<li>Enséñale antes la sensación en la mano, el codo o la frente, para que sepa qué tiene que notar.</li>
<li>Explora tres puntos en cada pie, elegidos entre los que marca la figura. Nunca sobre una úlcera, un callo, una cicatriz ni tejido necrótico.</li>
<li>Apóyalo perpendicular a la piel y aprieta hasta que el filamento se dobla. Acercar, apoyar y retirar dura unos 2 segundos.</li>
<li>No lo deslices por la piel ni repitas dos veces seguidas en el mismo punto.</li>
<li>Que no vea dónde se lo aplicas. En cada punto haz tres preguntas: dos aplicaciones de verdad y al menos una simulada, sin llegar a tocar.</li>
<li>Conserva la sensibilidad protectora si acierta 2 de 3. La ha perdido si falla 2 de 3.</li>
</ul>
<figure class="fig"><img src="./img/fig-17.jpg" alt="Puntos de exploración con monofilamento. Se exploran tres por pie, elegidos entre estos: ocho en la planta (1-8) y uno en el dorso (9)." width="1534" height="922" loading="lazy" decoding="async"><figcaption><strong>Figura 17.</strong> Puntos de exploración con monofilamento. Se exploran tres por pie, elegidos entre estos: ocho en la planta (1-8) y uno en el dorso (9).</figcaption></figure>
<div class="callout truco"><span class="lbl">Consejo</span> <p>Comprueba el monofilamento antes de usarlo: apriétalo contra la palma de tu mano y mira que se curve de golpe, en arco limpio. Si se dobla blando o se queda vencido, ha perdido la calibración y el resultado no vale.</p><p>Si no tienes monofilamento ni diapasón, queda el roce con la yema del dedo: con los ojos cerrados, toca 1-2 segundos la punta del primero, el tercero y el quinto dedo de cada pie, sin empujar ni dar golpecitos. Si no nota el roce en dos o más puntos, es probable que haya perdido la sensación protectora.</p></div>
<h3>Diapasón de 128 Hz</h3>
<p>Mide la sensibilidad vibratoria, que suele perderse antes que la sensibilidad a la presión.</p>
<ul>
<li>Enséñale antes la vibración en la muñeca, el codo o la clavícula.</li>
<li>Apóyalo en el relieve óseo del dorso de la falange distal del primer dedo —en otro dedo si no hay primer dedo—, perpendicular y con presión constante.</li>
<li>Dos aplicaciones vibrando y al menos una simulada, con el diapasón parado.</li>
<li>Normal si acierta 2 de 3; alterado si falla 2 de 3.</li>
<li>Si no nota la vibración en el dedo, repite más arriba: maléolo y, si hace falta, tuberosidad tibial. Cuanto más haya que subir, más avanzada está la neuropatía.</li>
</ul>
<h3>Palpación de pulsos</h3>
<p>Se palpan con los dedos índice y medio, nunca con el pulgar: notarías tu propio pulso y lo confundirías con el de la otra persona.</p>
<p>En la revisión del pie importan dos. El pedio, en el dorso del pie, lateral al tendón extensor del primer dedo, entre el primer y el segundo metatarsiano. El tibial posterior, detrás del maléolo interno, en el surco entre el maléolo y el tendón de Aquiles. El femoral (triángulo de Scarpa) y el poplíteo (fosa poplítea, con la rodilla ligeramente flexionada) se exploran cuando ya buscas a qué altura está la obstrucción, no en la revisión de rutina.</p>
<p>Registra lo que encuentres en tres categorías: presente, disminuido o ausente. Es lo que consta en la historia y lo que permite comparar de una visita a otra.</p>
<div class="callout alerta"><span class="lbl">Alerta</span> <p>La ausencia de los dos pulsos del pie, sobre todo junto a piel fría, palidez o cianosis distal, es isquemia y se deriva sin esperar.</p><p>Y al revés: que los pulsos se palpen no descarta arteriopatía. Con la arteria calcificada, frecuente en la diabetes, el pulso se nota aunque el flujo esté comprometido.</p></div>
<div class="callout truco"><span class="lbl">Fiabilidad de la palpación</span> <p>Palpar pulsos es menos fiable de lo que parece, también con experiencia: para el tibial posterior la sensibilidad ronda la mitad de los casos y los falsos positivos son frecuentes. Sirve para decidir si hace falta un ITB, no para descartar nada.</p><p>Sobre el pedio se repite que falta en el 8-10% de las personas sanas. Medido con Doppler en población joven y sana, falta en bastante menos del 2%. Que no palpes un pulso pedio es más importante de lo que dicen los manuales.</p></div>
<div class="callout pregunta"><span class="lbl">Para preguntar en el centro</span> Pregunta cada cuánto se repite esta exploración donde estés, quién la hace y a dónde se deriva cuando sale alterada. Depende del protocolo y de los recursos de cada sitio.</div>
` },
  ]
});
