/* ============================================================
   LOADER
============================================================ */
window.onload = function () {
    const loader = document.getElementById("loader");
    if (loader) loader.style.display = "none";
};

/* ============================================================
   AOS
============================================================ */
if (typeof AOS !== "undefined") {
    AOS.init({
        duration: 1000,
        once: true
    });
}

/* ============================================================
   TYPED.JS
============================================================ */
if (document.getElementById("typing") && typeof Typed !== "undefined") {
    new Typed("#typing", {
        strings: [
            "Python Developer",
            "Django Developer",
            "Backend Developer",
            "Web Developer",
            "BCA Graduate"
        ],
        typeSpeed: 80,
        backSpeed: 40,
        loop: true
    });
}

/* ============================================================
   SKILL PROGRESS BARS
============================================================ */
window.addEventListener("load", function () {
    document.querySelectorAll(".skill-progress").forEach(function (bar) {
        bar.style.width = bar.dataset.width + "%";
    });
});

/* ============================================================
   PROJECT SEARCH
============================================================ */
const search = document.getElementById("projectSearch");
if (search) {
    search.addEventListener("keyup", function () {
        const filter = this.value.toLowerCase();
        document.querySelectorAll(".project-card").forEach(card => {
            card.style.display = card.innerText.toLowerCase().includes(filter) ? "block" : "none";
        });
    });
}

/* ============================================================
   SCROLL PROGRESS BAR
============================================================ */
window.addEventListener("scroll", () => {
    const winScroll = document.documentElement.scrollTop;
    const height    = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled  = height > 0 ? (winScroll / height) * 100 : 0;
    const bar = document.getElementById("progressBar");
    if (bar) bar.style.width = scrolled + "%";
});

/* ============================================================
   BACK TO TOP
============================================================ */
const topBtn = document.getElementById("topBtn");
if (topBtn) {
    window.addEventListener("scroll", () => {
        topBtn.style.display = window.scrollY > 300 ? "block" : "none";
    });
    topBtn.onclick = () => window.scrollTo({ top: 0, behavior: "smooth" });
}

/* ============================================================
   ACTIVE NAV LINK  (desktop + mobile)
============================================================ */
const sections = document.querySelectorAll("section");
const allNavLinks = document.querySelectorAll(".nav-link, .mobile-nav-link");

window.addEventListener("scroll", () => {
    let current = "";
    sections.forEach(section => {
        if (window.scrollY >= section.offsetTop - 120) {
            current = section.getAttribute("id");
        }
    });
    allNavLinks.forEach(link => {
        link.classList.remove("active");
        if (link.getAttribute("href") === "#" + current ||
            link.getAttribute("href") === "/" + "#" + current ||
            link.getAttribute("href")?.endsWith("#" + current)) {
            link.classList.add("active");
        }
    });
});

/* ============================================================
   CURSOR GLOW  —  mouse + touch (rAF-driven, 60fps)
============================================================ */
(function () {
    const glow = document.querySelector(".cursor-glow");
    if (!glow) return;

    let targetX = -300, targetY = -300;   // start off-screen
    let currentX = -300, currentY = -300;
    let rafId = null;
    let isTouching = false;

    // Lerp factor: 1 = instant snap (good for touch), <1 = smooth lag (desktop feel)
    const LERP_MOUSE = 0.12;
    const LERP_TOUCH = 1;     // instant on touch — finger IS the cursor

    function lerp(a, b, t) { return a + (b - a) * t; }

    function render() {
        const factor = isTouching ? LERP_TOUCH : LERP_MOUSE;
        currentX = lerp(currentX, targetX, factor);
        currentY = lerp(currentY, targetY, factor);
        glow.style.left = currentX + "px";
        glow.style.top  = currentY + "px";

        // Keep looping only while there is visible movement
        const dx = targetX - currentX;
        const dy = targetY - currentY;
        if (Math.abs(dx) > 0.1 || Math.abs(dy) > 0.1 || isTouching) {
            rafId = requestAnimationFrame(render);
        } else {
            rafId = null;
        }
    }

    function startRaf() {
        if (!rafId) rafId = requestAnimationFrame(render);
    }

    // ── Mouse ──
    document.addEventListener("mousemove", function (e) {
        isTouching = false;
        targetX = e.clientX;
        targetY = e.clientY;
        glow.style.opacity = "1";
        startRaf();
    });

    // ── Touch ──
    function handleTouch(e) {
        if (!e.touches.length) return;
        const t = e.touches[0];
        targetX  = t.clientX;
        targetY  = t.clientY;
        isTouching = true;
        glow.style.opacity = "1";
        startRaf();
    }

    document.addEventListener("touchstart", handleTouch, { passive: true });
    document.addEventListener("touchmove",  handleTouch, { passive: true });

    document.addEventListener("touchend", function () {
        isTouching = false;
        // Fade out glow after finger lifts
        setTimeout(function () {
            glow.style.opacity = "0";
        }, 400);
    }, { passive: true });
})();

/* ============================================================
   HAMBURGER MENU
============================================================ */
const hamburgerBtn     = document.getElementById("hamburgerBtn");
const mobileNavOverlay = document.getElementById("mobileNavOverlay");
const mobileNavClose   = document.getElementById("mobileNavClose");
const mobileNavLinks   = document.querySelectorAll(".mobile-nav-link");

function openMobileNav() {
    if (!mobileNavOverlay || !hamburgerBtn) return;
    mobileNavOverlay.classList.add("is-open");
    hamburgerBtn.classList.add("is-open");
    hamburgerBtn.setAttribute("aria-expanded", "true");
}

function closeMobileNav() {
    if (!mobileNavOverlay || !hamburgerBtn) return;
    mobileNavOverlay.classList.remove("is-open");
    hamburgerBtn.classList.remove("is-open");
    hamburgerBtn.setAttribute("aria-expanded", "false");
}

if (hamburgerBtn) {
    hamburgerBtn.addEventListener("click", () => {
        if (mobileNavOverlay && mobileNavOverlay.classList.contains("is-open")) {
            closeMobileNav();
        } else {
            openMobileNav();
        }
    });
}
if (mobileNavClose) mobileNavClose.addEventListener("click", closeMobileNav);

// Close when a mobile link is clicked
mobileNavLinks.forEach(link => link.addEventListener("click", closeMobileNav));

// Close on Escape key
document.addEventListener("keydown", e => {
    if (e.key === "Escape") closeMobileNav();
});

// Close on outside click
document.addEventListener("click", e => {
    if (
        mobileNavOverlay &&
        mobileNavOverlay.classList.contains("is-open") &&
        !mobileNavOverlay.contains(e.target) &&
        e.target !== hamburgerBtn &&
        !hamburgerBtn.contains(e.target)
    ) {
        closeMobileNav();
    }
});

/* ============================================================
   PARTICLES.JS
============================================================ */
if (typeof particlesJS !== "undefined" && document.getElementById("particles-js")) {
    particlesJS("particles-js", {
        particles: {
            number: { value: 55, density: { enable: true, value_area: 900 } },
            color:  { value: "#4F46E5" },
            shape:  { type: "circle" },
            opacity: { value: 0.35, random: true },
            size:    { value: 3, random: true },
            line_linked: {
                enable: true,
                distance: 150,
                color: "#4F46E5",
                opacity: 0.25,
                width: 1
            },
            move: {
                enable: true,
                speed: 2,
                direction: "none",
                random: false,
                straight: false,
                out_mode: "out"
            }
        },
        interactivity: {
            detect_on: "canvas",
            events: {
                onhover: { enable: true,  mode: "repulse" },
                onclick: { enable: true,  mode: "push" },
                resize:  true
            }
        },
        retina_detect: true
    });
}

console.log("Main JS Loaded");
