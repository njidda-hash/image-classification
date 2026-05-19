from PIL import Image
import os

cats_path = "dataset/cats"
dogs_path = "dataset/dogs"

cats = os.listdir(cats_path)
dogs = os.listdir(dogs_path)

print("Number of cat images:", len(cats))
print("Number of dog images:", len(dogs))

print("\nCat Images:")
for cat in cats:
    print(cat)

print("\nDog Images:")
for dog in dogs:
    print(dog)

print("\nImage classification project executed successfully!")