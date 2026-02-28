import streamlit as st

# Configuração da Página
st.set_page_config(
    page_title="Portfólio | João Nogueira Clemente",
    page_icon="🤖",
    layout="wide",
)

# --- ESTILO CSS PERSONALIZADO ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    .project-card {
        background-color:gray ;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        margin-bottom: 20px;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (PERFIL E CONTATO) ---
with st.sidebar:
    st.image("https://github.com/Docas32.png", width=200) # Puxando sua foto do GitHub automaticamente
    st.title("João N. Clemente")
    st.write("📍 Curitiba, PR")
    st.write("📧 docasdocas33@gmail.com")
    st.write("🔗 [LinkedIn](https://www.linkedin.com/in/joão-noqueira-clemente)") 
    st.write("💻 [GitHub](https://github.com/Docas32)") 
    st.write("---")
    st.subheader("Idiomas")
    st.write("- **Português:** Nativo") 
    st.write("- **Inglês:** Avançado") 
    st.write("- **Mandarim:** Básico")

# --- HEADER / RESUMO ---
st.title("🚀 Engenheiro de Energias & Especialista em IA") 
st.subheader("Foco em Inteligência Artificial Aplicada à Indústria") 

st.markdown("""
Engenheiro com sólida base analítica em transição para Ciência de Dados e IA. 
Atualmente, pós-graduando na **UniSENAI SC**, desenvolvendo soluções de **LLM Engineering, Aprendizado de Maquina, RAG e Agentes de IA**.
""") 

st.write("---")

# --- COMPETÊNCIAS TÉCNICAS ---
st.header("🛠️ Arsenal Técnico")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### Linguagens")
    st.info("**Python (Avançado)**, SQL (Fundamental)") 

with col2:
    st.markdown("### IA & Dados")
    st.info("LLM Engineering, RAG, AI Agents, Machine Learning") 

with col3:
    st.markdown("### Dev & Ops")
    st.info("Streamlit, FastAPI, Git/GitHub, Pop!_OS, VS Code") 

st.write("---")

# --- PROJETOS EM DESTAQUE ---
st.header("📂 Projetos Relevantes (2026)")

# Projeto 1: Automador Jurídico
with st.container():
    st.markdown("""
    <div class="project-card">
        <h3>⚖️ Automador Jurídico</h3>
        <p>Aplicação full-stack para classificação e sumarização de documentos jurídicos.</p>
        <ul>
            <li><b>Tecnologias:</b> Google Gemini 2.5 Flash, LangChain, Streamlit.</li>
            <li><b>Destaque:</b> Processamento inteligente de PDFs para ganho de produtividade.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True) 

# Projeto 2: Lícita-Hunter
with st.container():
    st.markdown("""
    <div class="project-card">
        <h3>🔍 Lícita-Hunter</h3>
        <p>Sistema de análise automática de editais de licitação.</p>
        <ul>
            <li><b>Tecnologias:</b> Python e Multiprocessamento.</li>
            <li><b>Destaque:</b> Otimização de performance para análise de grandes volumes de texto.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True) 

# Projeto 3: 330 Dias de Código
with st.container():
    st.markdown("""
    <div class="project-card">
        <h3>📈 Projeto 330 Dias de Código</h3>
        <p>Compromisso diário de evolução técnica focado em Data Science e Engenharia de IA.</p>
        <ul>
            <li>Foco em senioridade técnica e consistência de código.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True) 

st.write("---")

# --- FORMAÇÃO E CERTIFICAÇÕES ---
st.header("🎓 Formação Acadêmica")
st.markdown("- **Pós-graduação em IA Aplicada à Indústria**, UniSENAI (Em andamento)") 
st.markdown("- **Bacharelado em Engenharia de Energias**") 

st.subheader("🏆 Certificações Chave")
cols = st.columns(2)
with cols[0]:
    st.markdown("- LLM Engineering & AI Agents Masterclass") 
    st.markdown("- Data Analysis with Python (freeCodeCamp)") 
with cols[1]:
    st.markdown("- Indústria 4.0: IA e Machine Learning (LinkedIn)") 
    st.markdown("- Big Data & Python Avançado") 

# Rodapé
st.markdown("---")
st.caption("Portfólio desenvolvido por João Nogueira Clemente utilizando Streamlit e Python.")