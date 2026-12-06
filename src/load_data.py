import csv


def load_data(filename):
    data = []

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data


if __name__ == "__main__":
    data = load_data("data/source.csv")

    print("Файл успешно прочитан!")
    print("Количество записей:", len(data))
    print("Первый элемент:", data[0])
