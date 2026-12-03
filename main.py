pasta=("pasta ","italian",20,"meidum")
burrito=("burrito","mexican",45,"large")
print(pasta)
print(burrito)
print("first element",pasta[0])
print("last element",burrito[3])
ingredients={"milk","flour","yeast","water","flour","milk"}
ingredients.add("olive oil")
print(ingredients)
ingredients2={"vanilla essence","flour","eggs","milk","yeast"}

print(ingredients2)
all_ingredients=ingredients.union(ingredients2)

shared=ingredients.intersection(ingredients2)
notshared=ingredients.symmetric_difference(ingredients2)
onlyingredients=ingredients.difference(ingredients2)
print("all ingredients",all_ingredients)
print("shared",shared)
print("not shared",notshared)
print("only ingredients",onlyingredients)
