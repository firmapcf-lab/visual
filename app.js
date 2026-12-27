const sections = document.querySelectorAll("main section[id]");
const navLinks = document.querySelectorAll(".topbar nav a");

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;
    navLinks.forEach((link) => {
      link.style.color = link.getAttribute("href") === `#${entry.target.id}` ? "#ff5a36" : "";
    });
  });
}, { rootMargin: "-40% 0px -55%", threshold: 0 });

sections.forEach((section) => observer.observe(section));
