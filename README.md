# 🌱 Nature Payback Assessment (NPA+) – Environment & Human Health Analysis System

An advanced AI-powered system that analyzes your daily activities to provide comprehensive insights into your environmental impact, health patterns, and lifestyle sustainability. Unlike traditional carbon calculators, NPA+ considers the invisible, cumulative effects of your daily choices on both nature and personal well-being.

## 🎯 What Makes NPA+ Different

**Human Analysis Limitations:**
- People cannot accurately remember daily data
- Long-term cumulative impact is invisible
- Multiple lifestyle factors cannot be connected manually
- Future risk prediction requires complex analysis

**NPA+ Solutions:**
- ✅ Comprehensive daily tracking system
- ✅ Advanced cumulative analysis (7, 30, 60 days)
- ✅ Cross-impact analysis between activities
- ✅ AI-powered pattern detection
- ✅ Future risk prediction (30, 60, 90 days)

## 📊 System Architecture

### 1️⃣ Input Module
**Personal & Lifestyle Details:**
- Age, Daily sleep hours, Mood level (Happy/Normal/Stressed), Screen time

**Environment Related Details:**
- Water usage (liters), Electricity consumption (units), Plastic usage (low/medium/high), Waste generated (low/medium/high)

**Activity & Travel Details:**
- Daily travel distance (km), Mode of transport (walk/bike/public/personal)

### 2️⃣ Analysis Module
**A. Cumulative Analysis**
- Time-based accumulation (7, 30, 60 days)
- Daily micro-activities → long-term effects conversion

**B. Weight-Based Impact Analysis**
- Plastic usage → High environmental weight
- Poor sleep → High mental health weight
- High screen time → Stress & anxiety weight
- High electricity usage → Climate & cost weight

**C. Cross-Impact Analysis**
- Sleep + Screen time correlation
- Plastic usage + Waste management connection
- Travel distance + Stress relationship

**D. Pattern Detection**
- Mood variation analysis
- Stress trigger identification
- Unhealthy habit recognition

**E. Future Risk Prediction**
- 30, 60, 90-day risk forecasting
- Health deterioration warnings
- Environmental impact projections

### 3️⃣ Output Module
**📊 Nature Payback Assessment (NPA) Score**
- Low/Medium/High impact assessment

**📉 Invisible Impact Report**
- Hidden environmental and health effects

**⚠ Future Risk Alerts**
- Mental stress, health discomfort, lifestyle risks

**📈 Lifestyle Impact Summary**
- Most harmful vs beneficial habits

**🧠 Human Comfort & Sustainability Score**
- Overall lifestyle balance metrics

### 4️⃣ Suggestion Module
**🌍 Environment Suggestions**
- Plastic alternatives, water conservation, energy saving

**🧠 Health & Mental Well-being**
- Sleep optimization, screen time management, stress reduction

**🚶 Lifestyle Improvements**
- Active transportation, digital detox, habit changes

**🎯 Priority-Based Actions**
- What to change first, maximum impact activities

## 🚀 Features

- **Comprehensive Tracking**: Personal, environmental, and activity data
- **Advanced Analytics**: Pattern detection, cross-impact analysis, cumulative effects
- **AI-Powered Insights**: Future risk prediction and personalized recommendations
- **Multi-Dimensional Scoring**: NPA, Health, Sustainability, and Comfort scores
- **Interactive Visualizations**: Trends, correlations, and risk assessments
- **Smart Suggestions**: Priority-based, actionable recommendations
- **Data Export**: Complete analysis data for external review

## 🛠 Installation

1. Clone or download this repository
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

1. Run the application:
   ```bash
   streamlit run app.py
   ```

2. Register/Login to your account

3. **Daily Input**: Enter comprehensive daily data across all categories

4. **Instant Analysis**: Get immediate NPA scores and risk assessments

5. **Advanced Analytics**: Explore patterns, trends, and cumulative impacts

6. **Personalized Suggestions**: Receive priority-based improvement recommendations

## 📈 Scoring System

### NPA Score Calculation
- **Environmental Impact**: Electricity, water, plastic, waste, travel (40%)
- **Health Impact**: Sleep, screen time, mood (30%)
- **Sustainability**: Inverse of environmental impact (20%)
- **Comfort**: Travel comfort, screen time balance (10%)

### Impact Levels
- **Low**: < 2.0 NPA score
- **Medium**: 2.0-4.0 NPA score
- **High**: > 4.0 NPA score

## 🔬 Technical Implementation

- **Backend**: SQLite database with comprehensive schema
- **Analysis Engine**: Python-based multi-factor analysis system
- **Frontend**: Streamlit web application with interactive visualizations
- **AI Features**: Pattern recognition, correlation analysis, risk prediction
- **Data Processing**: Pandas for time-series analysis and trend detection

## 🤝 Contributing

We welcome contributions to enhance NPA+:

- Improve analysis algorithms
- Add new impact factors
- Enhance visualization capabilities
- Expand suggestion engine
- Add new risk prediction models
- Improve user experience

## 📄 License

This project is open-source and available for educational and environmental impact purposes. Please cite the original work when using in research or commercial applications.

## 🌍 Impact

NPA+ helps individuals understand the true cost of their daily choices and make informed decisions for a sustainable future. By connecting personal health with environmental impact, it creates a holistic approach to sustainable living.

---

**Remember**: Small daily changes, when sustained, create massive long-term impact. NPA+ helps you see the invisible and predict the future.

- **Low**: < 10 kg CO₂/day
- **Medium**: 10-25 kg CO₂/day
- **High**: > 25 kg CO₂/day

## Contributing

Feel free to contribute by:
- Improving the carbon footprint calculation accuracy
- Adding more environmental factors
- Enhancing visualizations
- Adding new features like goal tracking or challenges

## License

This project is open-source. Feel free to use and modify it for educational and environmental purposes.