import streamlit as st
import time

# ------------------------------------------------------------------
# CONFIGURACIÓN GENERAL DE LA PÁGINA
# ------------------------------------------------------------------
st.set_page_config(
    page_title="LernMind - Bienestar Digital",
    page_icon="🧠",
    layout="wide"
)

# Inicializar variable de idioma en la sesión de Streamlit
if 'idioma' not in st.session_state:
    st.session_state['idioma'] = 'Español'

# ------------------------------------------------------------------
# BARRA LATERAL (NAVEGACIÓN E IDIOMA)
# ------------------------------------------------------------------
with st.sidebar:
    st.title("🧠 LernMind")
    
    # Selector de Idioma (Español / English)
    idioma_sel = st.radio("Idioma / Language", ["Español", "English"])
    st.session_state['idioma'] = idioma_sel
    
    st.divider()
    
    # Menú de Navegación
    if st.session_state['idioma'] == 'Español':
        opciones = [
            "Inicio", 
            "1. Bienestar Digital", 
            "2. Gestión del Tiempo", 
            "3. Hábitos Saludables", 
            "4. Ciberseguridad Práctica", 
            "5. Bienestar Mental y Emocional",
            "Créditos y Referencias"
        ]
    else:
        opciones = [
            "Home", 
            "1. Digital Wellbeing", 
            "2. Time Management", 
            "3. Healthy Habits", 
            "4. Practical Cybersecurity", 
            "5. Mental & Emotional Wellbeing",
            "Credits & References"
        ]
        
    menu = st.radio("Navegación / Navigation", opciones)

# ------------------------------------------------------------------
# SECCIÓN: INICIO / HOME
# ------------------------------------------------------------------
if menu in ["Inicio", "Home"]:
    if st.session_state['idioma'] == 'Español':
        st.title("Bienvenido a LernMind 🧠")
        st.subheader("Recurso multimedia educativo sobre bienestar digital para estudiantes universitarios.")
        st.write("""
        Esta aplicación interactiva está diseñada para ayudarte a desarrollar hábitos digitales saludables, 
        gestionar tu tiempo de estudio, proteger tus datos personales y cuidar tu salud física y mental 
        frente al uso prolongado de pantallas.
        """)
        
        st.info("👈 Selecciona cualquiera de los 5 módulos en la barra lateral para comenzar.")
        
        st.markdown("### 📚 Módulos disponibles:")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("- **1. Bienestar Digital:** Screen Time, Fatiga Visual y Regla 20-20-20.")
            st.markdown("- **2. Gestión del Tiempo:** Planificación, Pomodoro y Procrastinación.")
            st.markdown("- **3. Hábitos Saludables:** Higiene del Sueño, Postura y Ergonomía.")
        with col2:
            st.markdown("- **4. Ciberseguridad:** Contraseñas Seguras y Quiz de Phishing.")
            st.markdown("- **5. Bienestar Mental:** Estrés Digital, FOMO y Autoevaluación.")
    else:
        st.title("Welcome to LernMind 🧠")
        st.subheader("Educational multimedia resource on digital wellbeing for university students.")
        st.write("""
        This interactive application helps you develop healthy digital habits, manage study time, 
        protect personal data, and maintain physical and mental health.
        """)
        st.info("👈 Select any of the 5 modules from the sidebar to begin.")

# ------------------------------------------------------------------
# MÓDULO 1: BIENESTAR DIGITAL / DIGITAL WELLBEING
# ------------------------------------------------------------------
elif menu in ["1. Bienestar Digital", "1. Digital Wellbeing"]:
    if st.session_state['idioma'] == 'Español':
        st.header("Módulo 1: Bienestar Digital")
        
        st.subheader("1.1 Tiempo de Pantalla y Fatiga Digital")
        st.write("""
        El uso continuo de pantallas durante extensas jornadas de estudio expone a los ojos a un esfuerzo acomodativo constante, 
        provocando el **Síndrome de Visión por Computadora (CVS)**. Los síntomas comunes incluyen sequedad ocular, visión borrosa, 
        dolores de cabeza y rigidez muscular en el cuello.
        """)
        
        st.subheader("1.2 Hábitos Digitales Saludables")
        st.write("""
        Para mitigar la fatiga visual, los especialistas recomiendan aplicar la **Regla 20-20-20**: cada 20 minutos de uso de pantalla, 
        enfoca tu mirada en un objeto situado a 20 pies (aprox. 6 metros) de distancia durante 20 segundos.
        """)
        
        st.markdown("---")
        st.markdown("### 🎚️ Elemento Interactivo: Simulador de Uso de Pantalla")
        horas = st.slider("Selecciona tus horas diarias de exposición a pantallas:", min_value=1, max_value=14, value=6)
        
        if horas <= 4:
            st.success(f"Uso: {horas} horas. Nivel de Fatiga: Bajo / Saludable 🟢")
        elif horas <= 8:
            st.warning(f"Uso: {horas} horas. Nivel de Fatiga: Moderado 🟡 - Aplica la regla 20-20-20 y realiza descansos.")
        else:
            st.error(f"Uso: {horas} horas. Nivel de Fatiga: Alto 🔴 - Riesgo elevado de fatiga ocular. Se sugieren pausas urgentes.")
    else:
        st.header("Module 1: Digital Wellbeing")
        st.subheader("1.1 Screen Time & Digital Fatigue")
        st.write("Uninterrupted screen exposure can cause Computer Vision Syndrome (CVS).")
        st.subheader("1.2 Healthy Digital Habits")
        st.write("Apply the 20-20-20 rule to reduce visual fatigue.")
        st.markdown("---")
        horas = st.slider("Select daily screen time hours:", min_value=1, max_value=14, value=6)
        if horas <= 4:
            st.success(f"Time: {horas} hrs. Fatigue Level: Low 🟢")
        elif horas <= 8:
            st.warning(f"Time: {horas} hrs. Fatigue Level: Moderate 🟡")
        else:
            st.error(f"Time: {horas} hrs. Fatigue Level: High 🔴")

# ------------------------------------------------------------------
# MÓDULO 2: GESTIÓN DEL TIEMPO / TIME MANAGEMENT
# ------------------------------------------------------------------
elif menu in ["2. Gestión del Tiempo", "2. Time Management"]:
    if st.session_state['idioma'] == 'Español':
        st.header("Módulo 2: Gestión del Tiempo")
        
        st.subheader("2.1 Planifica tu Tiempo")
        st.write("""
        Organizar las tareas académicas mediante técnicas como **Pomodoro** y la **Matriz de Eisenhower** permite clasificar 
        actividades según su urgencia e importancia, maximizando la eficiencia de estudio.
        """)
        
        st.subheader("2.2 Evitar la Procrastinación")
        st.write("""
        Las notificaciones constantes son el principal detonante de distracción digital. Desactivar alertas no esenciales 
        durante bloques de estudio previene la fragmentación de la atención.
        """)
        
        st.markdown("---")
        st.markdown("### ⏱️ Elemento Interactivo: Temporizador de Estudio (Pomodoro)")
        tiempo_mins = st.number_input("Minutos para el bloque de estudio:", min_value=1, max_value=60, value=25)
        
        if st.button("Iniciar Temporizador"):
            progreso = st.progress(0)
            status_text = st.empty()
            total_pasos = 100
            for i in range(total_pasos):
                time.sleep(0.02)
                progreso.progress(i + 1)
                status_text.text(f"Progresando... {i+1}%")
            st.success(f"¡Bloque de {tiempo_mins} minutos finalizado! Toma un descanso activo.")
    else:
        st.header("Module 2: Time Management")
        st.subheader("2.1 Planning Your Time")
        st.write("Organizing study time with the Pomodoro Technique maximizes productivity.")
        st.subheader("2.2 Avoiding Procrastination")
        st.write("Muting non-essential notifications helps prevent distraction.")
        st.markdown("---")
        tiempo_mins = st.number_input("Study block (minutes):", min_value=1, max_value=60, value=25)
        if st.button("Start Timer"):
            st.success("Study session completed! Take a break.")

# ------------------------------------------------------------------
# MÓDULO 3: HÁBITOS SALUDABLES / HEALTHY HABITS
# ------------------------------------------------------------------
elif menu in ["3. Hábitos Saludables", "3. Healthy Habits"]:
    if st.session_state['idioma'] == 'Español':
        st.header("Módulo 3: Hábitos Saludables")
        
        st.subheader("3.1 Sueño y Tecnología")
        st.write("""
        La luz azul emitida por dispositivos inhibe la segregación de melatonina, la hormona que regula el descanso. 
        Se aconseja suspender el uso de pantallas al menos 1 hora antes de dormir.
        """)
        
        st.subheader("3.2 Actividad Física y Ergonomía")
        st.write("""
        Mantener una postura adecuada reduce el riesgo de dolores musculares. La pantalla debe estar a la altura 
        de la vista y la espalda totalmente apoyada en el respaldo de la silla.
        """)
        
        st.markdown("---")
        st.markdown("### 🃏 Elemento Interactivo: Tarjetas de Consejos Ergonómicos")
        col1, col2 = st.columns(2)
        with col1:
            with st.expander("📐 Postura de Espalda (Haz clic para ver)"):
                st.write("Mantén la columna recta apoyada firmemente a 90°-100° sobre el respaldo de tu silla.")
        with col2:
            with st.expander("👀 Posición de la Pantalla (Haz clic para ver)"):
                st.write("Ajusta el borde superior del monitor al nivel horizontal de tus ojos para evitar tensión cervical.")
    else:
        st.header("Module 3: Healthy Habits")
        st.subheader("3.1 Sleep and Technology")
        st.write("Blue light inhibits melatonin production. Avoid screens 1 hour before sleep.")
        st.subheader("3.2 Physical Activity & Ergonomics")
        st.write("Maintain correct posture to prevent muscle pain.")
        st.markdown("---")
        with st.expander("📐 Ergonomic Advice Card"):
            st.write("Keep your back straight and fully supported against the chair.")

# ------------------------------------------------------------------
# MÓDULO 4: CIBERSEGURIDAD / CYBERSECURITY
# ------------------------------------------------------------------
elif menu in ["4. Ciberseguridad Práctica", "4. Practical Cybersecurity"]:
    if st.session_state['idioma'] == 'Español':
        st.header("Módulo 4: Ciberseguridad Práctica")
        
        st.subheader("4.1 Contraseñas y Autenticación")
        st.write("""
        Crea contraseñas robustas combinando letras, números y símbolos. Habilitar la Autenticación de Dos Factores (2FA) 
        brinda una capa crítica de protección ante accesos no autorizados.
        """)
        
        st.subheader("4.2 Phishing y Estafas")
        st.write("""
        El Phishing busca engañar a los usuarios para robar credenciales. Verifica siempre la dirección del remitente 
        y desconfía de correos que soliciten datos con urgencia.
        """)
        
        st.markdown("---")
        st.markdown("### 🛡️ Elemento Interactivo: Quiz de Detección de Phishing")
        st.write("**Caso:** Recibes un correo con el asunto: *'Urgente: Su cuenta institucional UNAD será bloqueada hoy. Ingrese sus claves aquí.'*")
        
        opcion = st.radio("¿Cómo clasificas este correo?", ["Selecciona una opción...", "Es un correo Oficial Seguro", "Es un intento de Phishing / Fraude"])
        
        if opcion == "Es un intento de Phishing / Fraude":
            st.success("¡Correcto! Es un ataque de Phishing. Las instituciones nunca solicitan tus contraseñas urgentes por correo.")
        elif opcion == "Es un correo Oficial Seguro":
            st.error("Incorrecto. Los mensajes que infunden falsa urgencia son característicos de las estafas digitales.")
    else:
        st.header("Module 4: Practical Cybersecurity")
        st.subheader("4.1 Passwords & Authentication")
        st.write("Create complex passwords and enable 2FA.")
        st.subheader("4.2 Phishing & Scams")
        st.write("Learn to spot suspicious emails requesting credentials.")
        st.markdown("---")
        opcion = st.radio("Classify this email:", ["Select...", "Safe Email", "Phishing Scam"])
        if opcion == "Phishing Scam":
            st.success("Correct! This is a phishing attempt.")

# ------------------------------------------------------------------
# MÓDULO 5: BIENESTAR MENTAL / MENTAL WELLBEING
# ------------------------------------------------------------------
elif menu in ["5. Bienestar Mental y Emocional", "5. Mental & Emotional Wellbeing"]:
    if st.session_state['idioma'] == 'Español':
        st.header("Módulo 5: Bienestar Mental y Emocional")
        
        st.subheader("5.1 Estrés Digital y FOMO")
        st.write("""
        El fenómeno FOMO (*Fear of Missing Out*) genera hiperconectividad y ansiedad por no perderse nada en redes sociales, 
        incrementando el estrés digital.
        """)
        
        st.subheader("5.2 Redes Sociales y Autocuidado")
        st.write("""
        Establecer horarios de desconexión y practicar el consumo consciente de contenido mejora la salud mental y la concentración.
        """)
        
        st.markdown("---")
        st.markdown("### 📊 Elemento Interactivo: Autoevaluación de Estrés Digital")
        p1 = st.checkbox("Reviso el celular justo al despertar.")
        p2 = st.checkbox("Siento ansiedad cuando no tengo acceso a internet.")
        p3 = st.checkbox("Utilizo el teléfono durante las comidas o mientras estudio.")
        
        puntos = sum([p1, p2, p3])
        if puntos == 0:
            st.success("Nivel de Estrés: Bajo 🟢 - Mantienes un excelente equilibrio digital.")
        elif puntos in [1, 2]:
            st.warning("Nivel de Estrés: Moderado 🟡 - Intenta aplicar breves pausas de desconexión.")
        else:
            st.error("Nivel de Estrés: Alto 🔴 - Se recomienda definir límites más estrictos de uso de pantallas.")
    else:
        st.header("Module 5: Mental & Emotional Wellbeing")
        st.subheader("5.1 Digital Stress & FOMO")
        st.write("FOMO causes digital anxiety and hyperconnectivity.")
        st.subheader("5.2 Social Media & Self-Care")
        st.write("Setting boundaries protects mental health.")
        st.markdown("---")
        p1 = st.checkbox("I check my phone immediately after waking up.")
        if p1:
            st.warning("Try taking morning breaks from technology.")

# ------------------------------------------------------------------
# SECCIÓN: CRÉDITOS Y REFERENCIAS
# ------------------------------------------------------------------
elif menu in ["Créditos y Referencias", "Credits & References"]:
    st.header("Créditos y Referencias Académicas")
    st.write("**Estudiante / Desarrollador:** Daniela Cristina Niño Sierra")
    st.write("**Curso:** Aplicaciones Multimedia - Universidad Nacional Abierta y a Distancia (UNAD)")
    st.write("**Año:** 2026")
    
    st.markdown("---")
    st.subheader("Referencias Bibliográficas Consultadas (Norma APA):")
    st.write("""
    - National Institute of Standards and Technology. (2021). *Digital Identity Guidelines*. NIST Special Publication 800-63.
    - World Health Organization. (2020). *Guidelines on physical activity, sedentary behaviour and sleep*. World Health Organization.
    """)