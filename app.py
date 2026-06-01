import streamlit as st
import google.generativeai as genai

# Configuración de la pantalla web
st.set_page_config(page_title="IA de HookCraft", page_icon="⚡", layout="centered")

st.title("⚡ IA de HookCraft")
st.subheader("Transforma tus temas en guiones de videos cortos que se volverán virales.")

# Caja de texto para poner el tema
topic = st.text_input("¿De qué trata tu video?", placeholder="Por ejemplo, cómo armar una PC gamer")
generate_button = st.button("Genera un guion viral 🔥")

if generate_button and topic:
    with st.spinner("Cocinando tu guion viral con Gemini IA... Espere un toque..."):
        try:
            # PEGA ACÁ TU CLAVE DE GOOGLE ADENTRO DE LAS COMILLAS
            clave_google = st.secrets["GEMINI_API_KEY"]
            
            genai.configure(api_key=clave_google)
            model = genai.GenerativeModel("gemini-2.5-flash")
            
            prompt = f"""
            Actúa como un creador de contenido experto en TikTok, Instagram Reels y YouTube Shorts.
            Escribe un guion para un video corto de menos de 60 segundos sobre el siguiente tema: "{topic}".
            
            El guion debe tener la siguiente estructura estricta:
            1. GANCHO VIRAL (Primeros 3 segundos): Una frase impactante que obligue a la gente a no pasar el video.
            2. CUERPO (Retención): 3 puntos clave, rápidos y dinámicos. Evita el relleno.
            3. LLAMADO A LA ACCIÓN (CTA): Una pregunta o invitación para que la gente comente o comparta.
            
            Formatea el resultado de manera clara, usando negritas para separar las secciones de forma muy visual.
            """
            
            # Llamada a la IA de Google
            response = model.generate_content(prompt)
            
            st.success("¡Guion cocinado con éxito! 😎")
            st.markdown(response.text)
            
        except Exception as e:
            st.error(f"Hubo un problema con la IA: {str(e)}")