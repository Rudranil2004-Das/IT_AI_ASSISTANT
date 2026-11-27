
import asyncio
import flet as ft

from config import APP_NAME
from database import initialize_database
from services.ai_agent import chat_with_agent


def main(page: ft.Page):

    # ==========================================
    # PAGE CONFIGURATION
    # ==========================================

    page.title = APP_NAME
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0B1020"
    page.padding = 0
    page.spacing = 0

    page.window.width = 1150
    page.window.height = 820
    page.window.min_width = 650
    page.window.min_height = 600

    chat_history = []

    # ==========================================
    # THEME COLORS
    # ==========================================

    BG = "#0B1020"
    SIDEBAR = "#10182B"
    PANEL = "#141E33"
    CARD = "#18243B"
    BLUE = "#6366F1"
    CYAN = "#38BDF8"
    WHITE = "#F8FAFC"
    MUTED = "#94A3B8"
    BORDER = "#263550"

    # ==========================================
    # BORDER HELPER
    # ==========================================

    def make_border(color):
        return ft.Border(
            left=ft.BorderSide(1, color),
            right=ft.BorderSide(1, color),
            top=ft.BorderSide(1, color),
            bottom=ft.BorderSide(1, color),
        )

    # ==========================================
    # CHAT COMPONENTS
    # ==========================================

    chat_column = ft.Column(
        expand=True,
        spacing=18,
        scroll=ft.ScrollMode.AUTO,
        auto_scroll=True,
    )

    message_input = ft.TextField(
        hint_text="Ask anything about your IT issue...",
        expand=True,
        multiline=True,
        min_lines=1,
        max_lines=4,
        border=ft.InputBorder.NONE,
        filled=False,
        color=WHITE,
        cursor_color=CYAN,
        text_size=14,
        content_padding=12,
    )

    loading_indicator = ft.ProgressRing(
        width=20,
        height=20,
        stroke_width=2,
        color=CYAN,
        visible=False,
    )

    # ==========================================
    # MESSAGE DISPLAY
    # ==========================================

    def add_message(message, is_user=False):

        avatar = ft.Container(
            content=ft.Icon(
                ft.Icons.PERSON_ROUNDED
                if is_user
                else ft.Icons.SMART_TOY_ROUNDED,
                color=WHITE,
                size=19,
            ),
            width=38,
            height=38,
            alignment=ft.Alignment.CENTER,
            bgcolor=BLUE if is_user else "#263B62",
            border_radius=13,
        )

        bubble = ft.Container(
            content=ft.Column(
                [
                    ft.Text(
                        "YOU" if is_user else "NEXUS AI",
                        size=10,
                        weight=ft.FontWeight.BOLD,
                        color="#A5B4FC" if is_user else CYAN,
                    ),
                    ft.Text(
                        message,
                        size=14,
                        color=WHITE,
                        selectable=True,
                    ),
                ],
                spacing=8,
                tight=True,
            ),
            padding=16,
            bgcolor="#253A70" if is_user else CARD,
            border=make_border(
                "#3D5591" if is_user else BORDER
            ),
            border_radius=16,
            width=560,
        )

        chat_column.controls.append(
            ft.Row(
                [
                    avatar,
                    bubble,
                ] if not is_user else [
                    bubble,
                    avatar,
                ],
                alignment=(
                    ft.MainAxisAlignment.END
                    if is_user
                    else ft.MainAxisAlignment.START
                ),
                vertical_alignment=ft.CrossAxisAlignment.START,
            )
        )

        page.update()

    # ==========================================
    # CLEAR CONVERSATION
    # ==========================================

    def clear_chat(e=None):

        chat_history.clear()
        chat_column.controls.clear()

        add_message(
            "Hello! Welcome back to Nexus IT Helpdesk.\n\n"
            "I'm your AI support assistant. "
            "How can I help you today?"
        )

    # ==========================================
    # SEND MESSAGE
    # ==========================================

    async def send_message(e=None):

        user_message = (message_input.value or "").strip()

        if not user_message:
            return

        add_message(user_message, True)

        chat_history.append({
            "role": "user",
            "content": user_message,
        })

        message_input.value = ""
        message_input.disabled = True
        send_button.disabled = True
        loading_indicator.visible = True

        page.update()

        try:

            answer = await asyncio.to_thread(
                chat_with_agent,
                chat_history.copy()
            )

            chat_history.append({
                "role": "assistant",
                "content": answer,
            })

            add_message(answer)

        except Exception as error:

            add_message(
                "I'm sorry, I couldn't connect to the AI service.\n\n"
                f"Error: {error}\n\n"
                "Please check whether Ollama is running."
            )

        finally:

            message_input.disabled = False
            send_button.disabled = False
            loading_indicator.visible = False

            message_input.focus()
            page.update()

    # ==========================================
    # QUICK PROMPTS
    # ==========================================

    def set_prompt(prompt):

        message_input.value = prompt
        message_input.focus()
        page.update()

    # ==========================================
    # SUGGESTION CARDS
    # ==========================================

    def suggestion_card(icon, title, subtitle, prompt):

        return ft.Container(
            content=ft.Column(
                [
                    ft.Icon(
                        icon,
                        size=26,
                        color=CYAN,
                    ),
                    ft.Text(
                        title,
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=WHITE,
                    ),
                    ft.Text(
                        subtitle,
                        size=11,
                        color=MUTED,
                    ),
                ],
                spacing=9,
            ),
            padding=17,
            bgcolor=CARD,
            border=make_border(BORDER),
            border_radius=16,
            expand=True,
            ink=True,
            on_click=lambda e: set_prompt(prompt),
        )

    # ==========================================
    # WELCOME SCREEN
    # ==========================================

    welcome_screen = ft.Column(
        [
            ft.Container(height=35),

            ft.Container(
                content=ft.Icon(
                    ft.Icons.AUTO_AWESOME,
                    size=34,
                    color=WHITE,
                ),
                width=75,
                height=75,
                bgcolor="#293D78",
                border_radius=24,
                alignment=ft.Alignment.CENTER,
            ),

            ft.Text(
                "Your IT Support,\nPowered by AI.",
                size=34,
                weight=ft.FontWeight.BOLD,
                color=WHITE,
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Text(
                "Smart assistance for your technical problems.",
                size=14,
                color=MUTED,
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Container(height=15),

            ft.Row(
                [
                    suggestion_card(
                        ft.Icons.LAPTOP_ROUNDED,
                        "Laptop Support",
                        "Troubleshoot device issues",
                        "Help me troubleshoot my laptop.",
                    ),
                    suggestion_card(
                        ft.Icons.CONFIRMATION_NUMBER_ROUNDED,
                        "Create Ticket",
                        "Report a technical issue",
                        "I want to create a support ticket.",
                    ),
                ],
                spacing=12,
            ),

            ft.Row(
                [
                    suggestion_card(
                        ft.Icons.TASK_ALT_ROUNDED,
                        "Ticket Status",
                        "Track existing requests",
                        "Check the status of my support ticket.",
                    ),
                    suggestion_card(
                        ft.Icons.SETTINGS_ROUNDED,
                        "Technical Help",
                        "Get troubleshooting guidance",
                        "My computer is running slowly. Help me fix it.",
                    ),
                ],
                spacing=12,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=14,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # ==========================================
    # SIDEBAR
    # ==========================================

    sidebar = ft.Container(
        width=245,
        bgcolor=SIDEBAR,
        padding=20,
        content=ft.Column(
            [
                # BRAND

                ft.Row(
                    [
                        ft.Container(
                            content=ft.Icon(
                                ft.Icons.HUB_ROUNDED,
                                color=WHITE,
                                size=23,
                            ),
                            bgcolor=BLUE,
                            padding=10,
                            border_radius=12,
                        ),

                        ft.Column(
                            [
                                ft.Text(
                                    "NEXUS",
                                    size=17,
                                    weight=ft.FontWeight.BOLD,
                                    color=WHITE,
                                ),
                                ft.Text(
                                    "AI HELPDESK",
                                    size=9,
                                    color=MUTED,
                                ),
                            ],
                            spacing=2,
                        ),
                    ],
                    spacing=10,
                ),

                ft.Container(height=25),

                # WORKSPACE

                ft.Text(
                    "WORKSPACE",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color=MUTED,
                ),

                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(
                                ft.Icons.CHAT_BUBBLE_OUTLINE,
                                color=WHITE,
                                size=18,
                            ),
                            ft.Text(
                                "New Conversation",
                                color=WHITE,
                                size=13,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ],
                        spacing=12,
                    ),
                    padding=13,
                    bgcolor="#273B70",
                    border_radius=12,
                    ink=True,
                    on_click=clear_chat,
                ),

                ft.Container(height=20),

                # QUICK ACCESS

                ft.Text(
                    "QUICK ACCESS",
                    size=10,
                    weight=ft.FontWeight.BOLD,
                    color=MUTED,
                ),

                ft.TextButton(
                    "Laptop Troubleshooting",
                    icon=ft.Icons.COMPUTER_ROUNDED,
                    style=ft.ButtonStyle(color=MUTED),
                    on_click=lambda e: set_prompt(
                        "Help me troubleshoot my laptop."
                    ),
                ),

                ft.TextButton(
                    "Support Tickets",
                    icon=ft.Icons.CONFIRMATION_NUMBER_OUTLINED,
                    style=ft.ButtonStyle(color=MUTED),
                    on_click=lambda e: set_prompt(
                        "I want to create a support ticket."
                    ),
                ),

                ft.TextButton(
                    "Check Ticket Status",
                    icon=ft.Icons.HISTORY_ROUNDED,
                    style=ft.ButtonStyle(color=MUTED),
                    on_click=lambda e: set_prompt(
                        "Check my support ticket status."
                    ),
                ),

                ft.Container(expand=True),

                # AI STATUS

                ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Container(
                                        width=9,
                                        height=9,
                                        bgcolor="#22C55E",
                                        border_radius=10,
                                    ),
                                    ft.Text(
                                        "AI ENGINE ONLINE",
                                        size=10,
                                        color="#86EFAC",
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                ],
                                spacing=8,
                            ),

                            ft.Text(
                                "Powered by Ollama\nLlama 3.1",
                                size=11,
                                color=MUTED,
                            ),
                        ],
                        spacing=8,
                    ),
                    padding=14,
                    bgcolor=CARD,
                    border_radius=13,
                ),

                ft.Text(
                    "NEXUS v1.0.0",
                    size=10,
                    color="#64748B",
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            spacing=12,
        ),
    )

    # ==========================================
    # HEADER
    # ==========================================

    header = ft.Container(
        content=ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "AI Support Center",
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE,
                        ),

                        ft.Text(
                            "Get instant assistance for your IT problems",
                            size=11,
                            color=MUTED,
                        ),
                    ],
                    spacing=3,
                    expand=True,
                ),

                ft.Container(
                    content=ft.Row(
                        [
                            ft.Container(
                                width=8,
                                height=8,
                                bgcolor="#22C55E",
                                border_radius=10,
                            ),

                            ft.Text(
                                "Online",
                                size=11,
                                color="#86EFAC",
                            ),
                        ],
                        spacing=7,
                    ),
                    padding=10,
                    bgcolor="#153329",
                    border_radius=20,
                ),

                ft.IconButton(
                    icon=ft.Icons.DELETE_OUTLINE_ROUNDED,
                    icon_color=MUTED,
                    tooltip="Clear chat",
                    on_click=clear_chat,
                ),
            ],
        ),
        padding=20,
        border=ft.Border(
            bottom=ft.BorderSide(1, BORDER)
        ),
    )

    # ==========================================
    # CHAT PANEL
    # ==========================================

    chat_panel = ft.Column(
        [
            welcome_screen,
            chat_column,
        ],
        expand=True,
        spacing=0,
    )

    # ==========================================
    # MESSAGE INPUT AREA
    # ==========================================

    send_button = ft.IconButton(
        icon=ft.Icons.ARROW_UPWARD_ROUNDED,
        icon_color=WHITE,
        bgcolor=BLUE,
        icon_size=22,
        tooltip="Send message",
        on_click=send_message,
    )

    input_area = ft.Container(
        content=ft.Column(
            [
                ft.Container(
                    content=ft.Row(
                        [
                            message_input,

                            ft.Container(
                                content=ft.Row(
                                    [
                                        loading_indicator,
                                        send_button,
                                    ],
                                    spacing=8,
                                ),
                                padding=5,
                            ),
                        ],
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    bgcolor=CARD,
                    border=make_border(BORDER),
                    border_radius=18,
                    padding=6,
                ),

                ft.Text(
                    "AI can make mistakes. Verify important information.",
                    size=10,
                    color="#64748B",
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
            spacing=10,
        ),
        padding=20,
        bgcolor=BG,
    )

    # ==========================================
    # FINAL LAYOUT
    # ==========================================

    main_content = ft.Container(
        content=ft.Column(
            [
                header,
                chat_panel,
                input_area,
            ],
            expand=True,
            spacing=0,
        ),
        expand=True,
        bgcolor=BG,
    )

    page.add(
        ft.Row(
            [
                sidebar,
                main_content,
            ],
            expand=True,
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
        )
    )

    # ==========================================
    # INITIAL MESSAGE
    # ==========================================

    add_message(
        "Hello! Welcome to Nexus IT Helpdesk.\n\n"
        "I'm your AI support assistant. I can help you "
        "troubleshoot laptop issues, create support tickets, "
        "and check existing ticket status.\n\n"
        "What can I help you with today?"
    )


# ==============================================
# APPLICATION ENTRY POINT
# ==============================================

if __name__ == "__main__":
    initialize_database()
    ft.run(main)
