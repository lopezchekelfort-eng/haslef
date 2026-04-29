import streamlit as st
import random

st.set_page_config(page_title="Trivia Villanas Disney", page_icon="🦹‍♀️")

st.title("🦹‍♀️ Trivia: Villanas de Disney")

# Preguntas
preguntas = [
    {
        "pregunta": "¿Cómo se llama la villana de La Sirenita?",
        "opciones": ["Úrsula", "Maléfica", "Cruella", "Jafar"],
        "respuesta": "Úrsula"
    },
    {
        "pregunta": "¿Qué villana puede transformarse en dragón?",
        "opciones": ["Maléfica", "Reina Grimhilde", "Madre Gothel", "Yzma"],
        "respuesta": "Maléfica"
    },
    {
        "pregunta": "¿Quién quiere matar a Blancanieves?",
        "opciones": ["Reina Malvada", "Cruella", "Lady Tremaine", "Úrsula"],
        "respuesta": "Reina Malvada"
    },
    {
        "pregunta": "¿Qué villana está obsesionada con abrigos de piel?",
        "opciones": ["Cruella de Vil", "Yzma", "Gothel", "Maléfica"],
        "respuesta": "Cruella de Vil"
    },
    {
        "pregunta": "¿Quién es la villana de Enredados?",
        "opciones": ["Madre Gothel", "Úrsula", "Reina Malvada", "Yzma"],
        "respuesta": "Madre Gothel"
    }
]

# Mezclar preguntas
random.shuffle(preguntas)

respuestas_usuario = []

# Formulario
with st.form("trivia_form"):
    for i, q in enumerate(preguntas):
        opciones = q["opciones"][:]
        random.shuffle(opciones)  # Mezclar opciones
        
        respuesta = st.radio(
            f"{i+1}. {q['pregunta']}",
            opciones,
            key=f"pregunta_{i}"
        )
        respuestas_usuario.append(respuesta)

    submit = st.form_submit_button("Enviar respuestas")

# Evaluación
if submit:
    puntaje = 0

    for i, q in enumerate(preguntas):
        if respuestas_usuario[i] == q["respuesta"]:
            puntaje += 1

    st.subheader(f"Tu puntaje: {puntaje}/5")

    if puntaje == 5:
        st.success("¡Perfecto! ¡Conoces a todas las villanas! 🏆")
        st.balloons()  # Animación 🎈
    elif puntaje >= 3:
        st.info("¡Buen trabajo! Pero puedes mejorar 😏")
    else:
        st.warning("¡Sigue intentando! 💪")
