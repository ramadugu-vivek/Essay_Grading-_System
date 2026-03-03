# AutoGrade AI 🚀

An automated essay grading system that evaluates student submissions using NLP and provides instant feedback.

## 🌟 Features

- **Instant Grading**: Automated scoring based on Grammar, Coherence, Vocabulary, Structure, and Relevance.
- **AI Feedback**: Detailed strengths, weaknesses, and suggestions powered by OpenAI.
- **Student Dashboard**: History tracking and submission portal.
- **Teacher Portal**: Review student work and override grades manually.
- **Modern UI**: Dark/light mode, animated score reveals, and glassmorphism design.

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python 3.11), SQLAlchemy, PostgreSQL/SQLite.
- **NLP**: spaCy, OpenAI API.
- **Frontend**: React.js, Tailwind CSS, Lucide Icons.
- **Infrastructure**: Docker & Docker Compose.

## 🚀 Getting Started

### Prerequisites

- [Docker](https://www.docker.com/products/docker-desktop)
- [OpenAI API Key](https://platform.openai.com/)

### Installation & Run

1. **Clone the project**
2. **Setup Environment Variables**:
   Copy `.env.example` to `.env` and add your `OPENAI_API_KEY`.

   ```bash
   cp .env.example .env
   ```

3. **Run with Docker Compose**:

   ```bash
   docker-compose up --build
   ```

   - **Frontend**: `http://localhost:3000`
   - **Backend API**: `http://localhost:8000`
   - **API Docs**: `http://localhost:8000/docs`

### Manual Setup (Without Docker)

**Backend:**

1. `cd backend`
2. `python -m venv venv`
3. `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
4. `pip install -r requirements.txt`
5. `python -m spacy download en_core_web_md`
6. `uvicorn app.main:app --reload`

**Frontend:**

1. `cd frontend`
2. `npm install`
3. `npm run dev`

## 📊 Scoring Algorithm

The final score is calculated as:
`Final Score = (Grammar × 0.25) + (Coherence × 0.20) + (Vocabulary × 0.20) + (Structure × 0.15) + (Relevance × 0.20)`

- **Grammar**: Analyzed via token/error density.
- **Coherence**: Measured by sentence-to-sentence semantic similarity.
- **Vocabulary**: Type-Token Ratio (TTR) scaling.
- **Structure**: Paragraph count and length consistency.
- **Relevance**: Semantic similarity between the essay and the prompt/topic.
