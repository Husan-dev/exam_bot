from aiogram.dispatcher.filters.state import State, StatesGroup

class UserForm(StatesGroup):
 name = State()
 location = State()
 job = State()
 phone = State()




PHOTO = []
VIDEO = []
AUDIO = []
DOCUMENT = []
FILE_ID = None