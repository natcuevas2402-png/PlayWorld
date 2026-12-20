
const listaJuegos = [
    {nombre:"Carrera Turbo", categoria:"Carreras", emoji:"🏎️", tipo:"carrera"},
    {nombre:"Aventura Ninja", categoria:"Acción", emoji:"🥷", tipo:"ninja"},
    {nombre:"Fútbol Pro", categoria:"Deportes", emoji:"⚽", tipo:"futbol"},
    {nombre:"Memoria Flash", categoria:"Puzzle", emoji:"🧠", tipo:"memoria"},
    {nombre:"Space Shooter", categoria:"Arcade", emoji:"🚀", tipo:"espacio"},
    {nombre:"Rompe Bloques", categoria:"Arcade", emoji:"🧱", tipo:"bloques"},
    {nombre:"Mundo Mágico", categoria:"Acción", emoji:"🧙", tipo:"ninja"},
    {nombre:"Moto Extrema", categoria:"Carreras", emoji:"🏍️", tipo:"carrera"},
    {nombre:"Basket Pro", categoria:"Deportes", emoji:"🏀", tipo:"futbol"},
    {nombre:"Puzzle Color", categoria:"Puzzle", emoji:"🧩", tipo:"memoria"},
    {nombre:"Galaxy War", categoria:"Arcade", emoji:"👾", tipo:"espacio"},
    {nombre:"Pixel Adventure", categoria:"Acción", emoji:"🎮", tipo:"bloques"}
];

let categoriaActual = "Todos";

function mostrarJuegos() {
    const contenedor = document.getElementById("juegos");
    contenedor.innerHTML = "";

    const texto = document.getElementById("buscador").value.toLowerCase();

    const filtrados = listaJuegos.filter(juego =>
        (categoriaActual === "Todos" || juego.categoria === categoriaActual) &&
        juego.nombre.toLowerCase().includes(texto)
    );

    filtrados.forEach(juego => {
        const tarjeta = document.createElement("div");
        tarjeta.className = "tarjeta";

        tarjeta.innerHTML = `
            <div class="emoji">${juego.emoji}</div>
            <h3>${juego.nombre}</h3>
            <p>${juego.categoria}</p>
            <br>
            <button>JUGAR</button>
        `;

        tarjeta.querySelector("button").onclick = () => abrirJuego(juego);

        contenedor.appendChild(tarjeta);
    });

    if (filtrados.length === 0) {
        contenedor.innerHTML = "<p>No se encontraron juegos.</p>";
    }
}

function filtrar(categoria) {
    categoriaActual = categoria;
    mostrarJuegos();
}

function buscarJuegos() {
    mostrarJuegos();
}

function abrirJuego(juego) {
    document.getElementById("juegos").style.display = "none";
    document.querySelector(".busqueda").style.display = "none";
    document.querySelector(".titulo").style.display = "none";

    const zona = document.getElementById("zonaJuego");
    zona.style.display = "block";

    document.getElementById("nombreJuego").textContent = juego.nombre;

    const contenido = document.getElementById("contenidoJuego");

    if (juego.tipo === "memoria") {
        contenido.innerHTML = `
            <p>Encuentra el número secreto entre 1 y 10.</p>
            <input id="respuesta" type="number" min="1" max="10">
            <button onclick="adivinar()">PROBAR</button>
            <p id="resultado"></p>
        `;
    } else if (juego.tipo === "futbol") {
        contenido.innerHTML = `
            <p>¡Intenta marcar un gol!</p>
            <button onclick="chutar('Izquierda')">IZQUIERDA</button>
            <button onclick="chutar('Centro')">CENTRO</button>
            <button onclick="chutar('Derecha')">DERECHA</button>
            <p id="resultado"></p>
        `;
    } else if (juego.tipo === "espacio") {
        contenido.innerHTML = `
            <p>¡Destruye los meteoritos!</p>
            <button onclick="disparar()">🚀 DISPARAR</button>
            <p id="puntos">Puntos: 0</p>
        `;
        puntos = 0;
    } else if (juego.tipo === "carrera") {
        contenido.innerHTML = `
            <p>¡Corre hasta la meta!</p>
            <button onclick="acelerar()">ACELERAR 🏎️</button>
            <p id="progreso">Distancia: 0 / 100</p>
        `;
        distancia = 0;
    } else {
        contenido.innerHTML = `
            <p>¡Bienvenido a este desafío!</p>
            <p>Presiona el botón para ganar puntos.</p>
            <button onclick="sumarPuntos()">JUGAR</button>
            <p id="resultado">Puntos: 0</p>
        `;
        puntos = 0;
    }
}

let puntos = 0;
let distancia = 0;
let secreto = 0;

function adivinar() {
    if (secreto === 0) {
        secreto = Math.floor(Math.random() * 10) + 1;
    }

    const valor = Number(document.getElementById("respuesta").value);
    const resultado = document.getElementById("resultado");

    if (!valor || valor < 1 || valor > 10) {
        resultado.textContent = "Escribe un número del 1 al 10.";
    } else if (valor === secreto) {
        resultado.textContent = "¡Correcto! ¡Ganaste!";
        secreto = 0;
    } else {
        resultado.textContent = valor < secreto ? "Prueba con uno mayor." : "Prueba con uno menor.";
    }
}

function chutar(lugar) {
    const opciones = ["Izquierda", "Centro", "Derecha"];
    const portero = opciones[Math.floor(Math.random() * 3)];

    document.getElementById("resultado").textContent =
        lugar === portero ? "¡El portero atajó!" : "⚽ ¡GOOOOOOL!";
}

function disparar() {
    puntos++;
    document.getElementById("puntos").textContent = "Puntos: " + puntos;
}

function acelerar() {
    distancia += 10;
    document.getElementById("progreso").textContent =
        "Distancia: " + Math.min(distancia, 100) + " / 100";

    if (distancia >= 100) {
        document.getElementById("progreso").textContent = "🏆 ¡LLEGASTE A LA META!";
    }
}

function sumarPuntos() {
    puntos++;
    document.getElementById("resultado").textContent = "Puntos: " + puntos;
}

function cerrarJuego() {
    document.getElementById("zonaJuego").style.display = "none";
    document.getElementById("juegos").style.display = "grid";
    document.querySelector(".busqueda").style.display = "block";
    document.querySelector(".titulo").style.display = "block";
    secreto = 0;
}

mostrarJuegos();
