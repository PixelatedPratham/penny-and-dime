
const cursor = document.querySelector('.cursor-dot');
const interactive = document.querySelectorAll('a, button, summary');

window.addEventListener('pointermove', (event) => {
  if (!cursor) return;
  cursor.style.left = `${event.clientX}px`;
  cursor.style.top = `${event.clientY}px`;
});

interactive.forEach((element) => {
  element.addEventListener('pointerenter', () => cursor?.classList.add('is-active'));
  element.addEventListener('pointerleave', () => cursor?.classList.remove('is-active'));
});

const resourcesToggle = document.querySelector('.resources-toggle');
const resourcesMenu = document.querySelector('.resources-menu');
const mobileMenu = document.querySelector('.mobile-menu');

function updateResourcesMenuPlacement() {
  if (!resourcesToggle || !resourcesMenu) return;
  const header = document.querySelector('.site-header');
  if (!header) return;

  const isMobile = window.matchMedia('(max-width: 900px)').matches;
  if (isMobile) {
    resourcesMenu.style.left = '';
    resourcesMenu.style.right = '16px';
    resourcesMenu.style.top = '68px';
    resourcesMenu.style.width = 'min(320px, calc(100vw - 32px))';
    return;
  }

  const triggerRect = resourcesToggle.getBoundingClientRect();
  const headerRect = header.getBoundingClientRect();
  const menuWidth = resourcesMenu.offsetWidth;
  let left = Math.max(16, triggerRect.left - headerRect.left);
  const rightLimit = headerRect.width - 16;
  if (left + menuWidth > rightLimit) {
    left = Math.max(16, rightLimit - menuWidth);
  }

  resourcesMenu.style.left = `${left}px`;
  resourcesMenu.style.top = `${triggerRect.bottom - headerRect.top + 8}px`;
  resourcesMenu.style.right = 'auto';
  resourcesMenu.style.width = 'auto';
}

function closeResourcesMenu() {
  if (!resourcesToggle || !resourcesMenu || !mobileMenu) return;
  resourcesToggle.classList.remove('is-open');
  resourcesMenu.classList.remove('is-open');
  mobileMenu.classList.remove('is-open');
  resourcesToggle.setAttribute('aria-expanded', 'false');
  mobileMenu.setAttribute('aria-expanded', 'false');
  resourcesMenu.setAttribute('aria-hidden', 'true');
}

resourcesToggle?.addEventListener('click', (event) => {
  event.stopPropagation();
  const open = resourcesToggle.classList.toggle('is-open');
  resourcesMenu?.classList.toggle('is-open', open);
  resourcesToggle.setAttribute('aria-expanded', String(open));
  resourcesMenu?.setAttribute('aria-hidden', String(!open));
  mobileMenu?.classList.remove('is-open');
  mobileMenu?.setAttribute('aria-expanded', 'false');
  if (open) updateResourcesMenuPlacement();
});

mobileMenu?.addEventListener('click', (event) => {
  event.stopPropagation();
  const open = resourcesMenu?.classList.toggle('is-open');
  if (open === undefined) return;
  mobileMenu.classList.toggle('is-open', open);
  mobileMenu.setAttribute('aria-expanded', String(open));
  resourcesToggle?.classList.toggle('is-open', open);
  resourcesToggle?.setAttribute('aria-expanded', String(open));
  resourcesMenu?.setAttribute('aria-hidden', String(!open));
  if (open) updateResourcesMenuPlacement();
});

window.addEventListener('resize', () => {
  if (resourcesMenu?.classList.contains('is-open')) {
    updateResourcesMenuPlacement();
  }
});

document.addEventListener('click', (event) => {
  if (!resourcesToggle || !resourcesMenu || !mobileMenu) return;
  if (resourcesToggle.contains(event.target) || resourcesMenu.contains(event.target) || mobileMenu.contains(event.target)) {
    return;
  }
  closeResourcesMenu();
});

const faqSearch = document.querySelector('#faqSearch');
const faqDetails = document.querySelectorAll('.faq-list details');

if (faqSearch) {
  faqSearch.addEventListener('input', (event) => {
    const query = event.target.value.toLowerCase();
    faqDetails.forEach((detail) => {
      const text = detail.textContent.toLowerCase();
      detail.style.display = text.includes(query) ? 'grid' : 'none';
    });
  });
}

const navLinks = document.querySelectorAll('.desktop-nav a.nav-pill');
const currentPage = window.location.pathname.split('/').pop() || 'index.html';
navLinks.forEach((link) => {
  const href = link.getAttribute('href');
  if (href === currentPage || (currentPage === '' && href === 'index.html')) {
    link.classList.add('active');
  }
});

const themeToggle = document.querySelector('.theme-toggle');
const THEME_KEY = 'pennyAndDimeTheme';

function applyTheme(theme) {
  document.body.dataset.theme = theme;
  if (themeToggle) {
    themeToggle.classList.toggle('is-active', theme === 'dark');
    themeToggle.setAttribute('aria-pressed', String(theme === 'dark'));
    themeToggle.textContent = theme === 'dark' ? '◑' : '◐';
  }
}

function initTheme() {
  const saved = window.localStorage.getItem(THEME_KEY);
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const theme = saved || (prefersDark ? 'dark' : 'light');
  applyTheme(theme);
}

themeToggle?.addEventListener('click', () => {
  const nextTheme = document.body.dataset.theme === 'dark' ? 'light' : 'dark';
  applyTheme(nextTheme);
  window.localStorage.setItem(THEME_KEY, nextTheme);
});

initTheme();

const revealObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) entry.target.classList.add('is-visible');
    });
  },
  { threshold: 0.15 }
);

document.querySelectorAll('section, .section-intro, .feature-grid, .stats-band, .faq-list, .contact-panel, .project-info, .download-center, .timeline').forEach((element) => {
  element.classList.add('reveal');
  revealObserver.observe(element);
});

const canvas = document.querySelector('#ribbonCanvas');
const context = canvas?.getContext('2d');
let graphAnimationId = 0;
let graphLines = [];

function resizeCanvas() {
  if (!canvas || !context) return;
  const ratio = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = Math.round(rect.width * ratio);
  canvas.height = Math.round(rect.height * ratio);
  context.setTransform(ratio, 0, 0, ratio, 0, 0);
  initGraphLines();
}

function initGraphLines() {
  if (!canvas) return;
  const height = canvas.clientHeight;
  const palette = [
    ['#3A5A40', '#1C2024'],
    ['#E28743', '#E28743'],
    ['#87B393', '#3A5A40'],
    ['#1C2024', '#3A5A40'],
    ['#E1E0DD', '#E1E0DD']
  ];

  graphLines = [];
  for (let i = 0; i < 5; i += 1) {
    const fBase = 0.001 + i * 0.0005;
    const amplitude = height * (0.1 + i * 0.05);
    const speed = 0.0003 + i * 0.0002;
    const lineWidth = i === 1 ? 2 : 1 + i * 0.5;
    const alpha = 0.3 + i * 0.15;
    const phase = Math.random() * Math.PI * 2;
    const slope = (i - 2) * 0.05;
    const color = palette[i % palette.length];

    graphLines.push({ fBase, amplitude, speed, lineWidth, alpha, phase, slope, color });
  }
}

function drawGraphWaves(time = 0) {
  if (!canvas || !context) return;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  context.clearRect(0, 0, width, height);

  const centerY = height * 0.5;
  const t = time * 0.001;

  context.save();
  context.globalCompositeOperation = 'source-over';

  graphLines.forEach((line) => {
    context.beginPath();
    const step = Math.max(40, Math.floor(width / 15));
    
    for (let x = 0; x <= width + step; x += step) {
      const xNorm = x / width;
      const wave1 = Math.sin(x * line.fBase + line.phase + t * line.speed) * line.amplitude;
      const wave2 = Math.cos(x * (line.fBase * 1.3) - line.phase * 0.5 + t * line.speed * 0.8) * (line.amplitude * 0.5);
      const slopeOffset = (xNorm - 0.5) * height * line.slope;
      const y = centerY + wave1 + wave2 - slopeOffset;

      if (x === 0) {
        context.moveTo(x, y);
      } else {
        context.lineTo(x, y);
      }
    }

    const gradient = context.createLinearGradient(0, 0, width, 0);
    gradient.addColorStop(0, line.color[0]);
    gradient.addColorStop(1, line.color[1]);

    context.strokeStyle = gradient;
    context.lineWidth = line.lineWidth;
    context.globalAlpha = line.alpha;
    context.lineJoin = 'miter';
    context.lineCap = 'butt';
    context.stroke();
    context.closePath();
  });

  context.restore();
  graphAnimationId = requestAnimationFrame(drawGraphWaves);
}

resizeCanvas();
drawGraphWaves();
window.addEventListener('resize', resizeCanvas);
window.addEventListener('beforeunload', () => cancelAnimationFrame(graphAnimationId));
