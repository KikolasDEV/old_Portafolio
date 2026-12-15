// All navigation and the contact form remain available without JavaScript.
const theme = document.querySelector("#theme-choice");
if (theme) {
    theme.closest("label").hidden = false;
    theme.value = document.documentElement.dataset.theme || "system";
    theme.addEventListener("change", () => {
        if (theme.value === "system") delete document.documentElement.dataset.theme;
        else document.documentElement.dataset.theme = theme.value;
        try {
            if (theme.value === "system") localStorage.removeItem("kikolas-theme");
            else localStorage.setItem("kikolas-theme", theme.value);
        } catch { /* The preference still applies to this page. */ }
    });
}

const menu = document.querySelector(".menu-toggle");
const nav = document.querySelector("#site-navigation");
if (menu && nav) {
    const setOpen = (open) => {
        menu.setAttribute("aria-expanded", String(open));
        nav.classList.toggle("is-open", open);
    };
    menu.hidden = false;
    nav.classList.add("is-collapsible");
    menu.addEventListener("click", () => {
        const open = menu.getAttribute("aria-expanded") !== "true";
        setOpen(open);
        if (open) nav.querySelector("a").focus();
    });
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
            setOpen(false);
            menu.focus();
        }
    });
    nav.addEventListener("click", () => setOpen(false));
    document.addEventListener("click", (event) => {
        if (!event.target.closest(".site-header")) setOpen(false);
    });
}

document.querySelectorAll(".language-switcher a").forEach((link) => {
    link.addEventListener("click", () => { link.hash = location.hash; });
});

const copy = document.querySelector("[data-copy-email]");
if (copy && navigator.clipboard?.writeText) {
    const status = document.querySelector("[data-copy-status]");
    const english = document.documentElement.lang === "en";
    copy.hidden = false;
    copy.addEventListener("click", async () => {
        try {
            await navigator.clipboard.writeText(copy.dataset.copyEmail);
            status.textContent = english ? "Email address copied." : "Correo copiado.";
        } catch {
            status.textContent = english ? "Select the address above to copy it." : "Selecciona la dirección de arriba para copiarla.";
        }
    });
}
document.querySelector(".dossier-notice[tabindex]")?.focus();

const contact = document.querySelector(".dossier-form");
if (contact) {
    const submit = contact.querySelector('button[type="submit"]');
    const original = submit.textContent;
    contact.addEventListener("submit", (event) => {
        if (submit.disabled) {
            event.preventDefault();
            return;
        }
        submit.disabled = true;
        submit.textContent = document.documentElement.lang === "en" ? "Sending…" : "Enviando…";
        contact.setAttribute("aria-busy", "true");
    });
    window.addEventListener("pageshow", () => {
        if (submit.disabled) {
            submit.disabled = false;
            submit.textContent = original;
            contact.removeAttribute("aria-busy");
        }
    });
}
