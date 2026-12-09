(function () {
    "use strict";

    // Mostrar / ocultar contraseña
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

    // Validación de formularios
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

    var rules = {
        nombre: function (v) {
            return v.trim().length < 3 ? "Ingresa tu nombre (mínimo 3 caracteres)." : "";
        },
        correo: function (v) {
            return !EMAIL_RE.test(v.trim()) ? "Ingresa un correo válido." : "";
        },
        rol: function (v) {
            return !v ? "Selecciona un rol." : "";
        },
        password: function (v, form) {
            if (form.id === "loginForm") return v ? "" : "Ingresa tu contraseña.";
            if (v.length < 8) return "Mínimo 8 caracteres.";
            if (!/[A-Za-z]/.test(v) || !/\d/.test(v)) return "Debe incluir letras y números.";
            return "";
        },
        confirm_password: function (v, form) {
            var pass = form.querySelector("#password");
            return pass && v !== pass.value ? "Las contraseñas no coinciden." : "";
        }
    };

    // Los mismos controles para los campos con nombre en inglés
    rules.name = rules.nombre;
    rules.email = rules.correo;
    rules.role = rules.rol;

    function validateField(input, form) {
        var rule = rules[input.name];
        return rule ? setState(input, rule(input.value, form)) : true;
    }

    function initForm(id) {
        var form = document.getElementById(id);
        if (!form) return;

        var fields = form.querySelectorAll("input[name], select[name]");

        fields.forEach(function (input) {
            input.addEventListener("blur", function () { validateField(input, form); });
            input.addEventListener("input", function () {
                var group = input.closest(".form-group");
                if (group && group.classList.contains("invalid")) validateField(input, form);
                if (input.name === "password") {
                    var confirm = form.querySelector("#confirm_password");
                    if (confirm && confirm.value) validateField(confirm, form);
                }
            });
        });

        form.addEventListener("submit", function (e) {
            var ok = true;
            fields.forEach(function (input) {
                if (!validateField(input, form)) ok = false;
            });
            if (!ok) {
                e.preventDefault();
                var first = form.querySelector(".invalid input, .invalid select");
                if (first) first.focus();
                return;
            }
            var btn = form.querySelector("button[type='submit']");
            if (btn) {
                btn.disabled = true;
                btn.textContent = "Procesando...";
            }
        });
    }

    document.addEventListener("DOMContentLoaded", function () {
        initForm("loginForm");
        initForm("createForm");
        initForm("recoverForm");
        initForm("resetForm");
    });
})();