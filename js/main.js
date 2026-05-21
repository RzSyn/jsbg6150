/* ===================== MAIN.JS ===================== */
/* ครูวรายุภัสร์ ปานอำพันธ์ (Kru Pu) — Website Interactions */

'use strict';

// ======================== NAVBAR SCROLL ========================
const navbar = document.getElementById('navbar');

window.addEventListener('scroll', () => {
  if (window.scrollY > 60) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
}, { passive: true });

// ======================== HAMBURGER MENU ========================
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');
let menuOpen = false;

function toggleMenu() {
  menuOpen = !menuOpen;
  mobileMenu.classList.toggle('open', menuOpen);
  mobileMenu.setAttribute('aria-hidden', !menuOpen);
  hamburger.setAttribute('aria-expanded', menuOpen);

  // Animate hamburger lines
  const spans = hamburger.querySelectorAll('span');
  if (menuOpen) {
    spans[0].style.transform = 'translateY(7px) rotate(45deg)';
    spans[1].style.opacity = '0';
    spans[2].style.transform = 'translateY(-7px) rotate(-45deg)';
    document.body.style.overflow = 'hidden';
  } else {
    spans[0].style.transform = '';
    spans[1].style.opacity = '';
    spans[2].style.transform = '';
    document.body.style.overflow = '';
  }
}

hamburger.addEventListener('click', toggleMenu);

// Close mobile menu on link click
document.querySelectorAll('.mobile-close-trigger').forEach(link => {
  link.addEventListener('click', () => {
    if (menuOpen) toggleMenu();
  });
});

// Close mobile menu on overlay click (outside links)
mobileMenu.addEventListener('click', (e) => {
  if (e.target === mobileMenu) {
    if (menuOpen) toggleMenu();
  }
});

// Close on Escape
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && menuOpen) toggleMenu();
});

// ======================== SMOOTH SCROLL ========================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    const targetId = this.getAttribute('href');
    if (targetId === '#') return;

    const target = document.querySelector(targetId);
    if (target) {
      e.preventDefault();
      const navbarHeight = navbar.offsetHeight;
      const targetPosition = target.getBoundingClientRect().top + window.scrollY - navbarHeight - 16;

      window.scrollTo({
        top: targetPosition,
        behavior: 'smooth'
      });
    }
  });
});


// ======================== SCROLL REVEAL ========================
const revealElements = document.querySelectorAll('.reveal');

const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
      revealObserver.unobserve(entry.target);
    }
  });
}, {
  threshold: 0.12,
  rootMargin: '0px 0px -40px 0px'
});

revealElements.forEach(el => revealObserver.observe(el));

// ======================== ACTIVE NAV LINK ========================
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-link[href^="#"]');

const sectionObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const id = entry.target.getAttribute('id');
      navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + id) {
          link.classList.add('active');
        }
      });
    }
  });
}, {
  threshold: 0.4
});

sections.forEach(section => sectionObserver.observe(section));

// ======================== HERO PARALLAX ========================
const heroContent = document.querySelector('.hero-content');

window.addEventListener('scroll', () => {
  const scrolled = window.scrollY;
  if (scrolled < window.innerHeight && heroContent) {
    heroContent.style.transform = `translateY(${scrolled * 0.25}px)`;
    heroContent.style.opacity = 1 - (scrolled / window.innerHeight) * 1.5;
  }
}, { passive: true });

// ======================== STEM PILL HOVER EFFECT ========================
document.querySelectorAll('.stem-pill').forEach(pill => {
  pill.addEventListener('mouseenter', function() {
    this.style.transform = 'translateY(-4px) scale(1.05)';
  });
  pill.addEventListener('mouseleave', function() {
    this.style.transform = '';
  });
});

// ======================== CARD HOVER TILT ========================
document.querySelectorAll('.course-card').forEach(card => {
  card.addEventListener('mousemove', function(e) {
    const rect = this.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    const centerX = rect.width / 2;
    const centerY = rect.height / 2;
    const rotateX = ((y - centerY) / centerY) * -4;
    const rotateY = ((x - centerX) / centerX) * 4;
    this.style.transform = `translateY(-6px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
  });

  card.addEventListener('mouseleave', function() {
    this.style.transform = '';
  });
});

// ======================== WEEK CARD STAGGER ========================
const weekCards = document.querySelectorAll('.week-card');
const weekObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry, i) => {
    if (entry.isIntersecting) {
      setTimeout(() => {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
      }, i * 80);
      weekObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

weekCards.forEach(card => {
  card.style.opacity = '0';
  card.style.transform = 'translateY(24px)';
  card.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  weekObserver.observe(card);
});

// ======================== ACHIEVEMENT ITEMS STAGGER ========================
const achievements = document.querySelectorAll('.achievement-item');
const achieveObserver = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      const items = entry.target.querySelectorAll('.achievement-item');
      items.forEach((item, i) => {
        setTimeout(() => {
          item.style.opacity = '1';
          item.style.transform = 'translateX(0)';
        }, i * 60);
      });
      achieveObserver.unobserve(entry.target);
    }
  });
}, { threshold: 0.2 });

const achievementContainer = document.querySelector('.teacher-achievements');
if (achievementContainer) {
  achievements.forEach(item => {
    item.style.opacity = '0';
    item.style.transform = 'translateX(-16px)';
    item.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
  });
  achieveObserver.observe(achievementContainer);
}

// ======================== FOOTER YEAR ========================
// (no dynamic year needed — content is historical)

// ======================== LOG ========================
console.log('%c ครูวรายุภัสร์ ปานอำพันธ์ (Kru Pu) — Reboot 🚀 ', 'background:#7c3aed;color:white;padding:8px 16px;border-radius:8px;font-size:14px;font-weight:bold;');
console.log('%c โรงเรียนยอแซฟอุปถัมภ์ สามพราน — STEM Education Website ', 'color:#a78bfa;font-size:12px;');

// ======================== COURSE DETAIL TOGGLE ========================
function toggleDetail(detailId) {
  const detail = document.getElementById(detailId);
  if (!detail) return;
  const arrow = detail.parentElement.querySelector('.card-arrow');
  
  detail.classList.toggle('open');
  if (arrow) {
    arrow.classList.toggle('open');
  }
}
