import streamlit as st
from calculator import Calculator
from unit import Imperial, Metric

st.set_page_config(
    page_title = "Calculateur de taille de texte AutoCAD",
    page_icon = "📐",
    layout = "centered",
)

st.title("Calculateur de taille de texte AutoCAD")
st.caption("Conversion des hauteurs de texte papier vers l'espace objet.")

with st.sidebar:
    st.header("Paramètres")
    system_name = st.radio("Système d'unités", ["Métrique (mm)", "Impérial (po/pi)"])

    if system_name.startswith("Métrique"):
        scale_label = st.selectbox("Échelle", list(Metric.METRIC_SCALES.keys()), index=10)
        paper_unit, drawing_unit = Metric.METRIC_SCALES[scale_label]
        use_custom = st.checkbox("Échelle personnalisée")
        if use_custom:
            paper_unit = st.number_input("Unités papier", min_value=0.001, value=float(paper_unit), step=1.0)
            drawing_unit = st.number_input("Unités dessin", min_value=0.001, value=float(drawing_unit), step=1.0)

        unit_system = Metric(paper_unit=paper_unit, drawing_unit=drawing_unit)

        preset_height = st.selectbox("Hauteur papier standard (mm)", Metric.METRIC_TEXT_HEIGHTS, index=2)
        custom_toggle = st.checkbox("Saisir une hauteur personnalisée (mm)")
        desired_height = (
            st.number_input("Hauteur papier (mm)", min_value=0.1, value=float(preset_height), step=0.5)
            if custom_toggle
            else preset_height
        )
    else:
        scale_label = st.selectbox("Échelle", list(Imperial.IMPERIAL_SCALES.keys()), index=8)
        paper_str, drawing_str = Imperial.IMPERIAL_SCALES[scale_label]
        use_custom = st.checkbox("Échelle personnalisée")
        if use_custom:
            paper_str = st.text_input("Unité papier (ex. 1/4\")", value=paper_str)
            drawing_str = st.text_input("Unité dessin (ex. 1'-0\")", value=drawing_str)

        try:
            unit_system = Imperial(paper_unit=paper_str, drawing_unit=drawing_str)
        except Exception as exc:
            st.error(f"Échelle impériale invalide : {exc}")
            st.stop()

        preset_height = st.selectbox("Hauteur papier standard", Imperial.IMPERIAL_TEXT_HEIGHTS, index=2)
        custom_toggle = st.checkbox("Saisir une hauteur fractionnaire personnalisée")
        desired_height = (
            st.text_input("Hauteur papier (ex. 3/16\" ou 1 1/2\")", value=preset_height)
            if custom_toggle
            else preset_height
        )

calc = Calculator(unit_system)

try:
    autocad_height = calc.get_text_height(desired_height)
except Exception as exc:
    st.error(f"Erreur de calcul : {exc}")
    st.stop()

scale_factor = unit_system.drawing_unit / unit_system.paper_unit

col1, col2 = st.columns(2)
col1.metric("Hauteur AutoCAD à saisir", autocad_height)
col2.metric("Facteur d'échelle", f"{scale_factor:.4g}x")

st.code(autocad_height, language="text")

st.subheader("Aperçu rapide sur les hauteurs standards")
if isinstance(unit_system, Metric):
    rows = [
        {"Hauteur papier": f"{h} mm", "Hauteur AutoCAD": calc.get_text_height(h)}
        for h in Metric.METRIC_TEXT_HEIGHTS
    ]
else:
    rows = [
        {"Hauteur papier": h, "Hauteur AutoCAD": calc.get_text_height(h)}
        for h in Imperial.IMPERIAL_TEXT_HEIGHTS
    ]
st.dataframe(rows, use_container_width=True, hide_index=True)
