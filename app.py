import streamlit as st

st.set_page_config(
    page_title="Proyecto CAPM",
    page_icon="📊",
    layout="centered"
)

# Estilos personalizados
st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #BFE9FF;
}

div.stButton > button:first-child {
    background-color: #FF6B00;
    color: white;
    font-size: 16px;
    font-weight: bold;
    border-radius: 10px;
    border: none;
    padding: 0.6rem 1.2rem;
}

div.stButton > button:first-child:hover {
    background-color: #E65F00;
    color: white;
}

.resultado {
    background-color: black;
    color: white;
    padding: 20px;
    border-radius: 12px;
    font-size: 24px;
    font-weight: bold;
    text-align: center;
    margin-top: 20px;
}

.success-box {
    background-color: #00A651;
    color: white;
    padding: 12px;
    border-radius: 10px;
    font-weight: bold;
    text-align: center;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("📈 Calculadora CAPM")
st.write("Modelo de valoración de activos financieros (CAPM)")

# Sidebar
st.sidebar.header("Parámetros")

risk_free = st.sidebar.number_input(
    "Tasa libre de riesgo (%)",
    min_value=0.0,
    max_value=100.0,
    value=5.0,
    step=0.1
)

beta = st.sidebar.number_input(
    "Beta",
    min_value=0.0,
    max_value=10.0,
    value=1.2,
    step=0.1
)

market_return = st.sidebar.number_input(
    "Rendimiento de mercado (%)",
    min_value=0.0,
    max_value=100.0,
    value=10.0,
    step=0.1
)

# Botón
if st.button("Correr cálculo"):

    capm = risk_free + beta * (market_return - risk_free)

    st.markdown(
        f"""
        <div class="resultado">
            Rendimiento esperado CAPM: {capm:.2f}%
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="success-box">
            ✅ Cálculo realizado exitosamente
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.info("Completa los parámetros y presiona el botón para ejecutar el cálculo.")
