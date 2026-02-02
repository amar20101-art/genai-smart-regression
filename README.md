# GenAI-Based Smart Regression Test Selection

## Overview
This project demonstrates a **GenAI-enabled intelligent regression test selection system**
designed to optimize hotfix validation in CI/CD pipelines.

Instead of executing large regression suites, the system analyzes Jira hotfix defects,
applies governance rules, and uses semantic AI to identify the most relevant test cases.

This solution is framework-agnostic, CI/CD-friendly, and reusable across QE projects.

---

## Problem Statement
Hotfix regressions are often slow and inefficient due to:
- Over-reliance on large regression suites
- Manual test selection
- Lack of context-aware automation

---

## Solution Highlights
- Jira-driven defect analysis
- Rule-based test governance
- GenAI-powered semantic similarity
- CI/CD-ready output
- No application code changes required

---

## Architecture
1. Fetch hotfix defects from Jira using JQL
2. Restrict test scope using project-to-test rules
3. Rank valid tests using semantic embeddings
4. Select top-N tests for regression
5. Pass results to CI/CD pipelines dynamically

---

## Tech Stack
- Python
- Sentence Transformers (MiniLM)
- Jira REST API
- Pandas / NumPy
- CI/CD (Jenkins / GitHub Actions / Azure DevOps)

---

## Use Cases
- Hotfix validation
- Risk-based regression
- Intelligent CI optimization
- Enterprise QE acceleration

---

## Future Enhancements
- Learning-to-rank using execution history
- RAG over test failures and logs
- MCP-style CI orchestration
