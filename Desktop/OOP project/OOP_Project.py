import nlpcloud
class NLPApp:

    def __init__(self):

        self.__database = {}
        self.__first_menu()
        self.__register()

    def __first_menu(self):

        first_input = input("""
        Hi! how would you like to proceed?
        1. Not a member? Register
        2. Already a member? Login
        3. Was a mistake? Exit
        """)
        if first_input == '1':
            self.__register()
        elif first_input == '2':
            self.__login()
        elif first_input == '3':
            exit()
        else:
            print("Enter a valid number(1,2,or3)")

    def __second_menu(self):
        second_input = input("""
        Hi! how would you like to proceed?
        1.NER
        2. Language detection
        3. Sentiment Analysis
        4. Logout
        """)
        if second_input == '1':
            self.__ner()
        elif second_input == '2':
            self.__language_detection()
        elif second_input == '3':
            self.__sentiment_analysis()
        else:
            exit()

    def __register(self):
        name = input("Enter name: ")
        email = input("Enter email: ")
        password = input("Enter password: ")

        if email in self.__database:
            print('Email already exists')
        else:
            self.__database[email] = [name,password]
            print('registration successful. Now login')
            self.__login()
            print(self.__database)


    def __login(self):
        email = input("Enter email: ")
        password = input("Enter password: ")

        if email in self.__database:
            if self.__database[email][1] == password:
                print("Login successful")
                self.__second_menu()
            else:
                print("Wrong password. Try again.")
                self.__login()
        else:
            print("This email is not registered")
            self.__first_menu()

    def __ner(self):
        para = input("Enter the paragraph: ")
        search_term = input("What would you like to search?")

        client = nlpcloud.Client("gpt-oss-120b", "30ad105135f7c1e8a1bebe3e200eb6d0c340b58a", gpu=True)
        response = client.entities(para, searched_entity = search_term)

        L = []
        for i in response['scored_labels']:
            L.append(i['score'])

        index = sorted(list(enumerate(L)),key=lambda x:x[1],reverse=True)[0][0]

        print(response['scored_labels'][index]['label'])

    def __language_detection(self):
        para = input("Enter the paragraph: ")
        search_term = input("What would you like to search? ")
        client = nlpcloud.Client("python-langdetect", "30ad105135f7c1e8a1bebe3e200eb6d0c340b58a", gpu=False)
        response = client.langdetection(para,target=search_term)

        L = []
        for i in response['scored_labels']:
            L.append(i['score'])

        index = sorted(list(enumerate(L)),key=lambda x:x[1],reverse=True)[0][0]

        print(response['scored_labels'][index]['label'])



    def __sentiment_analysis(self):
        para = input('Enter the paragraph: ')
        search_term = input("What would you like to search?")
        client = nlpcloud.Client("gpt-oss-120b", "30ad105135f7c1e8a1bebe3e200eb6d0c340b58a", gpu=True)
        response = client.sentiment(para,target=search_term)

        L = []
        for i in response['scored_labels']:
            L.append(i['score'])

        index = sorted(list(enumerate(L)),key=lambda x:x[1],reverse=True)[0][0]

        print(response['scored_labels'][index]['label'])