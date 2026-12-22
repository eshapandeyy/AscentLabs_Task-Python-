import sys
import requests
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QLabel, QWidget, QLineEdit, QPushButton)

# what we want:
# "enter your city name" label
# for entering the name we want a line edit
# a button to sumbit after we get the city namr
# temperature display (with emoji will be fun)
# can put comments like sunny, rainy, clear sky...


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Wheather App")
        self.setGeometry(700, 300, 500, 500)

        self.city_name = QLabel("Enter your city name: ", self)
        self.name_enter = QLineEdit(self)
        self.submit_button = QPushButton("Submit", self)
        self.temperature = QLabel(self)
        self.emoji = QLabel(self)
        self.description = QLabel(self)

        self.initUI()   # all the user interface setting will be done in this function

    def initUI(self):

        # for widget being in row wise format kinda
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_name)
        vbox.addWidget(self.name_enter)
        vbox.addWidget(self.submit_button)
        vbox.addWidget(self.temperature)
        vbox.addWidget(self.emoji)
        vbox.addWidget(self.description)
        self.setLayout(vbox)

        # for text to be align center
        self.city_name.setAlignment(
            Qt.AlignmentFlag.AlignCenter)
        self.name_enter.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temperature.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # for styling we will do by object name
        self.city_name.setObjectName("city_name")
        self.name_enter.setObjectName("name_enter")
        self.submit_button.setObjectName("submit_button")
        self.temperature.setObjectName("temperature")
        self.emoji.setObjectName("emoji")
        self.description.setObjectName("description")
        self.setObjectName("MainWindow")

        # with the help of object name we will do CSS styling
        self.setStyleSheet("""
            QLabel,QPushButton{
              font-family: calibri;
              }
            QLabel#city_name{
              font-size:40px;
              font-family:lucida console;
            }
            QLineEdit#name_enter{
              font-size:35px;
              font-family:lucida console;
              border: 2px solid #6cafcc;
            }
            QPushButton#submit_button{
              width-30px;
              font-size:25px;
              font-weight:bold;
              border-radius:12px;
              background-color:hsl(77, 10%, 70%);
            }
            QPushButton#submit_button:hover{
                background-color:hsl(77, 10%, 60%);
            }
            QLabel#temperature{
              font-size:60px;
            }
            QLabel#emoji{
              font-size:90px;
              font-family:Seoge UI emoji;
            }
            QLabel#description{
              font-size:40px;
              font-style:italic;
            }
            #MainWindow{
                background-color:#f2f0dc;
            }
        """)

        # signal->clicked, slot->get_whether_info
        self.submit_button.clicked.connect(self.get_whether_info)

    def get_whether_info(self):
        api_key = "256c862fbaaee675ee75444ff056cd2b"
        city = self.name_enter.text()  # to get the text from the line edit
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try:
            response = requests.get(url)
            # using a built in method that raises an HTTP error exception
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:    # ["cod"] is the key, 200-> successfull
                self.display_whether(data)

        except requests.exceptions.HTTPError as http_error:   # other than 200 errors
            match response.status_code:  # access response module and then status code
                case 400:
                    self.error_message("Bad request\nPlease check your input")
                case 401:
                    self.error_message(
                        "Unauthorized\nInvaid API key, please check!")
                case 403:
                    self.error_message("Forrbiden\nAccess is denied")
                case 404:
                    self.error_message("Not found\n City not found")
                case 500:
                    self.error_message(
                        "Internal server error\nPlease try again later")
                case 502:
                    self.error_message(
                        "Bad Gateaway\nInvalid response from the server")
                case 503:
                    self.error_message(
                        "Service Unavailable\nServer is down.Please try again later")
                case 504:
                    self.error_message(
                        "Gateaway Timeout\nNo response from the server")
                case _:
                    self.error_message(f"HTTP error occurred\n{http_error}")

        except requests.exceptions.ConnectionError:  # if internet is not connected
            self.error_message(
                "No internet\n Please check your internet connection!")

        except requests.exceptions.RequestException:
            self.error_message("Request error")

    def error_message(self, message):  # to display error on window
        self.temperature.setText(message)
        self.temperature.setStyleSheet("font-size:30px;")
        self.emoji.clear()
        self.description.clear()

    def display_whether(self, data):
        # from data accessing 'main' key in that there is 'temperature'(in kelvin) key
        temp_k = data['main']['temp']
        temp_f = (temp_k*9/5) - 459.67   # converting kelvin -> F
        # .0f used to not to display after decimal
        self.temperature.setText(f"{temp_f:.0f}°F")
        self.temperature.setStyleSheet("font-size:65px;")

        # data -> weather list -> 0th index -> 'id'
        weather_id = data['weather'][0]['id']
        self.emoji.setText(self.weather_emoji(weather_id))

        # from data -> weather list -> [{}}] only one index in list -> 'description'
        weather_description = data['weather'][0]['description']
        self.description.setText(f"{weather_description}")

    # since this function does not need any instance variables i.e. data(weather_id) belongs to specific object
    @staticmethod
    def weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "🌨️"
        elif 701 <= weather_id <= 781:
            return "💨"
        elif weather_id == 800:
            return "🌇"
        elif 801 <= weather_id <= 804:
            return "🌥️"
        else:
            return "🌡️"


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exit(app.exec())


if __name__ == "__main__":
    main()
