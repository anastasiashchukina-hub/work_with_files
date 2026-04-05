def forming_receipt_book(filename):
    cook_book = {}

    with open(filename,'r', encoding='utf-8') as file:
        line = file.readlines()

    i = 0
    while i < len(line):
        name = line[i].strip()
        if not name:
            i += 1
            continue

        i += 1
        ingredient_count = int(line[i].strip())

        ingredients = []
        for j in range(ingredient_count):
            i += 1
            ingredient_line = line[i].strip()
            parts = [part.strip() for part in ingredient_line.split('|')]
            if len(parts) == 3:
                ingredient_name, quantity, measure = parts
                ingredients.append({
                    'ingredient_name': ingredient_name,
                    'quantity': quantity,
                    'measure': measure
                })
        cook_book[name] = ingredients
        i += 1

    return cook_book

cook_book = forming_receipt_book('receipt.txt')

def get_shop_list_by_dishes(dishes, person_count):
    shop_list = {}

    for dish, ingredients in cook_book.items():
        if dish in dishes:
            for ingredient in ingredients:
                ingredient_name = ingredient['ingredient_name']
                quantity = ingredient['quantity'] * person_count
                measure = ingredient['measure']

                if ingredient_name not in shop_list:
                    shop_list[ingredient_name] = {
                        'quantity': quantity,
                        'measure': measure
                    }
                else:
                    shop_list[ingredient_name]['quantity'] += quantity

    return shop_list

print(get_shop_list_by_dishes(['Запеченный картофель', 'Омлет'], 2))

def merge_files(folder):
    files = []
    for name in ['1.txt', '2.txt', '3.txt']:
        with open(folder + '/' + name, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        files.append([name, lines])

    for i in range(len(files)):
        for j in range(i+1, len(files)):
            if len(files[i][1]) > len(files[j][1]):
                files[i], files[j] = files[j], files[i]

    with open('result.txt', 'w', encoding='utf-8') as out:
        for name, content in files:
            out.write(name+'\n')
            out.write(str(len(content))+'\n')
            out.writelines(content)
            out.write('\n')

merge_files('folder')