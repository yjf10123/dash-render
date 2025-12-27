import dash
from dash import html, dcc
import plotly.express as px

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species",
                 title="Iris Sepal Width vs Length")

app = dash.Dash(__name__)
server = app.server  # 在 Render 上暴露的 WSGI 入口

app.layout = html.Div([
    html.H1("我的 Dash Plotly 图"),
    dcc.Graph(id="iris-scatter", figure=fig)
])

if __name__ == "__main__":
    app.run_server(host="0.0.0.0", port=8080)