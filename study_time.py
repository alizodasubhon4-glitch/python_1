import datetime

class Auth:

    def __init__(self):
        self.fill_name = 'study_users.txt'

        open(self.fill_name, 'a').close()

    def get_users(self):
        users = []
        with open(self.fill_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    user = line.split(',')
                    users.append(user)
        return users

    def register(self):
        username = input('Enter ur username: ')
        password = input('Enter ur password: ')

        if username=='' or password=='':
            print('Username and password can not be empty!')
            return 

        for user in self.get_users():
            if user[0]==username:
                print('This username already exists!')
                return

        with open(self.fill_name, 'a') as file:
            file.write(f'{username},{password}\n')

            print('You have been added.')

    
    def login(self):
        username = input('Enter ur username: ')
        password = input('Enter ur password: ')

        if username=='' or password=='':
            print('Username and password can not be empty!')
            return 

        for user in self.get_users():
            if user[0]==username and user[1]==password:
                print(f'{username}, Welcom, dear user 🎉')
                return username
        print('This username already exists!')
        return
        
class StudyTracker:

    def __init__(self, username):
        self.username = username
        self.file_name = 'studies.txt'

        open(self.file_name, 'a').close()

    def add_study(self):
        study = input('What did you study? ')
        minut = input('How many minutes?')
        if study=='':
            print('Subject can not be empty!')
            return
        if not minut.isdigit() or len(minut)<0:
            print('Minutes must be a number greater than 0!')
            return

        today = datetime.datetime.now().strftime(f'%d.%m.%Y')

        with open(self.file_name, 'a') as file:
            file.write(f'{self.username},{study},{minut},{today}\n')
            print('Study added! ✅')
            return
    def get_my_studies(self):
        studies = []

        with open(self.file_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    studiess = line.split(',')
                    if studiess[0]==self.username:
                        studies.append([studiess[1], studiess[2], studiess[3]])
        return studies

    def show_studies(self, studies):
        if len(studies)==0:
            print('No studies yet!')
            return
        count = 0
        total = 0
        for stude, minute, date in studies:
            print('==='*4)
            count+=1
            print(f'Count: {count}\nStude: {stude}\nMinute: {minute}\nDate: {date}\n')
            total+=int(minute)
        print(f'Total: {total}\n')

    def show_all(self):
        self.show_studies(self.get_my_studies())

    def show_today(self):
        today = datetime.datetime.now().strftime(f'%d.%m.%Y')
        today_studies = []
        for studies in self.get_my_studies():
            if studies[0]==today:
                today_studies.append(studies)

        self.show_studies(today_studies)


        

auth = Auth()
while True:
    print('========== MY STUDY TIME ==========')
    print('1.Register')
    print('2.Login')
    print('0.Exit')

    action = input('Enter ur action plz: ')
    match action:
        case '1': auth.register()
        case '2': 
            user = auth.login()
            if not user:
                continue
            else:
                studytracker = StudyTracker(user)
                while True:
                    print(f'========== {user} ==========')
                    print('1.Add study')
                    print('2.Today studies')
                    print('0.Logout')
                    action1 = input('Enter ur action plz: ')
                    match action1:
                        case '1': studytracker.add_study()
                        case '2': studytracker.show_all()
                        case '0': break
        case '0':
            print('Bay 🙋🏼‍♂️')
            break

        



    

    


