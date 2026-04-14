def write_to_file(cleaned_text):
    with open("./cleaned_data.txt","w")as file:
        file.write(cleaned_text)