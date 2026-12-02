import dash
from dash import dcc, html, Input, Output, State
import plotly.express as px
from loguru import logger

import logic

# Carga única de modelo y datos (archivos locales)
modelo, meta, datos, centros = logic.cargar()
modelo_precio, meta_precio = logic.cargar_precio()
UMBRAL_DECISION = float(meta["umbral_decision"])
logger.info("Modelo y datos cargados: {} anuncios", len(datos))

app = dash.Dash(__name__)
app.title = "Anuncios Airbnb Nueva York"
server = app.server  # gunicorn app:server

COLOR = "#7030A0"
ZONAS = sorted(meta["barrio_por_grupo"].keys())
HABITACIONES = [{"label": logic.TRADUCCION_HABITACION.get(v, v), "value": v} for v in meta["categoricas"]["room_type"]]
PROPIEDADES = [{"label": v, "value": v} for v in meta["categoricas"]["property_type"]]
LICENCIAS = [{"label": logic.TRADUCCION_LICENCIA.get(v, v), "value": v} for v in meta["categoricas"]["license_status"]]
d_num = meta["defecto_numericas"]


def campo(etiqueta, componente):
    return html.Div([html.Label(etiqueta), componente], className="campo")


def numero(id_, valor, minimo, maximo, paso=1):
    return dcc.Input(id=id_, type="number", value=valor, min=minimo, max=maximo, step=paso, debounce=True)


formulario = html.Div([
    html.H3("1. Describa el anuncio"),
    html.Div([
        campo("Zona", dcc.Dropdown(id="zona", options=ZONAS, value="Manhattan", clearable=False)),
        campo("Barrio", dcc.Dropdown(id="barrio", clearable=False)),
        campo("Tipo de habitación", dcc.Dropdown(id="habitacion", options=HABITACIONES, value="Entire home/apt", clearable=False)),
        campo("Tipo de propiedad", dcc.Dropdown(id="propiedad", options=PROPIEDADES, value="Apartment", clearable=False)),
    ], className="fila"),
    html.Div([
        campo("Capacidad (personas)", numero("capacidad", 2, 1, 16)),
        campo("Habitaciones", numero("habitaciones", 1, 0, 9)),
        campo("Camas", numero("camas", 1, 1, 13)),
        campo("Baños", numero("banos", 1, 0.5, 8, 0.5)),
        campo("Precio publicado por noche (USD)", numero("precio", 150, 15, 2000)),
        campo("Noches mínimas", numero("noches_min", 30, 1, 365)),
    ], className="fila"),
    html.Div([
        campo("Baño compartido", dcc.Dropdown(id="bano_compartido", options=[
            {"label": "No", "value": 0}, {"label": "Sí", "value": 1}],
            value=int(d_num["bathroom_shared"]), clearable=False)),
        campo("Anuncios del anfitrión", numero("anuncios_anfitrion",
              int(d_num["host_listings_count"]), 1, 10000)),
        campo("Meses como usuario de Airbnb", numero("meses_usuario",
              int(d_num["host_months_as_user"]), 0, 220)),
        campo("¿El anuncio tiene disponibilidad?", dcc.Dropdown(id="disponibilidad", options=[
            {"label": "Sí", "value": 1}, {"label": "No", "value": 0}],
            value=int(d_num["has_availability"]), clearable=False)),
    ], className="fila"),
    html.Div([
        campo("Anfitrión", dcc.Dropdown(id="superhost", options=[{"label": "Superanfitrión", "value": 1}, {"label": "Anfitrión regular", "value": 0}], value=0, clearable=False)),
        campo("Licencia", dcc.Dropdown(id="licencia", options=LICENCIAS, value="No license", clearable=False)),
        campo("Meses como anfitrión", numero("meses_anfitrion", int(d_num["host_months_as_host"]), 0, 220)),
        campo("Número de amenidades", numero("n_amenidades", int(d_num["amenities_count"]), 0, 120)),
    ], className="fila"),
    html.Label("Amenidades principales"),
    dcc.Checklist(id="amenidades",
                  options=[{"label": " " + v, "value": k} for k, v in logic.AMENIDADES.items()],
                  value=[k for k in logic.AMENIDADES if d_num[k] >= 0.5],
                  inline=True, className="amenidades"),
    html.Br(),
    html.Button("Calcular resultados", id="calcular", n_clicks=0, className="boton"),
], className="tarjeta")

resultado = html.Div([
    html.H3("2. Resultado"),
    html.Div(id="resultado", children="Complete el formulario y presione «Calcular resultados»."),
], className="tarjeta")

instrucciones = html.Div([
    html.H1("Anuncios de Airbnb en Nueva York"),
    html.P("Esta herramienta estima el precio por noche y si un anuncio sería recomendado, es decir, "
           "si tendría una calificación de 4.8 o más con al menos 10 reseñas. "
           "Describa el anuncio y presione «Calcular resultados». El precio publicado se utiliza "
           "para calcular la recomendación; la estimación de precio se obtiene de las otras características. "
           "Abajo puede explorar los datos por zona."),
], className="encabezado")

exploracion = html.Div([
    html.H3("3. Exploración de los datos"),
    campo("Zona a explorar", dcc.Dropdown(id="zona_vis", options=["Todas"] + ZONAS, value="Todas", clearable=False)),
    html.Div([
        html.Div(dcc.Graph(id="g_mapa"), className="grafico ancho"),
        html.Div(dcc.Graph(id="g_precio"), className="grafico"),
        html.Div(dcc.Graph(id="g_recomendados"), className="grafico"),
    ], className="graficos"),
], className="tarjeta")

app.layout = html.Div([instrucciones, html.Div([formulario, resultado], className="superior"), exploracion],
                      className="contenedor")


@app.callback(Output("barrio", "options"), Output("barrio", "value"), Input("zona", "value"))
def actualizar_barrios(zona):
    barrios = meta["barrio_por_grupo"][zona]
    return barrios, barrios[0]


@app.callback(
    Output("resultado", "children"),
    Input("calcular", "n_clicks"),
    State("barrio", "value"), State("zona", "value"), State("habitacion", "value"), State("propiedad", "value"),
    State("capacidad", "value"), State("habitaciones", "value"), State("camas", "value"), State("banos", "value"),
    State("precio", "value"), State("noches_min", "value"), State("superhost", "value"), State("licencia", "value"),
    State("meses_anfitrion", "value"), State("n_amenidades", "value"), State("amenidades", "value"),
    State("bano_compartido", "value"), State("anuncios_anfitrion", "value"),
    State("meses_usuario", "value"), State("disponibilidad", "value"),
    prevent_initial_call=True,
)
def calcular(n, barrio, zona, habitacion, propiedad, capacidad, habitaciones, camas, banos, precio,
             noches_min, superhost, licencia, meses, n_amenidades, amenidades,
             bano_compartido, anuncios_anfitrion, meses_usuario, disponibilidad):
    obligatorios = [barrio, zona, habitacion, propiedad, superhost, licencia,
                   capacidad, habitaciones, camas, banos, precio, noches_min, meses, n_amenidades,
                   bano_compartido, anuncios_anfitrion, meses_usuario, disponibilidad]
    if any(v is None for v in obligatorios):
        return html.P("Complete todos los campos del formulario para calcular.", className="aviso")
    numericos = [capacidad, habitaciones, camas, banos, precio, noches_min, meses,
                 n_amenidades, anuncios_anfitrion, meses_usuario]
    limites = [(1, 16), (0, 9), (1, 13), (0.5, 8), (15, 2000), (1, 365),
               (0, 220), (0, 120), (1, 10000), (0, 220)]
    if any(not minimo <= valor <= maximo for valor, (minimo, maximo) in zip(numericos, limites)):
        return html.P("Revise los valores: deben estar dentro de los límites de cada campo.", className="aviso")
    enteros = [capacidad, habitaciones, camas, noches_min, meses,
               n_amenidades, anuncios_anfitrion, meses_usuario]
    if any(valor != int(valor) for valor in enteros):
        return html.P("Use números enteros, excepto en el número de baños y el precio.", className="aviso")
    if meses_usuario < meses:
        return html.P("Los meses como usuario deben ser iguales o mayores que los meses como anfitrión.",
                      className="aviso")
    valores = {
        "neighbourhood_cleansed": barrio, "neighbourhood_group_cleansed": zona,
        "room_type": habitacion, "property_type": propiedad,
        "accommodates": capacidad, "bedrooms": habitaciones, "beds": camas, "bathrooms": banos,
        "price": precio, "minimum_nights": noches_min, "host_is_superhost": superhost,
        "license_status": licencia, "host_months_as_host": meses, "amenities_count": n_amenidades,
        "bathroom_shared": bano_compartido, "host_listings_count": anuncios_anfitrion,
        "host_months_as_user": meses_usuario, "has_availability": disponibilidad,
    }
    for clave in logic.AMENIDADES:
        valores[clave] = 1 if clave in (amenidades or []) else 0
    try:
        precio_estimado = logic.predecir_precio(modelo_precio, meta_precio, valores)
        prob = logic.predecir(modelo, meta, centros, valores)
    except ValueError as error:
        return html.P(str(error), className="aviso")
    clase = logic.etiqueta(prob, umbral=UMBRAL_DECISION)
    logger.info("Predicción: {:.3f} ({})", prob, clase)
    logger.info("Precio estimado por el modelo del Tec: {:.2f} USD", precio_estimado)
    if precio_estimado > 0:
        salida_precio = html.P("USD {:,.2f}".format(precio_estimado),
                              style={"fontSize": "28px", "fontWeight": "bold", "color": COLOR,
                                     "margin": "8px 0"})
    else:
        salida_precio = html.P(
            "El modelo produjo un precio fuera del rango válido. Revise las características del anuncio.",
            className="aviso")
    return html.Div([
        html.H4("Recomendación del anuncio"),
        html.Div(clase, className="veredicto " + ("si" if prob >= UMBRAL_DECISION else "no")),
        html.P("Probabilidad de ser recomendado: {:.1f} %".format(prob * 100)),
        html.Div(html.Div(style={"width": "{:.0f}%".format(prob * 100)}, className="barra-relleno"), className="barra"),
        html.P("Estimación basada en una red neuronal entrenada con anuncios que tienen 10 o más reseñas "
               "(exactitud de {:.0f} % en datos de prueba). Es una guía, no una garantía.".format(
                   meta["metricas_prueba"]["accuracy"] * 100), className="nota"),
        html.Div([
            html.H4("Precio estimado por noche"),
            salida_precio,
            html.P("Regresión lineal del Tec. Error absoluto medio en prueba: USD {:.2f}. "
                   "Este error resume el desempeño del modelo; no es un intervalo de confianza. "
                   "La estimación es orientativa y puede diferir del precio real.".format(
                       meta_precio["metricas_prueba"]["mae_usd"]), className="nota"),
        ], style={"borderTop": "1px solid #ddd", "marginTop": "20px", "paddingTop": "4px"}),
    ])


@app.callback(Output("g_mapa", "figure"), Output("g_precio", "figure"), Output("g_recomendados", "figure"),
              Input("zona_vis", "value"))
def actualizar_graficos(zona):
    t_mapa = logic.tabla_mapa(datos, zona)
    fig_mapa = px.scatter_map(
        t_mapa, lat="latitude", lon="longitude", color="clase", zoom=9.5 if zona == "Todas" else 10.5,
        hover_data={"price": True, "neighbourhood_cleansed": True, "latitude": False, "longitude": False},
        color_discrete_map={"Recomendado": COLOR, "No recomendado": "#F2A900"},
        title="Anuncios evaluados: recomendados y no recomendados", height=450)
    fig_mapa.update_layout(map_style="open-street-map", margin=dict(l=0, r=0, t=40, b=0), legend_title_text="")

    t_precio = logic.tabla_precio(datos, zona)
    fig_precio = px.bar(t_precio, x="Tipo de habitación", y="Precio mediano por noche (USD)",
                        title="Precio mediano por tipo de habitación", color_discrete_sequence=[COLOR], height=380)

    t_rec = logic.tabla_recomendados(datos, zona)
    fig_rec = px.bar(t_rec, x="Tipo de habitación", y="% recomendados", color="Anfitrión", barmode="group",
                     title="% de anuncios recomendados según tipo de anfitrión",
                     color_discrete_map={"Superanfitrión": COLOR, "Anfitrión regular": "#F2A900"}, height=380)
    etiquetas = {
        "Apartamento o casa completa": "Alojamiento<br>completo",
        "Habitación de hotel": "Habitación<br>de hotel",
        "Habitación privada": "Habitación<br>privada",
        "Habitación compartida": "Habitación<br>compartida",
    }

    for figura in (fig_precio, fig_rec):
        figura.update_xaxes(
            tickangle=0,
            tickmode="array",
            tickvals=list(etiquetas),
            ticktext=list(etiquetas.values()),
            title_text=""
        )
        figura.update_layout(
            margin=dict(l=70, r=25, t=70, b=80)
        )

    fig_precio.update_yaxes(title_text="USD por noche")
    fig_rec.update_yaxes(title_text="Recomendados (%)")

    return fig_mapa, fig_precio, fig_rec


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=8050)
