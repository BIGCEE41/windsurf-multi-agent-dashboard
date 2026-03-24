# 🧠 Windsurf Multi-Agent Research Dashboard

An intelligent multi-agent research system that leverages AI to analyze complex questions through a collaborative pipeline of specialized agents.

![Dashboard Screenshot](https://via.placeholder.com/800x400/1e293b/ffffff?text=Multi-Agent+Research+Dashboard+Screenshot)

## ✨ Features

- 🤖 **Multi-Agent Architecture**: Researcher → Summarizer → Critic pipeline
- 🧠 **Vector Memory System**: Persistent context and learning across conversations
- 🌐 **Real-time Web Interface**: Interactive dashboard with live agent visualization
- ⚡ **WebSocket Communication**: Real-time updates and streaming responses
- 🔍 **Smart Search Integration**: Web search capabilities for research queries
- 📊 **Visual Agent Tracking**: Graph visualization of agent execution flow
- 💾 **Context Retention**: Agents maintain memory of past interactions

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Researcher    │───▶│   Summarizer    │───▶│     Critic      │
│                 │    │                 │    │                 │
│ • Web Search    │    │ • Structuring   │    │ • Quality Review│
│ • Fact Finding  │    │ • Draft Answer  │    │ • Improvements  │
│ • Memory Store  │    │ • Memory Store  │    │ • Memory Store  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         └───────────────────────┼───────────────────────┘
                                 │
                    ┌─────────────────┐
                    │  Vector Memory  │
                    │                 │
                    │ • Embeddings    │
                    │ • Similarity    │
                    │ • Context       │
                    └─────────────────┘
```

## 🚀 Tech Stack

### Backend
- **FastAPI**: High-performance web framework
- **LangChain**: AI agent orchestration
- **OpenAI GPT**: Language model integration
- **NumPy**: Vector operations for memory
- **WebSockets**: Real-time communication

### Frontend
- **Vanilla JavaScript**: Clean, lightweight implementation
- **Vis.js**: Interactive graph visualization
- **HTML5/CSS3**: Modern responsive design

### Infrastructure
- **Uvicorn**: ASGI server
- **Python 3.13**: Runtime environment
- **Vector Memory**: Embedding-based storage

## 📦 Installation

### Prerequisites
- Python 3.13+
- OpenAI API key

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/BIGCEE41/windsurf-multi-agent-dashboard.git
cd windsurf-multi-agent-dashboard
```

2. **Create virtual environment**
```bash
python -m venv .venv
```

3. **Activate virtual environment**

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Configure environment variables**
```bash
# Copy .env file and add your OpenAI API key
# OPENAI_API_KEY=your_openai_api_key_here
# MODEL_NAME=gpt-4o-mini
```

6. **Start the application**
```bash
uvicorn main:app --reload
```

7. **Access the dashboard**
Open your browser and navigate to:
```
http://localhost:8000/ui/index.html
```

## 🎯 Usage

1. **Enter your research question** in the input field
2. **Click "Run"** to start the multi-agent analysis
3. **Watch the agents work** in real-time:
   - 🔵 **Researcher**: Gathers information and extracts key facts
   - 🟢 **Summarizer**: Creates structured draft answers
   - 🔴 **Critic**: Reviews and improves the final response
4. **View the final answer** in the details panel

## 🧠 How It Works

### Agent Pipeline
1. **Researcher Agent**: Performs web search, extracts relevant information, and stores findings in vector memory
2. **Summarizer Agent**: Structures the research into a coherent draft answer using memory context
3. **Critic Agent**: Reviews the draft for quality, identifies gaps, and provides improved final answer

### Vector Memory System
- Each agent output is converted to embeddings
- Similarity search retrieves relevant past conversations
- Context is passed to subsequent agents for continuity
- Enables learning and improvement over time

### Real-time Communication
- WebSocket connections provide instant updates
- Graph visualization shows agent execution flow
- Timeline displays step-by-step progress
- Details panel shows agent outputs

## 🔧 Configuration

### Environment Variables
```env
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4o-mini
```

### Customization
- Modify agent prompts in `graph/nodes.py`
- Adjust memory settings in `vector_memory.py`
- Customize UI in `web/` directory
- Configure search tools in `graph/tools.py`

## 📊 API Endpoints

### Graph Structure
```http
GET /graph
```
Returns the agent graph structure for visualization.

### WebSocket Execution
```http
WS /ws/run
```
Real-time agent execution with streaming updates.

### Static Files
```http
GET /ui/*
```
Serves the web interface.

## 🧪 Testing

### Run the example query
```
"how does reinforcement learning differ from supervised learning?"
```

### Test individual components
```bash
# Test vector memory
python vector_memory.py

# Test agent imports
python -c "from graph.nodes import node_researcher; print('✅ Agents working')"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📈 Future Enhancements

- [ ] Support for multiple LLM providers
- [ ] Advanced memory management with persistence
- [ ] Agent customization and configuration
- [ ] Export functionality for research results
- [ ] Integration with academic databases
- [ ] Collaborative research features

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **LangChain** for agent orchestration framework
- **OpenAI** for powerful language models
- **FastAPI** for the robust web framework
- **Vis.js** for interactive graph visualization

## 👨‍💻 About the Developer

Built by **[BIGCEE41]** as a demonstration of modern AI agent systems, vector memory integration, and real-time web applications.

---

**🚀 Ready to revolutionize your research workflow?**  
**Install now and experience the power of multi-agent AI collaboration!**