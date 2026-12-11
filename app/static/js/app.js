(function () {
    "use strict";

    // ------------------------------------------------------------
    // Tema claro / oscuro (preferencia persistente en este navegador)
    // ------------------------------------------------------------
    function initTheme() {
        var root = document.documentElement;
        var toggle = document.getElementById("themeToggle");
        var saved = null;

        try {
            saved = localStorage.getItem("otd-theme");
        } catch (error) {}

        // Icono de sol
        var sunIcon = `
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"
                viewBox="0 0 24 24" fill="none" stroke="currentColor"
                stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="4"/>
                <path d="M12 2v2"/>
                <path d="M12 20v2"/>
                <path d="m4.93 4.93 1.42 1.42"/>
                <path d="m17.65 17.65 1.42 1.42"/>
                <path d="M2 12h2"/>
                <path d="M20 12h2"/>
                <path d="m6.35 17.65-1.42 1.42"/>
                <path d="m19.07 4.93-1.42 1.42"/>
            </svg>
        `;

        // Icono de luna
        var moonIcon = `
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"
                viewBox="0 0 24 24" fill="none" stroke="currentColor"
                stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M20.985 12.486a9 9 0 1 1-9.473-9.472
                        c.405-.022.617.463.402.807a6.5 6.5 0 0 0
                        8.268 8.268c.344-.215.829-.003.803.397z"/>
            </svg>
        `;

        function applyTheme(theme) {
            var dark = theme === "dark";

            root.setAttribute("data-theme", dark ? "dark" : "light");

            if (toggle) {
                toggle.querySelector(".theme-toggle-icon").innerHTML =
                    dark ? sunIcon : moonIcon;

                toggle.querySelector(".theme-toggle-label").textContent = "";

                toggle.setAttribute(
                    "aria-label",
                    dark ? "Cambiar a tema claro" : "Cambiar a tema oscuro"
                );

                toggle.setAttribute("aria-pressed", dark ? "true" : "false");

                toggle.title = dark
                    ? "Cambiar a tema claro"
                    : "Cambiar a tema oscuro";
            }
        }

    applyTheme(saved === "dark" ? "dark" : "light");

    if (toggle) {
        toggle.addEventListener("click", function () {
            var currentTheme = root.getAttribute("data-theme");
            var newTheme = currentTheme === "dark" ? "light" : "dark";

            applyTheme(newTheme);

            try {
                localStorage.setItem("otd-theme", newTheme);
            } catch (error) {}
        });
    }
}

    // ------------------------------------------------------------
    // Menú lateral en pantallas pequeñas
    // ------------------------------------------------------------
    function initNav() {
        var shell = document.getElementById("appShell");
        var toggle = document.getElementById("navToggle");
        var backdrop = document.getElementById("navBackdrop");
        if (!shell || !toggle) return;

        function setOpen(open) {
            shell.classList.toggle("nav-open", open);
            toggle.setAttribute("aria-expanded", open ? "true" : "false");
        }

        toggle.addEventListener("click", function () {
            setOpen(!shell.classList.contains("nav-open"));
        });
        if (backdrop) backdrop.addEventListener("click", function () { setOpen(false); });
        document.addEventListener("keydown", function (e) {
            if (e.key === "Escape") setOpen(false);
        });
    }

    // ------------------------------------------------------------
    // Mostrar / ocultar contraseña (igual que en form_access.js)
    // ------------------------------------------------------------
    document.addEventListener("click", function (e) {
        var btn = e.target.closest(".toggle-password");
        if (!btn) return;
        e.preventDefault();

        var input = document.getElementById(btn.getAttribute("data-target"));
        if (!input) return;

        var mostrar = input.type === "password";
        input.type = mostrar ? "text" : "password";
        btn.textContent = mostrar ? "Ocultar" : "Ver";
        btn.setAttribute("aria-label", mostrar ? "Ocultar contraseña" : "Mostrar contraseña");
    });

    // ------------------------------------------------------------
    // Validación de formularios (.app-form)
    // Las reglas salen de los atributos del campo: required, type,
    // minlength y min. Contraseña y confirmación tienen regla propia.
    // ------------------------------------------------------------
    var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    function setState(input, message) {
        var group = input.closest(".form-group");
        if (!group) return !message;
        var error = group.querySelector(".error-msg");
        if (message) {
            group.classList.add("invalid");
            group.classList.remove("valid");
            if (error) error.textContent = message;
        } else {
            group.classList.remove("invalid");
            group.classList.add("valid");
            if (error) error.textContent = "";
        }
        return !message;
    }

    function clearState(input) {
        var group = input.closest(".form-group");
        if (!group) return;
        group.classList.remove("invalid", "valid");
        var error = group.querySelector(".error-msg");
        if (error) error.textContent = "";
    }

    function messageFor(input, form) {
        var raw = input.value;
        var value = raw.trim();

        if (input.required && !value) {
            return input.tagName === "SELECT" ? "Selecciona una opción." : "Este campo es obligatorio.";
        }
        if (!value) return "";

        if (input.name === "password") {
            if (raw.length < 8) return "Mínimo 8 caracteres.";
            if (!/[A-Za-z]/.test(raw) || !/\d/.test(raw)) return "Debe incluir letras y números.";
            return "";
        }
        if (input.name === "confirm_password") {
            var pass = form.querySelector("[name='password']");
            return pass && raw !== pass.value ? "Las contraseñas no coinciden." : "";
        }

        if (input.type === "email" && !EMAIL_RE.test(value)) return "Ingresa un correo válido.";

        var minLength = input.getAttribute("minlength");
        if (minLength && value.length < Number(minLength)) {
            return "Escribe al menos " + minLength + " caracteres.";
        }

        if (input.type === "number") {
            var number = Number(value);
            if (isNaN(number)) return "Ingresa un número.";
            var min = input.getAttribute("min");
            if (min !== null && number < Number(min)) return "El valor mínimo es " + min + ".";
            if (input.getAttribute("step") === "1" && Math.floor(number) !== number) {
                return "Ingresa un número entero.";
            }
        }
        return "";
    }

    function validateField(input, form) {
        // Los campos de una sección desactivada no se validan ni se envían.
        if (input.matches(":disabled") || input.type === "checkbox") return true;
        // Un campo opcional vacío no se marca ni en verde ni en rojo.
        if (!input.required && !input.value.trim()) {
            clearState(input);
            return true;
        }
        return setState(input, messageFor(input, form));
    }

    function initForm(form) {
        var fields = form.querySelectorAll("input[name], select[name], textarea[name]");

        fields.forEach(function (input) {
            input.addEventListener("blur", function () { validateField(input, form); });
            input.addEventListener("input", function () {
                var group = input.closest(".form-group");
                if (group && group.classList.contains("invalid")) validateField(input, form);
                if (input.name === "password") {
                    var confirm = form.querySelector("[name='confirm_password']");
                    if (confirm && confirm.value) validateField(confirm, form);
                }
            });
            if (input.tagName === "SELECT") {
                input.addEventListener("change", function () { validateField(input, form); });
            }
        });

        form.addEventListener("submit", function (e) {
            var ok = true;
            fields.forEach(function (input) {
                if (!validateField(input, form)) ok = false;
            });
            if (!ok) {
                e.preventDefault();
                var first = form.querySelector(".invalid input, .invalid select, .invalid textarea");
                if (first) first.focus();
                return;
            }
            var btn = form.querySelector("button[type='submit']");
            if (btn) {
                btn.disabled = true;
                btn.textContent = "Guardando...";
            }
        });
    }

    // ------------------------------------------------------------
    // Secciones opcionales: una casilla con data-toggles="idDeLaSeccion"
    // muestra y activa esa sección.
    // ------------------------------------------------------------
    function initToggles() {
        document.querySelectorAll("input[type='checkbox'][data-toggles]").forEach(function (box) {
            var section = document.getElementById(box.getAttribute("data-toggles"));
            if (!section) return;

            function apply() {
                section.hidden = !box.checked;
                section.disabled = !box.checked;
                if (!box.checked) {
                    section.querySelectorAll("input, select, textarea").forEach(clearState);
                }
            }
            box.addEventListener("change", apply);
            apply();
        });
    }

    // ------------------------------------------------------------
    // Listas dependientes: <select data-depends-on="idDelPadre"> solo
    // muestra las opciones cuyo data-parent coincide con el valor del padre.
    // ------------------------------------------------------------
    function initDependentSelects() {
        document.querySelectorAll("select[data-depends-on]").forEach(function (child) {
            var parent = document.getElementById(child.getAttribute("data-depends-on"));
            if (!parent) return;

            var placeholder = child.options[0];
            var placeholderText = placeholder ? placeholder.textContent : "";

            function apply() {
                var visible = 0;
                Array.prototype.forEach.call(child.options, function (option) {
                    var owner = option.getAttribute("data-parent");
                    if (owner === null) return;
                    var show = parent.value !== "" && owner === parent.value;
                    option.hidden = !show;
                    option.disabled = !show;
                    if (show) visible += 1;
                    if (!show && option.selected) child.value = "";
                });
                child.disabled = visible === 0;
                if (child.disabled) clearState(child);
                if (placeholder) {
                    placeholder.textContent = visible === 0 && parent.value !== ""
                        ? "Esta categoría no tiene variantes"
                        : placeholderText;
                }
            }
            parent.addEventListener("change", apply);
            apply();
        });
    }

    // ------------------------------------------------------------
    // Búsqueda y filtros de tablas
    // <div class="toolbar" data-table-filter="idDeLaTabla">
    //   [data-filter-text]            caja de búsqueda
    //   [data-filter-col="category"]  filtra por el atributo data-category de cada fila
    //   [data-autofill]               llena la lista con los valores que haya en la tabla
    //   [data-filter-count]           muestra cuántas filas se ven
    // ------------------------------------------------------------
    function normalize(text) {
        return String(text).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
    }

    function initTableFilter(toolbar) {
        var table = document.getElementById(toolbar.getAttribute("data-table-filter"));
        if (!table || !table.tBodies.length) return;

        var rows = Array.prototype.slice.call(table.tBodies[0].rows);
        var search = toolbar.querySelector("[data-filter-text]");
        var selects = Array.prototype.slice.call(toolbar.querySelectorAll("[data-filter-col]"));
        var count = toolbar.querySelector("[data-filter-count]");
        var emptyNote = document.querySelector("[data-filter-empty='" + table.id + "']");
        var wrap = table.closest(".table-wrap");
        var texts = rows.map(function (row) { return normalize(row.textContent); });

        selects.forEach(function (select) {
            if (!select.hasAttribute("data-autofill")) return;
            var attribute = "data-" + select.getAttribute("data-filter-col");
            var seen = {};
            var values = [];
            rows.forEach(function (row) {
                var value = row.getAttribute(attribute) || "";
                if (value && !seen[value]) {
                    seen[value] = true;
                    values.push(value);
                }
            });
            values.sort(function (a, b) { return a.localeCompare(b, "es"); });
            values.forEach(function (value) {
                var option = document.createElement("option");
                option.value = value;
                option.textContent = value.charAt(0).toUpperCase() + value.slice(1);
                select.appendChild(option);
            });
        });

        function apply() {
            var query = search ? normalize(search.value.trim()) : "";
            var shown = 0;

            rows.forEach(function (row, i) {
                var visible = !query || texts[i].indexOf(query) !== -1;
                selects.forEach(function (select) {
                    if (!visible || !select.value) return;
                    var attribute = "data-" + select.getAttribute("data-filter-col");
                    if (row.getAttribute(attribute) !== select.value) visible = false;
                });
                row.hidden = !visible;
                if (visible) shown += 1;
            });

            if (count) {
                count.textContent = shown === rows.length
                    ? rows.length + (rows.length === 1 ? " registro" : " registros")
                    : shown + " de " + rows.length;
            }
            if (emptyNote) emptyNote.hidden = shown !== 0;
            if (wrap) wrap.hidden = shown === 0;
        }

        if (search) search.addEventListener("input", apply);
        selects.forEach(function (select) { select.addEventListener("change", apply); });
        apply();
    }

    // En celulares cada fila de una tabla se muestra como una tarjeta (ver app.css).
    // Aquí se copia el título de cada columna a sus celdas, para mostrarlo junto al dato.
    function initTableCards() {
        document.querySelectorAll("table.table").forEach(function (table) {
            var headers = Array.prototype.map.call(table.querySelectorAll("thead th"), function (th) {
                return th.textContent.trim();
            });
            if (!headers.length) return;

            table.querySelectorAll("tbody tr").forEach(function (row) {
                Array.prototype.forEach.call(row.children, function (cell, i) {
                    if (cell.colSpan === 1 && headers[i]) cell.setAttribute("data-label", headers[i]);
                });
            });
            table.classList.add("table-cards");
        });
    }

    document.addEventListener("DOMContentLoaded", function () {
        initTheme();
        initNav();
        initToggles();
        initDependentSelects();
        document.querySelectorAll("form.app-form").forEach(initForm);
        initTableCards();
        document.querySelectorAll("[data-table-filter]").forEach(initTableFilter);
    });
})();