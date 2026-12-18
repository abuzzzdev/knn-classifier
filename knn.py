import json


def r_point(c):
        x=int(input('Введите координаты точки по значению х: '))
        y = int(input('Введите координаты точки по значению y: '))
        koord = (x,y)
        point_class = str(input('Введите класс точки по значению: '))
        a = str(input('Хотите ли вы добавить еще одну точку? Если да, введите y, если нет, нажмите любую другую клавишу: '))
        if a=='y' or a=='у':
            return r_point(c) and collect_points(c, point_class, koord)
        else:
            return collect_points(c, point_class, koord)

def collect_points(a,b,c):
    a.setdefault(b,[]).append(c)
    return a

def count(points):
    return len(points),sum(len(i) for i in points.values())

def read_k(total):
    print("Введите координаты точки k неизвестного класса.")
    x = int(input('Введите координаты точки по значению х: '))
    y = int(input('Введите координаты точки по значению y: '))
    koord = (x, y)
    k = int(input('Введите количество ближайших соседей k: '))
    if k>total or k<1:
        while k>total or k<1:
            k = int(input('Введите количество ближайших соседей k (k должно быть не больше общего количества точек, и не меньше 1): '))
        return koord, k
    else: return koord, k

def distance(p1, p2, metric='euclid'):
    if metric == 'manhattan':
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])
    d = (p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2
    return d

def neighbours(data, point, k, metric='euclid'):
    a=[]
    for key, i in data.items():
        for j in i:
            a.append(((distance(j,point,metric), j),key))
    a.sort()
    a=a[:k]
    b={}
    for dist, key in a:
        b.setdefault(key,[]).append(dist)
    return b

def read_metric():
    print('Выберите метрику расстояния: 1 - евклидова, 2 - манхэттенская')
    choice = input('Введите 1 или 2: ')
    while choice not in ('1', '2'):
        choice = input('Ошибка. Введите 1 или 2: ')
    if choice == '2':
        return 'manhattan'
    return 'euclid'

def save_data(data, path):
    """Сохраняет выборку в JSON-файл."""
    plain = {label: [list(p) for p in points]
             for label, points in data.items()}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(plain, f, ensure_ascii=False)

def load_data(path):
    """Читает выборку из файла; None, если файла нет или он повреждён."""
    try:
        with open(path, encoding="utf-8") as f:
            raw = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    return {label: [tuple(p) for p in points]
            for label, points in raw.items()}

DATA_FILE = "data.json"

def main():
    points = load_data(DATA_FILE)
    if points is not None:
        total = sum(len(p) for p in points.values())
        answer = input(f"Найдена сохранённая выборка ({total} точек). "
                       "Использовать? (y/n): ")
        if answer.strip().lower() != "y":
            points = None
    if points is None:
        points = {}
        r_point(points)
        save_data(points, DATA_FILE)
    print(points)
    counts=count(points)
    print(counts)
    print('Количество классов:', counts[0], " Количество точек:", counts[1])
    total_k=read_k(counts[1])
    print(total_k)
    k_koord=total_k[0]
    k=total_k[1]
    print('Координаты точки без класса:', k_koord, 'количество искомых точек рядом:', k)
    metric=read_metric()
    print('Метрика:', metric)
    neib=neighbours(points,k_koord,k,metric)
    print(neib)
    print('Ближайшие соседи точки', k_koord, ':')
    for key, value in neib.items():
        for j in value:
            print(j[1],'расстояние', j[0],'класс', key)
    votes={}
    for key, value in neib.items():
        votes[key]=len(value)
    for key, value in votes.items():
        print('Голоса:', key,'-', value)
    win=max(votes, key=votes.get)
    print('Предсказанная метка класса:',win)

if __name__ == '__main__':
    main()