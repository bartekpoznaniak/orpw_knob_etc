import dash
from dash import html
import dash_daq as daq

app = dash.Dash(__name__)

app.layout = html.Div([
    daq.Knob(
        id='my-knob',
        label="Volume",
        value=7,
        max=10
    ),
    html.Div(id='knob-output')
])

if __name__ == '__main__':
    # Use .run() instead of .run_server()
    app.run(debug=True)

