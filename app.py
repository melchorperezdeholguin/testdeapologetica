import streamlit as st
import random
import copy
import math

# ======================
# CONFIGURACIÓN DE PÁGINA
# ======================
st.set_page_config(
    page_title="Test de Apologética Católica ✝️",
    page_icon="✝️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ======================
# CSS PERSONALIZADO
# ======================
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #f5f5f5 0%, #e8e8e8 100%);
        padding: 20px;
    }
    .question-card {
        background: white;
        border-left: 6px solid #8B0000;
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin-bottom: 25px;
    }
    .theme-badge {
        display: inline-block;
        background: #8B0000;
        color: #fff;
        padding: 5px 14px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 700;
        margin-bottom: 15px;
        letter-spacing: 0.5px;
    }
    .correct-msg {
        color: #2E7D32;
        font-weight: 700;
        font-size: 1.1rem;
    }
    .wrong-msg {
        color: #C62828;
        font-weight: 700;
        font-size: 1.1rem;
    }
    .stButton > button {
        background: #8B0000;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 700;
        width: 100%;
        font-size: 1rem;
    }
    .stButton > button:hover {
        background: #B22222;
    }
    .btn-next > button {
        background: #1565C0 !important;
    }
    .btn-next > button:hover {
        background: #0D47A1 !important;
    }
    .btn-result > button {
        background: #8B0000 !important;
    }
    .btn-result > button:hover {
        background: #B22222 !important;
    }
    .score-badge {
        font-size: 3.5rem;
        font-weight: 800;
        color: #8B0000;
        line-height: 1;
    }
    .result-card {
        background: #fff;
        border-radius: 12px;
        padding: 30px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.1);
        text-align: center;
        margin-top: 20px;
    }
    .footer {
        text-align: center;
        color: #777;
        font-size: 0.85rem;
        margin-top: 40px;
    }
    .pie-container {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 40px;
        margin: 30px 0;
    }
    .pie-chart {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        position: relative;
    }
    .pie-center {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 100px;
        height: 100px;
        background: white;
        border-radius: 50%;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        font-weight: 800;
        font-size: 1.5rem;
        color: #8B0000;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    }
    .pie-legend {
        display: flex;
        flex-direction: column;
        gap: 10px;
        font-size: 1rem;
    }
    .legend-item {
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .legend-dot {
        width: 16px;
        height: 16px;
        border-radius: 50%;
    }
    .welcome-title {
        text-align: center;
        color: #8B0000;
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 10px;
    }
    .welcome-sub {
        text-align: center;
        color: #555;
        font-size: 1.05rem;
        margin-bottom: 30px;
    }
    .welcome-card {
        background: white;
        border-radius: 12px;
        padding: 35px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.08);
        text-align: center;
    }
    .progress-text {
        text-align: center;
        color: #555;
        font-weight: 600;
        margin-bottom: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ======================
# BANCO DE PREGUNTAS (20)
# ======================
BASE_QUESTIONS = [
    {
        "tema": "Iglesia y Salvación",
        "pregunta": "¿Es la Iglesia Católica la única Iglesia fundada por Cristo?",
        "opciones": [
            "Sí, es la Iglesia Católica Apostólica Romana, fundada directamente por Cristo.",
            "No, es solo una de muchas ramas válidas del cristianismo.",
            "Sí, pero solo para los romanos; los demás tienen sus propias iglesias.",
            "No, Cristo fundó una confederación de sectas independientes."
        ],
        "correcta": 0,
        "explicacion": "La Iglesia de Cristo es la Iglesia Católica Apostólica Romana, una realidad visible y única. Fuera de ella no hay salvación plena, aunque hay elementos de verdad en otras comunidades."
    },
    {
        "tema": "Iglesia y Salvación",
        "pregunta": "Si hay muchos pecadores en la Iglesia Católica, ¿cómo puede ser la verdadera Iglesia de Cristo?",
        "opciones": [
            "Porque es una institución divina compuesta por humanos falibles; Cristo prometió: 'Las puertas del infierno no prevalecerán contra ella'.",
            "Porque los pecadores están fuera de la Iglesia, no dentro.",
            "Porque la santidad depende de la perfección moral de cada miembro.",
            "Porque Cristo no fundó ninguna Iglesia visible."
        ],
        "correcta": 0,
        "explicacion": "Jesús ilustró con la parábola del trigo y la cizaña que justos y pecadores conviven en la Iglesia hasta el fin del mundo."
    },
    {
        "tema": "Escritura y Tradición",
        "pregunta": "¿Es la Biblia la única fuente de fe (Sola Scriptura)?",
        "opciones": [
            "No, la fe se basa en la Sagrada Escritura y la Sagrada Tradición inseparables.",
            "Sí, solo la Biblia es Palabra de Dios.",
            "Sí, pero solo el Nuevo Testamento cuenta.",
            "No, solo la Tradición oral cuenta, la Biblia no es necesaria."
        ],
        "correcta": 0,
        "explicacion": "La Revelación Divina se transmite de dos formas inseparables: Escritura y Tradición. La Biblia misma no define su propio canon; fue la Tradición viva de la Iglesia la que lo discernió."
    },
    {
        "tema": "Escritura y Tradición",
        "pregunta": "¿Por qué la Biblia católica tiene más libros que la Biblia protestante?",
        "opciones": [
            "Porque sigue el canon de la Septuaginta usado por los Apóstoles, con 7 libros deuterocanónicos.",
            "Porque la Iglesia los inventó en la Edad Media.",
            "Porque los protestantes los eliminaron por ser demasiado largos.",
            "Porque los judíos del siglo I los añadieron después de Cristo."
        ],
        "correcta": 0,
        "explicacion": "La Biblia católica sigue el canon de la Septuaginta (versión griega de Alejandría), que contenía 7 libros deuterocanónicos. Lutero los eliminó en el siglo XVI."
    },
    {
        "tema": "Sacramentos",
        "pregunta": "¿Cometen los católicos idolatría al venerar imágenes?",
        "opciones": [
            "No, distinguen entre adoración (latría), debida solo a Dios, y veneración (dulía) a las imágenes como representaciones.",
            "Sí, cualquier imagen es idolatría según el primer mandamiento.",
            "Sí, pero es una idolatría permitida por la tradición.",
            "No, porque las imágenes son dioses menores."
        ],
        "correcta": 0,
        "explicacion": "La Iglesia distingue entre adoración (latría) a Dios y veneración (dulía) a las imágenes. Dios mismo ordenó hacer imágenes en el Antiguo Testamento."
    },
    {
        "tema": "Sacramentos",
        "pregunta": "¿Es válido el bautismo de niños y por aspersión (infusión)?",
        "opciones": [
            "Sí, la Biblia menciona bautismos de 'casas enteras' y lo importante es la gracia, no la cantidad de agua.",
            "No, solo el bautismo de adultos por inmersión total es válido.",
            "Sí, pero solo si el niño lo pide explícitamente.",
            "No, el bautismo infantil es una invención del siglo IV."
        ],
        "correcta": 0,
        "explicacion": "Se mencionan bautismos de 'casas enteras' (Hechos 16), lo que incluía niños. Lo esencial es la gracia de Dios, no el modo ni la cantidad de agua."
    },
    {
        "tema": "Sacramentos",
        "pregunta": "¿Por qué los católicos se confiesan con un sacerdote si solo Dios perdona los pecados?",
        "opciones": [
            "Porque Cristo instituyó este sacramento dando a los Apóstoles el poder de perdonar o retener pecados en Su nombre (Juan 20,22-23).",
            "Porque los sacerdotes tienen poderes mágicos propios.",
            "Porque Dios no puede perdonar sin intermediario humano.",
            "Porque es una tradición humana sin fundamento bíblico."
        ],
        "correcta": 0,
        "explicacion": "Cristo dio a los Apóstoles (y a sus sucesores) el poder de perdonar o retener pecados: 'A quienes perdonéis los pecados, les quedan perdonados'."
    },
    {
        "tema": "Sacramentos",
        "pregunta": "¿Qué es la Transubstanciación y es bíblica?",
        "opciones": [
            "Es la conversión real de la sustancia del pan y del vino en el Cuerpo y la Sangre de Cristo, permaneciendo solo las apariencias.",
            "Es un símbolo meramente espiritual sin cambio real.",
            "Es un cambio físico detectable por microscopio.",
            "Es una leyenda medieval sin base en las palabras de Jesús."
        ],
        "correcta": 0,
        "explicacion": "Se fundamenta en las palabras de Jesús: 'Esto es mi cuerpo... esta es mi sangre' (Mateo 26,26-28) y en el discurso del Pan de Vida (Juan 6)."
    },
    {
        "tema": "Papado y Clero",
        "pregunta": "¿Es el Papa la 'Bestia' del Apocalipsis con el número 666?",
        "opciones": [
            "No, es una interpretación arbitraria; el número 666 se refería a Nerón César o a emperadores romanos perseguidores.",
            "Sí, está escrito explícitamente en Apocalipsis 13.",
            "Sí, porque su título oficial es 'Vicarius Filii Dei'.",
            "No, porque el Papa no existe en el Apocalipsis."
        ],
        "correcta": 0,
        "explicacion": "El número 666 era un código para los cristianos del siglo I (Nerón César en hebreo suma 666), no una referencia al Papado."
    },
    {
        "tema": "Papado y Clero",
        "pregunta": "¿Por qué el celibato sacerdotal si 1 Timoteo 3,2 dice que el obispo debe ser 'marido de una sola mujer'?",
        "opciones": [
            "Esa frase restringía la poligamia, no mandaba casarse; San Pablo recomienda el celibato como el estado más perfecto para servir al Señor.",
            "Porque los obispos deben estar casados obligatoriamente.",
            "Porque el celibato es una invención del Concilio de Nicea.",
            "Porque San Pablo estaba casado y lo obligaba a todos."
        ],
        "correcta": 0,
        "explicacion": "Era una restricción contra la poligamia o las segundas nupcias, no un mandato de casarse. San Pablo recomienda el celibato (1 Corintios 7,32-34)."
    },
    {
        "tema": "María, Santos y Más Allá",
        "pregunta": "¿Tuvo María otros hijos después de Jesús, como sugieren los 'hermanos de Jesús' en la Biblia?",
        "opciones": [
            "No, en arameo y hebreo 'hermano' se usa para primos o parientes cercanos; Jesús confió a María al apóstol Juan en la cruz.",
            "Sí, la Biblia menciona claramente a sus hijos biológicos.",
            "Sí, pero fueron adoptados por José.",
            "No, porque María no tuvo ningún hijo."
        ],
        "correcta": 0,
        "explicacion": "En arameo y hebreo, 'hermano' incluye primos y parientes. En la cruz, Jesús confió a María a Juan, no a un hijo biológico."
    },
    {
        "tema": "María, Santos y Más Allá",
        "pregunta": "¿Existe el Purgatorio?",
        "opciones": [
            "Sí, aunque la palabra no aparece, el concepto está en 2 Macabeos 12 y en Mateo 12,32 y Mateo 5,26.",
            "No, es una invención de la Edad Media para recaudar dinero.",
            "Sí, pero es un segundo infierno eterno.",
            "No, porque nadie se purifica después de la muerte."
        ],
        "correcta": 0,
        "explicacion": "2 Macabeos 12,43-46 habla de orar y ofrecer sacrificios por los muertos. Jesús también habla de un perdón 'ni en este siglo ni en el futuro'."
    },
    {
        "tema": "María, Santos y Más Allá",
        "pregunta": "¿Es bíblico rezar a los santos y a María?",
        "opciones": [
            "Sí, por la comunión de los santos y la intercesión de los justos en el cielo, como muestra 2 Macabeos 15.",
            "No, solo se puede rezar directamente a Dios.",
            "Sí, porque los santos son dioses menores.",
            "No, porque los muertos no pueden oír nada."
        ],
        "correcta": 0,
        "explicacion": "La comunión de los santos une a la Iglesia militante, purgante y triunfante. Pedir intercesión a un santo es como pedirle a un hermano en la fe que ore por nosotros."
    },
    {
        "tema": "Sectas y Herejías",
        "pregunta": "¿Cuándo y por quién fueron fundadas las principales denominaciones protestantes y sectas?",
        "opciones": [
            "Por hombres posteriores a Cristo: Lutero (1517), Enrique VIII (1534), Joseph Smith (1830), entre otros.",
            "Por Cristo mismo en el siglo I.",
            "Por los Apóstoles en Jerusalén.",
            "Por la Iglesia Católica en el Concilio de Trento."
        ],
        "correcta": 0,
        "explicacion": "Luteranos (1517), Anglicanos (1534), Bautistas (siglo XVII), Adventistas (1831), Testigos de Jehová (1874), Mormones (1830). Ninguna fue fundada por Cristo."
    },
    {
        "tema": "Sectas y Herejías",
        "pregunta": "¿Por qué la Iglesia Católica cambió el día de reposo del sábado al domingo?",
        "opciones": [
            "No fue un cambio arbitrario, sino por la Resurrección de Cristo, ocurrida en el 'primer día de la semana' (domingo).",
            "Porque el emperador Constantino lo impuso por razones paganas.",
            "Porque la Iglesia odiaba el sábado judío.",
            "Porque el domingo es el séptimo día según el calendario original."
        ],
        "correcta": 0,
        "explicacion": "Los cristianos primitivos ya se reunían el domingo para la fracción del pan (Hechos 20,7). El domingo es el 'Día del Señor' y el día de la nueva creación."
    },
    {
        "tema": "Fe, Razón y el Mal",
        "pregunta": "Si Dios es bueno y todopoderoso, ¿por qué existe el mal y el sufrimiento?",
        "opciones": [
            "El mal es una privación del bien, resultado del abuso de la libertad humana; Dios puede sacar bienes mayores del mal.",
            "Porque Dios no es todopoderoso.",
            "Porque Dios creó el mal para castigar a los humanos.",
            "Porque el mal no existe, es una ilusión."
        ],
        "correcta": 0,
        "explicacion": "El mal no es una sustancia creada por Dios, sino una privación del bien. Dios permite el mal por respeto a la libertad humana, pero puede sacar bienes mayores de él."
    },
    {
        "tema": "Fe, Razón y el Mal",
        "pregunta": "¿Se puede probar la existencia de Dios con la razón?",
        "opciones": [
            "Sí, mediante las Cinco Vías de Santo Tomás de Aquino (movimiento, causalidad, contingencia, grados de perfección, orden del universo).",
            "No, la fe es irracional y se opone a la razón.",
            "Sí, solo mediante el método científico moderno.",
            "No, solo se puede probar por revelación privada."
        ],
        "correcta": 0,
        "explicacion": "Santo Tomás de Aquino propuso cinco vías racionales para demostrar la existencia de Dios: Primer Motor, Causa Primera, Ser Necesario, Máximo Absoluto e Inteligencia Directora."
    },
    {
        "tema": "Historia y Disciplina",
        "pregunta": "¿Fue la Inquisición una institución puramente eclesiástica y malvada?",
        "opciones": [
            "No, fue usada principalmente por reyes con fines políticos; tuvo excesos condenables pero no fue un invento malvado de la Iglesia.",
            "Sí, fue creada por la Iglesia para torturar herejes por diversión.",
            "No, nunca existió la Inquisición.",
            "Sí, y fue exclusivamente un tribunal papal sin intervención civil."
        ],
        "correcta": 0,
        "explicacion": "La Inquisición Española fue usada principalmente por los reyes de España con fines políticos de unificación nacional. Hubo excesos humanos condenables, pero no fue un invento malvado de la Iglesia."
    },
    {
        "tema": "Historia y Disciplina",
        "pregunta": "¿Qué son las Indulgencias? ¿La Iglesia vende el perdón?",
        "opciones": [
            "Es la remisión ante Dios de la pena temporal por pecados ya perdonados, basada en el Tesoro de la Iglesia.",
            "Es la venta del perdón de los pecados por dinero.",
            "Es un permiso para pecar sin consecuencia.",
            "Es una excomunión temporal."
        ],
        "correcta": 0,
        "explicacion": "Una indulgencia remite la pena temporal por pecados ya perdonados en cuanto a la culpa. La Iglesia no vende el perdón; las limosnas son actos de caridad, no pago por indulgencia."
    },
    {
        "tema": "Historia y Disciplina",
        "pregunta": "¿Qué hace que un matrimonio sea nulo (anulación) en la Iglesia Católica?",
        "opciones": [
            "La falta de condiciones esenciales en el momento del consentimiento (falta de razón, vínculo previo, exclusión de fidelidad o prole, etc.).",
            "Que la Iglesia 'divorcie' a los cónyuges tras un tiempo.",
            "Que el matrimonio no se hiciera en una catedral.",
            "Que uno de los cónyuges sea católico y el otro no."
        ],
        "correcta": 0,
        "explicacion": "La Iglesia no divorcia, sino que declara que el matrimonio nunca fue válido por falta de condiciones esenciales en el consentimiento inicial."
    }
]

# ======================
# ESTADO DE SESIÓN
# ======================
def init_state():
    if "stage" not in st.session_state:
        st.session_state.stage = "inicio"
        st.session_state.user_name = ""
        st.session_state.score = 0
        st.session_state.q_index = 0
        st.session_state.answered = False
        st.session_state.selected_option = None
        st.session_state.user_answers = []
        st.session_state.streak = 0
        st.session_state.max_streak = 0
        qs = copy.deepcopy(BASE_QUESTIONS)
        for q in qs:
            opts = q["opciones"][:]
            correct_text = opts[0]
            random.shuffle(opts)
            q["opciones_mostrar"] = opts
            q["indice_correcto"] = opts.index(correct_text)
        st.session_state.questions = qs

init_state()

# ======================
# FUNCIONES AUXILIARES
# ======================
def clasificar(score, total):
    if score >= 18:
        return "🏆 Buen Apologeta", "Dominas la defensa de la fe católica. Conoces bien la Escritura, la Tradición, los sacramentos y la historia de la Iglesia. ¡Sigue siendo luz para los demás!"
    elif score >= 13:
        return "✝️ Católico por Convicción", "Tienes bases sólidas y conoces lo esencial de tu fe, pero aún hay temas que puedes profundizar. ¡No te detengas en el camino de la formación!"
    else:
        return "⚠️ Católico en Formación", "Tus conocimientos católicos son limitados. Es urgente que estudies el Catecismo y la apologética católica para defender tu fe con solidez."

def reset_quiz():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_state()
    st.rerun()

def generar_pie_chart(correctas, incorrectas):
    total = correctas + incorrectas
    if total == 0:
        return ""
    pct_correct = (correctas / total) * 100
    pct_incorrect = (incorrectas / total) * 100
    
    # Gradiente cónico usando conic-gradient
    gradient = f"conic-gradient(#2E7D32 0% {pct_correct}%, #C62828 {pct_correct}% 100%)"
    
    html = f"""
    <div class="pie-container">
        <div class="pie-chart" style="background: {gradient};">
            <div class="pie-center">
                <div>{correctas}/{total}</div>
                <div style="font-size: 0.8rem; color: #666;">Aciertos</div>
            </div>
        </div>
        <div class="pie-legend">
            <div class="legend-item">
                <div class="legend-dot" style="background: #2E7D32;"></div>
                <span><b>Correctas:</b> {correctas} ({pct_correct:.0f}%)</span>
            </div>
            <div class="legend-item">
                <div class="legend-dot" style="background: #C62828;"></div>
                <span><b>Incorrectas:</b> {incorrectas} ({pct_incorrect:.0f}%)</span>
            </div>
        </div>
    </div>
    """
    return html

# ======================
# PANTALLA DE INICIO
# ======================
if st.session_state.stage == "inicio":
    st.markdown('<div class="welcome-title">✝️ Test de Apologética Católica</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-sub">Pon a prueba tus conocimientos sobre la fe católica</div>', unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="welcome-card">', unsafe_allow_html=True)
        st.markdown("### 📖 ¿De qué trata este test?")
        st.markdown("""
        - **20 preguntas** sobre la doctrina católica
        - Temas: Iglesia, Escritura, Sacramentos, Papado, María, Sectas, Historia
        - Basado en el libro *"Apologética Católica"* de Márcio Carvalho
        - Al finalizar recibirás una **clasificación** según tu desempeño
        """)
        
        st.markdown("---")
        user_name = st.text_input("✍️ Escribe tu nombre para comenzar:", placeholder="Tu nombre...")
        
        if st.button("🚀 COMENZAR TEST"):
            if user_name.strip():
                st.session_state.user_name = user_name.strip()
                st.session_state.stage = "quiz"
                st.rerun()
            else:
                st.warning("⚠️ Por favor, ingresa tu nombre antes de comenzar.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="footer">Basado en el libro "Apologética Católica" de Márcio Carvalho</div>', unsafe_allow_html=True)

# ======================
# PANTALLA DE QUIZ
# ======================
elif st.session_state.stage == "quiz":
    total_qs = len(st.session_state.questions)
    q_idx = st.session_state.q_index
    q = st.session_state.questions[q_idx]
    
    # Barra de progreso
    progress = (q_idx) / total_qs
    st.progress(progress)
    st.markdown(f'<div class="progress-text">Pregunta {q_idx + 1} de {total_qs} — {st.session_state.user_name}</div>', unsafe_allow_html=True)
    
    # Tarjeta de pregunta
    st.markdown('<div class="question-card">', unsafe_allow_html=True)
    st.markdown(f'<span class="theme-badge">{q["tema"]}</span>', unsafe_allow_html=True)
    st.markdown(f"### {q['pregunta']}")
    
    # Opciones
    opciones = q["opciones_mostrar"]
    if not st.session_state.answered:
        for i, opcion in enumerate(opciones):
            if st.button(f"{chr(65+i)}) {opcion}", key=f"opt_{q_idx}_{i}"):
                st.session_state.selected_option = i
                st.session_state.answered = True
                if i == q["indice_correcto"]:
                    st.session_state.score += 1
                    st.session_state.streak += 1
                    if st.session_state.streak > st.session_state.max_streak:
                        st.session_state.max_streak = st.session_state.streak
                    st.session_state.user_answers.append({
                        "pregunta": q["pregunta"],
                        "correcta": True,
                        "tema": q["tema"]
                    })
                else:
                    st.session_state.streak = 0
                    st.session_state.user_answers.append({
                        "pregunta": q["pregunta"],
                        "correcta": False,
                        "tema": q["tema"]
                    })
                st.rerun()
    else:
        # Mostrar feedback
        sel = st.session_state.selected_option
        correcta_idx = q["indice_correcto"]
        
        for i, opcion in enumerate(opciones):
            if i == correcta_idx:
                st.success(f"✅ {opcion}")
            elif i == sel:
                st.error(f"❌ {opcion}")
            else:
                st.markdown(f"⚪ {opcion}")
        
        # Mostrar explicación
        if sel == correcta_idx:
            st.markdown(f'<div class="correct-msg">🎯 ¡Correcto! Racha actual: {st.session_state.streak}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="wrong-msg">✖️ Incorrecto</div>', unsafe_allow_html=True)
        
        st.info(f"📚 **Explicación:** {q['explicacion']}")
        
        # Botón siguiente
        col1, col2 = st.columns([3, 1])
        with col2:
            if q_idx < total_qs - 1:
                st.markdown('<div class="btn-next">', unsafe_allow_html=True)
                if st.button("Siguiente ➡️", key="next_btn"):
                    st.session_state.answered = False
                    st.session_state.selected_option = None
                    st.session_state.q_index += 1
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="btn-result">', unsafe_allow_html=True)
                if st.button("📊 Ver Resultados", key="result_btn"):
                    st.session_state.stage = "resultado"
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ======================
# PANTALLA DE RESULTADOS
# ======================
elif st.session_state.stage == "resultado":
    score = st.session_state.score
    total = len(st.session_state.questions)
    pct = (score / total) * 100
    titulo, mensaje = clasificar(score, total)
    
    st.markdown(f'<div class="welcome-title">📊 Resultados de {st.session_state.user_name}</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="result-card">', unsafe_allow_html=True)
    
    # Puntaje grande
    st.markdown(f'<div class="score-badge">{score}/{total}</div>', unsafe_allow_html=True)
    st.markdown(f"**{pct:.0f}% de aciertos**")
    
    # Gráfico de torta
    incorrectas = total - score
    st.markdown(generar_pie_chart(score, incorrectas), unsafe_allow_html=True)
    
    # Clasificación
    st.markdown("---")
    st.markdown(f"### {titulo}")
    st.markdown(mensaje)
    
    # Estadísticas
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("✅ Correctas", score)
    with col2:
        st.metric("❌ Incorrectas", incorrectas)
    with col3:
        st.metric("🔥 Racha máxima", st.session_state.max_streak)
    
    # Análisis por tema
    st.markdown("---")
    st.markdown("### 📚 Desempeño por tema")
    
    temas = {}
    for answer in st.session_state.user_answers:
        tema = answer["tema"]
        if tema not in temas:
            temas[tema] = {"correctas": 0, "total": 0}
        temas[tema]["total"] += 1
        if answer["correcta"]:
            temas[tema]["correctas"] += 1
    
    for tema, data in temas.items():
        pct_tema = (data["correctas"] / data["total"]) * 100 if data["total"] > 0 else 0
        st.markdown(f"**{tema}**: {data['correctas']}/{data['total']} ({pct_tema:.0f}%)")
        st.progress(pct_tema / 100)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Botón de reinicio
    st.markdown('<div class="btn-result">', unsafe_allow_html=True)
    if st.button("🔄 Volver a jugar", key="restart_btn"):
        reset_quiz()
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="footer">Basado en el libro "Apologética Católica" de Márcio Carvalho</div>', unsafe_allow_html=True)