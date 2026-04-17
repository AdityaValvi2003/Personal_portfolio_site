const THEME_STORAGE_KEY = "portfolio-theme";

const root = document.documentElement;
const themeToggle = document.querySelector("[data-theme-toggle]");
const navToggle = document.querySelector("[data-nav-toggle]");
const nav = document.querySelector("[data-nav]");
const loader = document.getElementById("page-loader");

const systemPrefersDark = window.matchMedia("(prefers-color-scheme: dark)");

function applyTheme(themePreference) {
    const resolvedTheme =
        themePreference === "system"
            ? systemPrefersDark.matches
                ? "dark"
                : "light"
            : themePreference;

    root.dataset.theme = resolvedTheme;
    root.dataset.themePreference = themePreference;

    if (themeToggle) {
        const nextTheme = resolvedTheme === "dark" ? "light" : "dark";
        themeToggle.setAttribute("aria-label", `Switch to ${nextTheme} mode`);
    }
}

function initializeTheme() {
    const savedTheme = localStorage.getItem(THEME_STORAGE_KEY) || "system";
    applyTheme(savedTheme);

    if (themeToggle) {
        themeToggle.addEventListener("click", () => {
            const currentTheme = root.dataset.theme === "dark" ? "dark" : "light";
            const nextTheme = currentTheme === "dark" ? "light" : "dark";
            localStorage.setItem(THEME_STORAGE_KEY, nextTheme);
            applyTheme(nextTheme);
        });
    }

    systemPrefersDark.addEventListener("change", () => {
        const savedTheme = localStorage.getItem(THEME_STORAGE_KEY) || "system";
        if (savedTheme === "system") {
            applyTheme("system");
        }
    });
}

function initializeNavigation() {
    if (!navToggle || !nav) {
        return;
    }

    navToggle.addEventListener("click", () => {
        const isOpen = nav.classList.toggle("is-open");
        navToggle.setAttribute("aria-expanded", String(isOpen));
    });

    nav.querySelectorAll("a").forEach((link) => {
        link.addEventListener("click", () => {
            nav.classList.remove("is-open");
            navToggle.setAttribute("aria-expanded", "false");
        });
    });
}

function initializeRevealAnimations() {
    const revealElements = document.querySelectorAll(".reveal");
    if (!("IntersectionObserver" in window)) {
        revealElements.forEach((element) => element.classList.add("is-visible"));
        return;
    }

    const observer = new IntersectionObserver(
        (entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        },
        { threshold: 0.14 }
    );

    revealElements.forEach((element) => observer.observe(element));
}

function initializeTypingEffect() {
    const typingElement = document.querySelector("[data-typing]");
    if (!typingElement) {
        return;
    }

    const roles = (typingElement.dataset.roles || "")
        .split(",")
        .map((role) => role.trim())
        .filter(Boolean);

    if (!roles.length) {
        return;
    }

    let roleIndex = 0;
    let characterIndex = 0;
    let isDeleting = false;

    function tick() {
        const currentRole = roles[roleIndex];
        const nextText = isDeleting
            ? currentRole.slice(0, characterIndex - 1)
            : currentRole.slice(0, characterIndex + 1);

        typingElement.textContent = nextText;
        characterIndex = nextText.length;

        let delay = isDeleting ? 55 : 95;

        if (!isDeleting && nextText === currentRole) {
            delay = 1300;
            isDeleting = true;
        } else if (isDeleting && nextText.length === 0) {
            isDeleting = false;
            roleIndex = (roleIndex + 1) % roles.length;
            delay = 280;
        }

        window.setTimeout(tick, delay);
    }

    tick();
}

function initializeProjectFilters() {
    const filterButtons = document.querySelectorAll("[data-filter]");
    const projectCards = document.querySelectorAll("[data-project-card]");

    if (!filterButtons.length || !projectCards.length) {
        return;
    }

    filterButtons.forEach((button) => {
        button.addEventListener("click", () => {
            const filter = button.dataset.filter;

            filterButtons.forEach((item) => item.classList.remove("is-active"));
            button.classList.add("is-active");

            projectCards.forEach((card) => {
                const cardTechnologies = (card.dataset.tech || "").trim().split(/\s+/).filter(Boolean);
                const shouldShow = filter === "all" || cardTechnologies.includes(filter);
                card.classList.toggle("is-hidden", !shouldShow);
            });
        });
    });
}

function initializeLoader() {
    if (!loader) {
        return;
    }

    window.addEventListener("load", () => {
        window.setTimeout(() => {
            loader.classList.add("is-hidden");
        }, 250);
    });
}

initializeTheme();
initializeNavigation();
initializeRevealAnimations();
initializeTypingEffect();
initializeProjectFilters();
initializeLoader();
