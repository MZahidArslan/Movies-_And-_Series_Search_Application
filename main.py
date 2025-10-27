import tkinter
from io import BytesIO
import requests
from PIL import Image, ImageTk
#ana ekran
window = tkinter.Tk()
window.title("Film dizi arama")
window.geometry("750x750")
window.configure(bg="#183B4E")

#üst baslik
baslik=tkinter.Label(window, text="Film dizi arama",font=("arial",25,"bold"),background="#183B4E",fg="#F5EEDC")
baslik.pack(side=tkinter.TOP)

#veri baslik
input_baslik=tkinter.Label(window,text="Film Veya Dizi İsmi Giriniz",font=("arial",16,"bold"),background="#183B4E",fg="#F5EEDC")
input_baslik.place(x=250,y=90)

#veri alma
movie_name=tkinter.Entry(width=40,font=("arial",15,"bold"))
movie_name.place(x=160,y=130)
movie_name.focus()
def click():
    global film_adi
    film_adi = movie_name.get()
    print(film_adi)
    url = f"http://www.omdbapi.com/?apikey=bd83af76&t={film_adi}"
    response = requests.get(url)
    data = response.json()
    film_bilgieri = tkinter.Label(text=f"Filmin İsmi:{data['Title']}\n"
                                       f"Filmin Yılı:{data['Year']}\n"
                                       f"Vizyon Tarihi:{data['Released']}\n"
                                       f"IMBD Puanı:{data['imdbRating']}\n", font=("arial", 18, "bold"),fg="#F5EEDC",bg="#183B4E")
    film_bilgieri.place(x=230,y=600)
    poster_url = data['Poster']
    if poster_url is not None:
        img_data = requests.get(poster_url).content
        img = Image.open(BytesIO(img_data))
        img=img.resize((200, 300))
        poster=ImageTk.PhotoImage(img)
        resim=tkinter.Label(window, image=poster)
        resim.place(x=270,y=270)
        resim.image=poster
    print(data)


veri_butonu=tkinter.Button(window,text="ARA",command=click,width=25,font=("arial",15,"bold"),background="#27548A",fg="#F5EEDC")
veri_butonu.place(x=220,y=200)



window.mainloop()