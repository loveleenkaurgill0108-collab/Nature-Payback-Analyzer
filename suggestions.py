from npa_logic import get_patterns, get_future_risks, get_cumulative_impact

def get_suggestions(username, impact_level, data=None):
    """Generate personalized suggestions based on user data and analysis"""

    suggestions = {
        'environment': [],
        'health': [],
        'lifestyle': [],
        'priority_actions': [],
        'future_risks': []
    }

    # Get analysis data
    patterns = get_patterns(username)
    risks = get_future_risks(username)
    cumulative = get_cumulative_impact(username)

    # Environment Suggestions
    suggestions['environment'] = _get_environment_suggestions(impact_level, patterns, data)

    # Health & Mental Well-being Suggestions
    suggestions['health'] = _get_health_suggestions(patterns, risks)

    # Lifestyle Improvement Suggestions
    suggestions['lifestyle'] = _get_lifestyle_suggestions(patterns, data)

    # Priority-Based Suggestions
    suggestions['priority_actions'] = _get_priority_actions(impact_level, patterns, risks, cumulative)

    # Future Risk Alerts
    suggestions['future_risks'] = _get_future_risk_alerts(risks)

    return suggestions

def _get_environment_suggestions(impact_level, patterns, data):
    """Generate environment-focused suggestions"""
    suggestions = []

    if impact_level == "High":
        suggestions.extend([
            "⚠️ Immediate action needed for high environmental impact!",
            "🌱 Switch to renewable energy sources or solar panels",
            "🚫 Eliminate single-use plastics completely",
            "💧 Install water-saving fixtures and fix leaks immediately"
        ])
    elif impact_level == "Medium":
        suggestions.extend([
            "🚿 Reduce shower time and install low-flow showerheads",
            "🗑️ Start composting organic waste",
            "🔌 Unplug electronics when not in use"
        ])
    else:  # Low
        suggestions.extend([
            "🌱 Excellent environmental habits! Keep it up!",
            "🌳 Consider supporting reforestation projects",
            "♻️ Continue and expand recycling efforts"
        ])

    # Personalized based on patterns
    if patterns.get('avg_electricity', 0) > 15:
        suggestions.append("⚡ High electricity usage detected - consider energy audit")

    if data and data.get('plastic_usage') == 'high':
        suggestions.append("🛍️ Switch to reusable shopping bags and containers")

    if data and data.get('waste_generated') == 'high':
        suggestions.append("📦 Reduce packaging waste by buying in bulk")

    return suggestions

def _get_health_suggestions(patterns, risks):
    """Generate health and mental well-being suggestions"""
    suggestions = []

    # Always provide some general health advice
    suggestions.extend([
        "🧠 Maintain a consistent sleep schedule for optimal health",
        "💧 Stay hydrated throughout the day",
        "🧘 Practice mindfulness or meditation daily"
    ])

    # Sleep suggestions
    avg_sleep = patterns.get('avg_sleep', 7)
    if avg_sleep < 6:
        suggestions.extend([
            "😴 Critical: Improve sleep schedule immediately",
            "🌙 Aim for 7-8 hours of sleep nightly",
            "📱 Remove screens from bedroom 1 hour before sleep"
        ])
    elif avg_sleep < 7:
        suggestions.append("😴 Consider adjusting bedtime for better rest")

    # Screen time suggestions
    avg_screen = patterns.get('avg_screen_time', 3)
    if avg_screen > 6:
        suggestions.extend([
            "📱 Reduce screen time for better mental health",
            "🕐 Try 'digital detox' evenings",
            "👀 Follow 20-20-20 rule: every 20 min, look 20 feet away for 20 sec"
        ])
    elif avg_screen > 4:
        suggestions.append("📱 Consider screen time management apps")

    # Mood-based suggestions
    mood_dist = patterns.get('mood_distribution', {})
    stressed_count = mood_dist.get('Stressed', 0)
    total_days = sum(mood_dist.values())
    if total_days > 0 and (stressed_count / total_days) > 0.3:
        suggestions.extend([
            "🧘 Practice daily stress-reduction techniques",
            "🌿 Try meditation or deep breathing exercises",
            "🚶 Take short walks in nature for mood improvement"
        ])

    # Risk-based suggestions
    if risks.get('stress_risk', 0) > 0.5:
        suggestions.append("⚠️ High stress risk detected - prioritize mental health activities")

    return suggestions

def _get_lifestyle_suggestions(patterns, data):
    """Generate lifestyle improvement suggestions"""
    suggestions = []

    # Travel suggestions
    if data and data.get('travel_distance', 0) > 20:
        suggestions.extend([
            "🚶 Walk or bike for distances under 5km",
            "🚌 Use public transport for daily commuting",
            "🚗 Carpool or use ride-sharing services"
        ])

    # Cross-impact suggestions
    cross_impacts = patterns.get('cross_impacts', {})
    if 'sleep_screen' in cross_impacts:
        suggestions.append("📱💤 Reduce evening screen time to improve sleep quality")

    if 'mood_travel' in cross_impacts:
        suggestions.append("😊🎯 On stressful days, choose shorter routes or relaxing travel modes")

    # General lifestyle improvements
    suggestions.extend([
        "🏠 Create a 'green corner' in your home with plants",
        "🥗 Try plant-based meals twice a week",
        "📅 Plan your week to reduce unnecessary travel",
        "🎵 Listen to calming music during commutes"
    ])

    return suggestions

def _get_priority_actions(impact_level, patterns, risks, cumulative):
    """Generate priority-based actions"""
    priorities = []

    # High priority actions
    if impact_level == "High":
        priorities.append("🚨 PRIORITY 1: Address high environmental impact immediately")

    if risks.get('health_risk', 0) > 0.7:
        priorities.append("🏥 PRIORITY 1: Focus on health improvements this week")

    # Medium priority based on patterns
    if patterns.get('avg_sleep', 7) < 6:
        priorities.append("😴 PRIORITY 2: Establish better sleep routine")

    if patterns.get('avg_screen_time', 3) > 5:
        priorities.append("📱 PRIORITY 2: Reduce daily screen time")

    # Long-term priorities
    priorities.append("🌱 PRIORITY 3: Build sustainable daily habits")

    # Most impactful factor
    for period_data in cumulative.values():
        if 'most_impactful_factor' in period_data:
            factor = period_data['most_impactful_factor']
            priorities.append(f"🎯 FOCUS: Address {factor} for maximum impact")

    return priorities

def _get_future_risk_alerts(risks):
    """Generate future risk alerts"""
    alerts = []

    stress_risk = risks.get('stress_risk', 0)
    health_risk = risks.get('health_risk', 0)
    env_risk = risks.get('environmental_risk', 0)

    if stress_risk > 0.7:
        alerts.append("🚨 HIGH STRESS RISK: Current habits may lead to burnout in 30 days")
    elif stress_risk > 0.4:
        alerts.append("⚠️ MODERATE STRESS RISK: Monitor stress levels closely")

    if health_risk > 0.7:
        alerts.append("🏥 HIGH HEALTH RISK: Lifestyle changes needed to prevent health issues")
    elif health_risk > 0.4:
        alerts.append("⚕️ MODERATE HEALTH RISK: Consider health check-up")

    if env_risk > 0.7:
        alerts.append("🌍 HIGH ENVIRONMENTAL RISK: Current impact unsustainable long-term")
    elif env_risk > 0.4:
        alerts.append("🌱 MODERATE ENVIRONMENTAL RISK: Small changes can make big difference")

    if not alerts:
        alerts.append("✅ Low risk profile - maintain current healthy habits!")

    return alerts

def get_invisible_impact_report(username):
    """Generate invisible impact report"""
    patterns = get_patterns(username)
    cumulative = get_cumulative_impact(username)

    report = {
        'cumulative_effects': {},
        'hidden_impacts': [],
        'long_term_risks': []
    }

    # Cumulative effects
    for period, data in cumulative.items():
        report['cumulative_effects'][period] = {
            'avg_impact': data.get('avg_npa_score', 0),
            'trend': data.get('trend', 'stable'),
            'entries': data.get('total_entries', 0)
        }

    # Hidden impacts
    report['hidden_impacts'] = [
        "💧 Water usage contributes to energy consumption for treatment and heating",
        "📱 Screen time affects sleep quality and stress hormone production",
        "🚗 Daily travel choices compound into significant carbon accumulation",
        "😴 Poor sleep patterns lead to reduced immune function over time",
        "🛍️ Plastic usage creates microplastic pollution in ecosystems"
    ]

    # Long-term risks
    risks = get_future_risks(username, 90)
    if risks['health_risk'] > 0.3:
        report['long_term_risks'].append("Potential chronic stress or sleep disorders")
    if risks['environmental_risk'] > 0.3:
        report['long_term_risks'].append("Contributing to climate change acceleration")
    if risks['stress_risk'] > 0.3:
        report['long_term_risks'].append("Mental health deterioration risk")

    return report

def get_lifestyle_impact_summary(username):
    """Generate lifestyle impact summary"""
    patterns = get_patterns(username)

    summary = {
        'most_harmful_habit': "",
        'most_beneficial_habit': "",
        'habit_strengths': [],
        'habit_weaknesses': []
    }

    # Check if we have any data
    has_data = bool(patterns)

    # Analyze patterns to find most harmful/beneficial
    if has_data:
        # Sleep analysis
        avg_sleep = patterns.get('avg_sleep', 7)
        if avg_sleep < 6:
            summary['most_harmful_habit'] = "Inadequate sleep"
            summary['habit_weaknesses'].append("Poor sleep hygiene")
        elif avg_sleep >= 8:
            summary['most_beneficial_habit'] = "Excellent sleep habits"
            summary['habit_strengths'].append("Good sleep routine")
        elif avg_sleep >= 7:
            summary['habit_strengths'].append("Adequate sleep schedule")

        # Screen time analysis
        avg_screen = patterns.get('avg_screen_time', 3)
        if avg_screen > 6:
            if not summary['most_harmful_habit']:
                summary['most_harmful_habit'] = "Excessive screen time"
            summary['habit_weaknesses'].append("High digital consumption")
        elif avg_screen < 2:
            summary['most_beneficial_habit'] = "Minimal screen time"
            summary['habit_strengths'].append("Digital wellness")
        elif avg_screen <= 4:
            summary['habit_strengths'].append("Balanced screen time")

        # Electricity analysis
        avg_electricity = patterns.get('avg_electricity', 10)
        if avg_electricity > 15:
            if not summary['most_harmful_habit']:
                summary['most_harmful_habit'] = "High energy consumption"
            summary['habit_weaknesses'].append("Energy inefficiency")
        elif avg_electricity < 8:
            summary['most_beneficial_habit'] = "Energy conscious"
            summary['habit_strengths'].append("Efficient energy use")
        elif avg_electricity <= 12:
            summary['habit_strengths'].append("Moderate energy usage")

        # Mood analysis
        mood_dist = patterns.get('mood_distribution', {})
        if mood_dist:
            happy_count = mood_dist.get('Happy', 0)
            stressed_count = mood_dist.get('Stressed', 0)
            total_moods = sum(mood_dist.values())

            if total_moods > 0:
                happy_ratio = happy_count / total_moods
                stressed_ratio = stressed_count / total_moods

                if stressed_ratio > 0.4:
                    if not summary['most_harmful_habit']:
                        summary['most_harmful_habit'] = "Frequent stress"
                    summary['habit_weaknesses'].append("High stress levels")
                elif happy_ratio > 0.6:
                    summary['habit_strengths'].append("Positive mood patterns")

    # Default values if no specific analysis found
    if not summary['most_harmful_habit']:
        if has_data:
            summary['most_harmful_habit'] = "Maintaining balanced lifestyle"
        else:
            summary['most_harmful_habit'] = "Need more data to analyze"

    if not summary['most_beneficial_habit']:
        if has_data:
            summary['most_beneficial_habit'] = "Consistent healthy choices"
        else:
            summary['most_beneficial_habit'] = "Start tracking to identify strengths"

    # Add general insights
    if not summary['habit_weaknesses'] and has_data:
        summary['habit_weaknesses'].append("Monitor lifestyle for potential improvements")

    if not summary['habit_strengths'] and has_data:
        summary['habit_strengths'].append("Building healthy habits")

    return summary
