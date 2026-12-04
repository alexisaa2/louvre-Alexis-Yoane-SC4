# louvre-Alexis-Yoane-SC4

Commande utile pour accélerer à entrer dans le terminal pycharm : 

git config --local alias.envoie '!echo Message du commit : && head -n 1 | git commit -a -F - && git push origin master:main'

Elle sert pour push facilement, une fois éxécuté on a simplement besoin de faire 
"git envoie" puis écrire un commentaire et ça push tout seul

Pour synchroniser ses fichiers avec ce qu'il y a déja on fait : 

git config --local alias.recup 'pull --ff-only origin main'

Et ensuite quand on voudra récupérer les modifs on aura qu'a faire git recup



Alexis :
Je me suis arrêté à 3.4.2.3. def ecrire_json(donnees, nom)

Je l'ai pas encore commencé