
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
  // recreate lines for the new size
  initGraphLines();
}

function initGraphLines() {
  if (!canvas) return;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  const count = 5; // 4-6 layered lines
  const palette = [
    ['#08365f', '#0b4f83'], // deep blue
    ['#b78f3b', '#d6a94b'], // muted gold
    ['#8aa994', '#9fc6a8'], // sage green
    ['#6f8fa0', '#90a9bb'], // gray-blue
    ['#0b4f83', '#8aa994']  // accent blend
  ];

  graphLines = [];
  for (let i = 0; i < count; i++) {
    const fBase = 0.003 + i * 0.0012; // base spatial frequency
    const amplitude = height * (0.06 + i * 0.03); // varying amplitude
    const speed = 0.0006 + i * 0.00035; // different speeds for parallax
    const lineWidth = 1.4 + i * 0.6;
    const alpha = 0.18 + (i * 0.12);
    const color = palette[i % palette.length];
    const phase = Math.random() * Math.PI * 2;
    const slope = (i - count / 2) * 0.02; // gentle long-term slope

    graphLines.push({ fBase, amplitude, speed, lineWidth, alpha, color, phase, slope });
  }
}

function drawGraphWaves(time = 0) {
  if (!canvas || !context) return;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  context.clearRect(0, 0, width, height);

  const centerY = height * 0.53;
  const t = time * 0.001; // seconds

  // subtle backdrop fade to keep contrast low
  context.save();
  context.globalCompositeOperation = 'source-over';

  for (let i = 0; i < graphLines.length; i++) {
    const line = graphLines[i];
    context.beginPath();

    const step = Math.max(6, Math.floor(width / 220));
    let lastX = 0;
    let lastY = 0;
    for (let x = 0; x <= width; x += step) {
      const xNorm = x / width;
      const wave1 = Math.sin(x * line.fBase + line.phase + t * line.speed) * line.amplitude;
      const wave2 = Math.sin(x * (line.fBase * 1.6) - line.phase * 0.7 + t * line.speed * 0.6) * (line.amplitude * 0.38);
      // gentle long-term slope to suggest growth
      const slopeOffset = (xNorm - 0.5) * height * line.slope;
      const y = centerY + wave1 + wave2 - slopeOffset;

      if (x === 0) {
        context.moveTo(x, y);
        lastX = x;
        lastY = y;
      } else {
        const midX = (x + lastX) / 2;
        const midY = (y + lastY) / 2;
        context.quadraticCurveTo(lastX, lastY, midX, midY);
        lastX = x;
        lastY = y;
      }
    }

    // finalize path style
    const grad = context.createLinearGradient(0, 0, width, 0);
    grad.addColorStop(0, line.color[0]);
    grad.addColorStop(1, line.color[1]);

    context.strokeStyle = grad;
    context.lineWidth = line.lineWidth;
    context.globalAlpha = line.alpha;
    context.lineJoin = 'round';
    context.lineCap = 'round';
    context.stroke();
    context.closePath();
  }

  context.restore();
  graphAnimationId = requestAnimationFrame(drawGraphWaves);
}

resizeCanvas();
drawGraphWaves();
window.addEventListener('resize', resizeCanvas);
window.addEventListener('beforeunload', () => cancelAnimationFrame(graphAnimationId));
