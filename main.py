import requests
from pathlib import Path

r = requests.get('https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjejRHnvvvk_htRHki6CDGblJ6pIYuC_L6m3-5mv4MaKMY5EJA-BObPQqkohT0ZD9BBWRBamq_vi30_sCz0DnrjPuDkWdLMSpTmoim8JAxqokkTZj9hSblNTT1HQTRQBRV9IwTqZJ4jBCeQF5U1aAg5LUYgY5X2sf3X3T0yRmigwzrEBrmIFmV_cqN05w/s1024/url-structure-and-scheme-1024x441.png')

image_file = Path(__file__).with_name('urls.png')
with open(image_file, 'wb') as f:
    f.write(r.content)
# wb means writing bite
print(f'Saved image to {image_file}')


# url= https://training.delaunch.us/tim?video = 123
#      |          DOMAIN           |path| Query Parameter|  
# this are parts of urls we can say path as path or endpoint

r2 = requests.get('https://i0.wp.com/codingtute.com/wp-content/uploads/2023/05/HTTP-Status-Codes-Cheat-Sheet.jpg?resize=768%2C644&ssl=1')

image_file2 = Path(__file__).with_name('http_status_code.png')
# make sure to add .png at the end of the file name in case of having it in the form of png
with open (image_file2, 'wb') as f :
    f.write(r2.content)

# books
# get/books (lists all the books in the database)
# delete/books/{booksID} (deletes a book on their id)
# post/books (Creates a Book)
# put/books/{booksID} (method to update a book)
# get/books/booksID (retrieves a book based on their id)
