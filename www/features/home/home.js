/* License ID: DEVOMATE-SRC-20260225-JG4H5XNMRZ | alikacemyoucef9@gmail.com | 2026-02-25 22:16:47 */
/* Navbar */
const menuBtn = document.getElementById("menuBtn");
const mobileMenu = document.getElementById("mobileMenu");
const navbar = document.getElementById("navbar");

if (menuBtn && mobileMenu) {
  menuBtn.addEventListener("click", () => {
    mobileMenu.classList.toggle("hidden");
  });
  // Close the mobile menu after tapping any link inside it
  mobileMenu.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => mobileMenu.classList.add("hidden"));
  });
}

if (navbar) {
  const onScroll = () => navbar.classList.toggle("scrolled", window.scrollY > 20);
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}

/* Hero Background Slider */
const images = ["/shared/images/k.jpeg", "/shared/images/kk.jpeg"];

let bgIndex = 0;
const heroBg = document.getElementById("heroBg");

if (heroBg) {
  setInterval(() => {
    heroBg.style.opacity = "0";
    setTimeout(() => {
      bgIndex = (bgIndex + 1) % images.length;
      heroBg.src = images[bgIndex];
      heroBg.style.opacity = "1";
    }, 600);
  }, 5000);
}

/* Tabs */
const tabs = document.querySelectorAll(".tab-btn");
const indicator = document.getElementById("tabIndicator");
const locationInput = document.getElementById("locationInput");

function moveIndicator(tab) {
  if (!indicator || !tab) return;
  indicator.style.width = tab.offsetWidth + "px";
  indicator.style.left = tab.offsetLeft + "px";
}

if (tabs.length) moveIndicator(tabs[0]);

tabs.forEach((tab) => {
  tab.addEventListener("click", () => {
    tabs.forEach((t) => t.classList.remove("text-primary"));
    tabs.forEach((t) => t.classList.add("text-muted"));

    tab.classList.add("text-primary");
    tab.classList.remove("text-muted");

    moveIndicator(tab);

    if (locationInput)
      locationInput.placeholder =
        tab.dataset.type === "buy"
          ? "Enter location to buy"
          : tab.dataset.type === "rent"
            ? "Enter location to rent"
            : "Enter investment location";
  });
});

/* Hero Load Animation */
document.addEventListener("DOMContentLoaded", () => {
  const heroText = document.getElementById("heroText");
  const heroCard = document.getElementById("heroCard");
  if (!heroText || !heroCard) return;

  heroText.getBoundingClientRect();
  heroCard.getBoundingClientRect();

  setTimeout(() => heroText.classList.add("animate-hero-text"), 150);
  setTimeout(() => heroCard.classList.add("animate-hero-card"), 350);
});

document.addEventListener("DOMContentLoaded", () => {
  const scroller = document.getElementById("propertyScroller");
  const prevBtn = document.getElementById("scrollPrev");
  const nextBtn = document.getElementById("scrollNext");

  if (!scroller || !prevBtn || !nextBtn) return;

  function getScrollAmount() {
    const card = scroller.querySelector(".feature-card");
    const gap = 24; // gap-6
    return card ? card.offsetWidth + gap : 0;
  }

  nextBtn.addEventListener("click", () => {
    const amount = getScrollAmount();
    const maxScroll = scroller.scrollWidth - scroller.clientWidth;

    scroller.scrollTo({
      left: Math.min(scroller.scrollLeft + amount, maxScroll),
      behavior: "smooth",
    });
  });

  prevBtn.addEventListener("click", () => {
    const amount = getScrollAmount();

    scroller.scrollTo({
      left: Math.max(scroller.scrollLeft - amount, 0),
      behavior: "smooth",
    });
  });
});

/* Generic reveal-on-scroll for .reveal elements */
document.addEventListener("DOMContentLoaded", () => {
  const items = document.querySelectorAll(".reveal");
  if (!items.length) return;
  if (!("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("in")); // fallback: show all
    return;
  }
  const io = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          obs.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15, rootMargin: "0px 0px -40px 0px" },
  );
  items.forEach((el) => io.observe(el));
});

/* Brand Story Scroll Animation */
document.addEventListener("DOMContentLoaded", () => {
  const storyLines = document.querySelectorAll(".story-line");

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("active");
        }
      });
    },
    {
      threshold: 0.4,
    },
  );

  storyLines.forEach((line) => observer.observe(line));
});

/* Testimonials Slider */
document.addEventListener("DOMContentLoaded", () => {
  const track = document.getElementById("testimonialTrack");
  const prev = document.getElementById("testimonialPrev");
  const next = document.getElementById("testimonialNext");
  const cards = document.querySelectorAll(".testimonial-card");
  if (!track || !cards.length) return;

  let index = 0;

  function updateSlider() {
    const cardWidth = cards[0].offsetWidth + 40; // gap-10
    track.style.transform = `translateX(-${index * cardWidth}px)`;

    cards.forEach((card) => card.classList.remove("active"));
    cards[index]?.classList.add("active");
  }

  if (next)
    next.addEventListener("click", () => {
      if (index < cards.length - 1) {
        index++;
        updateSlider();
      }
    });

  if (prev)
    prev.addEventListener("click", () => {
      if (index > 0) {
        index--;
        updateSlider();
      }
    });

  updateSlider();
});
