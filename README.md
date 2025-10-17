# ToDo List (Phase 1)

##  Overview
A command-line To-Do List app built with **Python OOP**, using **in-memory storage**.  
You can create projects, add tasks, and manage their status — all without a database.

---

##  Features
- Create / List / Delete projects  
- Add / Edit / Delete / List tasks  
- Change task status (`todo`, `doing`, `done`)  
- Validations for names, descriptions, and limits  
- Uses `.env` for configuration  

---

##  Folder Structure
src/
│
├── todo_sd/
│ ├── main.py
│ ├── model/
│ ├── services/
│ └── utils/
├── .env
├── README.md
└── pyproject.toml


---

##  .env Example
MAX_NUMBER_OF_PROJECT=5
MAX_NUMBER_OF_TASK=10


---

##  How to Run
In the project root:
poetry run python -m todo_sd 


---

##  Requirements
- Python 3.10+
- python-dotenv 