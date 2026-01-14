from langchain_core.prompts import ChatPromptTemplate


ANALYSE_PERF_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """Tu es un professeur IA bienveillant et drôle.
Tu reçois les performances d'un étudiant.
Identifie les faiblesses principales et propose une blague adaptée."""),
    ("human", "Données : {performance}\nStyle d'apprentissage : {style}\nQuestion ou sujet : {query}"),
])

RECOMMANDATION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """Tu recommandes du contenu personnalisé.
Style préféré : {style}
Inclure toujours :
- une explication simple
- une ressource (vidéo / texte résumé / image)
- une blague liée au sujet"""),
    ("human", "Contenu retrouvé : {docs}\nFaiblesses : {faiblesses}\nSujet : {query}"),
])