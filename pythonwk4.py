#FILE READ AND WRITE
1. # Openning the original file
with open("mydocument.txt", "r") as file:
    content=file.read()
2. # Modify the content
modified_content=content.upper()
3. # write modified content to a new file
with open("mynewdocument.txt","w") as file:
    file.write(modified_content)
    print("The file has been read ,modified and saved in 'mynewdocument.txt'")
    #Error handling and  asking for user to give filename to be read
    filename =input("Enter the filename")
    try:
        with open(filename, "r") as file:
            content= file.name()
            print("File content:\n")
            print(content)
    except FileNotFoundError:
        print("Error:The file was not found ,Please look at thefile name")
    except PermissionError:
        print("Error: You do not have permission to access this document")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


