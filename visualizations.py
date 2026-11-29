import plotly.express as px
import plotly.graph_objects as go

def usage_pie(df):
    # Update to use new column names
    fig = px.pie(
        values=[
            df["electricity_units"].sum(),
            df["water_usage"].sum(),
            df["travel_distance"].sum(),
            (df["plastic_usage"].map({"low": 1, "medium": 2, "high": 3}).sum()),
            (df["waste_generated"].map({"low": 1, "medium": 2, "high": 3}).sum())
        ],
        names=["Electricity", "Water", "Travel", "Plastic Usage", "Waste"],
        title="Resource Usage Distribution",
        hole=0.5,
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    return fig

def usage_bar(df):
    # Aggregate by date for new metrics
    df_agg = df.groupby('date')[['electricity_units', 'water_usage', 'travel_distance']].sum().reset_index()
    # Add categorical data as numeric
    df_agg['plastic_score'] = df.groupby('date')['plastic_usage'].apply(lambda x: x.map({"low": 1, "medium": 2, "high": 3}).mean()).reset_index(drop=True)
    df_agg['waste_score'] = df.groupby('date')['waste_generated'].apply(lambda x: x.map({"low": 1, "medium": 2, "high": 3}).mean()).reset_index(drop=True)

    fig = px.bar(
        df_agg.melt(id_vars='date', var_name='Resource', value_name='Usage'),
        x='date',
        y='Usage',
        color='Resource',
        title="Daily Usage Breakdown",
        barmode='stack',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    return fig

def npa_trend(df):
    fig = px.line(
        df,
        x="date",
        y="npa_score",
        markers=True,
        title="Nature Payback Analyzer (NPA) Score Trend",
        line_shape='spline'
    )
    fig.update_traces(line_color='#228B22', marker_color='#32CD32')
    return fig

def impact_gauge(df):
    latest_impact = df.iloc[-1]['impact_level'] if not df.empty else "Low"
    impact_score = {"Low": 33, "Medium": 66, "High": 100}[latest_impact]

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=impact_score,
        title={'text': "Current Impact Level"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#228B22"},
            'steps': [
                {'range': [0, 33], 'color': "#28a745", 'name': "Low"},
                {'range': [33, 66], 'color': "#ffc107", 'name': "Medium"},
                {'range': [66, 100], 'color': "#dc3545", 'name': "High"}
            ]
        }
    ))
    return fig

def health_trend(df):
    """New visualization for health score trends"""
    fig = px.line(
        df,
        x="date",
        y="health_score",
        markers=True,
        title="Health Score Trend Over Time",
        line_shape='spline'
    )
    fig.update_traces(line_color='#FF6B6B', marker_color='#FF8E8E')
    fig.update_yaxes(range=[0, 10])
    return fig

def sustainability_trend(df):
    """New visualization for sustainability score trends"""
    fig = px.line(
        df,
        x="date",
        y="sustainability_score",
        markers=True,
        title="Sustainability Score Trend Over Time",
        line_shape='spline'
    )
    fig.update_traces(line_color='#4ECDC4', marker_color='#6ED7D3')
    fig.update_yaxes(range=[0, 10])
    return fig

def comfort_trend(df):
    """New visualization for comfort score trends"""
    fig = px.line(
        df,
        x="date",
        y="comfort_score",
        markers=True,
        title="Comfort Score Trend Over Time",
        line_shape='spline'
    )
    fig.update_traces(line_color='#FFD93D', marker_color='#FFE066')
    fig.update_yaxes(range=[0, 10])
    return fig

def mood_distribution(df):
    """Visualization for mood patterns"""
    if 'mood' in df.columns:
        mood_counts = df['mood'].value_counts()
        fig = px.pie(
            values=mood_counts.values,
            names=mood_counts.index,
            title="Mood Distribution",
            color_discrete_sequence=['#FFD93D', '#6ED7D3', '#FF6B6B']
        )
        return fig
    return None

def sleep_screen_correlation(df):
    """Visualization showing correlation between sleep and screen time"""
    if 'sleep_hours' in df.columns and 'screen_time' in df.columns:
        fig = px.scatter(
            df,
            x="screen_time",
            y="sleep_hours",
            trendline="ols",
            title="Sleep vs Screen Time Correlation",
            labels={"screen_time": "Screen Time (hours)", "sleep_hours": "Sleep Hours"}
        )
        return fig
    return None

def transport_mode_distribution(df):
    """Visualization for transport mode preferences"""
    if 'transport_mode' in df.columns:
        transport_counts = df['transport_mode'].value_counts()
        fig = px.bar(
            x=transport_counts.index,
            y=transport_counts.values,
            title="Transport Mode Distribution",
            labels={'x': 'Transport Mode', 'y': 'Days Used'},
            color=transport_counts.index,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        return fig
    return None

def risk_gauge(risks):
    """Visualization for future risk levels"""
    fig = go.Figure()

    # Stress Risk
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=risks.get('stress_risk', 0) * 100,
        title={'text': "Stress Risk"},
        domain={'x': [0, 0.3], 'y': [0, 1]},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#FF6B6B"},
            'steps': [
                {'range': [0, 30], 'color': "#28a745"},
                {'range': [30, 70], 'color': "#ffc107"},
                {'range': [70, 100], 'color': "#dc3545"}
            ]
        }
    ))

    # Health Risk
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=risks.get('health_risk', 0) * 100,
        title={'text': "Health Risk"},
        domain={'x': [0.35, 0.65], 'y': [0, 1]},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#FF8E8E"},
            'steps': [
                {'range': [0, 30], 'color': "#28a745"},
                {'range': [30, 70], 'color': "#ffc107"},
                {'range': [70, 100], 'color': "#dc3545"}
            ]
        }
    ))

    # Environmental Risk
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=risks.get('environmental_risk', 0) * 100,
        title={'text': "Environmental Risk"},
        domain={'x': [0.7, 1], 'y': [0, 1]},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#4ECDC4"},
            'steps': [
                {'range': [0, 30], 'color': "#28a745"},
                {'range': [30, 70], 'color': "#ffc107"},
                {'range': [70, 100], 'color': "#dc3545"}
            ]
        }
    ))

    fig.update_layout(title="Future Risk Assessment")
    return fig

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=impact_score,
        title={'text': "Current Impact Level"},
        gauge={
            'axis': {'range': [0, 100]},
            'bar': {'color': "#2E8B57"},
            'steps': [
                {'range': [0, 33], 'color': "#90EE90"},
                {'range': [33, 66], 'color': "#FFD700"},
                {'range': [66, 100], 'color': "#FF6347"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': impact_score
            }
        }
    ))
    return fig
