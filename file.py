import os

def write_file():
    with open('data.txt', 'w') as f:
        f.write('Hello by Ayush\n')
        f.write('Welcome to Python File Handling')

    print("Data written successfully!")



def read_file():
    if os.path.exists('data.txt'):
        with open('data.txt', 'r') as f:
            content = f.read()
            print("\nFile Content:")
            print(content)
    else:
        print("File does not exist!")


def append_file():
    with open('data.txt', 'a') as f:
        f.write('\nThis line is appended later.')

    print("\nNew data appended successfully!")


def count_words():
    with open('data.txt', 'r') as f:
        content = f.read()
        words = content.split()

        print("\nTotal Words:", len(words))


# Main Program
write_file()
read_file()
append_file()
read_file()
count_words()