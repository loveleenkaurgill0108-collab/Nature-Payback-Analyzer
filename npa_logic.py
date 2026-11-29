import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from database import get_connection

class NPAAnalyzer:
    def __init__(self):
        # Impact weights for different factors
        self.environment_weights = {
            'electricity_units': 0.25,
            'water_usage': 0.15,
            'plastic_usage': {'low': 0.1, 'medium': 0.3, 'high': 0.5},
            'waste_generated': {'low': 0.1, 'medium': 0.3, 'high': 0.5},
            'travel_distance': 0.2,
            'transport_mode': {'walk': 0.0, 'bike': 0.05, 'public': 0.15, 'personal': 0.4}
        }

        self.health_weights = {
            'sleep_hours': {'>8': 0.0, '6-8': 0.2, '<6': 0.4},
            'screen_time': {'<2': 0.0, '2-4': 0.15, '4-6': 0.3, '>6': 0.5},
            'mood': {'Happy': 0.0, 'Normal': 0.2, 'Stressed': 0.4}
        }

        self.comfort_weights = {
            'travel_distance': {'<5': 0.0, '5-15': 0.2, '>15': 0.4},
            'screen_time': {'<4': 0.0, '4-8': 0.3, '>8': 0.5}
        }

    def calculate_daily_scores(self, data):
        """Calculate all scores for a single day"""
        # Environmental Impact Score (NPA Score)
        env_score = self._calculate_environmental_score(data)

        # Health Score
        health_score = self._calculate_health_score(data)

        # Sustainability Score
        sustainability_score = self._calculate_sustainability_score(data)

        # Comfort Score
        comfort_score = self._calculate_comfort_score(data)

        # Overall NPA Score (weighted combination)
        npa_score = (env_score * 0.4 + health_score * 0.3 + sustainability_score * 0.2 + comfort_score * 0.1)

        # Impact Level
        impact_level = self._get_impact_level(npa_score)

        return {
            'npa_score': round(npa_score, 2),
            'impact_level': impact_level,
            'health_score': round(health_score, 2),
            'sustainability_score': round(sustainability_score, 2),
            'comfort_score': round(comfort_score, 2)
        }

    def _calculate_environmental_score(self, data):
        """Calculate environmental impact score"""
        score = 0

        # Electricity impact
        score += data.get('electricity_units', 0) * self.environment_weights['electricity_units']

        # Water impact
        score += data.get('water_usage', 0) * self.environment_weights['water_usage']

        # Plastic impact
        plastic_level = data.get('plastic_usage', 'medium')
        score += self.environment_weights['plastic_usage'].get(plastic_level, 0.3)

        # Waste impact
        waste_level = data.get('waste_generated', 'medium')
        score += self.environment_weights['waste_generated'].get(waste_level, 0.3)

        # Travel impact
        distance = data.get('travel_distance', 0)
        mode = data.get('transport_mode', 'personal')
        score += distance * self.environment_weights['transport_mode'].get(mode, 0.4)

        return score

    def _calculate_health_score(self, data):
        """Calculate health impact score"""
        score = 0

        # Sleep impact
        sleep = data.get('sleep_hours', 7)
        if sleep > 8:
            score += self.health_weights['sleep_hours']['>8']
        elif 6 <= sleep <= 8:
            score += self.health_weights['sleep_hours']['6-8']
        else:
            score += self.health_weights['sleep_hours']['<6']

        # Screen time impact
        screen = data.get('screen_time', 3)
        if screen < 2:
            score += self.health_weights['screen_time']['<2']
        elif 2 <= screen < 4:
            score += self.health_weights['screen_time']['2-4']
        elif 4 <= screen < 6:
            score += self.health_weights['screen_time']['4-6']
        else:
            score += self.health_weights['screen_time']['>6']

        # Mood impact
        mood = data.get('mood', 'Normal')
        score += self.health_weights['mood'].get(mood, 0.2)

        return score

    def _calculate_sustainability_score(self, data):
        """Calculate sustainability score (inverse of environmental impact)"""
        env_score = self._calculate_environmental_score(data)
        # Lower environmental score = higher sustainability score
        return max(0, 10 - env_score)

    def _calculate_comfort_score(self, data):
        """Calculate comfort/lifestyle score"""
        score = 0

        # Travel comfort
        distance = data.get('travel_distance', 0)
        if distance < 5:
            score += self.comfort_weights['travel_distance']['<5']
        elif 5 <= distance <= 15:
            score += self.comfort_weights['travel_distance']['5-15']
        else:
            score += self.comfort_weights['travel_distance']['>15']

        # Screen time comfort
        screen = data.get('screen_time', 3)
        if screen < 4:
            score += self.comfort_weights['screen_time']['<4']
        elif 4 <= screen <= 8:
            score += self.comfort_weights['screen_time']['4-8']
        else:
            score += self.comfort_weights['screen_time']['>8']

        return score

    def _get_impact_level(self, npa_score):
        """Determine impact level based on NPA score"""
        if npa_score < 2.0:
            return "Low"
        elif npa_score < 4.0:
            return "Medium"
        else:
            return "High"

    def analyze_patterns(self, username, days=30):
        """Analyze patterns in user's data"""
        conn = get_connection()
        query = """
        SELECT * FROM daily_data
        WHERE username = ? AND date >= ?
        ORDER BY date DESC
        """
        cutoff_date = (datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')
        df = pd.read_sql(query, conn, params=(username, cutoff_date))
        conn.close()

        if df.empty:
            return {}

        patterns = {}

        # Mood patterns
        if 'mood' in df.columns:
            mood_counts = df['mood'].value_counts()
            patterns['mood_distribution'] = mood_counts.to_dict()

        # Sleep patterns
        if 'sleep_hours' in df.columns:
            avg_sleep = df['sleep_hours'].mean()
            patterns['avg_sleep'] = round(avg_sleep, 1)
            patterns['sleep_consistency'] = 'consistent' if df['sleep_hours'].std() < 1 else 'variable'

        # Screen time patterns
        if 'screen_time' in df.columns:
            avg_screen = df['screen_time'].mean()
            patterns['avg_screen_time'] = round(avg_screen, 1)

        # Environmental patterns
        if 'electricity_units' in df.columns:
            avg_electricity = df['electricity_units'].mean()
            patterns['avg_electricity'] = round(avg_electricity, 1)

        # Cross-impact analysis
        patterns['cross_impacts'] = self._analyze_cross_impacts(df)

        return patterns

    def _analyze_cross_impacts(self, df):
        """Analyze relationships between different factors"""
        impacts = {}

        if len(df) < 3:
            return impacts

        # Sleep and screen time correlation
        if 'sleep_hours' in df.columns and 'screen_time' in df.columns:
            correlation = df['sleep_hours'].corr(df['screen_time'])
            if correlation < -0.3:
                impacts['sleep_screen'] = "High screen time correlates with poor sleep"

        # Mood and travel correlation
        if 'mood' in df.columns and 'travel_distance' in df.columns:
            stressed_days = df[df['mood'] == 'Stressed']['travel_distance'].mean()
            happy_days = df[df['mood'] == 'Happy']['travel_distance'].mean()
            if stressed_days and happy_days and stressed_days > happy_days * 1.2:
                impacts['mood_travel'] = "Higher travel distance on stressed days"

        return impacts

    def predict_future_risks(self, username, days_ahead=30):
        """Predict future health and environmental risks"""
        patterns = self.analyze_patterns(username)

        risks = {
            'stress_risk': 0.0,
            'health_risk': 0.0,
            'environmental_risk': 0.0
        }

        # Calculate risks based on current patterns
        if patterns.get('avg_sleep', 7) < 6:
            risks['health_risk'] += 0.4
            risks['stress_risk'] += 0.3

        if patterns.get('avg_screen_time', 3) > 6:
            risks['stress_risk'] += 0.3
            risks['health_risk'] += 0.2

        if patterns.get('avg_electricity', 10) > 15:
            risks['environmental_risk'] += 0.4

        # Scale risks based on days ahead
        risk_multiplier = min(days_ahead / 30, 3)  # Max 3x risk for 90 days
        for risk_type in risks:
            risks[risk_type] = min(risks[risk_type] * risk_multiplier, 1.0)

        return risks

    def get_cumulative_analysis(self, username, periods=[7, 30, 60]):
        """Calculate cumulative impact over different time periods"""
        conn = get_connection()
        results = {}

        for period in periods:
            query = """
            SELECT * FROM daily_data
            WHERE username = ? AND date >= ?
            ORDER BY date DESC
            """
            cutoff_date = (datetime.now() - timedelta(days=period)).strftime('%Y-%m-%d')
            df = pd.read_sql(query, conn, params=(username, cutoff_date))

            if not df.empty:
                results[f'{period}_days'] = {
                    'avg_npa_score': round(df['npa_score'].mean(), 2),
                    'total_entries': len(df),
                    'trend': 'improving' if len(df) > 1 and df['npa_score'].iloc[-1] < df['npa_score'].iloc[0] else 'worsening',
                    'most_impactful_factor': self._find_most_impactful(df)
                }

        conn.close()
        return results

    def _find_most_impactful(self, df):
        """Find the factor with highest average impact"""
        factors = {
            'electricity_units': df['electricity_units'].mean(),
            'water_usage': df['water_usage'].mean(),
            'travel_distance': df['travel_distance'].mean(),
            'screen_time': df['screen_time'].mean()
        }

        # Normalize and find highest
        max_factor = max(factors, key=factors.get)
        return max_factor.replace('_', ' ').title()

# Global analyzer instance
analyzer = NPAAnalyzer()

def calculate_npa(data):
    """Main function to calculate NPA and related scores"""
    return analyzer.calculate_daily_scores(data)

def get_patterns(username, days=30):
    """Get pattern analysis for user"""
    return analyzer.analyze_patterns(username, days)

def get_future_risks(username, days_ahead=30):
    """Get future risk predictions"""
    return analyzer.predict_future_risks(username, days_ahead)

def get_cumulative_impact(username):
    """Get cumulative analysis"""
    return analyzer.get_cumulative_analysis(username)
