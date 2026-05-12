def load_cook_book(file_name):
    cook_book = {}

    with open(file_name, encoding='utf-8') as file:
        while True:
            dish_name = file.readline().strip()

            if not dish_name:
                break

            ingredients_count = int(file.readline().strip())
            ingredients_list = []

            for _ in range(ingredients_count):
                ingredient = file.readline().strip().split(' | ')

                ingredients_list.append({
                    'ingredient_name': ingredient[0],
                    'quantity': int(ingredient[1]),
                    'measure': ingredient[2]
                })

            cook_book[dish_name] = ingredients_list

            file.readline()

    return cook_book


def get_shop_list_by_dishes(dishes, person_count, cook_book):
    shop_list = {}

    for dish in dishes:
        if dish not in cook_book:
            print(f'Блюдо "{dish}" отсутствует в книге рецептов')
            continue

        for ingredient in cook_book[dish]:
            name = ingredient['ingredient_name']
            measure = ingredient['measure']
            quantity = ingredient['quantity'] * person_count

            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {
                    'measure': measure,
                    'quantity': quantity
                }

    return shop_list


def merge_files(files_list, result_file):
    files_data = []

    for file_name in files_list:
        with open(file_name, encoding='utf-8') as file:
            lines = file.readlines()

            files_data.append({
                'name': file_name,
                'lines_count': len(lines),
                'content': lines
            })

    files_data.sort(key=lambda x: x['lines_count'])

    with open(result_file, 'w', encoding='utf-8') as result:
        for file_data in files_data:
            result.write(file_data['name'] + '\n')
            result.write(str(file_data['lines_count']) + '\n')
            result.writelines(file_data['content'])
            result.write('\n')


# ЗАДАНИЕ 1

cook_book = load_cook_book('recipes.txt')

print(cook_book)


# ЗАДАНИЕ 2

print(
    get_shop_list_by_dishes(
        ['Запеченный картофель', 'Омлет'],
        2,
        cook_book
    )
)


# ЗАДАНИЕ 3

files = ['1.txt', '2.txt', '3.txt']

merge_files(files, 'result.txt')

print('Файлы успешно объединены в result.txt')