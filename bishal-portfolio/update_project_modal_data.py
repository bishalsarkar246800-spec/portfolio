with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "r") as f:
    js = f.read()

# Add spam_classifier and software_forge to caseStudyData
new_case_studies = """    spam_classifier: {
      tag: 'MACHINE LEARNING & NLP • 2026',
      title: 'Email / Spam Classifier — Real-Time ML Security Pipeline',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          An advanced machine learning and NLP-powered spam classification system designed to analyze incoming email streams, detect phishing attempts, and filter malicious payloads with sub-millisecond latency.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: var(--accent-cyan-pill); margin-bottom: 8px;">TECHNICAL HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Trained on 500k+ real-world email corpuses utilizing TF-IDF vectorization and Multinomial Naive Bayes / Transformer encoders.</li>
            <li>Achieved 99.2% classification accuracy with an extremely low false-positive rate (<0.08%).</li>
            <li>Real-time REST API endpoint built with FastAPI & Python for instant mobile inbox integration.</li>
          </ul>
        </div>
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px; flex-wrap: wrap;">
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Stack: Python, Scikit-Learn, FastAPI</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Role: ML Engineer & Developer</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Accuracy: 99.2%</span>
        </div>
      `
    },
    software_forge: {
      tag: 'DEVELOPER PLATFORM • 2026',
      title: 'SoftwareForge — Intelligent Collaborative Dev Platform',
      body: `
        <p style="font-size: 15px; line-height: 1.7; color: #e4e4dc; margin-bottom: 16px;">
          SoftwareForge is a comprehensive developer productivity suite unifying automated repository scaffolding, test matrix orchestrations, and live team contribution insights.
        </p>
        <div style="background: #14130e; border: 1px solid rgba(255,255,255,0.1); border-radius: 8px; padding: 18px; margin-bottom: 18px;">
          <h4 style="font-family: var(--font-mono); font-size: 12px; color: #34d399; margin-bottom: 8px;">TECHNICAL HIGHLIGHTS</h4>
          <ul style="padding-left: 20px; font-size: 13.5px; line-height: 1.8; color: #c4c3b8;">
            <li>Automated project scaffolding with modern microservices, Docker compose, and CI/CD pipelines.</li>
            <li>Real-time collaboration engine tracking active team sprints, commit graphs, and deploy status.</li>
            <li>Clean responsive dashboard built with modern full-stack frameworks and high-performance caching.</li>
          </ul>
        </div>
        <div style="display: flex; gap: 10px; font-family: var(--font-mono); font-size: 11px; flex-wrap: wrap;">
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Stack: React, Node.js, Docker, WebSockets</span>
          <span style="background: #24231b; padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(255,255,255,0.1);">Role: Full-Stack Architect</span>
        </div>
      `
    },"""

js = js.replace("loomflow: {", new_case_studies + "\n    loomflow: {")

with open("/Users/apple/.gemini/antigravity/scratch/robin-portfolio/app.js", "w") as f:
    f.write(js)

print("Updated app.js with spam_classifier and software_forge modal data")
