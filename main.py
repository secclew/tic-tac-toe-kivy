import random  # Usado para jogadas aleatórias do computador
from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.label import Label


class TicTacToe(GridLayout):
    def __init__(self, **kwargs):
        super(TicTacToe, self).__init__(**kwargs)
        self.cols = 3  # Define 3 colunas (jogo da velha é 3x3)
        self.buttons = []  # Lista para guardar referências dos botões
        self.create_board()  # Cria o tabuleiro inicial

    def create_board(self):
        """Cria ou reinicia o tabuleiro do jogo"""
        self.clear_widgets()  # Remove todos os widgets existentes do layout
        self.buttons.clear()  # Limpa a lista de botões
        for i in range(9):  # 9 botões (3x3)
            btn = Button(text='', font_size=32)  # Cria um botão vazio
            btn.bind(on_press=self.player_move)  # Liga o botão à função do jogador
            self.add_widget(btn)  # Adiciona o botão ao layout
            self.buttons.append(btn)  # Guarda o botão na lista

    def player_move(self, button):
        """Movimento do jogador humano"""
        if button.text == '':  # Só permite jogar em células vazias
            button.text = 'X'  # Marca X no botão
            if self.check_winner('X'):  # Verifica se o jogador ganhou
                self.show_popup("Você venceu! 🎉")
                return
            if self.is_full():  # Verifica se o tabuleiro está cheio
                self.show_popup("Empate!")
                return
            self.computer_move()  # Passa a vez para o computador

    def computer_move(self):
        """Movimento do computador (IA simples)"""
        # 1️⃣ Tentar ganhar
        for i in range(9):
            if self.buttons[i].text == '':
                self.buttons[i].text = 'O'
                if self.check_winner('O'):
                    self.show_popup("Computador venceu! 🤖")
                    return
                self.buttons[i].text = ''

        # 2️⃣ Bloquear o jogador
        for i in range(9):
            if self.buttons[i].text == '':
                self.buttons[i].text = 'X'
                if self.check_winner('X'):
                    self.buttons[i].text = 'O'
                    return
                self.buttons[i].text = ''

        # 3️⃣ Caso não haja risco ou chance de vitória, jogar aleatório
        empty_buttons = [btn for btn in self.buttons if btn.text == '']
        if empty_buttons:
            choice = random.choice(empty_buttons)
            choice.text = 'O'
            if self.check_winner('O'):
                self.show_popup("Computador venceu! 🤖")

    def check_winner(self, player):
        """Verifica se o jogador informado venceu"""
        win_positions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Linhas
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Colunas
            (0, 4, 8), (2, 4, 6)               # Diagonais
        ]
        for pos in win_positions:
            # Verifica se todas as casas dessa posição têm o símbolo do jogador
            if all(self.buttons[i].text == player for i in pos):
                self.highlight_winner(pos)  # Destaca as casas vencedoras
                return True
        return False

    def highlight_winner(self, pos):
        """Destaca de verde as casas vencedoras"""
        for i in pos:
            self.buttons[i].background_color = (0, 1, 0, 1)  # Verde (RGBA)

    def is_full(self):
        """Verifica se o tabuleiro está cheio"""
        return all(btn.text != '' for btn in self.buttons)

    def show_popup(self, message):
        """Exibe um popup com a mensagem e reinicia o jogo ao fechar"""
        popup = Popup(
            title="Fim de Jogo",
            content=Label(text=message, font_size=20),
            size_hint=(0.5, 0.5)
        )
        popup.bind(on_dismiss=lambda _: self.create_board())  # Ao fechar, reinicia
        popup.open()


class TicTacToeApp(App):
    """Classe principal do aplicativo"""
    def build(self):
        return TicTacToe()


# Executa o app
if __name__ == '__main__':
    TicTacToeApp().run()
