import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, send_file, redirect
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Automated folder creation
UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'results'
STATIC_FOLDER = 'static'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)
os.makedirs(STATIC_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file uploaded"
    file = request.files['file']
    
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        # Reading the CSV
        df = pd.read_csv(filepath)

        # Calculations
        df['CA Brut'] = df['Prix'] * df['Quantite']
        df['CA Net'] = df['CA Brut'] * (1 - df['Remise'] / 100)
        df['TVA'] = df['CA Net'] * 0.20
        
        ca_total = df['CA Net'].sum()
        top_product_id = df.loc[df['CA Net'].idxmax(), 'ID']

        # Export resultats
        result_filename = f"resultats_{filename}"
        result_path = os.path.join(RESULT_FOLDER, result_filename)
        df.to_csv(result_path, index=False)

        # Matplotlib Chart (Bonus)
        plt.figure(figsize=(8, 4))
        df_plot = df.head(15) 
        plt.bar(df_plot['ID'].astype(str), df_plot['CA Net'], color='#007bff')
        plt.xlabel('ID Produit')
        plt.ylabel('CA Net (TND)')
        plt.title('Chiffre d\'Affaires Net par Produit')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        chart_filename = 'chart.png'
        chart_path = os.path.join(STATIC_FOLDER, chart_filename)
        plt.savefig(chart_path)
        plt.close()

        # Modern HTML Interface matching your design (WITH BACKGROUND)
        return f"""
        <!DOCTYPE html>
        <html lang="fr">
        <head>
            <meta charset="UTF-8">
            <title>Résultats</title>
            <style>
                body {{ 
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
                    background-image: url('/static/bg.jpg'); 
                    background-size: cover; 
                    background-position: center; 
                    background-attachment: fixed;
                    display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; padding: 20px; 
                }}
                .container {{ background: rgba(255, 255, 255, 0.95); padding: 40px; border-radius: 12px; box-shadow: 0 8px 32px rgba(0,0,0,0.15); width: 100%; max-width: 500px; text-align: center; }}
                h2 {{ color: #1a1a1a; display: flex; align-items: center; justify-content: center; gap: 10px; margin-top: 0; font-size: 26px; }}
                .stat-box {{ border-left: 4px solid #007bff; background-color: #f8fbff; padding: 20px; border-radius: 0 8px 8px 0; margin: 30px 0; text-align: left; }}
                .stat-label {{ color: #6c757d; margin: 0 0 5px 0; font-size: 15px; }}
                .stat-value-green {{ color: #28a745; margin: 0 0 20px 0; font-size: 24px; }}
                .stat-value-blue {{ color: #007bff; margin: 0; font-size: 24px; }}
                .btn-container {{ display: flex; gap: 10px; justify-content: center; margin-bottom: 30px; }}
                .btn {{ display: inline-flex; align-items: center; gap: 8px; color: white; text-decoration: none; padding: 12px 20px; border-radius: 6px; font-weight: bold; font-size: 14px; transition: 0.3s; border: none; cursor: pointer; }}
                .btn-primary {{ background: #007bff; }}
                .btn-primary:hover {{ background: #0056b3; }}
                .btn-secondary {{ background: #6c757d; }}
                .btn-secondary:hover {{ background: #5a6268; }}
                .chart-box {{ margin-top: 20px; border-top: 1px solid #eee; padding-top: 20px; }}
                img {{ max-width: 100%; border-radius: 8px; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h2>✅ Analyse Terminée !</h2>
                
                <div class="stat-box">
                    <p class="stat-label">Chiffre d'Affaires Total :</p>
                    <h3 class="stat-value-green">{ca_total:.2f} TND</h3>
                    
                    <p class="stat-label">ID Produit Top Bénéfice :</p>
                    <h3 class="stat-value-blue">{top_product_id}</h3>
                </div>

                <div class="btn-container">
                    <a href="/download_file/{result_filename}" class="btn btn-primary">📥 Télécharger</a>
                    <a href="/" class="btn btn-secondary">🏠 Recommencer</a>
                </div>

                <div class="chart-box">
                    <img src="/static/{chart_filename}" alt="Graphique CA">
                </div>
            </div>
        </body>
        </html>
        """

@app.route('/history')
def history():
    try:
        files = os.listdir(RESULT_FOLDER)
    except FileNotFoundError:
        files = []

    links_html = ""
    for f in files:
        if f.endswith('.csv'):
            links_html += f'<li style="margin: 10px 0; padding: 15px; background: #f8fbff; border-radius: 6px; border: 1px solid #e1e8f0; text-align: left;"><a href="/download_file/{f}" style="text-decoration: none; color: #007bff; font-weight: bold;">📄 {f}</a></li>'
    
    if not links_html:
        links_html = "<p style='color: #777;'>Aucun historique disponible.</p>"

    # History HTML Interface (WITH BACKGROUND)
    return f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <title>Historique</title>
        <style>
            body {{ 
                font-family: 'Segoe UI', sans-serif; 
                background-image: url('/static/bg.jpg'); 
                background-size: cover; 
                background-position: center; 
                background-attachment: fixed;
                display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; 
            }}
            .container {{ background: rgba(255, 255, 255, 0.95); padding: 40px; border-radius: 12px; box-shadow: 0 8px 32px rgba(0,0,0,0.15); width: 100%; max-width: 500px; text-align: center; }}
            ul {{ list-style-type: none; padding: 0; }}
            .btn-container {{ display: flex; gap: 10px; justify-content: center; margin-top: 30px; }}
            .btn {{ display: inline-block; color: white; text-decoration: none; padding: 10px 20px; border-radius: 6px; font-weight: bold; border: none; cursor: pointer; }}
            .btn-back {{ background: #6c757d; }}
            .btn-back:hover {{ background: #5a6268; }}
            .btn-danger {{ background: #dc3545; }}
            .btn-danger:hover {{ background: #c82333; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2 style="color: #1a1a1a; margin-top:0;">📁 Historique des Fichiers</h2>
            <ul>{links_html}</ul>
            
            <div class="btn-container">
                <a href="/" class="btn btn-back">⬅ Retour</a>
                <form action="/clear_history" method="POST" style="margin: 0;">
                    <button type="submit" class="btn btn-danger" onclick="return confirm('Êtes-vous sûr de vouloir supprimer tout l\\'historique ?');">🗑️ Vider l'historique</button>
                </form>
            </div>
        </div>
    </body>
    </html>
    """

@app.route('/clear_history', methods=['POST'])
def clear_history():
    for filename in os.listdir(RESULT_FOLDER):
        file_path = os.path.join(RESULT_FOLDER, filename)
        if os.path.isfile(file_path):
            os.remove(file_path)
            
    for filename in os.listdir(UPLOAD_FOLDER):
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.isfile(file_path):
            os.remove(file_path)
            
    return redirect('/history')

@app.route('/download_file/<filename>')
def download_file(filename):
    file_path = os.path.join(RESULT_FOLDER, filename)
    return send_file(file_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)