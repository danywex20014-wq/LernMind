function mostrarSeccion(idSeccion) {
    const secciones = document.querySelectorAll('.modulo-card');
    secciones.forEach(sec => sec.classList.add('hidden'));
    secciones.forEach(sec => sec.classList.remove('active'));

    const seleccionada = document.getElementById(idSeccion);
    if (seleccionada) {
        seleccionada.classList.remove('hidden');
        seleccionada.classList.add('active');
    }
}

function calcularFatiga(val) {
    document.getElementById('val-horas').innerText = val;
    const res = document.getElementById('resultado-fatiga');
    if (val <= 4) {
        res.innerText = "Nivel de Fatiga: Bajo / Saludable 🟢";
        res.style.background = "#d4edda";
    } else if (val <= 8) {
        res.innerText = "Nivel de Fatiga: Moderado 🟡 - Aplica la regla 20-20-20.";
        res.style.background = "#fff3cd";
    } else {
        res.innerText = "Nivel de Fatiga: Alto 🔴 - Riesgo alto de fatiga ocular.";
        res.style.background = "#f8d7da";
    }
}

let timerInterval;
let tiempoRestante = 1500;

function actualizarDisplay() {
    const min = Math.floor(tiempoRestante / 60);
    const seg = tiempoRestante % 60;
    document.getElementById('timer-display').innerText = 
        `${min.toString().padStart(2, '0')}:${seg.toString().padStart(2, '0')}`;
}

function iniciarTimer() {
    clearInterval(timerInterval);
    timerInterval = setInterval(() => {
        if (tiempoRestante > 0) {
            tiempoRestante--;
            actualizarDisplay();
        } else {
            clearInterval(timerInterval);
            alert("¡Tiempo finalizado! Toma un descanso activo.");
        }
    }, 1000);
}

function pausarTimer() {
    clearInterval(timerInterval);
}

function reiniciarTimer() {
    clearInterval(timerInterval);
    tiempoRestante = 1500;
    actualizarDisplay();
}

function validarQuiz(esPhishing) {
    const res = document.getElementById('quiz-resultado');
    res.classList.remove('hidden');
    if (esPhishing) {
        res.innerText = "¡Correcto! Es un ataque de Phishing. Las instituciones nunca te pedirán credenciales de forma urgente.";
        res.style.background = "#d4edda";
    } else {
        res.innerText = "Incorrecto. Este tipo de correos alarmistas son fraudes digitales.";
        res.style.background = "#f8d7da";
    }
}

function actualizarTest() {
    const marcados = document.querySelectorAll('.chk-estres:checked').length;
    const res = document.getElementById('test-resultado');
    if (marcados === 0) {
        res.innerText = "Excelente equilibrio digital 🟢";
    } else if (marcados === 1 || marcados === 2) {
        res.innerText = "Nivel de Estrés Moderado 🟡 - Aplica pausas de desconexión.";
    } else {
        res.innerText = "Nivel de Estrés Alto 🔴 - Se recomienda establecer límites diarios.";
    }
}

let idiomaEsp = true;
function cambiarIdioma() {
    idiomaEsp = !idiomaEsp;
    document.getElementById('btn-lang').innerText = idiomaEsp ? "English" : "Español";

    const elementos = document.querySelectorAll('[data-es]');
    elementos.forEach(el => {
        el.innerText = idiomaEsp ? el.getAttribute('data-es') : el.getAttribute('data-en');
    });
}