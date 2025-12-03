import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
import matplotlib.patches as mpatches
import pandas as pd
import matplotlib
import matplotlib.font_manager as fm

# Suppression de la sélection de police emoji

# Données sans duration ni duration_weeks
sprint_data = {
    "Sprint 1": {
        "title": "Authentification et gestion des utilisateurs",
        "tasks": [
            {"id": 1, "story": "Connexion identifiant/mot de passe", "task": "POST authenticateUser", "priority": 1, "done": 100},
            {"id": 2, "story": "Déconnexion utilisateur", "task": "GET logoutUser", "priority": 1, "done": 100},
            {"id": 3, "story": "Valider compte utilisateur", "task": "GET confirmUser", "priority": 2, "done": 100},
            {"id": 4, "story": "Réinitialiser mot de passe", "task": "GET Resetpassword", "priority": 2, "done": 10},
            {"id": 5, "story": "Ajouter nouvel utilisateur", "task": "POST createUser", "priority": 1, "done": 80},
            {"id": 6, "story": "Consulter liste utilisateurs", "task": "GET getallUsers", "priority": 1, "done": 100},
            {"id": 7, "story": "Détails utilisateur", "task": "GET detailUser", "priority": 1, "done": 100},
            {"id": 8, "story": "Modifier infos utilisateur", "task": "PUT updateUser", "priority": 1, "done": 80},
            {"id": 9, "story": "Supprimer utilisateur", "task": "DELETE deleteUser", "priority": 1, "done": 40},
            {"id": 10, "story": "Envoyer email notification", "task": "POST SendMail", "priority": 3, "done": 100},
            {"id": 11, "story": "Récupérer fichier uploadé", "task": "GET getFile", "priority": 1, "done": 100},
            {"id": 12, "story": "Liste par rôle", "task": "GET getByRole", "priority": 3, "done": 10},
            {"id": 13, "story": "MAJ nombre tâches liées", "task": "PUT UpdateTaskCount", "priority": 3, "done": 10},
            {"id": 14, "story": "Récupérer employés disponibles", "task": "GET GetAvailableEmployees", "priority": 3, "done": 10}
        ]
    },
    "Sprint 2": {
        "title": "Gestion des projets",
        "new_tasks": [
            {"id": 15, "story": "Ajouter nouvel projet", "task": "POST createProject", "priority": 1, "done": 100},
            {"id": 16, "story": "Consulter liste projets", "task": "GET getallProjects", "priority": 1, "done": 100},
            {"id": 17, "story": "Détails projet", "task": "GET detailProject", "priority": 1, "done": 100},
            {"id": 18, "story": "Modifier infos projet", "task": "PUT updateProject", "priority": 1, "done": 100},
            {"id": 19, "story": "Supprimer projet", "task": "DELETE deleteProject", "priority": 1, "done": 40}
        ],
        "updated_tasks": [
            {"id": 4, "done": 100},
            {"id": 12, "done": 100}
        ]
    },
    "Sprint 3": {
        "title": "Gestion des tâches",
        "new_tasks": [
            {"id": 20, "story": "Ajouter nouvelle tache", "task": "POST createTask", "priority": 1, "done": 100},
            {"id": 21, "story": "Consulter liste taches", "task": "GET getallTasks", "priority": 1, "done": 100},
            {"id": 22, "story": "Détails tache", "task": "GET detailTask", "priority": 1, "done": 100},
            {"id": 23, "story": "Modifier infos tache", "task": "PUT updateTask", "priority": 1, "done": 100},
            {"id": 24, "story": "Supprimer tache", "task": "DELETE deleteTask", "priority": 1, "done": 100},
            {"id": 25, "story": "Lister tâches d'un projet", "task": "GET GetALLtasksbyPROJECTid", "priority": 2, "done": 100},
            {"id": 26, "story": "Détacher utilisateur d'une tâche", "task": "POST detachUserFromTask", "priority": 2, "done": 100},
            {"id": 27, "story": "Tâches affectées à utilisateur", "task": "GET GETALLTASKSBYUSERID", "priority": 2, "done": 100},
            {"id": 28, "story": "Supprimer tâches projet supprimé", "task": "DELETE deleteTasksByProjectId", "priority": 3, "done": 100},
            {"id": 29, "story": "Assigner utilisateur à tâche", "task": "POST attachUserToTask", "priority": 1, "done": 100}
        ],
        "updated_tasks": [
            {"id": 5, "done": 100},
            {"id": 8, "done": 100},
            {"id": 9, "done": 100},
            {"id": 13, "done": 100},
            {"id": 14, "done": 100},
            {"id": 19, "done": 100}
        ]
    },
    "Sprint 4": {
        "title": "Automatisation affectation tâches",
        "new_tasks": [
            {"id": 30, "story": "Comparer compétences utilisateur/tâche", "task": "POST match_skills_directly", "priority": 1, "done": 70},
            {"id": 31, "story": "Extraire compétences depuis CV PDF", "task": "POST extract_skills_from_cv", "priority": 1, "done": 70}
        ],
        "updated_tasks": []
    },
    "Sprint 5": {
        "title": "Optimisation avec JOBSHOP",
        "new_tasks": [
            {"id": 32, "story": "Lancer métaheuristique BRKGA", "task": "run_brkga", "priority": 1, "done": 100},
            {"id": 33, "story": "Lancer métaheuristique GRASP", "task": "run_grasp", "priority": 1, "done": 100},
            {"id": 34, "story": "Lancer métaheuristique GRASP-PR", "task": "run_grasp_pr", "priority": 1, "done": 100}
        ],
        "updated_tasks": [
            {"id": 30, "done": 100},
            {"id": 31, "done": 100}
        ]
    }
}

priority_colors = {
    1: '#1c2b4f',  
    2: '#0131b4', 
    3: '#d552d5'   # Vert pour basse priorité
}

def get_task_progress_by_sprint(task_id):
    progress_by_sprint = {}
    current_progress = 0
    for i in range(1, 6):
        sprint = sprint_data.get(f"Sprint {i}", {})
        updates = sprint.get("updated_tasks", [])
        for update in updates:
            if update["id"] == task_id:
                previous = current_progress
                current_progress = update["done"]
                progress_by_sprint[i] = current_progress - previous
    return progress_by_sprint

def get_completion_color(percentage):
    if percentage == 100:
        return '#27AE60'  # Vert foncé pour terminé
    elif percentage >= 70:
        return '#F1C40F'  # Jaune vif
    elif percentage >= 40:
        return '#E67E22'  # Orange
    else:
        return '#C0392B'  # Rouge

def build_cumulative_tasks(sprint_number):
    all_tasks = {}
    if sprint_number >= 1:
        for task in sprint_data["Sprint 1"]["tasks"]:
            all_tasks[task["id"]] = task.copy()
    sprint_names = ["Sprint 2", "Sprint 3", "Sprint 4", "Sprint 5"]
    for i, sprint_name in enumerate(sprint_names):
        if sprint_number >= i + 2:
            sprint_info = sprint_data[sprint_name]
            if "new_tasks" in sprint_info:
                for task in sprint_info["new_tasks"]:
                    all_tasks[task["id"]] = task.copy()
            if "updated_tasks" in sprint_info:
                for update in sprint_info["updated_tasks"]:
                    if update["id"] in all_tasks:
                        all_tasks[update["id"]]["done"] = update["done"]
    return list(all_tasks.values())

def create_gantt_chart(sprint_number, sprint_name):
    tasks = build_cumulative_tasks(sprint_number)
    tasks.sort(key=lambda x: ( x["id"]))
    
    plt.style.use('seaborn-v0_8-darkgrid')
    fig, ax = plt.subplots(figsize=(7, max(10, len(tasks) * 0.6)))

    plt.subplots_adjust(right=1.2, left=0.3)
    
    y_pos = np.arange(len(tasks))
    bar_height = 0.5
    
    for idx, task in enumerate(tasks):
        ax.barh(idx, 100, left=0, height=bar_height,
                color=priority_colors[task["priority"]], alpha=0.2, 
                hatch='//' if task["priority"] == 1 else ('xx' if task["priority"] == 2 else '..'),
                edgecolor=priority_colors[task["priority"]])
        
        ax.barh(idx, task["done"], left=0, height=bar_height,
                color=get_completion_color(task["done"]), alpha=0.8,
                edgecolor='black', linewidth=0.5)
        
        ax.text(task["done"] + 1, idx, f"{task['done']}%", 
                va='center', fontsize=9, fontweight='bold',
                bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=1))

    ax.set_yticks(y_pos)
    ax.set_yticklabels([""] * len(tasks))
    
    # Labels personnalisés sans emojis
    priority_symbols = {1: ' -P1- ', 2: ' -P2- ', 3: ' -P3- '}  # Pas d'emojis
    for idx, task in enumerate(tasks):
        color = priority_colors[task["priority"]]
        symbol = priority_symbols[task["priority"]]
        label = f" {task['story'][:35]}{'...' if len(task['story']) > 35 else ''} {symbol}".strip()
        ax.text(-15, idx, label, va='center', ha='right', 
                fontsize=10, color=color, fontweight='bold',
                bbox=dict(facecolor='white', alpha=0.3, edgecolor='none', pad=2))


    

    ax.set_xlim(0,100)
    ax.set_xlabel('Pourcentage d\'avancement', fontsize=11, labelpad=10, color='black')
    ax.set_ylabel('Tâches', fontsize=11, labelpad=10, color='black')
    ax.grid(True, alpha=0.8, axis='x', linestyle='--')
    
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["done"] == 100)
    avg_completion = sum(task["done"] for task in tasks) / len(tasks)
    title = f'{sprint_name} : {sprint_data[sprint_name]["title"]}\n'
    title += f'Total: {total_tasks} tâches | Terminées: {completed_tasks} | Progression: {avg_completion:.1f}%'
    plt.title(title, fontsize=12, fontweight='bold', pad=20, color='black', loc='right')

    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], color='#27AE60', lw=8, label='100% - Terminé'),
        Line2D([0], [0], color='#F1C40F', lw=8, label='70-99% - Presque fini'),
        Line2D([0], [0], color='#E67E22', lw=8, label='40-69% - En cours'),
        Line2D([0], [0], color='#C0392B', lw=8, label='0-39% - Peu avancé'),
        Line2D([0], [0], color=priority_colors[1], lw=8, label='Priorité 1 (Haute)'),
        Line2D([0], [0], color=priority_colors[2], lw=8, label='Priorité 2 (Moyenne)'),
        Line2D([0], [0], color=priority_colors[3], lw=8, label='Priorité 3 (Basse)')
    ]
    
    ax.legend(handles=legend_elements, loc='upper center', 
              bbox_to_anchor=(0.5, -0.1), ncol=2, fontsize=9)
    
    plt.tight_layout(rect=[0, 0.05, 1, 0.95])
    return fig


def generate_all_gantt_charts():
    figures = []
    for i in range(1, 6):
        sprint_name = f"Sprint {i}"
        print(f"Génération du diagramme de Gantt pour {sprint_name}...")
        fig = create_gantt_chart(i, sprint_name)
        figures.append(fig)
    print("Génération du résumé d'évolution...")
    return figures

if __name__ == "__main__":
    figures = generate_all_gantt_charts()
    for i, fig in enumerate(figures):
        plt.figure(fig.number)
        plt.show()
    save_figures = False
    if save_figures:
        for i in range(5):
            figures[i].savefig(f'gantt_sprint_{i+1}.png', dpi=300, bbox_inches='tight')
        figures[-1].savefig('project_evolution_summary.png', dpi=300, bbox_inches='tight')
        print("Tous les diagrammes de Gantt ont été sauvegardés!")
    print("Génération terminée!")
    print("Diagrammes générés:")
    for i in range(1, 6):
        tasks_count = len(build_cumulative_tasks(i))
        print(f"- Sprint {i}: {tasks_count} tâches cumulatives")
    print("- Résumé d'évolution du projet")
    # import matplotlib.pyplot as plt
# import numpy as np
# from matplotlib.patches import Rectangle
# import matplotlib.patches as mpatches
# import pandas as pd
# import matplotlib
# import matplotlib.font_manager as fm
# plt.rcParams.update({
#     'font.size': 12  # augmente la taille de TOUT le texte
# })

# # Données sans duration ni duration_weeks
# sprint_data = {
#     "Sprint 1": {
#         "title": "Authentification et gestion des utilisateurs",
#         "tasks": [
#             {"id": 1, "story": "Connexion identifiant/mot de passe", "task": "POST authenticateUser", "priority": 1, "done": 100},
#             {"id": 2, "story": "Déconnexion utilisateur", "task": "GET logoutUser", "priority": 1, "done": 100},
#             {"id": 3, "story": "Valider compte utilisateur", "task": "GET confirmUser", "priority": 2, "done": 100},
#             {"id": 4, "story": "Réinitialiser mot de passe", "task": "GET Resetpassword", "priority": 2, "done": 10},
#             {"id": 5, "story": "Ajouter nouvel utilisateur", "task": "POST createUser", "priority": 1, "done": 80},
#             {"id": 6, "story": "Consulter liste utilisateurs", "task": "GET getallUsers", "priority": 1, "done": 100},
#             {"id": 7, "story": "Détails utilisateur", "task": "GET detailUser", "priority": 1, "done": 100},
#             {"id": 8, "story": "Modifier infos utilisateur", "task": "PUT updateUser", "priority": 1, "done": 80},
#             {"id": 9, "story": "Supprimer utilisateur", "task": "DELETE deleteUser", "priority": 1, "done": 40},
#             {"id": 10, "story": "Envoyer email notification", "task": "POST SendMail", "priority": 3, "done": 100},
#             {"id": 11, "story": "Récupérer fichier uploadé", "task": "GET getFile", "priority": 1, "done": 100},
#             {"id": 12, "story": "Liste par rôle", "task": "GET getByRole", "priority": 3, "done": 10},
#             {"id": 13, "story": "MAJ nombre tâches liées", "task": "PUT UpdateTaskCount", "priority": 3, "done": 10},
#             {"id": 14, "story": "Récupérer employés disponibles", "task": "GET GetAvailableEmployees", "priority": 3, "done": 10}
#         ]
#     },
#     "Sprint 2": {
#         "title": "Gestion des projets",
#         "new_tasks": [
#             {"id": 15, "story": "Ajouter nouvel projet", "task": "POST createProject", "priority": 1, "done": 100},
#             {"id": 16, "story": "Consulter liste projets", "task": "GET getallProjects", "priority": 1, "done": 100},
#             {"id": 17, "story": "Détails projet", "task": "GET detailProject", "priority": 1, "done": 100},
#             {"id": 18, "story": "Modifier infos projet", "task": "PUT updateProject", "priority": 1, "done": 100},
#             {"id": 19, "story": "Supprimer projet", "task": "DELETE deleteProject", "priority": 1, "done": 40}
#         ],
#         "updated_tasks": [
#             {"id": 4, "done": 100},
#             {"id": 12, "done": 100}
#         ]
#     },
#     "Sprint 3": {
#         "title": "Gestion des tâches",
#         "new_tasks": [
#             {"id": 20, "story": "Ajouter nouvelle tache", "task": "POST createTask", "priority": 1, "done": 100},
#             {"id": 21, "story": "Consulter liste taches", "task": "GET getallTasks", "priority": 1, "done": 100},
#             {"id": 22, "story": "Détails tache", "task": "GET detailTask", "priority": 1, "done": 100},
#             {"id": 23, "story": "Modifier infos tache", "task": "PUT updateTask", "priority": 1, "done": 100},
#             {"id": 24, "story": "Supprimer tache", "task": "DELETE deleteTask", "priority": 1, "done": 100},
#             {"id": 25, "story": "Lister tâches d'un projet", "task": "GET GetALLtasksbyPROJECTid", "priority": 2, "done": 100},
#             {"id": 26, "story": "Détacher utilisateur d'une tâche", "task": "POST detachUserFromTask", "priority": 2, "done": 100},
#             {"id": 27, "story": "Tâches affectées à utilisateur", "task": "GET GETALLTASKSBYUSERID", "priority": 2, "done": 100},
#             {"id": 28, "story": "Supprimer tâches projet supprimé", "task": "DELETE deleteTasksByProjectId", "priority": 3, "done": 100},
#             {"id": 29, "story": "Assigner utilisateur à tâche", "task": "POST attachUserToTask", "priority": 1, "done": 100}
#         ],
#         "updated_tasks": [
#             {"id": 5, "done": 100},
#             {"id": 8, "done": 100},
#             {"id": 9, "done": 100},
#             {"id": 13, "done": 100},
#             {"id": 14, "done": 100},
#             {"id": 19, "done": 100}
#         ]
#     },
#     "Sprint 4": {
#         "title": "Automatisation affectation tâches",
#         "new_tasks": [
#             {"id": 30, "story": "Comparer compétences utilisateur/tâche", "task": "POST match_skills_directly", "priority": 1, "done": 70},
#             {"id": 31, "story": "Extraire compétences depuis CV PDF", "task": "POST extract_skills_from_cv", "priority": 1, "done": 70}
#         ],
#         "updated_tasks": []
#     },
#     "Sprint 5": {
#         "title": "Optimisation avec JOBSHOP",
#         "new_tasks": [
#             {"id": 32, "story": "Lancer métaheuristique BRKGA", "task": "run_brkga", "priority": 1, "done": 100},
#             {"id": 33, "story": "Lancer métaheuristique GRASP", "task": "run_grasp", "priority": 1, "done": 100},
#             {"id": 34, "story": "Lancer métaheuristique GRASP-PR", "task": "run_grasp_pr", "priority": 1, "done": 100}
#         ],
#         "updated_tasks": [
#             {"id": 30, "done": 100},
#             {"id": 31, "done": 100}
#         ]
#     }
# }

# priority_colors = {
#     1: '#1c2b4f',  
#     2: '#0131b4', 
#     3: '#d552d5'   
# }

# sprint_colors = {
#     1: '#E8F4FD',  # Bleu très clair
#     2: '#D1E7DD',  # Vert clair
#     3: '#F8D7DA',  # Rouge clair
#     4: '#FFF3CD',  # Jaune clair
#     5: '#E2E3E5'   # Gris clair
# }

# def get_completion_color(percentage):
#     if percentage == 100:
#         return '#27AE60'  # Vert foncé pour terminé
#     elif percentage >= 70:
#         return '#F1C40F'  # Jaune vif
#     elif percentage >= 40:
#         return '#E67E22'  # Orange
#     else:
#         return '#C0392B'  # Rouge

# def get_task_sprint_origin(task_id):
#     """Retourne le numéro du sprint où la tâche a été créée"""
#     if task_id <= 14:
#         return 1
#     elif task_id <= 19:
#         return 2
#     elif task_id <= 29:
#         return 3
#     elif task_id <= 31:
#         return 4
#     else:
#         return 5

# def get_task_evolution(task_id):
#     """Retourne l'évolution du pourcentage d'une tâche à travers les sprints"""
#     evolution = {}
    
#     # Sprint 1
#     for task in sprint_data["Sprint 1"]["tasks"]:
#         if task["id"] == task_id:
#             evolution[1] = task["done"]
#             break
    
#     # Sprints 2-5
#     for sprint_num in range(2, 6):
#         sprint_key = f"Sprint {sprint_num}"
#         sprint_info = sprint_data[sprint_key]
        
#         # Nouvelle tâche dans ce sprint
#         if "new_tasks" in sprint_info:
#             for task in sprint_info["new_tasks"]:
#                 if task["id"] == task_id:
#                     evolution[sprint_num] = task["done"]
        
#         # Mise à jour d'une tâche existante
#         if "updated_tasks" in sprint_info:
#             for update in sprint_info["updated_tasks"]:
#                 if update["id"] == task_id:
#                     evolution[sprint_num] = update["done"]
    
#     return evolution

# def build_all_tasks():
#     """Construit la liste de toutes les tâches avec leur état final"""
#     all_tasks = {}
    
#     # Sprint 1
#     for task in sprint_data["Sprint 1"]["tasks"]:
#         all_tasks[task["id"]] = task.copy()
    
#     # Sprints 2-5
#     for sprint_num in range(2, 6):
#         sprint_key = f"Sprint {sprint_num}"
#         sprint_info = sprint_data[sprint_key]
        
#         # Nouvelles tâches
#         if "new_tasks" in sprint_info:
#             for task in sprint_info["new_tasks"]:
#                 all_tasks[task["id"]] = task.copy()
        
#         # Mises à jour
#         if "updated_tasks" in sprint_info:
#             for update in sprint_info["updated_tasks"]:
#                 if update["id"] in all_tasks:
#                     all_tasks[update["id"]]["done"] = update["done"]
    
#     return list(all_tasks.values())

# def create_global_gantt_chart():
#     """Crée un diagramme de Gantt global avec tous les sprints"""
#     all_tasks = build_all_tasks()
#     all_tasks.sort(key=lambda x: x["id"])
    
#     plt.style.use('seaborn-v0_8-darkgrid')
#     fig, ax = plt.subplots(figsize=(16, max(12, len(all_tasks) * 0.7)))
    
#     plt.subplots_adjust(right=0.85, left=0.25, bottom=0.15, top=0.9)
    
#     y_pos = np.arange(len(all_tasks))
#     bar_height = 0.6
#     sprint_width = 12  # Largeur de chaque colonne de sprint
    
#     # Dessiner les barres pour chaque sprint
#     for sprint_num in range(1, 6):
#         x_offset = (sprint_num - 1) * sprint_width
        
#         for idx, task in enumerate(all_tasks):
#             task_evolution = get_task_evolution(task["id"])
#             task_origin = get_task_sprint_origin(task["id"])
            
#             # Barre de fond (si la tâche existe dans ce sprint)
#             if sprint_num in task_evolution or (sprint_num >= task_origin and task_evolution):
#                 current_done = task_evolution.get(sprint_num, task_evolution.get(max([s for s in task_evolution.keys() if s <= sprint_num], default=0), 0))
                
#                 # Barre de fond avec couleur du sprint
#                 ax.barh(idx, sprint_width-1, left=x_offset, height=bar_height,
#                         color=sprint_colors[sprint_num], alpha=0.3,
#                         edgecolor='gray', linewidth=0.5)
                
#                 # Barre de progression
#                 progress_width = (sprint_width-1) * current_done / 100
#                 ax.barh(idx, progress_width, left=x_offset, height=bar_height,
#                         color=get_completion_color(current_done), alpha=0.8,
#                         edgecolor='black', linewidth=0.5)
                
#                 # Affichage du pourcentage
#                 if current_done > 0:
#                     ax.text(x_offset + progress_width + 0.5, idx, f"{current_done}%", 
#                             va='center', fontsize=8, fontweight='bold',
#                             bbox=dict(facecolor='white', alpha=0.8, edgecolor='none', pad=1))
    
#     # Configuration des axes
#     ax.set_yticks(y_pos)
#     ax.set_yticklabels([""] * len(all_tasks))
    
    
#     # Labels des tâches avec indication du sprint d'origine
#     priority_symbols = {1: ' -P1- ', 2: ' -P2- ', 3: ' -P3- '}
#     for idx, task in enumerate(all_tasks):
#         color = priority_colors[task["priority"]]
#         symbol = priority_symbols[task["priority"]]
#         origin_sprint = get_task_sprint_origin(task["id"])
        
#         label = f"S{origin_sprint} | {task['story'][:30]}{'...' if len(task['story']) > 35 else ''} {symbol}".strip()
#         ax.text(-2, idx, label, va='center', ha='right', 
#                 fontsize=11, color=color, fontweight='bold',
#                 bbox=dict(facecolor='white', alpha=0.7, edgecolor='none', pad=2))
    
#     # Configuration de l'axe X
#     sprint_centers = [(i-1) * sprint_width + sprint_width/2 for i in range(1, 6)]
#     ax.set_xticks(sprint_centers)
#     ax.set_xticklabels([f'Sprint {i}' for i in range(1, 6)], fontsize=11, fontweight='bold')
    
#     ax.set_xlim(-1, 5 * sprint_width)
    
#     # Lignes de séparation entre sprints
#     for i in range(1, 5):
#         ax.axvline(x=i * sprint_width, color='gray', linestyle='--', alpha=0.5, linewidth=1)
    
#     # Titre avec statistiques globales
#     total_tasks = len(all_tasks)
#     completed_tasks = sum(1 for task in all_tasks if task["done"] == 100)
#     avg_completion = sum(task["done"] for task in all_tasks) / len(all_tasks)
    
#     title = 'Vue d\'ensemble du Projet - Évolution par Sprint\n'
#     title += f'Total: {total_tasks} tâches | Terminées: {completed_tasks} | Progression globale: {avg_completion:.1f}%'
#     plt.title(title, fontsize=14, fontweight='bold', pad=20, color='black')
    
#     # Légende
#     from matplotlib.lines import Line2D
#     legend_elements = [
#         Line2D([0], [0], color='#27AE60', lw=8, label='100% - Terminé'),
#         Line2D([0], [0], color='#F1C40F', lw=8, label='70-99% - Presque fini'),
#         Line2D([0], [0], color='#E67E22', lw=8, label='40-69% - En cours'),
#         Line2D([0], [0], color='#C0392B', lw=8, label='0-39% - Peu avancé'),
#         Line2D([0], [0], color=priority_colors[1], lw=8, label='Priorité 1 (Haute)'),
#         Line2D([0], [0], color=priority_colors[2], lw=8, label='Priorité 2 (Moyenne)'),
#         Line2D([0], [0], color=priority_colors[3], lw=8, label='Priorité 3 (Basse)')
#     ]
    
    
#     ax.legend(
#         handles=legend_elements,
#         loc='upper center',        # position en haut du bas de la figure
#         bbox_to_anchor=(0.5, -0.1),# centré horizontalement, et un peu en dessous du graphique
#         ncol=3,                    # nombre de colonnes pour compacter la légende (tu peux ajuster)
#         fontsize=9
#     )

#     plt.tight_layout()
#     return fig


# # Statistiques par sprint
# def print_sprint_statistics():
#     print("=== STATISTIQUES PAR SPRINT ===")
#     for sprint_num in range(1, 6):
#         sprint_key = f"Sprint {sprint_num}"
#         sprint_info = sprint_data[sprint_key]
        
#         new_tasks_count = len(sprint_info.get("new_tasks", []))
#         updated_tasks_count = len(sprint_info.get("updated_tasks", []))
        
#         if sprint_num == 1:
#             new_tasks_count = len(sprint_info["tasks"])
#             updated_tasks_count = 0
        
#         print(f"\n{sprint_key}: {sprint_info['title']}")
#         print(f"  - Nouvelles tâches: {new_tasks_count}")
#         print(f"  - Tâches mises à jour: {updated_tasks_count}")

# if __name__ == "__main__":
#     print("Génération du diagramme de Gantt global...")
#     fig = create_global_gantt_chart()
    
#     print_sprint_statistics()
    
#     # Affichage
#     plt.show()
    
#     # Optionnel : sauvegarder
#     save_figure = True
#     if save_figure:
#         fig.savefig('gantt_global_project.png', dpi=300, bbox_inches='tight')
#         print("Diagramme global sauvegardé!")
    
#     print("Génération terminée!")