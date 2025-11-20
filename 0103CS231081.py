Name: Ark Shrivastava
Enrollment: 0103CS231081
Batch: 6(MTF)
Batch Time: 12:10 PM


import json
import os
import random
from datetime import datetime

# Default admin credentials :-
    # username = admin
    # password = admin123

# File paths
USERS_FILE = "users.json"
ADMIN_FILE = "admin.json"
SCORES_FILE = "scores.json"

# Global variables
logged_user = ''
logged = False
is_admin = False

# Quiz questions (5 per category)
QUIZ_QUESTIONS = {
    "DSA": [
        {"q": "Time complexity of binary search?", "opts": ["O(n)", "O(log n)", "O(n^2)", "O(1)"], "ans": 1},
        {"q": "Which data structure uses LIFO?", "opts": ["Queue", "Stack", "Array", "Tree"], "ans": 1},
        {"q": "Best case of Quick Sort?", "opts": ["O(n log n)", "O(n^2)", "O(n)", "O(log n)"], "ans": 0},
        {"q": "Which traversal visits root first?", "opts": ["Inorder", "Preorder", "Postorder", "Level"], "ans": 1},
        {"q": "DFS uses which structure?", "opts": ["Queue", "Stack", "Array", "List"], "ans": 1}
    ],
    "DBMS": [
        {"q": "SQL stands for?", "opts": ["Structured Query Language", "Simple Query Language", "System Query", "Standard Query"], "ans": 0},
        {"q": "Which is DDL command?", "opts": ["SELECT", "INSERT", "CREATE", "UPDATE"], "ans": 2},
        {"q": "Primary key is?", "opts": ["Foreign reference", "Unique identifier", "Index", "Constraint"], "ans": 1},
        {"q": "3NF removes?", "opts": ["Partial dependency", "Transitive dependency", "Full dependency", "Multi-valued"], "ans": 1},
        {"q": "Command to remove table?", "opts": ["DELETE", "REMOVE", "DROP", "TRUNCATE"], "ans": 2}
    ],
    "PYTHON": [
        {"q": "Python is?", "opts": ["Compiled", "Interpreted", "Assembly", "Machine"], "ans": 1},
        {"q": "Which is mutable?", "opts": ["Tuple", "String", "List", "Integer"], "ans": 2},
        {"q": "Keyword for function?", "opts": ["fun", "define", "def", "function"], "ans": 2},
        {"q": "Single line comment?", "opts": ["//", "#", "/*", "<!--"], "ans": 1},
        {"q": "Add element to list?", "opts": ["add()", "append()", "insert()", "push()"], "ans": 1}
    ]
}

def load_data(filename, default=None):
    """Load data from JSON file"""
    if default is None:
        default = {}
    return json.load(open(filename)) if os.path.exists(filename) else default

def save_data(filename, data):
    """Save data to JSON file"""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def init_files():
    """Initialize files"""
    if not os.path.exists(USERS_FILE):
        save_data(USERS_FILE, {})
    if not os.path.exists(ADMIN_FILE):
        save_data(ADMIN_FILE, {"admin": {"password": "admin123"}})
    if not os.path.exists(SCORES_FILE):
        save_data(SCORES_FILE, {})

def register():
    """Student Registration"""
    print("\n" + "="*50)
    print("STUDENT REGISTRATION")
    print("="*50)
    
    users = load_data(USERS_FILE)
    username = input("Username: ").strip()
    
    if not username or username in users:
        print(" Username empty or already exists!")
        return
    
    password = input("Password: ").strip()
    if not password:
        print(" Password cannot be empty!")
        return
    
    users[username] = {
        "password": password,
        "name": input("Full Name: ").strip(),
        "email": input("Email: ").strip(),
        "mobile": input("Mobile: ").strip(),
        "branch": input("Branch: ").strip(),
        "year": input("Year: ").strip(),
        "enrollment": f"ENR{len(users):04d}"
    }
    
    save_data(USERS_FILE, users)
    print(f"\n Registration successful! Enrollment: {users[username]['enrollment']}")

def login():
    """User and Admin Login"""
    global logged, logged_user, is_admin
    
    print("\n" + "="*50)
    print("LOGIN")
    print("="*50)
    print("1. User Login\n2. Admin Login")
    
    choice = input("Select (1/2): ").strip()
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    
    if choice == "1":
        users = load_data(USERS_FILE)
        if username in users and users[username]["password"] == password:
            logged, logged_user, is_admin = True, username, False
            print(f"\n Welcome {users[username]['name']}!")
        else:
            print(" Invalid credentials")
    elif choice == "2":
        admins = load_data(ADMIN_FILE)
        if username in admins and admins[username]["password"] == password:
            logged, logged_user, is_admin = True, username, True
            print("\n Welcome Admin!")
        else:
            print(" Invalid credentials")

def show_profile():
    """Display profile"""
    if not logged:
        print(" Please login first!")
        return
    
    if is_admin:
        print(f"\n Admin: {logged_user}")
        return

    user = load_data(USERS_FILE)[logged_user]
    print("\n" + "="*50)
    print("PROFILE")
    print("="*50)
    for key, value in user.items():
        if key != "password":
            print(f"{key.title()}: {value}")

def update_profile():
    """Update profile"""
    if not logged or is_admin:
        print(" Only students can update profile!")
        return

    users = load_data(USERS_FILE)
    user = users[logged_user]
    
    print("\n" + "="*50)
    print("UPDATE PROFILE (Leave blank to keep current)")
    print("="*50)
    
    for key in ["name", "email", "mobile", "branch", "year"]:
        new_val = input(f"{key.title()} ({user[key]}): ").strip()
        if new_val:
            user[key] = new_val
    
    save_data(USERS_FILE, users)
    print("\n Profile updated!")

def attempt_quiz():
    """Attempt quiz"""
    if not logged or is_admin:
        print(" Only students can attempt quiz!")
        return

    print("\n" + "="*50)
    print("QUIZ CATEGORIES")
    print("="*50)
    print("1. DSA\n2. DBMS\n3. PYTHON")
    
    categories = {"1": "DSA", "2": "DBMS", "3": "PYTHON"}
    choice = input("\nSelect (1/2/3): ").strip()
    
    if choice not in categories:
        print(" Invalid category!")
        return
    
    category = categories[choice]
    questions = random.sample(QUIZ_QUESTIONS[category], 5)
    random.shuffle(questions)
    
    score = 0
    print(f"\n{'='*50}\n{category} QUIZ - 5 QUESTIONS\n{'='*50}\n")
    
    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['q']}")
        for idx, opt in enumerate(q['opts'], 1):
            print(f"  {idx}. {opt}")
        
        try:
            ans = int(input("\nAnswer (1-4): ")) - 1
            if ans == q['ans']:
                print(" Correct!\n")
                score += 1
            else:
                print(f" Wrong! Correct: {q['opts'][q['ans']]}\n")
        except:
            print(" Invalid input!\n")
        print("-" * 50)
    
    # Save score
    users = load_data(USERS_FILE)
    scores = load_data(SCORES_FILE)
    
    if logged_user not in scores:
        scores[logged_user] = []
    
    scores[logged_user].append({
        "enrollment": users[logged_user]["enrollment"],
        "category": category,
        "score": f"{score}/5",
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })
    
    save_data(SCORES_FILE, scores)
    print(f"\n{'='*50}\nQUIZ COMPLETED!\n{'='*50}")
    print(f"Score: {score}/5 ({(score/5)*100:.0f}%)")

def view_scores():
    """View scores"""
    if not logged:
        print(" Please login first!")
        return
    
    scores = load_data(SCORES_FILE)
    print("\n" + "="*50)
    
    if is_admin:
        print("ALL SCORES")
        print("="*50)
        for user, entries in scores.items():
            print(f"\n{user}:")
            for e in entries:
                print(f"  {e['enrollment']} | {e['category']} | {e['score']} | {e['datetime']}")
    else:
        print("YOUR SCORES")
        print("="*50)
        if logged_user not in scores:
            print("No attempts yet.")
            return
        for e in scores[logged_user]:
            print(f"{e['enrollment']} | {e['category']} | {e['score']} | {e['datetime']}")

def logout():
    """Logout"""
    global logged, logged_user, is_admin
    if not logged:
        print(" Not logged in.")
        return
    logged, logged_user, is_admin = False, '', False
    print("\n Logged out!")

def main():
    """Main menu"""
    init_files()
    
    while True:
        print("\n" + "="*50)
        print("LNCT QUIZ APP")
        print("="*50)
        
        if not logged:
            print("1. Registration\n2. Login\n3. Exit")
            choice = input("\nSelect (1-3): ").strip()
            
            if choice == '1': register()
            elif choice == '2': login()
            elif choice == '3':
                print("\n Goodbye!")
                break
        elif is_admin:
            print("ADMIN MENU\n1. View All Scores\n2. Profile\n3. Logout\n4. Exit")
            choice = input("\nSelect (1-4): ").strip()
            
            if choice == '1': view_scores()
            elif choice == '2': show_profile()
            elif choice == '3': logout()
            elif choice == '4':
                print("\n Goodbye!")
                break
        else:
            print("STUDENT MENU\n1. Attempt Quiz\n2. View Scores\n3. Profile\n4. Update Profile\n5. Logout\n6. Exit")
            choice = input("\nSelect (1-6): ").strip()
            
            if choice == '1': attempt_quiz()
            elif choice == '2': view_scores()
            elif choice == '3': show_profile()
            elif choice == '4': update_profile()
            elif choice == '5': logout()
            elif choice == '6':
                print("\n Goodbye!")
                break

if __name__ == "__main__":
    main()