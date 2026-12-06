import plotly.express as px

def make_chart(df, chart_type, x_col, y_col=None):
    if chart_type == "Histogram":
        return px.histogram(df, x=x_col, title=f"Distribution of {x_col}")
    if chart_type == "Bar":
        grouped = df.groupby(x_col, dropna=False)[y_col].sum().reset_index()
        return px.bar(grouped, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
    if chart_type == "Line":
        return px.line(df, x=x_col, y=y_col, title=f"{y_col} over {x_col}")
    if chart_type == "Scatter":
        return px.scatter(df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}")
    raise ValueError("Unknown chart type.")
