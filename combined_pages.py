from pathlib import Path

pages = {
    'index.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Penny & Dime</title>
    <meta name="description" content="Penny & Dime is a complete finance platform for budgeting, saving, spending, and financial literacy." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#key-stats">
      <span>Essential insights for your financial plan.</span>
      <span class="notice-arrow">→</span>
    </a>

    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home">
        <span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>
        <span>penny & dime</span>
      </a>
      <nav class="desktop-nav" aria-label="Main navigation">
        <button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button>
        <a class="nav-pill" href="about.html">About</a>
        <a class="nav-pill" href="contact.html">Contact</a>
      </nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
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
          <a class="primary-button" href="budgeting-basics.html"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>Explore budgeting</a>
        </div>
        <canvas id="ribbonCanvas" aria-hidden="true"></canvas>
        <div class="logo-row" aria-label="Partner logos"><span>nestegg</span><span>pocketwise</span><span>ACME</span><span>ledger</span><span>centspring</span></div>
      </section>

      <section class="section-intro" id="key-stats">
        <h2>Key metrics from our planning framework</h2>
        <p>See how budgeting, savings, and spending clarity help people make better choices each month.</p>
      </section>

      <section class="stats-band">
        <div class="stat-card"><strong>81%</strong><span>of users gain budget clarity in the first week.</span></div>
        <div class="stat-card"><strong>74%</strong><span>complete their first savings milestone within three months.</span></div>
        <div class="stat-card"><strong>93%</strong><span>say expense categories helped them cut wasteful spending.</span></div>
      </section>

      <section class="feature-grid">
        <article><p class="eyebrow">Budgeting</p><h3>Build plans that actually fit your lifestyle</h3><p>Use rules and categories so your budget works for you, not against you.</p></article>
        <article><p class="eyebrow">Saving</p><h3>Turn goals into tangible progress</h3><p>Track milestones and contributions so each step feels achievable.</p></article>
        <article><p class="eyebrow">Spending</p><h3>See the patterns behind your cash flow</h3><p>Organize expenses to find the best places to adjust.</p></article>
      </section>

      <section class="value-band">
        <h2>Designed to help you act with confidence.</h2>
        <p>We focus on clarity, consistency, and practical steps for everyday money management.</p>
        <div class="value-grid"><div><strong>Clear</strong><span>Everything is easy to review.</span></div><div><strong>Practical</strong><span>Plans built around real habits.</span></div><div><strong>Balanced</strong><span>Goals and spending stay aligned.</span></div></div>
      </section>

      <section class="final-cta">
        <div class="hand hand-left" aria-hidden="true"></div>
        <div><h2>Start your next finance step today.</h2><a class="primary-button" href="savings-goals.html">Choose a savings goal</a></div>
        <div class="hand hand-right" aria-hidden="true"></div>
      </section>
    </main>

    <footer class="footer">
      <div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div>
      <div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div>
      <div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div>
      <div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div>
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
    <meta name="description" content="Learn Penny & Dime's mission, story, team, and values behind the finance platform." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#mission"><span>Discover the principles behind Penny & Dime.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation">
        <button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button>
        <a class="nav-pill" href="about.html">About</a>
        <a class="nav-pill" href="contact.html">Contact</a>
      </nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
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
        <div class="hero-copy"><h1>Built to help people take control of their money.</h1><p>Penny & Dime is a finance platform designed around clarity, fairness, and practical progress.</p><a class="primary-button" href="resources.html"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>View resources</a></div>
        <canvas id="ribbonCanvas" aria-hidden="true"></canvas>
        <div class="logo-row" aria-label="Partner logos"><span>hive</span><span>atlas</span><span>nova</span><span>spark</span><span>pivot</span></div>
      </section>
      <section class="mission" id="mission"><div class="section-intro"><h2>Our mission</h2><p>We help people make better financial decisions with approachable guidance, realistic examples, and a calm, modern interface.</p></div></section>
      <section class="story"><div><h3>Why we started Penny & Dime</h3><p>We built this platform to bridge the gap between financial literacy and real daily money habits.</p></div><div><h3>How it works</h3><p>We combine budgeting frameworks, goal timelines, and expense clarity so planning feels doable.</p></div></section>
      <section class="team-grid"><article><strong>Amira Soto</strong><span>Founder & product lead</span><p>Amira creates tools that feel clear instead of overwhelming.</p></article><article><strong>Jordan Lee</strong><span>Content strategist</span><p>Jordan turns financial ideas into practical habits and examples.</p></article><article><strong>Riya Patel</strong><span>Operations lead</span><p>Riya keeps every resource aligned with real customer needs.</p></article></section>
      <section class="vision-values"><div><h3>Our vision</h3><p>Financial confidence should be accessible for everyone.</p></div><div><h3>What we value</h3><p>Practicality, empathy, transparency, and calm clarity.</p></div></section>
      <section class="value-grid"><div><strong>Accessible</strong><span>Designed to be easy to use.</span></div><div><strong>Supportive</strong><span>Focuses on helpful guidance.</span></div><div><strong>Reliable</strong><span>Built on real planning habits.</span></div></section>
    </main>
    <footer class="footer">
      <div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div>
      <div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div>
      <div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div>
      <div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div>
      <div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div>
    </footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'budgeting-basics.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Budgeting Basics · Penny & Dime</title>
    <meta name="description" content="Learn the fundamentals of budgeting with practical examples, the 50/30/20 rule, and common mistakes to avoid." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#rule"><span>Understand your budget with practical rules.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation">
        <button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button>
        <a class="nav-pill" href="about.html">About</a>
        <a class="nav-pill" href="contact.html">Contact</a>
      </nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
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
      <section class="hero"><div class="hero-copy"><h1>Build a budget that works for your real life.</h1><p>Budgeting Basics walks you through the 50/30/20 rule, sample plans, and smarter review habits.</p><a class="primary-button" href="#rule"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>See the rule</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>ledgerly</span><span>stax</span><span>oak</span><span>flowlab</span><span>cents</span></div></section>
      <section class="section-intro" id="rule"><h2>The 50/30/20 rule</h2><p>Divide your take-home pay into essentials, wants, and savings to keep your plan balanced.</p></section>
      <section class="stats-band"><div class="stat-card"><strong>50%</strong><span>Essentials like housing, utilities, and transport.</span></div><div class="stat-card"><strong>30%</strong><span>Wants like dining, entertainment, and subscriptions.</span></div><div class="stat-card"><strong>20%</strong><span>Savings, debt paydown, and future goals.</span></div></section>
      <section class="table-section"><div class="section-intro"><h2>Sample monthly budget</h2><p>Example breakdown for $4,000 take-home pay.</p></div><div class="table-card"><table class="budget-table"><thead><tr><th>Category</th><th>Allocation</th><th>Amount</th></tr></thead><tbody><tr><td>Housing & utilities</td><td>50%</td><td>$2,000</td></tr><tr><td>Groceries & transport</td><td>20%</td><td>$800</td></tr><tr><td>Dining & entertainment</td><td>10%</td><td>$400</td></tr><tr><td>Emergency savings</td><td>10%</td><td>$400</td></tr><tr><td>Short-term goals</td><td>10%</td><td>$400</td></tr></tbody></table></div></section>
      <section class="feature-grid"><article><p class="eyebrow">Stay flexible</p><h3>Budgets should adapt to your needs</h3><p>Give yourself room to adjust while keeping the structure intact.</p></article><article><p class="eyebrow">Review often</p><h3>Weekly check-ins keep progress on track</h3><p>Review your top spending categories instead of every purchase.</p></article><article><p class="eyebrow">Avoid overwhelm</p><h3>Use broad categories for clarity</h3><p>Too much detail makes the budget harder to maintain.</p></article></section>
      <section class="value-band"><h2>Budgeting with purpose</h2><p>Your plan should help you make choices, not trap you in strict limits.</p><div class="value-grid"><div><strong>Simple</strong><span>Rules you can follow each month.</span></div><div><strong>Practical</strong><span>Built for real income and expenses.</span></div><div><strong>Gradual</strong><span>Improvement comes step by step.</span></div></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'savings-goals.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Savings Goals · Penny & Dime</title>
    <meta name="description" content="Build savings goals with categories, timelines, milestone examples, and visual progress." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#categories"><span>Use savings categories to keep your goals focused.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Save with clear goals, not guesswork.</h1><p>Savings Goals helps you prioritize plans, track milestones, and stay motivated.</p><a class="primary-button" href="#timeline"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>View the timeline</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>thrift</span><span>rise</span><span>pulse</span><span>harbor</span><span>pearl</span></div></section>
      <section class="section-intro" id="categories"><h2>Goal categories that keep progress clear</h2><p>Separate emergency savings, short-term targets, and longer-term plans so each goal lives in the right place.</p></section>
      <section class="feature-grid"><article><p class="eyebrow">Safety</p><h3>Emergency savings</h3><p>Keep an accessible cushion for unexpected costs.</p></article><article><p class="eyebrow">Short-term</p><h3>Weekend trips & upgrades</h3><p>Save in a way that still feels achievable.</p></article><article><p class="eyebrow">Long-term</p><h3>Major priorities</h3><p>Track bigger goals without losing sight of current progress.</p></article></section>
      <section class="timeline" id="timeline"><div class="section-intro"><h2>Savings timeline</h2><p>Plan progress in stages instead of chasing a distant end date.</p></div><ol><li><strong>Week 1</strong><span>Define one priority and set a weekly contribution.</span></li><li><strong>Week 4</strong><span>Review progress and adjust contributions if needed.</span></li><li><strong>Week 12</strong><span>Reach your first milestone and choose the next step.</span></li></ol></section>
      <section class="testimonials"><div class="section-intro"><h2>Milestone examples</h2><p>See how realistic contributions become meaningful savings over time.</p></div><div class="feature-grid"><article><p class="eyebrow">$600</p><h3>Emergency kit</h3><p>$50 per week for three months.</p></article><article><p class="eyebrow">$1,200</p><h3>Short getaway</h3><p>$100 per week for three months.</p></article><article><p class="eyebrow">$2,400</p><h3>Home refresh</h3><p>$200 per week for three months.</p></article></div></section>
      <section class="progress-grid"><div class="section-intro"><h2>Progress examples</h2><p>Track how close each goal is to completion.</p></div><div><span>Emergency savings</span><div class="progress-track"><div class="progress-bar" style="width: 72%"></div></div></div><div><span>Vacation fund</span><div class="progress-track"><div class="progress-bar" style="width: 36%"></div></div></div><div><span>Home upgrade</span><div class="progress-track"><div class="progress-bar" style="width: 22%"></div></div></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'expense-categories.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Expense Categories · Penny & Dime</title>
    <meta name="description" content="Organize spending with expense categories, examples, analysis, and a monthly expense chart." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#breakdown"><span>Bring clarity to your monthly spending.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Put every dollar into a meaningful category.</h1><p>Expense Categories helps you organize spending, reduce clutter, and make monthly reviews productive.</p><a class="primary-button" href="#analysis"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>See the analysis</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>march</span><span>ledger</span><span>pulse</span><span>bloom</span><span>spark</span></div></section>
      <section class="section-intro" id="breakdown"><h2>Spending breakdown</h2><p>Choose categories that give useful insight without overwhelming your review.</p></section>
      <section class="feature-grid"><article><p class="eyebrow">Essentials</p><h3>Housing, utilities, and transport</h3><p>These costs are the foundation of your monthly plan.</p></article><article><p class="eyebrow">Lifestyle</p><h3>Dining, entertainment, and subscriptions</h3><p>Keep these categories intentional and flexible.</p></article><article><p class="eyebrow">Savings</p><h3>Goals and emergency funds</h3><p>Separate savings from regular spending for clarity.</p></article></section>
      <section class="category-cards"><div class="section-intro"><h2>Category examples</h2><p>Use broad labels that still give you a strong review structure.</p></div><div class="feature-grid"><article><p class="eyebrow">Housing</p><h3>Rent & utilities</h3><p>Plan for consistent core costs.</p></article><article><p class="eyebrow">Essentials</p><h3>Groceries & transport</h3><p>Keep everyday needs visible.</p></article><article><p class="eyebrow">Flex</p><h3>Dining & subscriptions</h3><p>Track discretionary spending with clear limits.</p></article></div></section>
      <section class="analysis" id="analysis"><div class="section-intro"><h2>Expense analysis</h2><p>Compare your top categories and identify where to focus adjustments.</p></div><div class="stats-band"><div class="stat-card"><strong>34%</strong><span>of spending goes to essentials after housing.</span></div><div class="stat-card"><strong>18%</strong><span>is used for flex categories like dining.</span></div><div class="stat-card"><strong>14%</strong><span>is set aside for savings and goals.</span></div></div></section>
      <section class="chart-grid"><div><h3>Monthly expense chart</h3><div class="bar-chart"><div class="bar" style="--height: 72%"><span>Essentials</span></div><div class="bar" style="--height: 58%"><span>Housing</span></div><div class="bar" style="--height: 39%"><span>Flex</span></div><div class="bar" style="--height: 18%"><span>Savings</span></div></div></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'financial-tips.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Financial Tips · Penny & Dime</title>
    <meta name="description" content="Browse practical financial tips, featured articles, quick advice cards, and recommended habits." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#tips"><span>Discover practical tips for everyday money decisions.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Practical financial tips you can use every day.</h1><p>Actionable advice for spending, saving, and planning that keeps your momentum going.</p><a class="primary-button" href="#featured"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>Featured tips</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>mint</span><span>thrive</span><span>horizon</span><span>pulse</span><span>branch</span></div></section>
      <section class="tip-library" id="tips"><div class="section-intro"><h2>Tip library</h2><p>Short, actionable guidance to help you make smarter money choices immediately.</p></div><div class="feature-grid"><article><p class="eyebrow">Saving</p><h3>Automate a small amount first</h3><p>Start with a contribution you can keep, then increase it later.</p></article><article><p class="eyebrow">Spending</p><h3>Wait one day on non-essentials</h3><p>A pause reduces impulse buys and strengthens your plan.</p></article><article><p class="eyebrow">Reviewing</p><h3>Focus on top categories weekly</h3><p>Spot trends in the areas that have the biggest effect.</p></article></div></section>
      <section class="featured-articles" id="featured"><div class="section-intro"><h2>Featured articles</h2><p>Deeper guidance on budgeting, savings, and more deliberate spending.</p></div><div class="article-grid"><article><strong>How to make your first budget</strong><p>Follow a simple process that keeps your plan useful.</p></article><article><strong>Saving without stress</strong><p>Small goals are easier to keep and still move you forward.</p></article><article><strong>Spending smarter</strong><p>Make choices based on priorities, not pressure.</p></article></div></section>
      <section class="advice-cards"><div class="section-intro"><h2>Quick advice cards</h2><p>Use practical rules that help your money habits feel more stable.</p></div><div class="feature-grid"><article><p class="eyebrow">Pay yourself first</p><h3>Save before spending</h3><p>Set money aside at the start of the month.</p></article><article><p class="eyebrow">Track the bigger picture</p><h3>Review totals instead of every transaction</h3><p>See how categories perform over time.</p></article><article><p class="eyebrow">Use decision rules</p><h3>Simplify spending choices</h3><p>Set a rule for non-essential purchases and follow it.</p></article></div></section>
      <section class="stats-band"><div class="stat-card"><strong>Daily</strong><span>Check your spending mindset before making a purchase.</span></div><div class="stat-card"><strong>Weekly</strong><span>Review your top categories and adjust as needed.</span></div><div class="stat-card"><strong>Monthly</strong><span>Update your plan and prepare for the next cycle.</span></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'resources.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Resources · Penny & Dime</title>
    <meta name="description" content="Access downloadable finance tools, a glossary, useful websites, and learning resources." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#downloads"><span>Find tools, checklists, and learning resources to support your financial plan.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Resources built to help you plan, track, and learn.</h1><p>Download templates, browse the glossary, and explore trusted websites for better financial habits.</p><a class="primary-button" href="#glossary"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>Explore glossary</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>hatch</span><span>lumen</span><span>arc</span><span>glide</span><span>cove</span></div></section>
      <section class="download-center" id="downloads"><div class="section-intro"><h2>Download center</h2><p>Grab budget worksheets, savings checklists, and planning templates designed for real use.</p></div><div class="download-grid"><article><strong>Budget worksheet</strong><span>Track monthly income and spending.</span></article><article><strong>Savings checklist</strong><span>Monitor your progress step by step.</span></article><article><strong>Expense organizer</strong><span>Keep spending categories simple and useful.</span></article></div></section>
      <section class="glossary" id="glossary"><div class="section-intro"><h2>Finance glossary</h2><p>Understand the terms that matter when you plan your money.</p></div><div class="feature-grid"><article><p class="eyebrow">Net income</p><p>What you actually bring home after taxes and deductions.</p></article><article><p class="eyebrow">Emergency fund</p><p>Money set aside for unexpected expenses.</p></article><article><p class="eyebrow">Category</p><p>A group of expenses used to make reviews clearer.</p></article></div></section>
      <section class="websites" id="websites"><div class="section-intro"><h2>Useful websites</h2><p>Trusted resources for budgeting advice, calculators, and learning content.</p></div><div class="feature-grid"><article><strong>Budget guides</strong><span>Step-by-step explanations you can follow.</span></article><article><strong>Planning tools</strong><span>Worksheets and trackers you can use now.</span></article><article><strong>Learning paths</strong><span>Clear lessons for each stage of your journey.</span></article></div></section>
      <section class="learning-resources"><div class="section-intro"><h2>Learning resources</h2><p>Choose the next guide that helps you act with confidence.</p></div><div class="stats-band"><div class="stat-card"><strong>Templates</strong><span>Practical downloads for budgets and goals.</span></div><div class="stat-card"><strong>Guides</strong><span>Structured advice for every phase.</span></div><div class="stat-card"><strong>Tools</strong><span>Simple systems made to use immediately.</span></div></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'faq.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>FAQ · Penny & Dime</title>
    <meta name="description" content="Frequently asked questions about Penny & Dime, budgeting, savings goals, categories, and financial guidance." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#faq-search"><span>Search the FAQ to find answers fast.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Get answers to the questions that matter most.</h1><p>Search the FAQ for fast guidance on budgeting, savings, spending, and planning.</p><a class="primary-button" href="#faq-search"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>Search FAQs</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>arc</span><span>nova</span><span>pulse</span><span>glide</span><span>cove</span></div></section>
      <section class="faq-search" id="faq-search"><div class="section-intro"><h2>Search the FAQ</h2><p>Type a keyword to filter the most common questions and answers.</p></div><input id="faqSearch" type="search" placeholder="Search budget, savings, categories, or tips" /></section>
      <section class="faq-list"><details open><summary>How do I start a budget?</summary><p>Begin with income and recurring expenses, then assign the remainder to savings and flexible spending.</p></details><details><summary>What is the 50/30/20 rule?</summary><p>Allocate roughly 50% of take-home pay to needs, 30% to wants, and 20% to savings.</p></details><details><summary>How do I set savings goals?</summary><p>Choose priorities, map a timeline, and break the target into smaller milestone amounts.</p></details><details><summary>How should I organize expense categories?</summary><p>Use broad groups like essentials, lifestyle, and savings for consistent monthly reviews.</p></details><details><summary>What is the best way to track progress?</summary><p>Review your top categories weekly and keep your goals visible each month.</p></details></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="resources.html">Resources</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
''',
    'contact.html': '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Contact · Penny & Dime</title>
    <meta name="description" content="Contact Penny & Dime for support, feedback, partnerships, and product information." />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Libre+Baskerville:wght@400;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet" />
    <link rel="stylesheet" href="./styles.css" />
  </head>
  <body>
    <div class="cursor-dot" aria-hidden="true"></div>
    <a class="notice" href="#contact-form"><span>Reach out for support, feedback, or partnership inquiries.</span><span class="notice-arrow">→</span></a>
    <header class="site-header">
      <a class="brand" href="index.html" aria-label="Penny & Dime home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span><span>penny & dime</span></a>
      <nav class="desktop-nav" aria-label="Main navigation"><button class="nav-pill resources-toggle" type="button" aria-expanded="false">Resources <span class="chevron" aria-hidden="true">⌄</span></button><a class="nav-pill" href="about.html">About</a><a class="nav-pill" href="contact.html">Contact</a></nav>
      <button class="mobile-menu" type="button" aria-label="Open menu" aria-expanded="false"><b aria-hidden="true">☰</b><span></span><span></span></button>
      <div class="resources-menu" aria-hidden="true"><a href="budgeting-basics.html">Budgeting Basics</a><a href="savings-goals.html">Savings Goals</a><a href="expense-categories.html">Expense Categories</a><a href="financial-tips.html">Financial Tips</a><a href="resources.html">Resources</a><a href="faq.html">FAQ</a></div>
    </header>
    <main>
      <section class="hero"><div class="hero-copy"><h1>Contact us for guidance, feedback, or collaboration.</h1><p>We’re here to help you make the most of your personal finance journey.</p><a class="primary-button" href="#contact-form"><span class="agent-icon" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></span>Send a message</a></div><canvas id="ribbonCanvas" aria-hidden="true"></canvas><div class="logo-row" aria-label="Partner logos"><span>lumen</span><span>atlas</span><span>hatch</span><span>bloom</span><span>pulse</span></div></section>
      <section class="contact-panel" id="contact-form"><div class="section-intro"><h2>Contact form</h2><p>Share a little about your financial goals or questions and we’ll follow up with useful guidance.</p></div><form><label>Name</label><input type="text" placeholder="Your name" /><label>Email</label><input type="email" placeholder="you@example.com" /><label>Message</label><textarea rows="5" placeholder="Tell us what you need help with"></textarea><button class="primary-button" type="button">Send message</button></form></section>
      <section class="contact-info"><div class="section-intro"><h2>Contact information</h2><p>Use these channels to reach our team, share feedback, or ask about partnerships.</p></div><div class="feature-grid"><article><p class="eyebrow">Email</p><h3>hello@pennyanddime.com</h3></article><article><p class="eyebrow">LinkedIn</p><h3>linkedin.com/company/pennyanddime</h3></article><article><p class="eyebrow">GitHub</p><h3>github.com/pennyanddime</h3></article></div></section>
      <section class="project-info"><div class="section-intro"><h2>Project information</h2><p>Penny & Dime is built to make personal finance education approachable and actionable for everyone.</p></div><div class="stats-band"><div class="stat-card"><strong>Focus</strong><span>Budgeting, savings, spending habits, and literacy.</span></div><div class="stat-card"><strong>Approach</strong><span>Clear examples, charts, and practical tools.</span></div><div class="stat-card"><strong>Support</strong><span>Advice designed to help you take the next step.</span></div></div></section>
    </main>
    <footer class="footer"><div class="footer-column footer-brand"><span>penny & dime</span><p>Financial literacy resources for goal-driven saving and spending.</p></div><div class="footer-column"><strong>Quick links</strong><a href="index.html">Home</a><a href="about.html">About</a><a href="budgeting-basics.html">Budgeting Basics</a><a href="resources.html">Resources</a></div><div class="footer-column"><strong>Connect</strong><a href="https://github.com/" target="_blank" rel="noopener noreferrer">GitHub</a><a href="https://linkedin.com/" target="_blank" rel="noopener noreferrer">LinkedIn</a><a href="mailto:hello@pennyanddime.com">Email</a></div><div class="footer-column"><strong>Follow</strong><a href="#">Twitter</a><a href="#">Instagram</a><a href="#">LinkedIn</a></div><div class="footer-copy">© 2026 Penny & Dime. All rights reserved.</div></footer>
    <script src="./script.js"></script>
  </body>
</html>
'''
}

styles = '''
:root {
  --surface: #ffffff;
  --surface-elevated: #f2f1ed;
  --surface-soft: #f7f6f5;
  --ink: #000000;
  --ink-soft: rgba(0, 0, 0, 0.58);
  --ink-muted: rgba(0, 0, 0, 0.42);
  --line: #dbd7cd;
  --accent: #2c8bff;
  --serif: "Libre Baskerville", Georgia, serif;
  --sans: "Inter", Arial, sans-serif;
  --mono: "IBM Plex Mono", "SFMono-Regular", Consolas, monospace;
}

* {
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  margin: 0;
  min-height: 100vh;
  background: var(--surface);
  color: var(--ink);
  font-family: var(--sans);
  overflow-x: hidden;
}

a {
  color: inherit;
  text-decoration: none;
}

button,
a {
  cursor: none;
}

body {
  cursor: none;
}

.cursor-dot {
  position: fixed;
  z-index: 999;
  top: 0;
  left: 0;
  width: 20px;
  height: 20px;
  border: 1.5px solid #000;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.72);
  box-shadow: 0 0 0 3px rgba(255, 255, 255, 0.72), 0 8px 22px rgba(0, 0, 0, 0.18);
  pointer-events: none;
  transform: translate(-50%, -50%);
  transition: width 160ms ease, height 160ms ease, background 160ms ease, border 160ms ease;
}

.cursor-dot.is-active {
  width: 38px;
  height: 38px;
  border-color: #000;
  background: rgba(0, 0, 0, 0.08);
}

.notice {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 4px;
  min-height: 40px;
  padding: 10px 16px;
  background: var(--surface-elevated);
  font-size: 14px;
  line-height: 20px;
}

.notice:hover {
  background: #e8e7e3;
}

.notice-arrow {
  display: inline-flex;
  width: 0;
  overflow: hidden;
  opacity: 0;
  transition: width 180ms ease, opacity 180ms ease;
}

.notice:hover .notice-arrow {
  width: 18px;
  opacity: 1;
}

.site-header {
  position: relative;
  z-index: 20;
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1512px;
  margin: 0 auto;
  padding: 24px 32px;
}

.brand {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  font-family: var(--serif);
  font-size: 28px;
  font-weight: 700;
}

.brand-mark,
.agent-icon {
  display: grid;
  gap: 3px;
  width: 34px;
}

.brand-mark span,
.agent-icon span {
  display: block;
  height: 3px;
  border-radius: 999px;
  background: currentColor;
}

.brand-mark span:nth-child(1),
.agent-icon span:nth-child(1) {
  width: 18px;
  margin-left: 8px;
}

.brand-mark span:nth-child(2),
.agent-icon span:nth-child(2) {
  width: 28px;
}

.brand-mark span:nth-child(3),
.agent-icon span:nth-child(3) {
  width: 22px;
  margin-left: 6px;
}

.brand-mark span:nth-child(4),
.agent-icon span:nth-child(4) {
  width: 30px;
  margin-left: 3px;
}

.brand-mark span:nth-child(5),
.agent-icon span:nth-child(5) {
  width: 16px;
  margin-left: 10px;
}

.desktop-nav {
  display: flex;
  gap: 8px;
}

.nav-pill,
.mobile-menu,
.resources-toggle {
  border: 0;
  background: transparent;
  color: var(--ink);
  font: inherit;
}

.nav-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  height: 40px;
  padding: 0 16px;
  border-radius: 999px;
  font-size: 14px;
  transition: background 120ms ease, transform 120ms ease;
}

.nav-pill:hover,
.nav-pill.is-open,
.nav-pill.active {
  background: var(--surface-soft);
}

.nav-pill:active,
.secondary-button:active,
.primary-button:active {
  transform: scale(0.96);
}

.chevron {
  font-size: 20px;
  transform: translateY(-1px);
  transition: transform 150ms ease;
}

.resources-toggle.is-open .chevron {
  transform: rotate(180deg) translateY(1px);
}

.resources-menu {
  position: absolute;
  top: 72px;
  right: 220px;
  display: grid;
  gap: 4px;
  min-width: 180px;
  padding: 8px;
  border: 1px solid var(--line);
  border-radius: 18px;
  background: rgba(255, 255, 255, 0.86);
  box-shadow: 0 24px 80px rgba(0, 0, 0, 0.1);
  opacity: 0;
  transform: translateY(-8px);
  pointer-events: none;
  backdrop-filter: blur(18px);
  transition: opacity 160ms ease, transform 160ms ease;
}

.resources-menu.is-open {
  opacity: 1;
  transform: translateY(0);
  pointer-events: auto;
}

.resources-menu a {
  padding: 10px 12px;
  border-radius: 12px;
  font-size: 14px;
}

.resources-menu a:hover {
  background: var(--surface-elevated);
}

.mobile-menu {
  display: none;
  width: 40px;
  height: 40px;
  border-radius: 999px;
  position: relative;
}

.mobile-menu b {
  display: none;
  font-size: 24px;
  line-height: 1;
  font-weight: 400;
}

.mobile-menu span {
  display: block;
  width: 18px;
  height: 1.5px;
  margin: 4px auto;
  background: var(--ink);
}

.mobile-menu::before,
.mobile-menu::after {
  content: "";
  position: absolute;
  left: 11px;
  width: 18px;
  height: 1.5px;
  border-radius: 999px;
  background: var(--ink);
}

.mobile-menu::before {
  top: 14px;
}

.mobile-menu::after {
  top: 24px;
}

.hero {
  position: relative;
  display: grid;
  min-height: calc(100vh - 88px);
  overflow: hidden;
}

.hero-copy {
  position: relative;
  z-index: 2;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 24px;
  padding: 8vh 24px 36vh;
  text-align: center;
}

h1,
h2,
h3,
p {
  margin: 0;
}

h1 {
  max-width: 880px;
  font-family: var(--serif);
  font-size: clamp(52px, 6vw, 116px);
  line-height: 1.04;
  font-weight: 400;
}

.hero-copy p {
  max-width: calc(100vw - 40px);
  font-size: 16px;
  line-height: 24px;
}

.primary-button,
.secondary-button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  min-height: 40px;
  border: 1px solid transparent;
  border-radius: 999px;
  padding: 0 18px;
  font: 400 14px/20px var(--sans);
  white-space: nowrap;
  transition: transform 150ms ease, background 150ms ease, border 150ms ease;
}

.primary-button {
  background: var(--ink);
  color: #fff;
}

.primary-button:hover {
  background: #2a2420;
}

.secondary-button {
  background: var(--surface-elevated);
  color: var(--ink);
}

.agent-icon {
  width: 24px;
  gap: 2px;
}

.agent-icon span {
  height: 2px;
}

#ribbonCanvas {
  position: absolute;
  left: 50%;
  bottom: 6vh;
  width: max(100vw, 1440px);
  height: 360px;
  transform: translateX(-50%);
}

.logo-row {
  position: absolute;
  right: 0;
  bottom: 44px;
  left: 0;
  z-index: 2;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: clamp(28px, 6vw, 86px);
  padding: 0 28px;
  font-size: 24px;
  font-weight: 700;
}

.logo-row span:nth-child(3) {
  font-style: italic;
}

.section-intro {
  display: grid;
  justify-items: center;
  gap: 18px;
  margin: 72px auto 0;
  text-align: center;
  width: min(920px, 100%);
}

.section-intro p,
.value-band > p {
  max-width: 680px;
  color: var(--ink-soft);
  line-height: 26px;
}

.eyebrow {
  color: var(--ink-muted);
  font-size: 13px;
  line-height: 18px;
}

.stats-band {
  display: grid;
  grid-template-columns: repeat(3, minmax(220px, 1fr));
  gap: 20px;
  margin: 40px auto 0;
  width: min(1180px, 100%);
}

.stat-card,
.feature-grid article,
.download-grid article,
.article-grid article,
.team-grid article,
.timeline li,
.table-card,
.contact-panel,
.faq-search,
.faq-list,
.project-info,
.learning-resources {
  border-radius: 28px;
  background: var(--surface-elevated);
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.06);
}

.stat-card {
  display: grid;
  gap: 12px;
  padding: 32px 28px;
}

.stat-card strong {
  font-family: var(--serif);
  font-size: 42px;
  line-height: 1;
}

.feature-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(240px, 1fr));
  gap: 24px;
  margin: 32px auto;
  width: min(1180px, 100%);
}

.feature-grid article,
.article-grid article,
.download-grid article,
.team-grid article {
  padding: 28px;
  display: grid;
  gap: 16px;
}

.feature-grid article p,
.team-grid article p,
.article-grid article p,
.download-grid article span {
  color: var(--ink-soft);
  line-height: 26px;
}

.team-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(220px, 1fr));
  gap: 24px;
  margin: 32px auto;
  width: min(1180px, 100%);
}

.team-grid article strong {
  font-size: 22px;
}

.vision-values {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 28px;
  margin: 32px auto 0;
  width: min(1180px, 100%);
}

.timeline {
  display: grid;
  gap: 18px;
  padding: 10px;
  margin: 32px auto 0;
  width: min(760px, 100%);
}

.timeline li {
  display: grid;
  gap: 10px;
  padding: 24px;
  background: var(--surface-elevated);
}

.timeline li strong {
  font-size: 18px;
}

.progress-grid {
  display: grid;
  gap: 18px;
  margin: 24px auto 0;
  width: min(760px, 100%);
}

.progress-track {
  height: 12px;
  border-radius: 999px;
  background: var(--surface-soft);
  overflow: hidden;
}

.progress-bar {
  height: 100%;
  border-radius: 999px;
  background: linear-gradient(90deg, var(--accent), #ffca4e);
}

.table-section {
  margin-top: 32px;
}

.table-card {
  overflow-x: auto;
  padding: 24px;
  margin-top: 24px;
}

.budget-table {
  width: 100%;
  border-collapse: collapse;
}

.budget-table th,
.budget-table td {
  padding: 18px 14px;
  border-bottom: 1px solid var(--line);
  text-align: left;
}

.budget-table th {
  color: var(--ink);
}

.budget-table tbody tr:last-child td {
  border-bottom: none;
}

.chart-grid {
  display: grid;
  gap: 28px;
  margin: 32px auto;
  width: min(760px, 100%);
}

.bar-chart {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 18px;
  min-height: 260px;
  padding: 24px;
  background: var(--surface-elevated);
}

.bar-chart .bar {
  position: relative;
  width: 18%;
  min-height: 40px;
  height: var(--height);
  background: linear-gradient(180deg, #2c8bff, #ffd87f);
  border-radius: 24px 24px 0 0;
}

.bar-chart .bar span {
  position: absolute;
  bottom: 100%;
  left: 50%;
  transform: translateX(-50%);
  width: max-content;
  font-size: 14px;
  color: var(--ink);
}

.article-grid,
.download-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(220px, 1fr));
  gap: 24px;
  margin: 32px auto;
  width: min(1180px, 100%);
}

.contact-panel {
  max-width: 720px;
  margin: 32px auto 0;
  padding: 28px;
}

.contact-panel form {
  display: grid;
  gap: 18px;
}

.contact-panel input,
.contact-panel textarea {
  width: 100%;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 14px 16px;
  font: inherit;
}

.contact-info,
.project-info,
.learning-resources {
  margin: 32px auto 0;
  width: min(1180px, 100%);
}

.faq-search {
  margin: 32px auto 0;
  width: min(760px, 100%);
  display: grid;
  gap: 18px;
  padding: 24px;
}

.faq-search input {
  width: 100%;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 14px 16px;
  font: inherit;
}

.faq-list {
  margin: 24px auto 0;
  width: min(760px, 100%);
  display: grid;
  gap: 10px;
}

.faq-list details {
  padding: 24px;
}

.faq-list details summary {
  font-size: 22px;
}

.faq-list details p {
  margin-top: 14px;
  color: var(--ink-soft);
  line-height: 26px;
}

.value-band {
  display: grid;
  justify-items: center;
  gap: 22px;
  text-align: center;
  margin: 32px auto;
  width: min(1180px, 100%);
}

.value-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
  width: min(920px, 100%);
  margin-top: 36px;
}

.value-grid div {
  display: grid;
  gap: 8px;
  padding: 28px;
  border-radius: 22px;
  background: var(--surface-elevated);
}

.value-grid strong {
  font-size: 18px;
}

.value-grid span {
  color: var(--ink-soft);
}

.section-intro h2,
section h3,
section h4 {
  font-family: var(--serif);
}

.final-cta {
  position: relative;
  display: grid;
  place-items: center;
  min-height: 480px;
  overflow: hidden;
  text-align: center;
  margin-top: 48px;
}

.final-cta > div:nth-child(2) {
  display: grid;
  justify-items: center;
  gap: 28px;
}

.hand {
  position: absolute;
  width: 330px;
  height: 180px;
  border-radius: 70px;
  background: linear-gradient(145deg, #f6dfbb, #fff9ee 55%, #e8d1ad);
  filter: blur(0.1px);
  opacity: 0.82;
}

.hand-left {
  top: 90px;
  left: -120px;
  transform: rotate(18deg);
}

.hand-right {
  right: -120px;
  bottom: 80px;
  transform: rotate(-18deg);
}

.footer {
  display: grid;
  grid-template-columns: minmax(220px, 1.4fr) repeat(3, minmax(150px, 1fr));
  gap: 28px;
  align-items: start;
  padding: 38px 24px 60px;
  color: var(--ink-soft);
  font-size: 14px;
}

.footer-column strong {
  display: block;
  margin-bottom: 14px;
  color: var(--ink);
  font-weight: 600;
}

.footer-column a {
  display: block;
  margin-bottom: 12px;
  color: var(--ink-soft);
}

.footer-column a:hover {
  color: var(--ink);
}

.footer-brand p {
  max-width: 320px;
  margin-top: 12px;
  line-height: 1.7;
  color: var(--ink-soft);
}

.footer-copy {
  grid-column: 1 / -1;
  padding-top: 18px;
  color: var(--ink-muted);
  font-size: 13px;
}

.reveal {
  opacity: 0;
  transform: translateY(18px);
  transition: opacity 600ms ease, transform 600ms ease;
}

.reveal.is-visible {
  opacity: 1;
  transform: translateY(0);
}

@keyframes logoSlide {
  from {
    transform: translateX(0);
  }
  to {
    transform: translateX(-420px);
  }
}

@media (max-width: 900px) {
  body,
  button,
  a {
    cursor: auto;
  }

  .cursor-dot {
    display: none;
  }

  .desktop-nav {
    display: none;
  }

  .mobile-menu {
    position: fixed;
    top: 18px;
    right: 16px;
    z-index: 40;
    display: grid;
    place-items: center;
  }

  .mobile-menu b {
    display: block;
  }

  .mobile-menu span,
  .mobile-menu::before,
  .mobile-menu::after {
    display: none;
  }

  .brand {
    font-size: 24px;
  }

  .site-header {
    width: 100vw;
    max-width: 100vw;
    padding: 18px 16px;
  }

  #ribbonCanvas {
    width: 100vw;
  }

  .hero-copy {
    width: 100%;
    padding-bottom: 30vh;
  }

  h1 {
    max-width: min(260px, calc(100vw - 56px));
    font-size: clamp(36px, 10vw, 48px);
    line-height: 1.12;
  }

  .notice {
    display: block;
    width: 100vw;
    max-width: 100vw;
    min-height: auto;
    padding: 8px 20px;
    text-align: center;
    font-size: 12px;
    line-height: 18px;
  }

  .hero-copy p {
    max-width: min(270px, calc(100vw - 60px));
    font-size: 15px;
  }

  .logo-row {
    justify-content: flex-start;
    gap: 44px;
    overflow: hidden;
    font-size: 20px;
    mask-image: linear-gradient(to right, transparent, black 18%, black 82%, transparent);
  }

  .logo-row span {
    flex: 0 0 auto;
    animation: logoSlide 22s linear infinite;
  }

  .feature-grid,
  .team-grid,
  .vision-values,
  .article-grid,
  .download-grid,
  .progress-grid,
  .timeline,
  .chart-grid,
  .faq-search,
  .faq-list,
  .value-grid {
    grid-template-columns: 1fr;
  }

  .section-intro,
  .stats-band,
  .feature-grid,
  .team-grid,
  .download-grid,
  .article-grid,
  .progress-grid,
  .timeline,
  .faq-search,
  .faq-list,
  .contact-panel,
  .contact-info,
  .project-info,
  .learning-resources {
    width: min(100%, 100vw);
    margin-left: 0;
    margin-right: 0;
    padding: 0 20px;
  }

  .footer {
    grid-template-columns: 1fr;
  }
}
'''

script = '''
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
let animationFrame = 0;

function resizeCanvas() {
  if (!canvas || !context) return;
  const ratio = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = Math.round(rect.width * ratio);
  canvas.height = Math.round(rect.height * ratio);
  context.setTransform(ratio, 0, 0, ratio, 0, 0);
}

function drawRibbon(time = 0) {
  if (!canvas || !context) return;
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  context.clearRect(0, 0, width, height);

  const centerY = height * 0.52;
  const amplitude = height * 0.23;
  const gradient = context.createLinearGradient(0, 0, width, 0);
  gradient.addColorStop(0, 'rgba(255, 219, 104, 0.38)');
  gradient.addColorStop(0.18, 'rgba(44, 139, 255, 0.68)');
  gradient.addColorStop(0.43, 'rgba(255, 226, 112, 0.76)');
  gradient.addColorStop(0.72, 'rgba(44, 139, 255, 0.68)');
  gradient.addColorStop(1, 'rgba(255, 198, 56, 0.44)');

  context.save();
  context.globalAlpha = 0.9;
  context.filter = 'blur(0.3px)';

  for (let layer = 0; layer < 4; layer += 1) {
    context.beginPath();
    const offset = layer * 18;
    for (let x = -40; x <= width + 40; x += 18) {
      const wave = Math.sin(x * 0.008 + time * 0.001 + layer * 0.9) * amplitude + Math.sin(x * 0.016 - time * 0.0014) * amplitude * 0.34;
      const y = centerY + wave + offset - 26;
      if (x === -40) context.moveTo(x, y);
      else context.lineTo(x, y);
    }
    for (let x = width + 40; x >= -40; x -= 18) {
      const wave = Math.sin(x * 0.008 + time * 0.001 + layer * 0.9) * amplitude + Math.sin(x * 0.016 - time * 0.0014) * amplitude * 0.34;
      const y = centerY + wave + offset + 52 + Math.sin(x * 0.011 + layer) * 18;
      context.lineTo(x, y);
    }
    context.closePath();
    context.fillStyle = gradient;
    context.fill();
  }

  context.restore();
  animationFrame = requestAnimationFrame(drawRibbon);
}

resizeCanvas();
drawRibbon();
window.addEventListener('resize', resizeCanvas);
window.addEventListener('beforeunload', () => cancelAnimationFrame(animationFrame));
'''

for filename, html in pages.items():
    Path(filename).write_text(html, encoding='utf-8')

Path('styles.css').write_text(styles, encoding='utf-8')
Path('script.js').write_text(script, encoding='utf-8')

print('All pages, CSS, and JS rewritten successfully.')
