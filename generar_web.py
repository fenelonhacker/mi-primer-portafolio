# generar_web.py

# 1. Personaliza estos datos con lo que tú quieras
juegos_hermanos = [
    "Minecraft (para construir mundos juntos)",
    "Roblox (tiene los mejores minijuegos)",
    "Mario Kart (para las carreras familiares)",
    "FIFA / EA Sports FC (para los días de torneo)"
]

mi_meta_futuro = "Cuando sea adulto, quiero ser **Desarrollador de Software / Ingeniero** para poder crear mis propios videojuegos y aplicaciones que ayuden a las personas de todo el mundo."


# 2. Definimos el diseño de la página (HTML + CSS)
contenido_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mi Página Personal</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #eef2f3;
            color: #333;
            padding: 40px 20px;
            margin: 0;
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .container {{
            max-width: 600px;
            width: 100%;
        }}
        .card {{
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.05);
            margin-bottom: 25px;
        }}
        h1 {{ 
            color: #2c3e50; 
            text-align: center;
            margin-bottom: 30px;
        }}
        h2 {{ 
            color: #2980b9; 
            border-bottom: 2px solid #3498db;
            padding-bottom: 8px;
            margin-top: 0;
        }}
        p {{
            line-height: 1.6;
            font-size: 1.1em;
        }}
        ul {{
            padding-left: 20px;
        }}
        li {{
            margin-bottom: 10px;
            font-size: 1.1em;
        }}
        .highlight {{
            color: #e67e22;
            font-weight: bold;
        }}
    </style>
</head>
<body>

    <div class="container">
        <h1>¡Bienvenidos a mi sitio web!</h1>
        
        <!-- SECCIÓN DE LOS JUEGOS DE MIS HERMANOS -->
        <div class="card">
            <h2>🎮 Los juegos favoritos de mis hermanos</h2>
            <p>A mis hermanos les encanta pasar el tiempo jugando. Estos son los videojuegos que más disfrutan:</p>
            <ul>
                {"".join([f"<li>{juego}</li>" for juego in juegos_hermanos])}
            </ul>
        </div>

        <!-- SECCIÓN DE MI FUTURO -->
        <div class="card">
            <h2>🚀 Mis metas para cuando sea adulto</h2>
            <p>{mi_meta_futuro}</p>
        </div>
    </div>

</body>
</html>
"""

# 3. Guardamos los cambios en el archivo index.html
with open("index.html", "w", encoding="utf-8") as archivo:
    archivo.write(contenido_html)

print("¡Página actualizada con éxito! Ahora puedes subir el nuevo index.html a GitHub.")
