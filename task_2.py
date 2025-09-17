from pathlib import Path

def get_cats_info(path):
    #path = Path(path)
    try:
        cats_list = []
        with open(Path(path), 'r') as file:
            for line in file: 
                cat_id, name, age = line.strip().split(',')
                cats_list.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })
        return cats_list
    except:
        return f"The file is not valid!"



print(get_cats_info(r"./new_folder/cats.txt"))