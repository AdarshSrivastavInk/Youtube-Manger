import json 

def load_data():
    try:
        with open('youtube.txt','r') as file:
           return json.load(file)
    except FileNotFoundError:
        return[]

def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos , file)


def list_all_videos(videos):
    if not videos:
        print("No videos found.")
    else:
        for index, video in enumerate(videos, start=1):
            print(f"{index}. Name: {video['name']}, Time: {video['time']}")
   
def add_video(videos):
    name = input("Enter video name: ")
    time = input("Enter video time: ")
    videos.append({"name": name, "time": time})
    save_data_helper(videos)

  
def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the index of the video to update: ")) - 1
    if 0 <= index < len(videos):
        name = input("Enter new video name: ")
        time = input("Enter new video time: ")
        videos[index] = {"name": name, "time": time}
        save_data_helper(videos)
  
def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the index of the video to delete: ")) - 1
    if 0 <= index < len(videos):
        videos.pop(index)
        save_data_helper(videos)
        print("Video deleted successfully.")
    else:
        print("Invalid index.")
  
def main():
    videos = load_data()
    while True:
        print("\nYoutube Manager")
        print("1. List favorite videos")
        print("2. Add a YouTube video")
        print("3. Update a YouTube video's details")
        print("4. Delete a YouTube video")
        print("5. Exit the app")
        choice = input("Enter your choice: ")
        if choice == '1':
            list_all_videos(videos)
        elif choice == '2':
            add_video(videos)
        elif choice == '3':
            update_video(videos)
        elif choice == '4':
            delete_video(videos)
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

