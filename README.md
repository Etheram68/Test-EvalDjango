# Evaluation Django

Ce projet est une évaluation pour les candidats qui veulent mettre à l'épreuve leurs connaissances de Python, de l'HTML, du CSS et de Javascript. Il faudra également maitriser Git, puisque le projet devra être cloné et que chaque étape devra faire l'objet d'une branche Git séparée, mais basée sur la branche de la précédente étape.

Les consignes seront affichées au lancement du projet.

## Durée de résolution
Le projet est assez simple, donc pour un développeur expérimenté, il faudra quelques minutes pour en prendre connaissance et une vingtaine de minutes pour résoudre toutes les étapes.


## Configuration du projet

Vous devez cloner le projet avec Git, puis créer un environnement virtuel avant de l'activer :

``` bash
python -m venv venv
venv\Scripts\activate 
```

Ensuite installez les dépendences :
``` bash
pip install -r requirements.txt
```

Lancez les migrations : 
``` bash
python manage.py migrate
```


### Lancement de l'évaluation
Vous devez lancer la commande suivante et accéder aux instructions depuis votre navigateur  
``` bash
python manage.py runserver
```

### Conseil du recruteur
Proposez le fruit de votre travail sur un dépôt privé accessible uniquement par invitation, si vous ne voulez pas que les candidats concurrents s'appuient sur vos travaux pour leur test. 