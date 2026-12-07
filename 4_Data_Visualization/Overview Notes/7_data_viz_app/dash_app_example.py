from dash import Dash, dcc, html, Input, Output
from sklearn.datasets import fetch_california_housing
import plotly.express as px

# Load Data
housing = fetch_california_housing(as_frame=True)
housing_df = housing.data
choose_features = list(housing_df.keys())
housing_df['MedHouseVal'] = housing.target

# Define App Layout
app = Dash(__name__)
app.layout = html.Div([
    html.H4('Choose two features to create a scatterplot with:', style={'color': 'white'}), 
    
    dcc.Dropdown(
        id='feature_1',
        options=[{'label': i, 'value': i} for i in choose_features],
        value=None
    ), 

    html.P('\n\n\n'), # Creates extra white space between dropdowns

    dcc.Dropdown(
        id='feature_2',
        options = [{'label': i, 'value': i} for i in choose_features],
        value=None,
    ), 

    html.P('\n\n\n'), # Creates extra white space between dropdowns

    dcc.Graph(id="scatterplot")
])

# Pass feature_1 to remove it from the options for feature_2
@app.callback(
    Output('feature_2','options'), # Updates the 'options' argument in app.layout for id='feature_2'
    Input('feature_1','value') # Extracts the 'value' argument in app.layout for id='feature_1'
)

def update_second_dropdown(value):
    if value is None:
        return choose_features
    else:
        updated_choose_features = choose_features.copy()
        updated_choose_features.remove(value)
        return [{'label': i, 'value': i} for i in updated_choose_features]

# Passes both features to output the resulting scatterplot
@app.callback(
    Output("scatterplot", "figure"),
    Input('feature_1','value'),
    Input('feature_2','value'),
)

def update_scatterplot(feature_1=None, feature_2=None):
    # The exact code we used before, replacing 'Latitude' and 'Longitude' with the variables feature_1 and feature_2
    if feature_1 is None:
        feature_1 = 'Latitude'
    if feature_2 is None:
        feature_2 = 'Longitude'
    fig = px.scatter(
        housing_df, 
        x=feature_1, 
        y=feature_2, 
        color='MedHouseVal')

    fig.update_layout(
        width=500, height=500, # Made smaller so it fits more easily on a page
        paper_bgcolor='white', # Default is a powder blue
        plot_bgcolor='white', # Default is a powder blue
        xaxis = dict(
            gridcolor = 'black'), # Default is white
        yaxis = dict(
            gridcolor = 'black') # Default is white
    )
    return fig

if __name__ == "__main__":
    app.run(debug=True)