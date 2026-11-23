import flet as ft  # подключаем Flet


def box(n, color=ft.Colors.BLUE, w=50, h=50):  # помощница: делает цветной квадрат с номером
    return ft.Container(  # квадрат — это контейнер
        content=ft.Text(str(n), color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),  # номер внутри
        width=w, height=h,  # размеры квадрата
        bgcolor=color,  # цвет квадрата
        alignment=ft.Alignment.CENTER,  # номер по центру квадрата
        border_radius=6,  # лёгкое скругление
    )


def frame(content, w=420, h=None):  # помощница: рисует рамку вокруг области, чтобы было видно границы
    return ft.Container(  # рамка — тоже контейнер
        content=content,  # то, что внутри
        width=w, height=h,  # размеры области
        border=ft.Border.all(1, ft.Colors.GREY),  # серая рамка
        margin=ft.Margin.only(bottom=10),  # отступ снизу от следующего блока
    )


def title(text):  # помощница: заголовок раздела
    return ft.Text(text, size=20, weight=ft.FontWeight.BOLD)  # крупный жирный текст


def main(page: ft.Page):  # главная функция
    page.title = "Расположение элементов"  # заголовок окна
    page.scroll = ft.ScrollMode.AUTO  # прокрутка страницы
    page.padding = 20  # отступ содержимого от краёв окна
    page.window.width = 600  # ширина окна (только десктоп)
    page.window.height = 800  # высота окна (только десктоп)


    # 0. ВЫРАВНИВАНИЕ ВСЕЙ СТРАНИЦЫ (раскомментируйте — всё содержимое сместится)

    # page.vertical_alignment = ft.MainAxisAlignment.CENTER      # все элементы по центру по вертикали
    # page.horizontal_alignment = ft.CrossAxisAlignment.CENTER   # все элементы по центру по горизонтали
    # (page.spacing = 20 — расстояние между элементами страницы)


    # 1. COLUMN — элементы друг под другом
    # Две оси: ГЛАВНАЯ (для Column — вертикаль) и ПОПЕРЁЧНАЯ (горизонталь)
    page.add(title("1. Column: alignment (вертикаль)"))  # заголовок
    for mode in [  # перебираем варианты главной оси
        ft.MainAxisAlignment.START,  # прижать к началу (вверх)
        ft.MainAxisAlignment.CENTER,  # по центру
        ft.MainAxisAlignment.END,  # прижать к концу (вниз)
        ft.MainAxisAlignment.SPACE_BETWEEN,  # равные промежутки между, края прижаты
    ]:
        page.add(ft.Text(f"alignment = {mode.name}"))  # подпись: какой режим показываем
        page.add(frame(  # рамка вокруг колонки
            ft.Column(  # колонка
                [box(1), box(2), box(3)],  # три элемента
                alignment=mode,  # главная ось: вертикаль
                expand=True,  # колонка занимает всю высоту рамки (иначе нечего распределять)
            ),
            h=200,  # высота рамки
        ))

    page.add(title("1б. Column: horizontal_alignment (горизонталь)"))  # заголовок
    for mode in [ft.CrossAxisAlignment.START, ft.CrossAxisAlignment.CENTER, ft.CrossAxisAlignment.END]:  # варианты поперечной оси
        page.add(ft.Text(f"horizontal_alignment = {mode.name}"))  # подпись
        page.add(frame(  # рамка
            ft.Column(  # колонка
                [box(1), box(2)],  # два элемента
                horizontal_alignment=mode,  # поперечная ось: горизонталь
                width=420,  # без ширины колонка сожмётся и выравнивать будет нечего
            ),
        ))

    # 2. ROW — элементы в строку
    # Главная ось для Row — горизонталь
    page.add(title("2. Row: alignment (горизонталь)"))  # заголовок
    for mode in [  # все варианты главной оси
        ft.MainAxisAlignment.START,  # слева
        ft.MainAxisAlignment.CENTER,  # по центру
        ft.MainAxisAlignment.END,  # справа
        ft.MainAxisAlignment.SPACE_BETWEEN,  # промежутки только между элементами
        ft.MainAxisAlignment.SPACE_AROUND,  # промежутки вокруг каждого (по краям вдвое меньше)
        ft.MainAxisAlignment.SPACE_EVENLY,  # абсолютно равные промежутки везде
    ]:
        page.add(ft.Text(f"alignment = {mode.name}"))  # подпись
        page.add(frame(ft.Row([box(1), box(2), box(3)], alignment=mode)))  # строка с выбранным выравниванием

    page.add(title("2б. Row: vertical_alignment (вертикаль внутри строки)"))  # заголовок
    for mode in [ft.CrossAxisAlignment.START, ft.CrossAxisAlignment.CENTER, ft.CrossAxisAlignment.END]:  # варианты
        page.add(ft.Text(f"vertical_alignment = {mode.name}"))  # подпись
        page.add(frame(  # рамка
            ft.Row(  # строка
                [box(1, h=30), box(2, h=60), box(3, h=90)],  # три квадрата разной высоты
                vertical_alignment=mode,  # выравнивание по вертикали
                height=100,  # высота строки (чтобы было куда выравнивать)
            ),
        ))

    page.add(title("2в. spacing — расстояние между элементами"))  # заголовок
    page.add(frame(ft.Row([box(1), box(2), box(3)], spacing=30)))  # spacing=30 — промежуток 30 пикселей


    # 3. CONTAINER.alignment — положение содержимого внутри контейнера
    page.add(title("3. Container.alignment (9 позиций)"))  # заголовок
    positions = [  # список из 9 положений
        ft.Alignment.TOP_LEFT, ft.Alignment.TOP_CENTER, ft.Alignment.TOP_RIGHT,  # верхний ряд
        ft.Alignment.CENTER_LEFT, ft.Alignment.CENTER, ft.Alignment.CENTER_RIGHT,  # средний ряд
        ft.Alignment.BOTTOM_LEFT, ft.Alignment.BOTTOM_CENTER, ft.Alignment.BOTTOM_RIGHT,  # нижний ряд
    ]
    page.add(ft.Row(  # сетка 3x3 из контейнеров, переносим по 3 штуки
        [  # создаём 9 контейнеров циклом
            ft.Container(  # одна ячейка
                content=ft.Text("●", color=ft.Colors.RED, size=20),  # красная точка — «содержимое»
                alignment=p,  # позиция точки внутри ячейки
                width=90, height=70,  # размеры ячейки
                border=ft.Border.all(1, ft.Colors.GREY),  # рамка для наглядности
            )
            for p in positions  # по одной ячейке на каждую позицию
        ],
        wrap=True,  # переносим на новую строку, когда не хватает места
        spacing=0, run_spacing=0,  # без промежутков
        width=280,  # ширина области: ровно 3 ячейки по 90 (с запасом)
    ))


    # 4. STACK — абсолютное позиционирование (элементы друг на друге)
    page.add(title("4. Stack: left / top / right / bottom"))  # заголовок
    page.add(frame(  # рамка
        ft.Stack(  # стопка слоёв
            [
                ft.Container(bgcolor=ft.Colors.GREY_300, width=420, height=200),  # фон (нижний слой)
                ft.Container(box(1, ft.Colors.RED), left=10, top=10),  # 1: 10px от левого и верхнего края
                ft.Container(box(2, ft.Colors.GREEN), right=10, top=10),  # 2: 10px от правого и верхнего края
                ft.Container(box(3, ft.Colors.BLUE), left=10, bottom=10),  # 3: левый нижний угол
                ft.Container(box(4, ft.Colors.ORANGE), right=10, bottom=10),  # 4: правый нижний угол
                ft.Container(box(5, ft.Colors.PURPLE), left=185, top=75),  # 5: примерно по центру (задан вручную)
            ],
            width=420, height=200,  # размеры стопки (Stack сам размеров не имеет — задаём)
        ),
    ))


    # 5. EXPAND — делим свободное место между элементами
    page.add(title("5. expand: пропорции 1 : 2 : 1"))  # заголовок
    page.add(frame(  # рамка
        ft.Row(  # строка
            [
                ft.Container(ft.Text("1"), bgcolor=ft.Colors.RED_200, expand=1, height=60, alignment=ft.Alignment.CENTER),  # 1 часть
                ft.Container(ft.Text("2"), bgcolor=ft.Colors.GREEN_200, expand=2, height=60, alignment=ft.Alignment.CENTER),  # 2 части
                ft.Container(ft.Text("1"), bgcolor=ft.Colors.BLUE_200, expand=1, height=60, alignment=ft.Alignment.CENTER),  # 1 часть
            ],
        ),
    ))


    # 6. ROW + wrap — перенос на новую строку
    page.add(title("6. Row(wrap=True)"))  # заголовок
    page.add(frame(  # рамка
        ft.Row(  # строка
            [box(i, ft.Colors.TEAL) for i in range(1, 13)],  # 12 квадратов
            wrap=True,  # если не помещаются — переходят на следующую строку
            spacing=8,  # промежуток по горизонтали
            run_spacing=8,  # промежуток между строками
        ),
    ))

    # 7. RESPONSIVEROW — адаптивная сетка (12 колонок)
    page.add(title("7. ResponsiveRow: меняйте ширину окна"))  # заголовок
    page.add(ft.ResponsiveRow([  # адаптивная строка
        ft.Container(ft.Text("A"), bgcolor=ft.Colors.RED_200, padding=10, col={"xs": 12, "md": 6, "lg": 4}),  # узкий экран: 12 колонок (вся ширина), средний: 6, широкий: 4
        ft.Container(ft.Text("B"), bgcolor=ft.Colors.GREEN_200, padding=10, col={"xs": 12, "md": 6, "lg": 4}),  # то же самое для B
        ft.Container(ft.Text("C"), bgcolor=ft.Colors.BLUE_200, padding=10, col={"xs": 12, "md": 12, "lg": 4}),  # C: на среднем экране занимает всю строку
    ]))

    # 8. GRIDVIEW — сетка
    page.add(title("8. GridView"))  # заголовок
    page.add(frame(  # рамка
        ft.GridView(  # сетка
            controls=[box(i, ft.Colors.INDIGO, w=None, h=None) for i in range(1, 9)],  # 8 ячеек (размер задаёт сетка)
            runs_count=4,  # 4 ячейки в ряду
            spacing=6, run_spacing=6,  # промежутки между ячейками
            height=140,  # высота сетки
        ),
    ))

    # 9. PADDING, MARGIN, OFFSET
    page.add(title("9. padding / margin / offset"))  # заголовок
    page.add(ft.Container(  # контейнер для демонстрации отступов
        content=ft.Container(  # внутренний контейнер
            content=ft.Text("Внутри"),  # его содержимое
            bgcolor=ft.Colors.AMBER_200,  # жёлтый фон, чтобы видеть границы
            margin=ft.Margin.all(20),  # margin — отступ СНАРУЖИ внутреннего контейнера
            padding=ft.Padding.symmetric(horizontal=30, vertical=10),  # padding — отступ ВНУТРИ (слева-справа 30, сверху-снизу 10)
        ),
        bgcolor=ft.Colors.GREY_300,  # серый фон внешнего контейнера
        width=420,  # его ширина
    ))
    page.add(ft.Container(  # контейнер со сдвигом
        content=box("→"),  # квадрат со стрелкой
        offset=ft.Offset(2, 0),  # сдвиг на 2 своих ширины вправо (в долях размера элемента, а не пикселях)
        margin=ft.Margin.only(top=10, bottom=10),  # небольшие отступы сверху и снизу
    ))

    # 10. ПРОКРУТКА
    page.add(title("10. Прокрутка"))  # заголовок
    page.add(frame(  # рамка
        ft.Column(  # колонка с прокруткой
            [ft.Text(f"Строка {i}") for i in range(30)],  # 30 строк — больше, чем влезает
            scroll=ft.ScrollMode.AUTO,  # включаем прокрутку внутри колонки
            height=100,  # ограничиваем высоту, иначе прокручивать нечего
        ),
    ))


ft.run(main)  # запуск приложения
