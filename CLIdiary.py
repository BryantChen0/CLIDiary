import json
import os.path
from datetime import date

class CLIdiary:
    def __init__(self, datafile = "diary.json"):
        self.datafile = datafile
        self.entries = []
        self.load_entry()

    def save_entry(self):
        with open(self.datafile, 'w') as f:
            json.dump(self.entries, f, indent=4)

    def load_entry(self):
        if os.path.exists(self.datafile):
            with open(self.datafile, 'r') as f:
                try:
                    self.entries = json.load(f)
                except json.JSONDecodeError:
                    self.entries = []
        else:
            self.entries = []

    def add_entry(self):
        print("\nentry a new diary: ")
        content = input("put the content of your diary: \n")

        entry = {
            "id" : len(self.entries)+1,
            "date" : str(date.today()),
            "content" : content
        }

        self.entries.append(entry)
        self.save_entry()
        print("the diary have been saved")

    def view_entry(self):
        if not self.entries:
            print("there don't have any diary yet\n")
            return
        else:
            print("\nall diary: ")
            for each in self.entries:
                print(f'id : {each["id"]}')
                print(f'date : {each["date"]}')
                print(f'content : {each["content"]}')

    def search_entry(self):
        if not self.entries:
            print("there don't have any diary yet\n")
            return

        keyword = input("\nEnter the content or date(YYYY-MM-DD) you try to look for: ")
        found = False

        for entry in self.entries:
            if(keyword.lower() == entry["content"].lower()) or (keyword == entry["date"]):
                print(f'id: {entry["id"]}')
                print(f'date: {entry["date"]}')
                print(f'content: {entry["content"]}')
                found = True

        if not found:
            print("Diary not found\n")
        print()

    def delete_entry(self):
        if not self.entries:
            print("there don't have any diary yet\n")
            return

        self.view_entry()
        try:
            entry_id = int(input("\nentry the id of diary try to delete: "))
        except ValueError:
            print("Invalid ID")
            return

        for i, entry in enumerate(self.entries):
            if entry['id'] == entry_id:
                del self.entries[i]
                self.save_entry()
                print(f'The diary {entry["id"]} has been delete')
                return

        print("the diary of the id have not found")

    def change_diary(self):
        if not self.entries:
            print("there don't have any diary yet\n")
            return

        self.view_entry()
        try:
            entry_id = int(input("\nentry the id of diary try to change: "))
        except ValueError:
            print("Invalid ID")
            return
        new_content = input("\nentry the new content replace old content: ")

        for i, entry in enumerate(self.entries):
            if entry['id'] == entry_id:
                entry["content"] = new_content
                self.save_entry()
                print(f'content of diary {entry["id"]} been change')
                return

        print("the diary of the id have not found")


def main():
    diary = CLIdiary()
    actions = {
        'a': diary.add_entry,
        'd': diary.delete_entry,
        's': diary.search_entry,
        'v': diary.view_entry,
        'c': diary.change_diary
    }

    while True:
        print("\nDiary App Menu:")
        print("a - Add new entry")
        print("d - Delete entry")
        print("s - Search entries")
        print("v - View all entries")
        print("c - Change content of entry")
        print("q - Quit")

        choice = input("\nChoose an action: ").lower()

        if choice == 'q':
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

