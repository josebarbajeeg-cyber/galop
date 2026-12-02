# GALOP Real Estate Group

Sitio web estático, en inglés (raíz) y español (`es/`).

- Textos: editar `build.py` y ejecutar `python build.py` (regenera los `.html`).
- Estilos: `assets/css/style.css`. Comportamiento: `assets/js/main.js`.
- Imágenes: `assets/img/`. Videos: `assets/video/`.
- Videos del inicio y fotos de destinos (`v-*`, `d-*`): tomas de Pexels (licencia libre para uso comercial, pexels.com/license), IDs 38456737, 38456739, 36483510, 36245608, 32258584, 8906063, 8906064, 17808515, 30364268, 31343905. Muestran los destinos, no los desarrollos.
- WhatsApp: constantes `PHONE_E164` y `PHONE_SHOW` en `build.py`.
- Formulario de contacto: llega al correo `FORM_EMAIL` de `build.py` mediante formsubmit.co. La primera vez que se usa (y cada vez que cambie el correo), FormSubmit manda a ese buzón un mensaje de activación: hay que abrirlo y confirmar.
- Dirección pública: constante `BASE_URL` en `build.py` (cambiarla si se usa dominio propio).
