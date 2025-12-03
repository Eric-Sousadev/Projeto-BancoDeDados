(function () {
    const toggle = document.getElementById("theme-toggle");
    const html = document.documentElement;

    // Carrega tema salvo
    const savedTheme = localStorage.getItem("ds_theme") || "light";
    html.setAttribute("data-theme", savedTheme);

    toggle.addEventListener("click", () => {
        const current = html.getAttribute("data-theme");
        const next = current === "dark" ? "light" : "dark";

        html.setAttribute("data-theme", next);
        localStorage.setItem("ds_theme", next);
    });
})();
