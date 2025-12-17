class Task :
    def __init__(self):
        self.work=[]

    def add_task(self, title, describtion,priority ,done_or_not ):
        self.work.append({'title': title , 'describtion' : describtion ,'priority' : priority , "done_or_not" : done_or_not })
        print(f"your task :{title} added")

    def remove_task (self, title):
        for task in self.work :
            if task['title'].lower()== title.lower():
                self.work.remove(task)
                print(f"the task :{title} deleted")
                return
            print("the task is not found")
    
    def show_task(self) :
        if not self.work :
            print('to do list is empty')
            return
        else :
         print("\nCurrent Tasks:")
         for i, task in enumerate(self.work, 1):
            print(f"{i}. Title: {task['title']}")
            print(f"   Describtion: {task['describtion']}")
            print(f"   Priority: {task['priority']}")
            print(f"   Status: {task['done_or_not']}\n")