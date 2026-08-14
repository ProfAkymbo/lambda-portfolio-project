def lambda_handler(event, context):
    # Your HTML content wrapped inside a triple-quoted Python string
    html_content = """
    <!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Kella — Junior Cloud Engineer</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Inter:wght@400;500;600&display=swap');

  :root{
    --bg: #0B1120;
    --panel: #131A33;
    --panel-hi: #1B2447;
    --line: #2A335C;
    --text: #F2F4FF;
    --muted: #9AA3C7;

    --compute: #FF9900;   /* EC2 / Lambda orange */
    --storage: #2EE6A6;   /* S3 green */
    --network: #8B5CF6;   /* VPC purple */
    --database: #3B82F6;  /* RDS blue */
    --monitor: #F472B6;   /* CloudWatch pink */

    --display: 'Space Grotesk', sans-serif;
    --mono: 'IBM Plex Mono', monospace;
    --body: 'Inter', sans-serif;
  }

  *{ box-sizing: border-box; margin:0; padding:0; }

  html{ scroll-behavior: smooth; }

  body{
    background: var(--bg);
    color: var(--text);
    font-family: var(--body);
    line-height: 1.6;
    overflow-x: hidden;
  }

  body::before{
    content: '';
    position: fixed;
    inset: 0;
    background:
      radial-gradient(circle at 15% 10%, rgba(255,153,0,0.10), transparent 40%),
      radial-gradient(circle at 85% 20%, rgba(139,92,246,0.12), transparent 40%),
      radial-gradient(circle at 50% 90%, rgba(46,230,166,0.08), transparent 45%);
    pointer-events: none;
    z-index: 0;
  }

  .wrap{ max-width: 1080px; margin: 0 auto; padding: 0 32px; position: relative; z-index: 1; }

  a{ color: inherit; text-decoration: none; }

  /* ---------- nav ---------- */
  nav{
    position: sticky; top: 0; z-index: 50;
    backdrop-filter: blur(10px);
    background: rgba(11,17,32,0.75);
    border-bottom: 1px solid var(--line);
  }
  nav .wrap{ display:flex; align-items:center; justify-content:space-between; padding: 18px 32px; }
  .logo{ font-family: var(--mono); font-size: 15px; letter-spacing: 0.02em; }
  .logo span{ color: var(--compute); }
  .navlinks{ display:flex; gap: 28px; font-family: var(--mono); font-size: 13px; color: var(--muted); }
  .navlinks a:hover{ color: var(--text); }

  /* ---------- hero ---------- */
  header.hero{ padding: 96px 0 64px; position: relative; }
  .eyebrow{
    font-family: var(--mono); font-size: 13px; color: var(--compute);
    letter-spacing: 0.08em; text-transform: uppercase;
    display:flex; align-items:center; gap:10px; margin-bottom: 22px;
  }
  .eyebrow::before{
    content:''; width:8px; height:8px; border-radius:50%;
    background: var(--storage); box-shadow: 0 0 0 4px rgba(46,230,166,0.15);
    animation: pulse 2.4s ease-in-out infinite;
  }
  @keyframes pulse{ 0%,100%{ opacity:1; } 50%{ opacity:0.4; } }

  h1{
    font-family: var(--display); font-weight: 700;
    font-size: clamp(2.4rem, 5.5vw, 4.2rem);
    line-height: 1.05; letter-spacing: -0.02em;
    margin-bottom: 20px;
  }
  h1 .grad{
    background: linear-gradient(90deg, var(--compute), var(--monitor) 55%, var(--network));
    -webkit-background-clip: text; background-clip:text; color: transparent;
  }
  .hero-sub{ font-size: 1.15rem; color: var(--muted); max-width: 560px; margin-bottom: 36px; }

  .cta-row{ display:flex; gap: 14px; flex-wrap: wrap; margin-bottom: 64px; }
  .btn{
    font-family: var(--mono); font-size: 13.5px; padding: 12px 22px;
    border-radius: 8px; border: 1px solid var(--line);
    display:inline-flex; align-items:center; gap:8px;
    transition: transform .15s ease, border-color .15s ease, background .15s ease;
  }
  .btn:hover{ transform: translateY(-2px); border-color: var(--compute); }
  .btn.primary{ background: var(--compute); color: #14100A; border-color: var(--compute); font-weight:600; }
  .btn.primary:hover{ background:#ffb238; }

  /* ---------- service map (signature element) ---------- */
  .map{
    position: relative; width: 100%; height: 260px;
    border: 1px solid var(--line); border-radius: 16px;
    background: linear-gradient(180deg, var(--panel), var(--bg));
    overflow: hidden;
  }
  .map svg{ width:100%; height:100%; display:block; }
  .node-label{ font-family: var(--mono); font-size: 10.5px; fill: var(--muted); }
  .node-tag{ font-family: var(--mono); font-size: 9px; fill: var(--muted); opacity: 0.7; }
  .edge{ stroke: var(--line); stroke-width: 1.4; stroke-dasharray: 4 5; }
  .edge-flow{ stroke-dasharray: 4 5; animation: dash 3s linear infinite; }
  @keyframes dash{ to{ stroke-dashoffset: -18; } }

  /* ---------- section shell ---------- */
  section{ padding: 72px 0; border-top: 1px solid var(--line); position: relative; }
  .section-head{ display:flex; align-items:baseline; gap:14px; margin-bottom: 40px; }
  .section-tag{ font-family: var(--mono); font-size: 12px; color: var(--muted); }
  h2{ font-family: var(--display); font-size: 1.8rem; font-weight: 600; }

  /* ---------- about ---------- */
  .about-grid{ display:grid; grid-template-columns: 1.3fr 1fr; gap: 48px; align-items:start; }
  .about-grid p{ color: var(--muted); margin-bottom: 16px; font-size: 1.02rem; }
  .about-grid p b{ color: var(--text); font-weight: 600; }
  .facts{ display:grid; gap: 14px; }
  .fact{
    border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px;
    background: var(--panel);
    border-left: 3px solid var(--network);
  }
  .fact .k{ font-family: var(--mono); font-size: 11px; color: var(--muted); text-transform: uppercase; letter-spacing: .06em; }
  .fact .v{ font-family: var(--display); font-size: 1.05rem; margin-top: 4px; }

  /* ---------- skills ---------- */
  .skill-groups{ display:grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 20px; }
  .skill-card{
    border: 1px solid var(--line); border-radius: 12px; padding: 20px;
    background: var(--panel);
  }
  .skill-card .cat{
    font-family: var(--mono); font-size: 12px; letter-spacing: .05em;
    text-transform: uppercase; margin-bottom: 14px; display:flex; align-items:center; gap:8px;
  }
  .dot{ width:9px; height:9px; border-radius:50%; display:inline-block; }
  .chips{ display:flex; flex-wrap:wrap; gap: 8px; }
  .chip{
    font-family: var(--mono); font-size: 12px; padding: 6px 11px;
    border-radius: 20px; border: 1px solid var(--line); color: var(--muted);
    transition: border-color .15s ease, color .15s ease;
  }
  .skill-card:hover .chip{ color: var(--text); }

  /* ---------- projects ---------- */
  .projects{ display:grid; grid-template-columns: repeat(auto-fit, minmax(280px,1fr)); gap: 22px; }
  .project{
    border: 1px solid var(--line); border-radius: 14px; overflow:hidden;
    background: var(--panel); display:flex; flex-direction:column;
    transition: transform .18s ease, border-color .18s ease;
  }
  .project:hover{ transform: translateY(-4px); border-color: var(--muted); }
  .project-top{ padding: 18px 20px; border-bottom:1px solid var(--line); display:flex; justify-content:space-between; align-items:center; }
  .project-top .tag{ font-family: var(--mono); font-size: 10.5px; padding:4px 9px; border-radius:6px; }
  .project-body{ padding: 18px 20px; flex:1; display:flex; flex-direction:column; gap:12px; }
  .project-body h3{ font-family: var(--display); font-size: 1.15rem; }
  .project-body p{ color: var(--muted); font-size: .95rem; }
  .project-stack{ display:flex; flex-wrap:wrap; gap:6px; margin-top: auto; }
  .project-stack span{ font-family: var(--mono); font-size: 10.5px; color: var(--muted); border:1px solid var(--line); border-radius:5px; padding:3px 7px; }
  .editme{ font-family: var(--mono); font-size: 11px; color: var(--monitor); }

  /* ---------- certifications ---------- */
  .certs{ display:flex; flex-wrap:wrap; gap: 16px; }
  .cert{
    flex: 1 1 220px; border: 1px dashed var(--line); border-radius: 12px;
    padding: 20px; background: var(--panel);
  }
  .cert .status{ font-family: var(--mono); font-size: 11px; color: var(--compute); text-transform:uppercase; letter-spacing:.05em; margin-bottom:8px; }
  .cert h4{ font-family: var(--display); font-size: 1.05rem; margin-bottom:6px; }
  .cert p{ color: var(--muted); font-size: .9rem; }

  /* ---------- contact ---------- */
  .contact-panel{
    border: 1px solid var(--line); border-radius: 16px; padding: 44px;
    background: linear-gradient(135deg, var(--panel), var(--panel-hi));
    text-align:center;
  }
  .contact-panel h2{ margin-bottom: 12px; }
  .contact-panel p{ color: var(--muted); margin-bottom: 30px; }
  .contact-links{ display:flex; justify-content:center; gap:14px; flex-wrap:wrap; }

  footer{ padding: 32px 0 48px; text-align:center; font-family: var(--mono); font-size: 12px; color: var(--muted); }

  @media (max-width: 760px){
    .about-grid{ grid-template-columns: 1fr; }
    .navlinks{ display:none; }
  }

  @media (prefers-reduced-motion: reduce){
    *{ animation: none !important; transition: none !important; }
  }

  :focus-visible{ outline: 2px solid var(--storage); outline-offset: 3px; }
</style>
</head>
<body>

<nav>
  <div class="wrap">
    <div class="logo">kella<span>@</span>cloud</div>
    <div class="navlinks">
      <a href="#about">about</a>
      <a href="#skills">skills</a>
      <a href="#projects">projects</a>
      <a href="#certs">certifications</a>
      <a href="#contact">contact</a>
    </div>
  </div>
</nav>

<div class="wrap">
  <header class="hero" id="top">
    <div class="eyebrow">status: open to junior new roles</div>
    <h1>profAkymbo —<br><span class="grad">Cloud DevOps Engineer</span>, building on AWS.</h1>
    <p class="hero-sub">I design, deploy, and troubleshoot cloud infrastructure — starting from the ground up with Linux, and working toward production-ready systems on AWS.</p>

    <div class="cta-row">
      <a class="btn primary" href="#contact">Get in touch</a>
      <a class="btn" href="#projects">View projects</a>
      <a class="btn" href="mailto:you@example.com">you@example.com <span class="editme">· edit me</span></a>
    </div>

    <div class="map">
      <svg viewBox="0 0 1000 260" preserveAspectRatio="xMidYMid meet">
        <!-- edges -->
        <line class="edge edge-flow" x1="150" y1="130" x2="330" y2="70"></line>
        <line class="edge edge-flow" x1="150" y1="130" x2="330" y2="190"></line>
        <line class="edge edge-flow" x1="330" y1="70" x2="530" y2="60"></line>
        <line class="edge edge-flow" x1="330" y1="190" x2="530" y2="200"></line>
        <line class="edge edge-flow" x1="530" y1="60" x2="720" y2="90"></line>
        <line class="edge edge-flow" x1="530" y1="200" x2="720" y2="170"></line>
        <line class="edge edge-flow" x1="720" y1="90" x2="880" y2="130"></line>
        <line class="edge edge-flow" x1="720" y1="170" x2="880" y2="130"></line>

        <!-- user / client -->
        <circle cx="150" cy="130" r="26" fill="none" stroke="#9AA3C7" stroke-width="1.5"></circle>
        <text x="150" y="135" text-anchor="middle" class="node-label" fill="#9AA3C7">client</text>

        <!-- CloudFront -->
        <circle cx="330" cy="70" r="24" fill="var(--network)" fill-opacity="0.18" stroke="var(--network)" stroke-width="1.5"></circle>
        <text x="330" y="66" text-anchor="middle" class="node-label" fill="#C9BCFA">CDN</text>
        <text x="330" y="80" text-anchor="middle" class="node-tag">cloudfront</text>

        <!-- VPC -->
        <circle cx="330" cy="190" r="24" fill="var(--network)" fill-opacity="0.18" stroke="var(--network)" stroke-width="1.5"></circle>
        <text x="330" y="186" text-anchor="middle" class="node-label" fill="#C9BCFA">VPC</text>
        <text x="330" y="200" text-anchor="middle" class="node-tag">networking</text>

        <!-- EC2 -->
        <circle cx="530" cy="60" r="24" fill="var(--compute)" fill-opacity="0.2" stroke="var(--compute)" stroke-width="1.5"></circle>
        <text x="530" y="56" text-anchor="middle" class="node-label" fill="#FFCC80">EC2</text>
        <text x="530" y="70" text-anchor="middle" class="node-tag">compute</text>

        <!-- Lambda -->
        <circle cx="530" cy="200" r="24" fill="var(--compute)" fill-opacity="0.2" stroke="var(--compute)" stroke-width="1.5"></circle>
        <text x="530" y="196" text-anchor="middle" class="node-label" fill="#FFCC80">λ</text>
        <text x="530" y="210" text-anchor="middle" class="node-tag">lambda</text>

        <!-- RDS -->
        <circle cx="720" cy="90" r="24" fill="var(--database)" fill-opacity="0.2" stroke="var(--database)" stroke-width="1.5"></circle>
        <text x="720" y="86" text-anchor="middle" class="node-label" fill="#93C5FD">RDS</text>
        <text x="720" y="100" text-anchor="middle" class="node-tag">database</text>

        <!-- S3 -->
        <circle cx="720" cy="170" r="24" fill="var(--storage)" fill-opacity="0.2" stroke="var(--storage)" stroke-width="1.5"></circle>
        <text x="720" y="166" text-anchor="middle" class="node-label" fill="#7CF0C8">S3</text>
        <text x="720" y="180" text-anchor="middle" class="node-tag">storage</text>

        <!-- CloudWatch -->
        <circle cx="880" cy="130" r="26" fill="var(--monitor)" fill-opacity="0.2" stroke="var(--monitor)" stroke-width="1.5"></circle>
        <text x="880" y="126" text-anchor="middle" class="node-label" fill="#FBB6D9">watch</text>
        <text x="880" y="140" text-anchor="middle" class="node-tag">monitoring</text>
      </svg>
    </div>
  </header>

  <section id="about">
    <div class="section-head">
      <span class="section-tag">01</span>
      <h2>About</h2>
    </div>
    <div class="about-grid">
      <div>
        <p>I'm a <b>Cloud DevOps engineer</b> focused on AWS, coming up through the fundamentals rather than skipping to the shortcuts. My path started with <b>Linux</b> — setting up Ubuntu via WSL, working through BIOS and virtualization issues, and building real command-line fluency before layering cloud services on top.</p>
        <p>I like understanding <b>why</b> a system works, not just which button to click — so I spend time in the terminal, read the docs before the tutorial, and rebuild things until they make sense.</p>
        <p><span class="editme">[Edit me]</span> Add a sentence here about what kind of team or role you're looking for.</p>
      </div>
      <div class="facts">
        <div class="fact"><div class="k">Focus</div><div class="v">AWS</div></div>
        <div class="fact"><div class="k">Foundation</div><div class="v">Linux · WSL · Ubuntu</div></div>
        <div class="fact"><div class="k">Level</div><div class="v">Junior / early career</div></div>
        <div class="fact"><div class="k">Based in</div><div class="v"><span class="editme">[Edit me — city]</span></div></div>
      </div>
    </div>
  </section>

  <section id="skills">
    <div class="section-head">
      <span class="section-tag">02</span>
      <h2>Skills</h2>
    </div>
    <div class="skill-groups">
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:var(--compute)"></span>Compute</div>
        <div class="chips">
          <span class="chip">EC2</span>
          <span class="chip">Lambda</span>
          <span class="chip">Auto Scaling</span>
        </div>
      </div>
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:var(--storage)"></span>Storage</div>
        <div class="chips">
          <span class="chip">S3</span>
          <span class="chip">EBS</span>
        </div>
      </div>
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:var(--network)"></span>Networking</div>
        <div class="chips">
          <span class="chip">VPC</span>
          <span class="chip">Route 53</span>
          <span class="chip">CloudFront</span>
        </div>
      </div>
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:var(--database)"></span>Database</div>
        <div class="chips">
          <span class="chip">RDS</span>
          <span class="chip">DynamoDB</span>
        </div>
      </div>
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:var(--monitor)"></span>Monitoring</div>
        <div class="chips">
          <span class="chip">CloudWatch</span>
          <span class="chip">IAM</span>
        </div>
      </div>
      <div class="skill-card">
        <div class="cat"><span class="dot" style="background:#9AA3C7"></span>Foundations</div>
        <div class="chips">
          <span class="chip">Linux</span>
          <span class="chip">Bash</span>
          <span class="chip">Git</span>
        </div>
      </div>
    </div>
  </section>

  <section id="projects">
    <div class="section-head">
      <span class="section-tag">03</span>
      <h2>Projects</h2>
    </div>
    <div class="projects">
      <div class="project">
        <div class="project-top">
          <strong>Linux Foundations</strong>
          <span class="tag" style="background:rgba(154,163,199,0.15); color:#C6CCE6;">in progress</span>
        </div>
        <div class="project-body">
          <h3>Ubuntu on WSL — from bare setup to daily driver</h3>
          <p>Set up Ubuntu via WSL on a Windows ThinkPad, troubleshooting virtualization and BIOS configuration along the way, and have been building command-line fluency since.</p>
          <div class="project-stack"><span>Linux</span><span>WSL</span><span>Bash</span></div>
        </div>
      </div>
      <div class="project">
        <div class="project-top">
          <strong><span class="editme">[Edit me] Project name</span></strong>
          <span class="tag" style="background:rgba(255,153,0,0.15); color:#FFCC80;">AWS</span>
        </div>
        <div class="project-body">
          <h3>Add your first AWS build here</h3>
          <p class="editme">e.g. "Deployed a static site to S3 + CloudFront" or "Provisioned an EC2 instance and configured a security group." Swap in the real details.</p>
          <div class="project-stack"><span>S3</span><span>CloudFront</span></div>
        </div>
      </div>
      <div class="project">
        <div class="project-top">
          <strong><span class="editme">[Edit me] Project name</span></strong>
          <span class="tag" style="background:rgba(139,92,246,0.15); color:#C9BCFA;">networking</span>
        </div>
        <div class="project-body">
          <h3>Add a networking or IaC project here</h3>
          <p class="editme">e.g. "Built a custom VPC with public/private subnets" or "Wrote a small Terraform module for X."</p>
          <div class="project-stack"><span>VPC</span><span>Terraform</span></div>
        </div>
      </div>
    </div>
  </section>

  <section id="certs">
    <div class="section-head">
      <span class="section-tag">04</span>
      <h2>Certifications</h2>
    </div>
    <div class="certs">
      <div class="cert">
        <div class="status">studying</div>
        <h4>AWS Certified Cloud Practitioner</h4>
        <p class="editme">[Edit me] Update with your real status, or swap for the cert you're pursuing.</p>
      </div>
      <div class="cert">
        <div class="status">planned</div>
        <h4>AWS Certified Solutions Architect — Associate</h4>
        <p class="editme">[Edit me] Add a target date, or remove if not applicable.</p>
      </div>
    </div>
  </section>

  <section id="contact">
    <div class="contact-panel">
      <h2>Let's build something.</h2>
      <p>Open to junior cloud engineer roles and internships. Reach out below.</p>
      <div class="contact-links">
        <a class="btn primary" href="mailto:you@example.com">Email <span class="editme">· you@example.com</span></a>
        <a class="btn" href="https://linkedin.com/in/yourname" target="_blank" rel="noopener">LinkedIn <span class="editme">· edit me</span></a>
        <a class="btn" href="https://github.com/yourusername" target="_blank" rel="noopener">GitHub <span class="editme">· edit me</span></a>
      </div>
    </div>
  </section>

  <footer>
    built by Kella · updated 2026
  </footer>
</div>

</body>
</html>

    """

    # Return the content with the text/html header
    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "text/html"
        },
        "body": html_content
    }
