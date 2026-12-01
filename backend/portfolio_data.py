"""Structured resume facts and cross-referencing helpers for Akshith Srinivas."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

PROFILE: dict[str, Any] = {
    "name": "Akshith Srinivas",
    "location": "Chennai, Tamil Nadu",
    "phone": "+91 89257 45390",
    "email": "akshithsrinivas2005@gmail.com",
    "headline": "Computer Science undergraduate at VIT Chennai working on document intelligence, applied machine learning, and FastAPI + React systems.",
    "summary": (
        "Computer Science undergraduate at VIT Chennai (2027; 8.08/10 CGPA) with internship experience in "
        "Python automation, document processing using OCR and machine learning. Built data pipelines, evaluated "
        "ML models, and developed API-backed prototypes using FastAPI, Pydantic and React. Practical strengths "
        "across software development, data analytics, AI/ML and document intelligence, supported by project and "
        "leadership experience."
    ),
    "resume_filename": "Akshith_Srinivas_Resume.pdf",
    "photo_url": "/api/profile/photo",
    "profiles": [
        {
            "platform": "LinkedIn",
            "handle": "akshith-srinivas-60978a303",
            "url": "https://www.linkedin.com/in/akshith-srinivas-60978a303/",
        },
        {
            "platform": "GitHub",
            "handle": "akshithsrinivas23bce5078",
            "url": "https://github.com/akshithsrinivas23bce5078",
        },
        {
            "platform": "LeetCode",
            "handle": "u/akshithsrinivas",
            "url": "https://leetcode.com/u/akshithsrinivas/",
        },
        {
            "platform": "CodeChef",
            "handle": "akshithsrinivs",
            "url": "https://www.codechef.com/users/akshithsrinivs",
        },
        {
            "platform": "HackerRank",
            "handle": "akshithsrinivas1",
            "url": "https://www.hackerrank.com/profile/akshithsrinivas1",
        },
        {
            "platform": "NeetCode",
            "handle": "PhantomMewtwo182",
            "url": "https://neetcode.io/user/PhantomMewtwo182",
        },
    ],
}

ABOUT_DATA: dict[str, Any] = {
    "title": "About",
    "lead": (
        "I am a Computer Science and Engineering student at Vellore Institute of Technology, Chennai "
        "(graduating 2027, 8.08/10 CGPA) who enjoys building systems where messy real-world inputs have to become "
        "dependable, structured software."
    ),
    "paragraphs": [
        (
            "My recent work sits at the intersection of document processing, machine learning, and backend APIs. "
            "At IITM Pravartak Technologies, I built Python pipelines that classify legal and government PDFs by "
            "layout and quality, extract and validate headings, tables, and numbering against source documents, "
            "and emit structured JSONL chunks ready for NLP and RAG workflows."
        ),
        (
            "Earlier, during my Machine Learning internship at Feynn Labs Services, I worked across three retail "
            "datasets—cleaning transactional records, engineering temporal features, evaluating Random Forest and "
            "XGBoost regressors with 5-fold cross-validation, and segmenting over 1,450 customer records with K-Means "
            "and Gaussian Mixture Models."
        ),
        (
            "Outside internships, I like prototyping full-stack and systems ideas end to end: from an adaptive HCI "
            "prototype powered by PyTorch, Bayesian POMDP belief-state modeling, and FastAPI/Pydantic APIs, to an "
            "offline ESP32 learning portal hosted over local Wi-Fi without any cloud server."
        ),
    ],
    "focus_areas": [
        {
            "title": "Document Intelligence & RAG",
            "summary": (
                "OCR, PDF parsing and classification, layout quality checks, document validation against source files, "
                "JSONL chunking, FAISS retrieval, and GraphRAG pipelines."
            ),
            "related_page": "/projects.html?category=ai-ml",
            "related_label": "See extraction & ML projects",
        },
        {
            "title": "Machine Learning & Analytics",
            "summary": (
                "Demand and sales forecasting with Scikit-learn, Random Forest, and XGBoost; feature engineering "
                "and importance analysis; unsupervised clustering with K-Means and GMM."
            ),
            "related_page": "/experience.html",
            "related_label": "Read internship work",
        },
        {
            "title": "Backend APIs & Practical Systems",
            "summary": (
                "Type-safe services using FastAPI, Pydantic, and Flask paired with React or lightweight vanilla web "
                "interfaces, plus Embedded C web hosting on microcontrollers."
            ),
            "related_page": "/projects.html?category=fullstack",
            "related_label": "Explore full-stack projects",
        },
    ],
    "coursework": [
        "Algorithms",
        "DBMS",
        "Operating Systems",
        "Computer Networks",
        "Functional Programming",
        "Software Engineering",
    ],
}

EXPERIENCE_DATA: list[dict[str, Any]] = [
    {
        "slug": "iitm-pravartak",
        "role": "Document Processing & AI Data Engineering Intern",
        "organization": "IITM Pravartak Technologies",
        "period": "May – Jun 2026",
        "bullets": [
            "Built Python automation pipelines for PDF classification using OCR, preprocessing, validation and structured JSONL chunking for downstream NLP/RAG workflows.",
            "Classified legal and government PDFs by quality and layout, automated document segregation, and checked extracted text, headings, tables and numbering against source files.",
            "Developed web-scraping utilities to collect, organize and preprocess government documents.",
        ],
        "skills": [
            "Python",
            "OCR",
            "PDF Parsing and Classification",
            "Preprocessing",
            "Document Validation",
            "Chunking",
            "JSONL",
            "Web Scraping",
            "RAG",
            "NLP",
        ],
        "work_samples": [
            {
                "label": "Web Scraping",
                "url": "https://github.com/akshithsrinivas23bce5078/Web-Scraping",
                "note": "Utilities to collect, organize, and preprocess government documents.",
            },
            {
                "label": "Chunking 1",
                "url": "https://github.com/akshithsrinivas23bce5078/Chunking-1",
                "note": "Structured document chunking pipeline producing JSONL records for RAG.",
            },
            {
                "label": "Chunking 2",
                "url": "https://github.com/akshithsrinivas23bce5078/Chunking-2",
                "note": "Follow-on chunking workflow tailored for layout-aware PDF segmentation.",
            },
            {
                "label": "Validation",
                "url": "https://github.com/akshithsrinivas23bce5078/Validation",
                "note": "Verification checks comparing extracted text, headings, tables, and numbering against source PDFs.",
            },
        ],
    },
    {
        "slug": "feynn-labs",
        "role": "Machine Learning Intern",
        "organization": "Feynn Labs Services",
        "period": "Sep – Nov 2025",
        "bullets": [
            "Built demand- and sales-forecasting pipelines across three retail datasets using Scikit-learn and XGBoost; evaluated Random Forest and XGBoost regressors with 5-fold cross-validation.",
            "Cleaned transactional data with Pandas, handled missing values, engineered temporal features and analyzed feature importance; base and checkout price together accounted for nearly 45% of reported feature importance.",
            "Applied K-Means and Gaussian Mixture Models to segment 1,450+ customer records into four consumer groups.",
        ],
        "skills": [
            "Python",
            "Scikit-learn",
            "XGBoost",
            "Random Forest",
            "K-Means",
            "Gaussian Mixture Models",
            "Pandas",
            "NumPy",
            "SciPy",
            "Feature Engineering",
            "Model Evaluation",
        ],
        "work_samples": [
            {
                "label": "Task 1",
                "url": "https://github.com/akshithsrinivas23bce5078/Task-1",
                "note": "Retail data preprocessing, feature engineering, and exploratory ML workflow.",
            },
            {
                "label": "Task 2",
                "url": "https://github.com/akshithsrinivas23bce5078/Task-2",
                "note": "Demand and sales forecasting evaluated with Random Forest, XGBoost, and 5-fold cross-validation.",
            },
            {
                "label": "Task 3",
                "url": "https://github.com/akshithsrinivas23bce5078/Task-3",
                "note": "Customer segmentation across 1,450+ records using K-Means and Gaussian Mixture Models.",
            },
        ],
    },
]

PROJECTS_DATA: list[dict[str, Any]] = [
    {
        "slug": "self-healing-extraction",
        "title": "Self-Healing Semantic Extraction & Categorization Pipeline",
        "short_title": "Self-Healing Semantic Extraction",
        "status": "Academic Project — Design Stage",
        "is_open_source": False,
        "categories": ["ai-ml", "document-ai"],
        "summary": (
            "Architecting a local workflow to convert unstructured PDFs into validated structured records using OCR, "
            "semantic embeddings, vector retrieval and graph-backed context."
        ),
        "highlights": [
            "Architecting a local workflow to convert unstructured PDFs into validated structured records using OCR, semantic embeddings, vector retrieval and graph-backed context.",
            "Specifying confidence-aware candidate selection, constrained local LLM post-correction and schema validation to reduce extraction errors and malformed outputs.",
        ],
        "tech": ["Python", "PaddleOCR", "FAISS", "Neo4j", "GraphRAG", "Qwen2.5-3B"],
        "skills": ["Python", "OCR", "PDF Parsing and Classification", "Document Validation", "RAG", "NLP"],
        "repo_label": None,
        "repo_url": None,
    },
    {
        "slug": "project-echo",
        "title": "Project ECHO — Empathic Cognitive Hook Orchestrator",
        "short_title": "Project ECHO",
        "status": "Open Source",
        "is_open_source": True,
        "categories": ["ai-ml", "fullstack"],
        "summary": (
            "Adaptive HCI prototype estimating cognitive load and modeling user trust from keyboard and mouse signals, "
            "connected to a React interface through FastAPI and Pydantic APIs."
        ),
        "highlights": [
            "Built an adaptive HCI prototype to estimate cognitive load and model user trust from keyboard/mouse signals; extracted digraph latency and mouse trajectory features, applied Spearman correlation and Sigma-Lognormal modelling, and developed a Dual Stream Transformer (DSTER) for emotion classification.",
            "Implemented Bayesian POMDP belief-state modelling and connected an adaptation engine to a React interface through FastAPI/Pydantic APIs.",
        ],
        "tech": ["Python", "PyTorch", "FastAPI", "React", "POMDP", "Pydantic"],
        "skills": ["Python", "PyTorch", "FastAPI", "React", "Pydantic", "REST APIs", "Feature Engineering", "NLP"],
        "repo_label": "GitHub: Project ECHO",
        "repo_url": "https://github.com/akshithsrinivas23bce5078/Project-ECHO",
    },
    {
        "slug": "off-learn-esp32",
        "title": "Off-Learn — Offline Educational Website using ESP32",
        "short_title": "Off-Learn (ESP32)",
        "status": "Open Source",
        "is_open_source": True,
        "categories": ["embedded"],
        "summary": (
            "ESP32-hosted learning website running over local Wi-Fi without cloud hosting, supporting subject-based "
            "study-material upload, download, and local storage."
        ),
        "highlights": [
            "Built an ESP32-hosted learning website over local Wi-Fi without cloud hosting; implemented an Embedded C web server and subject-based study-material upload, download and local storage.",
        ],
        "tech": ["Embedded C", "Arduino IDE", "JavaScript", "HTML", "CSS"],
        "skills": ["C", "JavaScript", "HTML", "CSS", "Computer Networks"],
        "repo_label": "GitHub: Off-Learn Website",
        "repo_url": "https://github.com/akshithsrinivas23bce5078/Off-Learn-Education-Website",
    },
    {
        "slug": "expense-tracker",
        "title": "Expense Tracker — Personal Finance Web App",
        "short_title": "Expense Tracker",
        "status": "Open Source",
        "is_open_source": True,
        "categories": ["fullstack"],
        "summary": (
            "Full-stack personal finance web application with persistent income/expense records, input validation, "
            "and dynamically updated financial summaries."
        ),
        "highlights": [
            "Developed a full-stack expense tracker with persistent income/expense records, input validation and dynamically updated summaries.",
        ],
        "tech": ["Python", "HTML", "CSS", "JavaScript"],
        "skills": ["Python", "HTML", "CSS", "JavaScript", "DBMS"],
        "repo_label": "GitHub: Expense Tracker",
        "repo_url": "https://github.com/akshithsrinivas23bce5078/expense-tracker",
    },
]

SKILL_GROUPS: list[dict[str, Any]] = [
    {
        "id": "languages",
        "name": "Languages",
        "skills": ["Python", "Java", "C", "C++", "JavaScript", "SQL", "HTML", "CSS"],
    },
    {
        "id": "software-apis",
        "name": "Software & APIs",
        "skills": ["FastAPI", "Flask", "REST APIs", "Pydantic", "React", "Firebase", "Streamlit", "Git", "GitHub"],
    },
    {
        "id": "ai-ml",
        "name": "AI/ML & Analytics",
        "skills": [
            "PyTorch",
            "Scikit-learn",
            "XGBoost",
            "Random Forest",
            "K-Means",
            "Gaussian Mixture Models",
            "Pandas",
            "NumPy",
            "SciPy",
            "Feature Engineering",
            "Model Evaluation",
            "NLP",
            "Computer Vision",
        ],
    },
    {
        "id": "document-intelligence",
        "name": "Document Intelligence",
        "skills": [
            "OCR",
            "PDF Parsing and Classification",
            "Preprocessing",
            "Document Validation",
            "Chunking",
            "JSONL",
            "Web Scraping",
            "RAG",
        ],
    },
    {
        "id": "computer-science",
        "name": "Computer Science",
        "skills": [
            "Data Structures and Algorithms",
            "OOP",
            "DBMS",
            "Operating Systems",
            "Computer Networks",
            "Software Engineering",
        ],
    },
]

EDUCATION_DATA: list[dict[str, Any]] = [
    {
        "qualification": "B.Tech — Computer Science and Engineering",
        "institution": "Vellore Institute of Technology, Chennai",
        "year": "2027 (Expected)",
        "result": "8.08/10 CGPA",
    },
    {
        "qualification": "Class XII (CBSE)",
        "institution": "Sunshine Chennai Senior Secondary School",
        "year": "2023",
        "result": "86.4%",
    },
    {
        "qualification": "Class X (CBSE)",
        "institution": "Sunshine Chennai Senior Secondary School",
        "year": "2021",
        "result": "93.6%",
    },
]

CREDENTIALS_DATA: list[dict[str, Any]] = [
    {
        "issuer": "IAMNEO",
        "title": "Java Full Stack Developer",
        "detail": "Credential covering Java full-stack application development.",
    },
    {
        "issuer": "Feynn Labs",
        "title": "Machine Learning and Data Science Internship",
        "detail": "Completed applied forecasting, feature analysis, and clustering internship program.",
    },
]

LEADERSHIP_DATA: list[dict[str, Any]] = [
    {
        "role": "Secretary, Exordio VIT (Toastmasters Club)",
        "period": "Oct 2025 – Present",
        "highlights": "Presentation Mastery Level 1; Best Ah-Counter and Best Grammarian awards.",
    },
    {
        "role": "VIT Mathematics Club",
        "period": "Sep 2024 – Nov 2025",
        "highlights": "Marketing, event promotions and Vibrance '25 logistics; engaged 50+ participants.",
    },
]


def get_skill_evidence(skill_name: str) -> dict[str, list[dict[str, str]]]:
    """Return matching internships, projects, and coursework for a given skill."""
    needle = skill_name.strip().lower()
    internships: list[dict[str, str]] = []
    projects: list[dict[str, str]] = []

    for exp in EXPERIENCE_DATA:
        exp_tokens = [s.lower() for s in exp.get("skills", [])]
        if needle in exp_tokens or any(needle in b.lower() for b in exp["bullets"]):
            internships.append(
                {
                    "title": f"{exp['role']} — {exp['organization']}",
                    "period": exp["period"],
                    "href": "/experience.html",
                }
            )

    for proj in PROJECTS_DATA:
        proj_tokens = [s.lower() for s in proj.get("skills", []) + proj.get("tech", [])]
        if needle in proj_tokens or needle in proj["summary"].lower():
            projects.append(
                {
                    "title": proj["title"],
                    "status": proj["status"],
                    "href": "/projects.html",
                }
            )

    coursework = [c for c in ABOUT_DATA["coursework"] if needle in c.lower() or c.lower() in needle]
    return {
        "internships": internships,
        "projects": projects,
        "coursework": [{"title": c, "href": "/about.html"} for c in coursework],
    }


def get_enriched_skill_groups(query: str = "") -> list[dict[str, Any]]:
    """Return skill groups optionally filtered by substring, with cross-referenced evidence."""
    q = query.strip().lower()
    results: list[dict[str, Any]] = []
    for group in SKILL_GROUPS:
        items = []
        for skill in group["skills"]:
            if q and q not in skill.lower():
                continue
            evidence = get_skill_evidence(skill)
            items.append(
                {
                    "name": skill,
                    "evidence_count": len(evidence["internships"]) + len(evidence["projects"]) + len(evidence["coursework"]),
                    "evidence": evidence,
                }
            )
        if items or not q:
            group_copy = deepcopy(group)
            group_copy["items"] = items
            results.append(group_copy)
    return results
