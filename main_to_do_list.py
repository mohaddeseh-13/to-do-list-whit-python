from task import Task
import csv

def save_to_file(tasks, filename):
    with open(filename, 'w', newline='', encoding='utf-8-sig') as file:
        writer = csv.DictWriter(file, fieldnames=['title', 'describtion', 'priority', 'done_or_not'])
        writer.writeheader()
        writer.writerows(tasks)

def load_from_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8-sig') as file:
            return list(csv.DictReader(file))
    except FileNotFoundError:
        return []

def main():
     t = Task()
     t.work= load_from_file('to_do_list.csv')
     while  True :     

        print("welcom to digital to do list")
        print("1 : add tasck")
        print("2 : remove the task")
        print("3 : show all task")
        print("4 : save to do list")
        print("5 : exit")
        print("chose the number from the list")
        n=int(input())
        if n == 1:
             title = input("title :")
             describtion = input("describtion:")
             priority = input("priority :")
             done_or_not = input("done_or_not :")
             t.add_task(title ,  describtion,priority, done_or_not)
             continue
        elif n == 2 :
             title = input("title:") 
             t.remove_task(title)
             continue
        elif n == 3 :
             t.show_task()
             continue
        elif n == 4 :
            save_to_file(t.work, "to_do_list.csv")
            print("Tasks saved successfully!")
        elif n == 5 :
             print("exit...")
             break
        else :
             print("pleas chose the number from the list")
             continue
     
if __name__ == "__main__" :
    main()

