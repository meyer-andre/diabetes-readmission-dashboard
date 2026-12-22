import pandas as pd
import plotly.express as px
import streamlit as st

st.header("Reinternação de pacientes com diabetes")

# Leitura e tratamento com cache: sem isso, cada clique relê o CSV inteiro.
@st.cache_data
def load_patients():
    diabetes_data = pd.read_csv("diabetes_hospitals.csv")

    # Só a primeira internação de cada paciente: reinternações repetidas
    # de poucos pacientes inflariam a taxa.
    unique_patients = diabetes_data.drop_duplicates(subset="patient_nbr")

    # Exclui óbito e hospice (discharge_disposition_id 11, 13, 14, 19, 20, 21):
    # quem morreu nunca reinterna e derrubaria a taxa.
    alive_unique_patients = unique_patients[
        ~unique_patients["discharge_disposition_id"].isin([11, 13, 14, 19, 20, 21])
    ].copy()

    return alive_unique_patients

alive_unique_patients = load_patients()

# Desafio extra: checkboxes no lugar de botões.
# Cada gráfico: 1 criar, 2 update_traces, 3 update_layout, 4 mostrar.

if st.checkbox("Histograma do tempo de internação"):
    # 1. Criar: contagem escrita nas barras (text_auto)
    histogram = px.histogram(
        alive_unique_patients,
        x="time_in_hospital",
        title="Distribuição do tempo de permanência hospitalar",
        labels={"time_in_hospital": "Tempo de internação (dias)"},
        text_auto=True
    )
    # 2. Traços: uma barra por dia, centrada no inteiro
    histogram.update_traces(xbins=dict(start=0.5, end=14.5, size=1))
    # 3. Layout: eixo x de 1 em 1, fundo branco
    histogram.update_layout(
        xaxis_dtick=1,
        yaxis_title="Quantidade de pacientes",
        bargap=0.1,
        template="plotly_white"
    )
    # 4. Mostrar
    st.plotly_chart(histogram)

if st.checkbox("Dispersão: visitas à emergência x taxa de reinternação"):
    # Agrupa por visitas à emergência (3 ou mais num grupo só, os demais
    # são pequenos demais) e calcula a taxa de reinternação <30 dias.
    emergency_groups = (
        alive_unique_patients
        .assign(
            emergency_group=alive_unique_patients["number_emergency"].clip(upper=3)
        )
        .groupby("emergency_group")
        .agg(
            total_patients=("readmitted", "size"),
            readmitted_under_30=("readmitted", lambda values: values.eq("<30").sum())
        )
        .reset_index()
        .assign(
            readmission_rate_pct_under_30=lambda x: (
                x["readmitted_under_30"] / x["total_patients"] * 100
            ).round(2)
        )
    )

    # 1. Criar: tamanho do ponto = pacientes, taxa escrita no ponto
    scatter = px.scatter(
        emergency_groups,
        x="emergency_group",
        y="readmission_rate_pct_under_30",
        size="total_patients",
        size_max=60,
        text="readmission_rate_pct_under_30",
        title="Taxa de reinternação em até 30 dias por visita à emergência no ano anterior",
        labels={
            "emergency_group": "Visitas à emergência no ano anterior",
            "readmission_rate_pct_under_30": "Taxa de reinternação em até 30 dias (%)",
            "total_patients": "Pacientes",
        },
    )
    # 2. Traços: taxa acima dos pontos, cor opaca igual ao histograma
    scatter.update_traces(textposition="top center", marker_opacity=1)
    # 3. Layout: fundo branco e rótulos do eixo x
    scatter.update_layout(template="plotly_white")
    scatter.update_xaxes(
        dtick=1,
        tickvals=[0, 1, 2, 3],
        ticktext=["0", "1", "2", "3+"]
    )
    # 4. Mostrar
    st.plotly_chart(scatter)
