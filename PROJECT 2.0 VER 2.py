import time
from datetime import datetime

# SIX SCHEDULE (TPB STEIK 2026) with no LFD
SCHEDULE = {
    "Monday": [
        {"course": "FI1101 Basic Physics I (K3. 304)", "start": "10:00", "end": "12:50"},
    ],
    "Tuesday": [
        {"course": "MA1101 Mathematics I (LT4.004)", "start": "08:00", "end": "09:50"},
        {"course": "WI1116 Computer Interaction Lab (K3. 203)", "start": "10:00", "end": "11:50"},
        {"course": "KI1101 Basic Chemistry I (LT4.001)", "start": "13:00", "end": "15:50"},
    ],
    "Wednesday": [
        {"course": "MA1101 Mathematics I (K3. 201)", "start": "08:00", "end": "09:50"},
        {"course": "WI2005 Bahasa Indonesia (K3. 301)", "start": "10:00", "end": "11:50"},
        {"course": "WI1103 Introduction to Principle of Sustainability (A1.9603)", "start": "13:00", "end": "14:50"},
        {"course": "WI1102 Computational Thinking (LT1.001)", "start": "15:00", "end": "16:50"},
    ],
    "Thursday": [], #free day
    "Friday": [], #free day
    "Saturday": [], #free day
    "Sunday": [], #free day
}

DAY_MAP = {
    0: "Monday", 1: "Tuesday", 2: "Wednesday",
    3: "Thursday", 4: "Friday", 5: "Saturday", 6: "Sunday"
}

#subprogram 1 get real server time & day
def get_real_server_time():
    now = datetime.now()
    day_name = DAY_MAP[now.weekday()]
    time_str = now.strftime("%H:%M")
    return day_name, time_str

#subprogram 2 check schedule from SIX
def check_schedule_from_SIX(day_name, current_time):
    classes_today = SCHEDULE.get(day_name, [])
    for c in classes_today:
        # Checking if current time is between star and end
        if c["start"] <= current_time <= c["end"]:
            return c
    return None

#subprogram 3 get current class's students data (NIM) from SIX (Temporary mockup data)
def get_students_list():
    return [
        {"NIM": "13526039", "face": "arkha", "attendance": False},
        {"NIM": "13226047", "face": "hasna", "attendance": False},
        {"NIM": "13526027", "face": "jessica", "attendance": False},
        {"NIM": "13526043", "face": "reiji", "attendance": False},
        {"NIM": "18226003", "face": "jessica", "attendance": False},
    ]

def main():
    while True:
        print("\n | system's online Sir | ")
        
        # get real server time & day
        day_name, server_time = get_real_server_time()
        print(f"server time: {day_name}, {server_time}")

        # check active schedule from SIX
        active_class = check_schedule_from_SIX(day_name, server_time)

        if active_class:
            print(f"green light")
            print(f"Toggle on, Active Class: {active_class['course']}")

            students_list = get_students_list()

            nim = input("\nScan student ID (Enter NIM, or 'q' to quit): ")
            if nim.lower() == 'q':
                break

            #search for students list using i = 0 
            i = 0
            found = False

            while i < len(students_list):
                if students_list[i]["NIM"] == nim:
                    found = True
                    face = input(f"scan face for NIM {nim} : ")
                    
                    if students_list[i]["face"] == face:
                        print("\ngreen light")
                        students_list[i]["attendance"] = True
                        
                        print("stored in local storage")
                        
                        is_online = input("Is device online? (yes/no): ").lower() == "yes"
                        if is_online:
                            print(f"Uploading {active_class['course']} attendance to server")
                        else:
                            print("system offline, Keeping data in local storage.")
                    else:
                        print("\nred light | Who this??")
                    break
                else:
                    i += 1
            if not found:
                print("NIM not registered in class")
        else:
            print("red light")
            print("no active class right now. Toggle off until 10 minutes before next class")
            time.sleep(3)

if __name__ == "__main__":
    main()