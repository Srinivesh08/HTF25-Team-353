# 🔍 Advanced Crowd-Powered Fact-Checking Platform

A comprehensive fact-checking platform built with Streamlit, MySQL, and AI integration for combating misinformation through community collaboration.

## 🚀 Features

### Core Features
- **User Authentication** - Secure login/registration system
- **Claim Submission** - Submit claims with evidence and categorization
- **Community Voting** - Upvote/downvote claims with credibility scoring
- **Discussion Threads** - Collaborative discussions on claims
- **AI-Powered Analysis** - Automated sentiment analysis and fact-checking

### Advanced Features
- **🎮 Gamification System** - Points, badges, and leaderboards
- **🔍 Tiered Verification** - Multi-level claim verification (Unverified → Partially Verified → Verified/Debunked)
- **🤖 AI Integration** - Sentiment analysis, bias detection, source credibility ranking
- **📚 Evidence Database** - Collaborative evidence collection and sharing
- **🏆 Expert System** - Expert user privileges with weighted votes
- **📊 Analytics Dashboard** - Trending claims and misinformation patterns
- **🔍 Real-time Fact-Checking** - Internet search with news source analysis

### Gamification & Incentives
- **Points System**: +10 claim submission, +5 voting, +50 verified evidence
- **Badge Levels**: 
  - 🌱 Newcomer (0-49 points)
  - 🔍 Investigator (50-99 points)
  - 🏅 Truth Seeker (100-499 points)
  - 🔍 Evidence Expert (500-999 points)
  - 🏆 Fact Master (1000+ points)
- **Leaderboards**: Global rankings and community recognition

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python, FastAPI (for complex endpoints)
- **Database**: MySQL
- **AI/ML**: Hugging Face Transformers
- **Authentication**: Streamlit-Authenticator, Auth0
- **Cloud**: AWS (EC2, S3, Lambda, RDS)
- **Caching**: Redis
- **Security**: Input sanitization, rate limiting, HTTPS

## 📋 Prerequisites

- Python 3.8+
- MySQL 8.0+
- Redis (optional, for caching)
- AWS Account (for deployment)

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone <repository-url>
cd fact-checking-platform
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Database Setup
```sql
-- Create database
CREATE DATABASE factcheck_db;

-- Update connection details in app.py or use environment variables
```

### 4. Environment Variables
Create a `.env` file:
```env
MYSQL_HOST=localhost
MYSQL_USER=your_username
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=factcheck_db
NEWSAPI_KEY=your_newsapi_key
OPENAI_API_KEY=your_openai_key
```

### 5. Run Application
```bash
streamlit run app.py
```

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    email VARCHAR(100),
    points INT DEFAULT 0,
    expert BOOLEAN DEFAULT FALSE,
    council BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Claims Table
```sql
CREATE TABLE claims (
    id INT AUTO_INCREMENT PRIMARY KEY,
    claim_text TEXT NOT NULL,
    submitter_id INT,
    status ENUM('Unverified', 'Partially Verified', 'Verified', 'Debunked') DEFAULT 'Unverified',
    evidence TEXT,
    category VARCHAR(50),
    upvotes INT DEFAULT 0,
    downvotes INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    author VARCHAR(50),
    FOREIGN KEY (submitter_id) REFERENCES users(id)
);
```

### Evidence Table
```sql
CREATE TABLE evidence (
    evidence_id INT AUTO_INCREMENT PRIMARY KEY,
    claim_id INT,
    evidence_url TEXT,
    description TEXT,
    topic_tags VARCHAR(255),
    verifier_ids TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (claim_id) REFERENCES claims(id)
);
```

## 🎯 Usage Guide

### For Users
1. **Register/Login** - Create account or login
2. **Submit Claims** - Add claims with evidence
3. **Vote on Claims** - Help verify community submissions
4. **Earn Points** - Build reputation through contributions
5. **Climb Leaderboard** - Compete with other fact-checkers

### For Experts
- Expert accounts have 5x voting weight
- Can fast-track claim verification
- Access to advanced moderation tools

### For Administrators
- User management and moderation
- System analytics and monitoring
- Expert user designation

## 🔧 Configuration

### AI Models
The platform uses Hugging Face models for:
- Sentiment analysis (BERT-based)
- Text summarization (BART)
- Bias detection

### API Integrations
- **NewsAPI** - News source verification
- **Wikipedia API** - Fact cross-referencing
- **Social Media APIs** - Claim tracking

## 🚀 Deployment

### AWS Deployment
1. **EC2 Instance** - t2.micro for application hosting
2. **RDS MySQL** - Database hosting
3. **S3 Bucket** - File storage
4. **ElastiCache** - Redis caching
5. **Lambda Functions** - Serverless tasks

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 🧪 Testing

Run tests with pytest:
```bash
pytest tests/
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Contact the development team
- Check the documentation wiki

## 🔮 Roadmap

- [ ] Mobile app development
- [ ] Blockchain integration for immutable records
- [ ] Advanced AI models for fact-checking
- [ ] Multi-language support
- [ ] API marketplace for developers
- [ ] Partnership integrations with news outlets

---

**Built with ❤️ for truth and transparency**