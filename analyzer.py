"""Core logic: extract skills from text and compare resume vs job description."""
import re
from collections import Counter

SKILLS = {
    "Languages": {
        "Python": ["python"], "Java": ["java"], "JavaScript": ["javascript", "node.js", "nodejs"],
        "TypeScript": ["typescript"], "C++": ["c++"], "Go": ["golang"], "Scala": ["scala"],
    },
    "ML & Data": {
        "Machine Learning": ["machine learning", "ml"], "Deep Learning": ["deep learning"],
        "NLP": ["nlp", "natural language processing"], "Computer Vision": ["computer vision"],
        "TensorFlow": ["tensorflow"], "PyTorch": ["pytorch"], "Scikit-learn": ["scikit-learn", "sklearn"],
        "Pandas": ["pandas"], "NumPy": ["numpy"], "Data Analysis": ["data analysis", "data analytics"],
        "Data Visualization": ["data visualization", "matplotlib", "tableau", "power bi"],
        "Statistics": ["statistics", "statistical"], "LLMs": ["llm", "llms", "large language models", "generative ai"],
        "MLOps": ["mlops"], "Spark": ["spark", "pyspark"],
    },
    "Backend & APIs": {
        "REST APIs": ["rest", "restful", "rest api", "rest apis", "api development"],
        "Flask": ["flask"], "Django": ["django"], "FastAPI": ["fastapi"], "Spring Boot": ["spring boot"],
        "Microservices": ["microservices"], "GraphQL": ["graphql"],
    },
    "Databases": {
        "SQL": ["sql"], "MySQL": ["mysql"], "PostgreSQL": ["postgresql", "postgres"],
        "MongoDB": ["mongodb"], "Redis": ["redis"], "NoSQL": ["nosql"],
    },
    "Cloud & DevOps": {
        "AWS": ["aws", "amazon web services"], "Azure": ["azure"], "GCP": ["gcp", "google cloud"],
        "Docker": ["docker"], "Kubernetes": ["kubernetes", "k8s"], "CI/CD": ["ci/cd", "jenkins", "github actions"],
        "Linux": ["linux"],
    },
    "Testing": {
        "Unit Testing": ["unit testing", "unit tests", "pytest", "unittest", "junit"],
        "Test Automation": ["test automation", "selenium", "automation testing"],
        "API Testing": ["api testing", "postman"],
    },
    "Frontend": {
        "HTML/CSS": ["html", "css"], "React": ["react", "reactjs", "react.js"], "Angular": ["angular"],
    },
    "Tools & Practices": {
        "Git": ["git", "github", "gitlab"], "Agile": ["agile", "scrum"],
        "Data Structures & Algorithms": ["data structures", "algorithms", "dsa"],
        "OOP": ["oop", "object-oriented", "object oriented"], "System Design": ["system design"],
    },
    "Soft Skills": {
        "Communication": ["communication"], "Teamwork": ["teamwork", "collaboration", "collaborative"],
        "Problem Solving": ["problem solving", "problem-solving"],
    },
}

TIPS = {
    "Docker": ("Containers, images, Dockerfile, docker-compose", "Containerize one of your Flask/ML apps"),
    "Kubernetes": ("Pods, deployments, services (after Docker)", "Deploy a containerized app on minikube"),
    "AWS": ("EC2, S3, IAM, Lambda basics", "Host a model API on EC2 or Lambda"),
    "Azure": ("App Service, Blob Storage, Azure ML basics", "Deploy a small API on Azure App Service"),
    "GCP": ("Compute Engine, Cloud Storage, Cloud Run", "Deploy an app on Cloud Run"),
    "PyTorch": ("Tensors, autograd, nn.Module, training loops", "Train an image or text classifier"),
    "TensorFlow": ("Keras API, tf.data, saving models", "Build and export a simple classifier"),
    "Deep Learning": ("Neural nets, CNNs, RNNs, transformers basics", "Fine-tune a small pretrained model"),
    "NLP": ("Tokenization, embeddings, transformers", "Build a text classifier or resume parser"),
    "LLMs": ("Prompting, embeddings, RAG basics", "Build a document Q&A app"),
    "MLOps": ("Experiment tracking, model serving, monitoring", "Track runs with MLflow and serve a model"),
    "Spark": ("DataFrames, transformations, PySpark", "Process a large CSV with PySpark"),
    "SQL": ("Joins, aggregations, window functions", "Write 30 queries on a sample database"),
    "PostgreSQL": ("Schemas, indexes, transactions", "Move a project's database to Postgres"),
    "MongoDB": ("Documents, queries, aggregation pipeline", "Store API data in MongoDB"),
    "Redis": ("Caching, TTL, data types", "Add caching to an API"),
    "FastAPI": ("Routes, Pydantic models, async, auth", "Rebuild one REST API in FastAPI"),
    "Django": ("Models, views, ORM, admin", "Build a CRUD app with auth"),
    "Flask": ("Routes, blueprints, SQLAlchemy", "Build a REST API with a database"),
    "REST APIs": ("HTTP methods, status codes, auth, versioning", "Design and document an API with Swagger"),
    "Microservices": ("Service boundaries, messaging, API gateway", "Split an app into two services"),
    "CI/CD": ("Pipelines, automated tests, deployments", "Add GitHub Actions to a repo"),
    "Linux": ("Shell, permissions, processes, bash scripts", "Automate a task with a bash script"),
    "Unit Testing": ("pytest fixtures, mocking, coverage", "Reach 80% coverage on a project"),
    "Test Automation": ("Selenium/Playwright, test frameworks", "Automate tests for a web app"),
    "API Testing": ("Postman collections, pytest + requests", "Write an automated API test suite"),
    "React": ("Components, hooks, state, fetching APIs", "Build a front end for your own API"),
    "System Design": ("Scaling, caching, load balancing, databases", "Design a URL shortener on paper"),
    "Data Structures & Algorithms": ("Arrays, trees, graphs, DP", "Solve 100 problems by topic"),
    "Statistics": ("Distributions, hypothesis tests, regression", "Do an A/B test analysis on a dataset"),
    "Data Visualization": ("Matplotlib/Seaborn, dashboards", "Build a dashboard for a public dataset"),
}


def _pattern(alias):
    return re.compile(r"(?<![A-Za-z0-9+#])" + re.escape(alias) + r"(?![A-Za-z0-9+#])", re.I)


_PATTERNS = {
    (cat, skill): [_pattern(a) for a in aliases]
    for cat, skills in SKILLS.items() for skill, aliases in skills.items()
}


def extract_skills(text):
    """Return Counter of {(category, skill): mentions}."""
    found = Counter()
    for key, pats in _PATTERNS.items():
        n = sum(len(p.findall(text)) for p in pats)
        if n:
            found[key] = n
    return found


def priority(count):
    return "High" if count >= 3 else "Medium" if count == 2 else "Low"


def analyze(resume_text, jd_text):
    jd, res = extract_skills(jd_text), extract_skills(resume_text)
    matched = [(k, c) for k, c in jd.items() if k in res]
    missing = sorted([(k, c) for k, c in jd.items() if k not in res], key=lambda x: -x[1])
    extra = [k for k in res if k not in jd]
    total = sum(jd.values())
    score = round(100 * sum(c for _, c in matched) / total) if total else 0
    roadmap = []
    for (cat, skill), c in missing:
        learn, project = TIPS.get(skill, (f"Fundamentals of {skill} from official docs",
                                          f"Build one small project using {skill}"))
        roadmap.append({"skill": skill, "category": cat, "priority": priority(c),
                        "mentions": c, "learn": learn, "project": project})
    return {"score": score, "matched": matched, "missing": missing, "extra": extra, "roadmap": roadmap}


def to_markdown(result):
    lines = [f"# Skill Gap Report\n\n**Match score:** {result['score']}%\n", "## Matched skills"]
    lines += [f"- {s} ({cat})" for (cat, s), _ in result["matched"]] or ["- None"]
    lines.append("\n## Learning roadmap (missing skills)")
    for r in result["roadmap"]:
        lines.append(f"- **{r['skill']}** [{r['priority']}] - Learn: {r['learn']}. Project: {r['project']}.")
    if not result["roadmap"]:
        lines.append("- No gaps found.")
    return "\n".join(lines)
