import flet as ft

def main(page: ft.Page):
    """
    ฟังก์ชันหลักสำหรับสร้างหน้าต่างแอปพลิเคชันเครื่องคิดเลข
    """
    page.title = "เครื่องคิดเลข"
    page.horizontal_alignment = "center"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER # จัดกึ่งกลางแนวตั้ง

    result_text = ft.TextField(
        value="0",
        text_align="right",
        read_only=True,
        border_color="transparent",
        height=60,
        text_size=40,
        content_padding=15,
        color="#FFFFFF"  # สีตัวอักษร
    )

    def on_button_click(e):
        """
        ฟังก์ชันสำหรับจัดการการกดปุ่ม
        """
        current_value = result_text.value
        button_value = e.control.text

        if button_value == "AC":
            result_text.value = "0"
        elif button_value == "=":
            try:
                # แก้ไขปัญหาการคำนวณ โดยแทนที่ x และ ÷
                expression = current_value.replace("x", "*").replace("÷", "/")
                result_text.value = str(eval(expression))
            except:
                result_text.value = "Error"
        elif button_value == "+/-":
            if current_value.startswith("-"):
                result_text.value = current_value[1:]
            else:
                result_text.value = "-" + current_value
        elif button_value == "%":
            try:
                result_text.value = str(float(current_value) / 100)
            except:
                result_text.value = "Error"
        else:
            if current_value == "0" or current_value == "Error":
                result_text.value = button_value
            else:
                # ป้องกันการใส่ตัวดำเนินการซ้ำๆ
                last_char = current_value[-1]
                if last_char in "+-x÷" and button_value in "+-x÷":
                    result_text.value = current_value[:-1] + button_value
                else:
                    result_text.value += button_value
        
        page.update()

    def create_button(text, color, bgcolor):
        """
        ฟังก์ชันสร้างปุ่มพร้อมกำหนดสไตล์
        """
        return ft.ElevatedButton(
            text=text,
            width=70,
            height=70,
            on_click=on_button_click,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=35),
                bgcolor=bgcolor,
                color=color,
            )
        )

    # สร้างแถวปุ่มต่างๆ
    row1 = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            create_button("AC", "#000000", "#a5a5a5"),
            create_button("+/-", "#000000", "#a5a5a5"),
            create_button("%", "#000000", "#a5a5a5"),
            create_button("÷", "#FFFFFF", "#ff9f0a"),
        ],
    )
    row2 = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            create_button("7", "#FFFFFF", "#333333"),
            create_button("8", "#FFFFFF", "#333333"),
            create_button("9", "#FFFFFF", "#333333"),
            create_button("x", "#FFFFFF", "#ff9f0a"),
        ],
    )
    row3 = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            create_button("4", "#FFFFFF", "#333333"),
            create_button("5", "#FFFFFF", "#333333"),
            create_button("6", "#FFFFFF", "#333333"),
            create_button("-", "#FFFFFF", "#ff9f0a"),
        ],
    )
    row4 = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            create_button("1", "#FFFFFF", "#333333"),
            create_button("2", "#FFFFFF", "#333333"),
            create_button("3", "#FFFFFF", "#333333"),
            create_button("+", "#FFFFFF", "#ff9f0a"),
        ],
    )
    row5 = ft.Row(
        alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.ElevatedButton(
                text="0",
                width=150,
                height=70,
                on_click=on_button_click,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=35),
                    bgcolor="#333333",
                    color="#FFFFFF",
                )
            ),
            create_button(".", "#FFFFFF", "#333333"),
            create_button("=", "#FFFFFF", "#ff9f0a"),
        ],
    )

    # จัดหน้าจอ
    page.add(
        ft.Container(
            content=ft.Column(
                controls=[
                    result_text,
                    row1,
                    row2,
                    row3,
                    row4,
                    row5
                ]
            ),
            width=320,
            padding=ft.padding.all(20),
            alignment=ft.alignment.center,
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
