from groq import Groq
#Pour pouvoir lire les variables d'evironnement (La cle API)
import os
#Pour charger le fichier .env
from dotenv import load_dotenv
#Rend l'API disponible
load_dotenv()

client= Groq(api_key=os.getenv("GROQ_API_KEY"))

#Charger un fichier txt qui sert de connaissance a l'ia
with open("ia.txt", "r", encoding="utf-8") as f:
    contenu_document=f.read()

#Injection memoire a chaque echange
historique=[
    {
        "role":"system",
        "content":f"Tu es un assistant qui repond aux questions UNIQUEMENT a partir du document suivant. Si la reponse n'est pas dans le document, dis-le clairement.\n\nDOCUMENT:\n{contenu_document}"
    }
]

#Boucle de conservation 
print("Assistant pret. Tape 'exit' pour quitter. \n" )

while True:
    question=input ("Toi: ")
    if question.lower()=="exit":
        break

    #Ajoute la question de l'user a l'historique
    historique.append({"role":"user", "content": question})

    #On envoie une requete a l'API 
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile", #Le modele utiliser
        messages=historique,
        temperature=0.3,
        max_tokens=500  
    )

    reponse_ia=response.choices[0].message.content
    #Reponse de l'IA
    print(f"IA: {reponse_ia}\n")
    #Ajoute des reponses de l'IA dans l'historique
    historique.append({"role":"assistant", "content": reponse_ia})