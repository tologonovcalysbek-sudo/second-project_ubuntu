import flet as ft 
from db import main_db

def main_page(page: ft.Page):
    page.title = 'Список покупок'
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column(scroll=ft.ScrollMode.ALWAYS, spacing=20)


    def load_products():
        product_list.controls.clear()

        for product_id, name, qty, done in main_db.get_products():
            product_list.controls.append(
                view_product(
                    product_id=product_id,
                    name=name,
                    qty=qty
                )
            )

        page.update()


    def view_product(product_id, name, qty):

        product_field = ft.TextField(
            value=name,
            expand=True,
            read_only=True
        )

        qty_field = ft.TextField(
            value=qty,
            width=100
        )


        def delete_product_click(_):
            main_db.delete_product(product_id)

            product_list.controls.remove(product_row)

            page.update()


        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            icon_color='red',
            on_click=delete_product_click
        )


        product_row = ft.Row([
            product_field,
            qty_field,
            delete_button
        ])

        return product_row


    def add_product_flet(_):

        if product_input.value:

            main_db.add_product(
                name=product_input.value,
                quantity=qty_input.value
            )

            product_input.value = None
            qty_input.value = None

            load_products()


    product_input = ft.TextField(
        label='Введите товар'
    )

    qty_input = ft.TextField(
        label='Количество'
    )

    add_button = ft.ElevatedButton(
        'ADD',
        on_click=add_product_flet
    )


    page.add(
        product_input,
        qty_input,
        add_button,
        product_list
    )

    load_products()


if __name__ == '__main__':
    main_db.init_db()
    ft.app(target=main_page)