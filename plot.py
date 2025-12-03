import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from collections import Counter
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Configuration du style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Données des employés
employees_data = {
    'Yahia Aousji': {
        'id': 5,
        'compatibility': 100,
        'skills': ['Algorithmes', 'Python', 'Logique', 'GraphQL', 'Node.js', 'MongoDB', 
                  'Java', 'Spring Boot', 'PostgreSQL', 'JavaScript', 'Express', 'JWT', 
                  'OAuth2', 'Spring Security', 'Power BI', 'SQL', 'Data Visualization', 
                  'Pandas', 'Notifications', 'React', 'Redux', 'Material UI', 'SEO', 'Analytics']
    },
    'Heroun Bey': {
        'id': 12,
        'compatibility': 70,
        'skills': ['API REST', 'GraphQL', 'Node.js', 'JavaScript', 'FullCalendar', 
                  'UI/UX', 'Python', 'Pandas']
    },
    'Zied Ben Ali': {
        'id': 2,
        'compatibility': 66,
        'skills': ['EDI', 'API REST', 'XML', 'Java', 'Forex API', 'Mathématiques', 
                  'JavaScript', 'Video.js', 'HTML5', 'Kafka', 'Python', 'Big Data', 
                  'MQTT', 'Raspberry Pi', 'Power BI', 'DAX', 'Data Visualization', 
                  'React', 'CSS-in-JS', 'Storybook']
    },
    'Salma Ben Ali': {
        'id': 4,
        'compatibility': 66,
        'skills': ['Figma', 'Adobe XD', 'Prototypage', 'Java', 'BPMN', 'Spring Boot', 
                  'REST API', 'SOAP', 'Stripe API', 'Sécurité', 'Tableau', 'D3.js', 
                  'DataViz', 'WebSockets', 'Node.js', 'React']
    },
    'Raja Rebhi': {
        'id': 7,
        'compatibility': 66,
        'skills': ['C++', 'OpenGL', 'Performance', 'DocuSign API', 'PDF', 'Java', 
                  'Flutter', 'Dart', 'Design Patterns', 'HTML5', 'CSS3', 'Bootstrap', 
                  'MySQL', 'MongoDB', 'Modélisation', 'Node.js', 'Twilio API', 
                  'Sécurité', 'Cryptographie', 'PCI']
    },
    'Ahmed Jbali': {
        'id': 8,
        'compatibility': 66,
        'skills': ['Cron', 'Python', 'Notifications', 'Flutter', 'Dart', 'Firebase', 
                  'Java', 'Spring Boot', 'WebSockets', 'Kotlin', 'Swift', 'FFI', 
                  'Node-RED', 'JavaScript', 'Automation', 'React', 'Chart.js', 
                  'UI/UX', 'Firebase']
    },
    'Houssem Selmi': {
        'id': 13,
        'compatibility': 65,
        'skills': ['agile', 'go', 'master', 'r', 'scrum', 'python', 'js', 'html']
    },
    'Khalil Jbali': {
        'id': 6,
        'compatibility': 11,
        'skills': ['Angular', 'TypeScript', 'UI/UX', 'AWS RDS', 'PostgreSQL', 'MySQL', 
                  'Blender', 'Unity', '3D Modeling', 'Swagger', 'OpenAPI', 'REST', 
                  'Recherche Utilisateur', 'Figma', 'Workflow', 'Audit', 'Java']
    },
    'Ahlem Jbeli': {
        'id': 9,
        'compatibility': 11,
        'skills': ['Markdown', 'Swagger UI', 'Technical Writing', 'NLP', 'Python', 
                  'Machine Learning', 'PHP', 'Laravel', 'MySQL', 'Scrapy', 'API REST', 
                  'React Native', 'TypeScript', 'UI/UX', 'SQL Server', 'Data Modeling', 'ETL']
    },
    'Salwa Dhaouadi': {
        'id': 10,
        'compatibility': 10,
        'skills': ['ARKit', 'ARCore', 'Computer Vision', 'AWS', 'Architecture', 
                  'DevOps', 'Profiling', 'Dart VM', 'Optimisation', 'Stripe API', 
                  'Sécurité', 'Java']
    },
    'Sarra Awedi': {
        'id': 3,
        'compatibility': 9,
        'skills': ['Java', 'Spring Security', 'Cryptographie', 'Machine Learning', 
                  'Python', 'Scala', 'PHP', 'Laravel', 'MySQL', 'R', 'Pandas', 'Data Analysis']
    }
}

# Compétences requises
required_skills = ['JavaScript', 'Node.js', 'Express']

class EmployeeSkillsAnalyzer:
    def __init__(self, data, required_skills):
        self.data = data
        self.required_skills = required_skills
        self.df = self.create_dataframe()
        
    def create_dataframe(self):
        """Créer un DataFrame à partir des données"""
        rows = []
        for name, info in self.data.items():
            rows.append({
                'name': name,
                'id': info['id'],
                'compatibility': info['compatibility'],
                'skills_count': len(info['skills']),
                'has_javascript': 'JavaScript' in info['skills'],
                'has_nodejs': 'Node.js' in info['skills'],
                'has_express': 'Express' in info['skills']
            })
        return pd.DataFrame(rows)
    
    def plot_compatibility_distribution(self):
        """Graphique de distribution des compatibilités"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Histogramme
        ax1.hist(self.df['compatibility'], bins=10, alpha=0.7, color='skyblue', edgecolor='black')
        ax1.set_xlabel('Pourcentage de Compatibilité')
        ax1.set_ylabel('Nombre d\'Employés')
        ax1.set_title('Distribution des Compatibilités')
        ax1.grid(True, alpha=0.3)
        
        # Box plot
        ax2.boxplot(self.df['compatibility'], patch_artist=True, 
                   boxprops=dict(facecolor='lightgreen', alpha=0.7))
        ax2.set_ylabel('Pourcentage de Compatibilité')
        ax2.set_title('Distribution des Compatibilités (Box Plot)')
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def plot_employee_ranking(self):
        """Graphique de classement des employés"""
        plt.figure(figsize=(14, 8))
        
        # Trier par compatibilité
        df_sorted = self.df.sort_values('compatibility', ascending=True)
        
        # Créer des couleurs en fonction de la compatibilité
        colors = ['red' if x < 20 else 'orange' if x < 50 else 'lightgreen' if x < 80 else 'green' 
                 for x in df_sorted['compatibility']]
        
        bars = plt.barh(range(len(df_sorted)), df_sorted['compatibility'], color=colors, alpha=0.8)
        
        # Ajouter les valeurs sur les barres
        for i, (bar, value) in enumerate(zip(bars, df_sorted['compatibility'])):
            plt.text(value + 1, i, f'{value}%', va='center', fontweight='bold')
        
        plt.yticks(range(len(df_sorted)), df_sorted['name'])
        plt.xlabel('Compatibilité (%)')
        plt.title('Classement des Employés par Compatibilité')
        plt.grid(True, alpha=0.3, axis='x')
        
        # Légende
        plt.axvline(x=20, color='red', linestyle='--', alpha=0.5, label='Faible (<20%)')
        plt.axvline(x=50, color='orange', linestyle='--', alpha=0.5, label='Moyen (20-50%)')
        plt.axvline(x=80, color='lightgreen', linestyle='--', alpha=0.5, label='Bon (50-80%)')
        plt.legend()
        
        plt.tight_layout()
        plt.show()
    
    def plot_skills_analysis(self):
        """Analyse des compétences"""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # 1. Nombre de compétences par employé
        df_sorted = self.df.sort_values('skills_count', ascending=True)
        bars1 = ax1.barh(range(len(df_sorted)), df_sorted['skills_count'], 
                        color='steelblue', alpha=0.7)
        ax1.set_yticks(range(len(df_sorted)))
        ax1.set_yticklabels(df_sorted['name'])
        ax1.set_xlabel('Nombre de Compétences')
        ax1.set_title('Nombre de Compétences par Employé')
        
        # Ajouter les valeurs
        for i, (bar, value) in enumerate(zip(bars1, df_sorted['skills_count'])):
            ax1.text(value + 0.5, i, str(value), va='center')
        
        # 2. Compétences requises par employé
        required_data = []
        for name, info in self.data.items():
            req_count = sum(1 for skill in self.required_skills if skill in info['skills'])
            required_data.append({'name': name, 'required_skills': req_count})
        
        req_df = pd.DataFrame(required_data).sort_values('required_skills', ascending=True)
        colors2 = ['red' if x == 0 else 'orange' if x == 1 else 'yellow' if x == 2 else 'green' 
                  for x in req_df['required_skills']]
        
        bars2 = ax2.barh(range(len(req_df)), req_df['required_skills'], color=colors2, alpha=0.8)
        ax2.set_yticks(range(len(req_df)))
        ax2.set_yticklabels(req_df['name'])
        ax2.set_xlabel('Nombre de Compétences Requises Maîtrisées')
        ax2.set_title('Maîtrise des Compétences Requises')
        ax2.set_xticks([0, 1, 2, 3])
        
        # 3. Corrélation compétences/compatibilité
        ax3.scatter(self.df['skills_count'], self.df['compatibility'], 
                   alpha=0.7, s=100, color='purple')
        
        # Ajouter les noms
        for i, name in enumerate(self.df['name']):
            ax3.annotate(name.split()[0], 
                        (self.df.iloc[i]['skills_count'], self.df.iloc[i]['compatibility']),
                        xytext=(5, 5), textcoords='offset points', fontsize=8)
        
        ax3.set_xlabel('Nombre de Compétences')
        ax3.set_ylabel('Compatibilité (%)')
        ax3.set_title('Relation Compétences vs Compatibilité')
        ax3.grid(True, alpha=0.3)
        
        # 4. Top compétences dans l'équipe
        all_skills = []
        for info in self.data.values():
            all_skills.extend(info['skills'])
        
        skill_counts = Counter(all_skills)
        top_skills = dict(skill_counts.most_common(10))
        
        ax4.bar(range(len(top_skills)), list(top_skills.values()), 
               color='teal', alpha=0.7)
        ax4.set_xticks(range(len(top_skills)))
        ax4.set_xticklabels(list(top_skills.keys()), rotation=45, ha='right')
        ax4.set_ylabel('Nombre d\'Employés')
        ax4.set_title('Top 10 des Compétences dans l\'Équipe')
        
        plt.tight_layout()
        plt.show()
    
    def plot_interactive_dashboard(self):
        """Tableau de bord interactif avec Plotly"""
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Compatibilité par Employé', 'Distribution des Compatibilités',
                          'Compétences vs Compatibilité', 'Compétences Requises'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}],
                   [{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # 1. Graphique en barres de compatibilité
        df_sorted = self.df.sort_values('compatibility', ascending=False)
        fig.add_trace(
            go.Bar(x=df_sorted['name'], y=df_sorted['compatibility'],
                   name='Compatibilité', marker_color='lightblue'),
            row=1, col=1
        )
        
        # 2. Histogramme de distribution
        fig.add_trace(
            go.Histogram(x=self.df['compatibility'], nbinsx=8,
                        name='Distribution', marker_color='lightgreen'),
            row=1, col=2
        )
        
        # 3. Scatter plot compétences vs compatibilité
        fig.add_trace(
            go.Scatter(x=self.df['skills_count'], y=self.df['compatibility'],
                      mode='markers+text', text=self.df['name'].str.split().str[0],
                      textposition='top center', name='Employés',
                      marker=dict(size=10, color='purple')),
            row=2, col=1
        )
        
        # 4. Compétences requises
        required_data = []
        for name, info in self.data.items():
            req_count = sum(1 for skill in self.required_skills if skill in info['skills'])
            required_data.append(req_count)
        
        fig.add_trace(
            go.Bar(x=self.df['name'], y=required_data,
                   name='Compétences Req.', marker_color='orange'),
            row=2, col=2
        )
        
        fig.update_layout(height=800, showlegend=False,
                         title_text="Tableau de Bord - Analyse des Compétences")
        fig.show()
    
    def generate_summary_report(self):
        """Générer un rapport de synthèse"""
        print("="*60)
        print("RAPPORT D'ANALYSE DES COMPÉTENCES")
        print("="*60)
        
        # Statistiques générales
        print(f"\n📊 STATISTIQUES GÉNÉRALES:")
        print(f"   • Nombre total d'employés: {len(self.df)}")
        print(f"   • Compatibilité moyenne: {self.df['compatibility'].mean():.1f}%")
        print(f"   • Compatibilité médiane: {self.df['compatibility'].median():.1f}%")
        print(f"   • Écart-type: {self.df['compatibility'].std():.1f}%")
        
        # Top performers
        top_3 = self.df.nlargest(3, 'compatibility')
        print(f"\n🏆 TOP 3 EMPLOYÉS:")
        for i, (_, row) in enumerate(top_3.iterrows(), 1):
            print(f"   {i}. {row['name']} - {row['compatibility']}%")
        
        # Employés avec toutes les compétences requises
        all_required = []
        for name, info in self.data.items():
            if all(skill in info['skills'] for skill in self.required_skills):
                all_required.append((name, info['compatibility']))
        
        print(f"\n✅ EMPLOYÉS AVEC TOUTES LES COMPÉTENCES REQUISES:")
        if all_required:
            for name, comp in sorted(all_required, key=lambda x: x[1], reverse=True):
                print(f"   • {name} - {comp}%")
        else:
            print("   Aucun employé ne maîtrise toutes les compétences requises")
        
        # Analyse des compétences
        all_skills = []
        for info in self.data.values():
            all_skills.extend(info['skills'])
        
        skill_counts = Counter(all_skills)
        print(f"\n🔧 COMPÉTENCES LES PLUS RÉPANDUES:")
        for skill, count in skill_counts.most_common(5):
            percentage = (count / len(self.df)) * 100
            print(f"   • {skill}: {count} employés ({percentage:.1f}%)")
        
        # Recommandations
        print(f"\n💡 RECOMMANDATIONS:")
        
        high_performers = self.df[self.df['compatibility'] >= 65]
        if not high_performers.empty:
            print(f"   • Prioriser les {len(high_performers)} employés avec >65% de compatibilité")
        
        no_required = []
        for name, info in self.data.items():
            if not any(skill in info['skills'] for skill in self.required_skills):
                no_required.append(name)
        
        if no_required:
            print(f"   • Former les employés sans compétences requises: {', '.join(no_required)}")
        
        print("="*60)

# Utilisation
def main():
    # Créer l'analyseur
    analyzer = EmployeeSkillsAnalyzer(employees_data, required_skills)
    
    # Générer les visualisations
    print("Génération des graphiques d'analyse...")
    
    # 1. Distribution des compatibilités
    analyzer.plot_compatibility_distribution()
    
    # 2. Classement des employés
    analyzer.plot_employee_ranking()
    
    # 3. Analyse détaillée des compétences
    analyzer.plot_skills_analysis()
    
    # 4. Tableau de bord interactif (nécessite plotly)
    try:
        analyzer.plot_interactive_dashboard()
    except:
        print("Plotly non disponible pour le tableau de bord interactif")
    
    # 5. Rapport de synthèse
    analyzer.generate_summary_report()

if __name__ == "__main__":
    main()