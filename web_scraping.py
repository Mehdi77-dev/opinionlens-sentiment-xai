import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

def scrape_reviews(url, max_pages=1):
    """
    Fonction robuste pour scraper des avis avec rotation d'User-Agents, 
    gestion des erreurs (try-except) et throttling (délais aléatoires).
    """
    print(f"Lancement du scraping sur : {url}")
    
    # 1. Rotation des User-Agents (Standards de l'industrie pour éviter le blocage)
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
    ]
    
    reviews_data = []
    
    for page in range(1, max_pages + 1):
        # On suppose que le site utilise une pagination standard par paramètre (ex: ?page=2)
        # À adapter selon le site web cible
        paginated_url = f"{url}?page={page}"
        print(f"Extraction de la page {page}...")
        
        # Choix aléatoire d'un User-Agent pour cette requête
        headers = {
            "User-Agent": random.choice(user_agents),
            "Accept-Language": "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7"
        }
        
        try:
            # 4. Gestion des requêtes avec timeout explicite
            response = requests.get(paginated_url, headers=headers, timeout=10)
            
            # Déclenche une exception pour les codes d'erreur HTTP (ex: 403, 404, 429)
            response.raise_for_status() 
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 5. Extraction (Mock-up avec sélecteurs génériques)
            # Il faudra inspecter le site cible et changer "div.review-text" et "span.rating"
            review_containers = soup.select('div.review-container') # Un conteneur englobant l'avis (Mock)
            
            # Si le site n'a pas de conteneur, on peut cibler directement les textes
            # Ici on simule une boucle sur les conteneurs d'avis
            texts = soup.select('div.review-text')
            ratings = soup.select('span.rating')
            
            # Parcours zippé (simulation)
            for text_elem in texts:
                text_content = text_elem.get_text(strip=True)
                # Mock rating : s'il n'y en a pas on met 0 par défaut
                rating_content = 0 
                
                if text_content:
                    reviews_data.append({
                        'review_text': text_content,
                        'rating': rating_content,
                        'category': 'enrichissement_scraping'
                    })
            
            print(f" -> {len(texts)} avis trouves sur la page {page}.")
            
        except requests.exceptions.HTTPError as http_err:
            print(f"Erreur HTTP sur la page {page} : {http_err}")
            # Si on tombe sur un 429 (Too Many Requests) ou 403 (Forbidden), on arrête tout
            if response.status_code in [429, 403]:
                print("Arret critique pour cause de bannissement temporaire ou rate-limit.")
                break
        except requests.exceptions.Timeout:
            print(f"Timeout (delai depasse) sur la page {page}. On passe a la suivante.")
        except requests.exceptions.RequestException as e:
            print(f"Erreur inattendue sur la page {page} : {e}")
            break
            
        # 3. Throttling : Délai aléatoire (éthique et furtivité)
        # Seulement s'il reste des pages à scraper
        if page < max_pages:
            delay = random.uniform(2.0, 5.0)
            print(f"Attente de {delay:.2f} secondes pour eviter la surcharge...")
            time.sleep(delay)
            
    # 6. Création du DataFrame et Exportation
    df_scraped = pd.DataFrame(reviews_data)
    
    csv_filename = "scraped_reviews.csv"
    if not df_scraped.empty:
        df_scraped.to_csv(csv_filename, index=False, encoding='utf-8')
        print(f"\nScraping termine ! {len(df_scraped)} avis sauvegardes dans '{csv_filename}'.")
    else:
        print("\nAucun avis recupere. Pense a ajuster les selecteurs CSS pour ton site cible.")
        # On sauvegarde quand même un CSV vide avec les bonnes colonnes
        df_scraped = pd.DataFrame(columns=['review_text', 'rating', 'category'])
        df_scraped.to_csv(csv_filename, index=False)
        
    return df_scraped

if __name__ == "__main__":
    # URL fictive pour le test
    test_url = "https://exemple.com/avis-produits"
    df = scrape_reviews(test_url, max_pages=3)
    
    if not df.empty:
        print(df.head())
