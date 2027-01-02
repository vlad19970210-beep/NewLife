# library_functions uses one shared loan and one open volume per genre.
default pages44 = {}
default length44 = {}

init python:
    genres44=("adventure","fantasy","romance","science","scifi")
    branches44={
        "city_library":(("city_center",""),"",1,5,1140),
        "pav_library":(("pav_commcenter",""),"",0,0,1080),
        "uni_library":(("uni_grounds",""),"start",7,5,1380)}
    titles44={"city_library":"Российская национальная библиотека","pav_library":"Библиотека Павловска",
        "uni_library":"Университетская библиотека","city_pharmacy":"Аптека · Спальный район",
        "pav_pharmacy":"Аптека · Павловск","kiosk":"Киоск"}

    def open_branch44(loc):
        return 480<=clock<branches44[loc][4] or (loc=="uni_library" and u_weekday()<5 and 480<=clock<1440)

    def options44(add):
        def link(k,title,dest=None,n=0,fee=0,ok=True):
            add("p44_"+k,title,dest,n,fee,ok)
        retail_options44(link)
        loc,arg=node41
        for branch,(site,entry,n,out,end) in branches44.items():
            if node41==site and open_branch44(branch):
                if branch!="uni_library" or clock>=540 or u_weekday()<5:
                    link("enter",titles44[branch],(branch,entry),n)
        if loc not in branches44: return
        site,entry,n,out,end=branches44[loc]
        opened=open_branch44(loc)
        link("leave","Уйти из библиотеки",site,2 if opened and loc=="uni_library" and arg==entry else out)
        if not opened: return
        if arg==entry:
            link("read","Читать книгу",(loc,"read"))
            link("loan","Взять книгу на дом",(loc,"loan"))
        else:
            link("back","Назад",(loc,entry),5 if loc=="uni_library" else 0)
            if arg=="read":
                for i,title in enumerate(cp_titles):
                    link("study"+str(i),"Читать · "+title,None,60)
            elif arg=="loan":
                if cp_book: link("return","Вернуть · "+cp_book)
                if cp_debt(): link("fine","Оплатить долг",fee=cp_debt())
                elif not cp_book:
                    for i,title in enumerate(cp_titles): link("borrow"+str(i),"Взять · "+title)

    def perform44(k,target,n,price):
        global node41,note41,pending41,cp_book,cp_pages,cp_due,cp_fine,total37,mood
        if k.startswith("retail_"):
            retail_action44(k[7:],target,n,price)
            return
        if k.startswith("study") and not allow_read38(True):
            note41=receipt30
            return
        if not spend_any26(price): return
        if n: effort26(n,"inventory30")
        node41=target
        if k.startswith("study"):
            i=int(k[-1])
            if genres44[i]=="science": gl_gain("intel",renpy.random.randint(3,6))
            else: mood=clamp(mood+10)
            note41=cp_titles[i]+" · 1 час чтения."
            pending41="Вернуть книгу на место"
        elif k.startswith("borrow"):
            cp_book=cp_titles[int(k[-1])]
            cp_due=day+14
            cp_pages=total37=renpy.random.randint(400,600)
            note41="Книга выдана до дня %d включительно."%cp_due
        elif k=="return":
            cp_fine=cp_debt()
            cp_book,cp_due,cp_pages,total37="",0,0,0
            note41="Книга возвращена."
        elif k=="fine":
            cp_fine=0
            if cp_book: cp_due=day
            note41="Долг оплачен · −%d ₽"%price
            record26(note41)
        elif k=="loan" and cp_book:
            note41="%s · срок возврата до дня %d включительно."%(cp_book,cp_due)

    def open_books44():
        if place!=home25() or open_date20(): return
        for i,genre in enumerate(genres44):
            key=genre+"_books"
            if pages44.get(genre,0)>0 or goods43.get(key,0)<=0: continue
            if cp_book==cp_titles[i] and cp_pages>0: continue
            goods43[key]-=1
            pages44[genre]=length44[genre]=renpy.random.randint(400,600)

    def read_owned44(genre):
        global mood,receipt30,finished37
        if place!=home25() or open_date20() or clock+60>=1440 or pages44.get(genre,0)<=0: return
        if not allow_read38(True): return
        science=genre=="science"
        academic=profile_traits.get("academic",0)
        read=min(pages44[genre],(70 if science else 80)+renpy.random.randint(0,40)+academic*(10 if science else 5))
        pages44[genre]-=read
        if science: gl_gain("intel",renpy.random.randint(3,6))
        effort26(60,"inventory30")
        mood=clamp(mood+(10 if profile_traits.get("bookworm" if genre=="adventure" else "bookworm_exp",0) else 5))
        receipt30="%s · прочитано за час %d стр."%(books43[genre],read)
        if not pages44[genre]:
            finished37+=1
            receipt30+=" Книга окончена."
            open_books44()

screen owned_view44():
    vbox:
        spacing 10
        hbox:
            spacing 25
            text "Домашняя библиотека" size 23 color "#91e3cc"
            text ("Прочитано книг · %d"%finished37) size 19
            textbutton "К книгам" action SetScreenVariable("section30","books") text_size 17 padding (10,3)
        text reading_status38() size 18
        if not any(pages44.values()):
            text "На полке нет открытых книг. Книги продаются на привокзальном рынке Павловска." size 18
        for genre44 in genres44:
            if pages44.get(genre44,0):
                hbox:
                    spacing 18
                    text books43[genre44] xsize 232 yalign 0.5 size 20
                    bar value StaticValue(length44[genre44]-pages44[genre44],length44[genre44]) xsize 230 ysize 10 yalign 0.5
                    text ("Осталось %d стр.   ·   в запасе %d"%(pages44[genre44],goods43.get(genre44+"_books",0))) size 18 yalign 0.5 xsize 320
                    textbutton "Читать · 60 мин" action Function(read_owned44,genre44) sensitive (place==home25() and clock+60<1440 and not open_date20()) text_size 17 padding (12,6)
            elif goods43.get(genre44+"_books",0):
                text (books43[genre44]+" · сначала закончи библиотечную книгу этого жанра.") size 17
