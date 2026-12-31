# Para Hailey ❤️

Sitio web interactivo de Año Nuevo: campo de lilys rojas, carta, ramo y retrato.  
Optimizado para móvil y listo para desplegar en **Vercel** o **Netlify**.

## Ver el sitio

- Abre `index.html` localmente, o
- Despliega el repositorio (instrucciones abajo).

## Flujo de la experiencia

1. Campo de lilys rojas animado (perspectiva + molino de viento).
2. Aparece una mariposa que lleva al sobre.
3. El sobre se abre y muestra la carta dedicada a Hailey (firma: **ATT: Angel**).
4. Pregunta: **¿Quieres iniciar el 2027 conmigo?**
   - **Sí** → ramo de lilys con la nota “For You”.
   - **No** → vuelve a la carta.
5. Al tocar el ramo se abre `face.html` con el retrato y los mensajes:
   - Arriba: *I love you for all eternity*
   - Abajo: *Happy New Year Sweetheart*

## Archivos

| Archivo          | Descripción                          |
|------------------|--------------------------------------|
| `index.html`     | Experiencia principal                |
| `face.html`      | Página del retrato                   |
| `hailey.jpg`     | Foto (debes subirla tú)              |
| `vercel.json`    | Configuración para Vercel            |
| `netlify.toml`   | Configuración para Netlify           |

## Desplegar en Vercel

1. Ve a [vercel.com](https://vercel.com) e inicia sesión con GitHub.
2. Importa el repositorio `para-hailey-2027`.
3. Vercel detecta el sitio estático automáticamente (gracias a `vercel.json`).
4. Pulsa **Deploy**. Listo.

## Desplegar en Netlify

1. Ve a [netlify.com](https://www.netlify.com) e inicia sesión con GitHub.
2. **Add new site** → **Import an existing project**.
3. Selecciona el repositorio `para-hailey-2027`.
4. Publish directory: `.` (ya configurado en `netlify.toml`).
5. Pulsa **Deploy site**.

## Nota importante sobre la foto

Sube el archivo `hailey.jpg` al repositorio para que la página del retrato funcione.  
Puedes arrastrarlo desde la interfaz web de GitHub o usar git.

---

Hecho con ❤️ para Hailey.
