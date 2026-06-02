from pathlib import Path

pages = {
    'index.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Penny & Dime</title>
    <meta
      name="description"
      content="Penny & Dime is a complete finance platform for budgeting, saving, spending, and financial literacy."
    />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#key-stats">
      <span>New finance insights available — explore essential metrics.</span>
      <span class="notice-arrow">→</span>
    </a>

    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home">
        <span class="brand-mark" aria-hidden="true">
          <span></span><span></span><span></span><span></span><span></span>
        </span>
        <span>penny & dime</span>
      </a>

      <nav class="desktop-nav" aria-label="Main navigation">
        <button class="nav-pill resources-toggle" type="button" aria-expanded="false">
          Resources
          <span class="chevron" aria-hidden="true">⌄</span>
        </button>
        <a class="nav-pill" href="about.html">About</a>
        <a class="nav-pill" href="contact.html">Contact</a>
      </nav>

      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false">
        <b aria-hidden="true">☰</b>
        <span></span>
        <span></span>
      </button>

      <div class="resources-menu" aria-hidden="true">
        <a href="budgeting-basics.html">Budgeting Basics</a>
        <a href="savings-goals.html">Savings Goals</a>
        <a href="expense-categories.html">Expense Categories</a>
        <a href="financial-tips.html">Financial Tips</a>
        <a href="resources.html">Resources</a>
        <a href="faq.html">FAQ</a>
      </div>
    </header>

    <main>
      <section class="hero">
        <div class="hero-copy">
          <h1>Financial confidence begins with a clear plan.</h1>
          <p>Penny & Dime combines budgeting guidance, savings strategy, and spending clarity in one calm, modern experience.</p>
          <a class="primary-button" href="budgeting-basics.html">
            <span class="agent-icon" aria-hidden="true">
              <span></span><span></span><span></span><span></span><span></span>
            </span>
            Explore budgeting
          </a>
        </div>
        <canvas id="ribbonCanvas" aria-hidden="true"></canvas>
        <div class="logo-row" aria-label="Partner logos">
          <span>nestegg</span>
          <span>pocketwise</span>
          <span>ACME</span>
          <span>ledger</span>
          <span>centspring</span>
        </div>
      </section>

      <section class="section-intro" id="key-stats">
        <h2>Key statistics from our financial planning community</h2>
        <p>Track the numbers that matter most: budgeting clarity, savings momentum, and spending balance.</p>
      </section>

      <section class="stats-band">
        <div class="stat-card">
          <strong>81%</strong>
          <span>of users report clearer monthly budgets after one week.</span>
        </div>
        <div class="stat-card">
          <strong>74%</strong>
          <span>build better savings habits with our timelines and milestone tools.</span>
        </div>
        <div class="stat-card">
          <strong>9/10</strong>
          <span>say our category framework improved their monthly expense reviews.</span>
        </div>
      </section>

      <section class="feature-grid">
        <article>
          <p class="eyebrow">Planning tools</p>
          <h3>Budget frameworks that fit real lives</h3>
          <p>Build plans around income, expenses, and savings without being overwhelmed by detail.</p>
        </article>
        <article>
          <p class="eyebrow">Goal clarity</p>
          <h3>Turn savings into achievable milestones</h3>
          <p>Use timelines and progress examples to keep each target visible and motivating.</p>
        </article>
        <article>
          <p class="eyebrow">Spending insight</p>
          <h3>Understand your expenses with better categories</h3>
          <p>Group spending so your monthly review feels useful instead of confusing.</p>
        </article>
      </section>

      <section class="value-band">
        <h2>Designed to help you act, not just learn.</h2>
        <p>We combine practical guidance with calming structure so financial decisions feel simpler.</p>
        <div class="value-grid">
          <div><strong>Clear</strong><span>Information is organized for quick review.</span></div>
          <div><strong>Practical</strong><span>Every section supports a real planning step.</span></div>
          <div><strong>Consistent</strong><span>The same system works across budgets, goals, and spending.</span></div>
        </div>
      </section>

      <section class="final-cta">
        <div class="hand hand-left" aria-hidden="true"></div>
        <div>
          <h2>Start building finance habits that last.</h2>
          <a class="primary-button" href="savings-goals.html">Choose your next step</a>
        </div>
        <div class="hand hand-right" aria-hidden="true"></div>
      </section>
    </main>

    <footer class="footer">
      <div class="footer-column footer-brand">
        <span>penny & dime</span>
        <p>Financial literacy resources for goal-driven saving and spending.</p>
      </div>
      <div class="footer-column">
        <strong>Quick links</strong>
        <a href="index.html">Home</a>
        <a href="about.html">About</a>
        <a href="budgeting-basics.html">Budgeting Basics</a>
        <a href="savings-goals.html">Savings Goals</a>
      </div>
      <div class="footer-column">
        <strong>Connect</strong>
        <a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        <a href="mailto:hello@pennyanddime.com">Email</a>
      </div>
      <div class="footer-column">
        <strong>Follow</strong>
        <a href="#">Twitter</a>
        <a href="#">Instagram</a>
        <a href="#">LinkedIn</a>
      </div>
      <div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div>
    </footer>

    <script src="./script.js"></script>
  </body>
</html>
''',
    'about.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>About · Penny & Dime</title>
    <meta
      name="description"
      content="Learn Penny & Dime's mission, story, team, and values behind the finance platform."
    />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap"
      rel="stylesheet"
    />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#mission">
      <span>Discover the principles behind Penny & Dime.</span>
      <span class="notice-arrow">→</span>
    </a>

    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home">
        <span class="brand-mark" aria-hidden="true">
          <span></span><span></span><span></span><span></span><span></span>
        </span>
        <span>penny & dime</span>
      </a>

      <nav class="desktop-nav" aria-label="Main navigation">
        <button class="nav-pill resources-toggle" type="button" aria-expanded="false">
          Resources
          <span class="chevron" aria-hidden="true">⌄</span>
        </button>
        <a class="nav-pill" href="about.html">About</a>
        <a class="nav-pill" href="contact.html">Contact</a>
      </nav>

      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false">
        <b aria-hidden="true">☰</b>
        <span></span>
        <span></span>
      </button>

      <div class="resources-menu" aria-hidden="true">
        <a href="budgeting-basics.html">Budgeting Basics</a>
        <a href="savings-goals.html">Savings Goals</a>
        <a href="expense-categories.html">Expense Categories</a>
        <a href="financial-tips.html">Financial Tips</a>
        <a href="resources.html">Resources</a>
        <a href="faq.html">FAQ</a>
      </div>
    </header>

    <main>
      <section class="hero">
        <div class="hero-copy">
          <h1>Built to help people take control of their money.</h1>
          <p>Penny & Dime is a finance platform designed around clarity, fairness, and practical progress.</p>
          <a class="primary-button" href="resources.html">
            <span class="agent-icon" aria-hidden="true">
              <span></span><span></span><span></span><span></span><span></span>
            </span>
            View resources
          </a>
        </div>
        <canvas id="ribbonCanvas" aria-hidden="true"></canvas>
        <div class="logo-row" aria-label="Partner logos">
          <span>hive</span>
          <span>atlas</span>
          <span>nova</span>
          <span>spark</span>
          <span>pivot</span>
        </div>
      </section>

      <section class="mission" id="mission">
        <div class="section-intro">
          <h2>Our mission</h2>
          <p>We help people make better financial decisions with approachable guidance, realistic examples, and a calm, modern interface.</p>
        </div>
      </section>

      <section class="story">
        <div>
          <h3>Why we started Penny & Dime</h3>
          <p>Every month, millions of people struggle to turn intentions into plans. We built this platform to bridge the gap between financial literacy and everyday habit.</p>
        </div>
        <div>
          <h3>How it works</h3>
          <p>We combine budgeting frameworks, savings timelines, and spending clarity so users can make decisions without feeling overwhelmed.</p>
        </div>
      </section>

      <section class="team-grid">
        <article>
          <strong>Amira Soto</strong>
          <span>Founder & product lead</span>
          <p>Amira blends design and finance to create tools that feel clear instead of confusing.</p>
        </article>
        <article>
          <strong>Jordan Lee</strong>
          <span>Content strategist</span>
          <p>Jordan translates financial concepts into practical habits that users can adopt quickly.</p>
        </article>
        <article>
          <strong>Riya Patel</strong>
          <span>Operations lead</span>
          <p>Riya keeps every guide aligned with real customer needs and everyday goals.</p>
        </article>
      </section>

      <section class="vision-values">
        <div>
          <h3>Our vision</h3>
          <p>Financial confidence should be accessible for everyone, not just experts.</p>
        </div>
        <div>
          <h3>What we value</h3>
          <p>Practicality, empathy, transparency, and a design that helps people move forward without anxiety.</p>
        </div>
      </section>

      <section class="value-grid">
        <div><strong>Accessible</strong><span>Information is easy to use and understand.</span></div>
        <div><strong>Supportive</strong><span>Guidance is helpful without being overwhelming.</span></div>
        <div><strong>Reliable</strong><span>Tools are grounded in realistic planning habits.</span></div>
      </section>
    </main>

    <footer class="footer">
      <div class="footer-column footer-brand">
        <span>penny & dime</span>
        <p>Financial literacy resources for goal-driven saving and spending.</p>
      </div>
      <div class="footer-column">
        <strong>Quick links</strong>
        <a href="index.html">Home</a>
        <a href="about.html">About</a>
        <a href="budgeting-basics.html">Budgeting Basics</a>
        <a href="savings-goals.html">Savings Goals</a>
      </div>
      <div class="footer-column">
        <strong>Connect</strong>
        <a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a>
        <a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        <a href="mailto:hello@pennyanddime.com">Email</a>
      </div>
      <div class="footer-column">
        <strong>Follow</strong>
        <a href="#">Twitter</a>
        <a href="#">Instagram</a>
        <a href="#">LinkedIn</a>
      </div>
      <div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div>
    </footer>

    <script src="./script.js"></script>
  </body>
</html>
'''}

for filename, html in pages.items():
    Path(filename).write_text(html, encoding='utf-8')

print('Temp script created and initial pages written.')
