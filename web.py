from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    html_content = """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Portfolio Profesional</title>
        <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600&display=swap" rel="stylesheet">
        <style>
            /* --- VARIABLES Y RESET --- */
            :root {
                --primary: #6C63FF;
                --secondary: #2A2D3E;
                --accent: #00d2ff;
                --text: #ffffff;
                --bg: #1a1a2e;
                --glass: rgba(255, 255, 255, 0.05);
                --border: rgba(255, 255, 255, 0.1);
            }
            
            * { margin: 0; padding: 0; box-sizing: border-box; }
            
            body {
                font-family: 'Poppins', sans-serif;
                background-color: var(--bg);
                color: var(--text);
                overflow-x: hidden;
            }

            /* --- FONDO ANIMADO --- */
            .background-gradient {
                position: fixed;
                top: 0; left: 0; width: 100%; height: 100%;
                background: radial-gradient(circle at 10% 20%, rgba(108, 99, 255, 0.2) 0%, transparent 40%),
                            radial-gradient(circle at 90% 80%, rgba(0, 210, 255, 0.2) 0%, transparent 40%);
                z-index: -1;
            }

            /* --- NAVEGACIÓN --- */
            nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 20px 50px;
                background: rgba(26, 26, 46, 0.8);
                backdrop-filter: blur(10px);
                position: fixed;
                width: 100%;
                top: 0;
                z-index: 100;
                border-bottom: 1px solid var(--border);
            }

            .logo { font-size: 1.5rem; font-weight: 600; color: var(--accent); cursor: pointer; }
            
            .menu a {
                text-decoration: none;
                color: #ccc;
                margin-left: 30px;
                transition: color 0.3s, transform 0.3s;
                font-size: 0.9rem;
                cursor: pointer;
            }
            .menu a:hover, .menu a.active { color: var(--accent); transform: translateY(-2px); }

            /* --- CONTENEDOR PRINCIPAL --- */
            .container {
                margin-top: 80px;
                padding: 50px;
                min-height: 90vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }

            /* --- SECCIONES (PANTALLAS) --- */
            section {
                display: none; /* Ocultamos todas por defecto */
                width: 100%;
                max-width: 1000px;
                animation: fadeIn 0.6s ease-in-out;
            }
            
            section.active-section { display: block; } /* Solo mostramos la activa */

            @keyframes fadeIn {
                from { opacity: 0; transform: translateY(20px); }
                to { opacity: 1; transform: translateY(0); }
            }

            /* --- HERO SECTION (INICIO) --- */
            .hero-content { text-align: center; }
            h1 { font-size: 3.5rem; background: -webkit-linear-gradient(45deg, var(--primary), var(--accent)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin-bottom: 20px; }
            p.subtitle { font-size: 1.2rem; color: #a0a0a0; margin-bottom: 40px; }
            
            .btn {
                padding: 12px 30px;
                background: linear-gradient(90deg, var(--primary), var(--accent));
                border: none;
                color: white;
                border-radius: 30px;
                font-weight: 600;
                cursor: pointer;
                transition: transform 0.3s, box-shadow 0.3s;
                text-decoration: none;
                display: inline-block;
            }
            .btn:hover { transform: scale(1.05); box-shadow: 0 10px 20px rgba(108, 99, 255, 0.4); }

            /* --- CARDS (SERVICIOS) --- */
            .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 30px; }
            .card {
                background: var(--glass);
                padding: 30px;
                border-radius: 15px;
                border: 1px solid var(--border);
                transition: transform 0.3s, background 0.3s;
                cursor: default;
            }
            .card:hover { transform: translateY(-10px); background: rgba(255, 255, 255, 0.1); border-color: var(--primary); }
            .card h3 { margin-bottom: 10px; color: var(--accent); }

            /* --- FORMULARIO (CONTACTO) --- */
            .form-box { max-width: 600px; margin: 0 auto; background: var(--glass); padding: 40px; border-radius: 20px; border: 1px solid var(--border); }
            .input-group { margin-bottom: 20px; text-align: left; }
            label { display: block; margin-bottom: 8px; font-size: 0.9rem; }
            input, textarea {
                width: 100%;
                padding: 12px;
                background: rgba(0,0,0,0.2);
                border: 1px solid var(--border);
                border-radius: 8px;
                color: white;
                outline: none;
                transition: border 0.3s;
            }
            input:focus, textarea:focus { border-color: var(--primary); }

        </style>
    </head>
    <body>

        <div class="background-gradient"></div>

        <nav>
            <div class="logo" onclick="showSection('home')">DevStudio 🚀</div>
            <div class="menu">
                <a onclick="showSection('home')" id="link-home" class="active">Inicio</a>
                <a onclick="showSection('services')" id="link-services">Servicios</a>
                <a onclick="showSection('contact')" id="link-contact">Contacto</a>
            </div>
        </nav>

        <div class="container">
            
            <section id="home" class="active-section">
                <div class="hero-content">
                    <h1>Desarrollo Web Next-Gen</h1>
                    <p class="subtitle">Creamos experiencias digitales que marcan la diferencia. <br>Diseño limpio, código robusto y velocidad extrema.</p>
                    <a onclick="showSection('contact')" class="btn">Empezar Proyecto</a>
                    <a onclick="showSection('services')" class="btn" style="background: transparent; border: 1px solid var(--border); margin-left: 10px;">Ver Servicios</a>
                </div>
            </section>

            <section id="services">
                <h2 style="text-align: center; margin-bottom: 40px; font-size: 2.5rem;">Mis Servicios</h2>
                <div class="grid">
                    <div class="card">
                        <h3>🎨 Diseño UI/UX</h3>
                        <p>Interfaces modernas, limpias y pensadas para el usuario. Glassmorphism y tendencias actuales.</p>
                    </div>
                    <div class="card">
                        <h3>🐍 Backend Python</h3>
                        <p>APIs robustas usando Flask y Django. Manejo de datos seguro y escalable.</p>
                    </div>
                    <div class="card">
                        <h3>⚡ Frontend Veloz</h3>
                        <p>HTML5, CSS3 avanzado y JavaScript para animaciones fluidas sin perder rendimiento.</p>
                    </div>
                </div>
            </section>

            <section id="contact">
                <div class="form-box">
                    <h2 style="text-align: center; margin-bottom: 30px;">Hablemos</h2>
                    <form onsubmit="event.preventDefault(); enviarFormulario();">
                        <div class="input-group">
                            <label>Nombre</label>
                            <input type="text" placeholder="Tu nombre" required>
                        </div>
                        <div class="input-group">
                            <label>Email</label>
                            <input type="email" placeholder="tucorreo@ejemplo.com" required>
                        </div>
                        <div class="input-group">
                            <label>Mensaje</label>
                            <textarea rows="4" placeholder="¿En qué puedo ayudarte?" required></textarea>
                        </div>
                        <button type="submit" class="btn" style="width: 100%">Enviar Mensaje</button>
                    </form>
                </div>
            </section>

        </div>

        <script>
            // Lógica para cambiar de pantallas sin recargar
            function showSection(sectionId) {
                // 1. Ocultar todas las secciones
                document.querySelectorAll('section').forEach(sec => {
                    sec.classList.remove('active-section');
                });

                // 2. Desactivar todos los links del menú
                document.querySelectorAll('.menu a').forEach(link => {
                    link.classList.remove('active');
                });

                // 3. Mostrar la sección elegida
                document.getElementById(sectionId).classList.add('active-section');

                // 4. Activar el link correspondiente
                document.getElementById('link-' + sectionId).classList.add('active');
            }

            // Simulación de envío de formulario
            function enviarFormulario() {
                const btn = document.querySelector('form button');
                const originalText = btn.innerText;
                
                btn.innerText = "Enviando...";
                btn.style.background = "#444";
                
                setTimeout(() => {
                    alert("¡Mensaje recibido! Nos pondremos en contacto contigo pronto.");
                    btn.innerText = "¡Enviado!";
                    btn.style.background = "#28a745";
                    
                    setTimeout(() => {
                        btn.innerText = originalText;
                        btn.style.background = "linear-gradient(90deg, var(--primary), var(--accent))";
                        document.querySelector('form').reset();
                    }, 2000);
                }, 1000);
            }
        </script>
    </body>
    </html>
    """
    return html_content

if __name__ == "__main__":
    print("🚀 Web Profesional corriendo en: http://localhost:5050")
    app.run(host="0.0.0.0", port=5050, debug=False)