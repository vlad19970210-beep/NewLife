# The existing campus loan and deadline remain authoritative for old saves.
default total37 = 0
default finished37 = 0

init python:
    def pages_read37():
        global cp_pages,finished37,mood
        if not cp_book or cp_pages<=0: return ""
        science=cp_book=="Естествознание"
        academic=profile_traits.get("academic",0)
        n=min(cp_pages,(70 if science else 80)+renpy.random.randint(0,40)+academic*(10 if science else 5))
        cp_pages-=n
        if science: gl_gain("intel",renpy.random.randint(3,6))
        mood=clamp(mood+(10 if profile_traits.get("bookworm" if cp_book=="Приключения" else "bookworm_exp",0) else 5))
        if not cp_pages: finished37+=1
        return "За час прочитано страниц · %d."%n+(" Книга окончена. Верни её в кампус." if not cp_pages else "")

    def read37():
        global receipt30
        if not cp_book or cp_pages<=0 or clock+60>=1440 or open_date20() or place!=home25(): return
        if not allow_read38(True): return
        effort26(60,"inventory30")
        receipt30=pages_read37()

    def library_trip37():
        global cp_room,receipt30
        if open_date20(): return
        if place!="Кампус":
            route29("Кампус")
            if place!="Кампус": return
            cp_room="square"
        if cp_room=="square" and "go:library" in cp_options():
            cp_act("go:library")
            receipt30="Ты в библиотеке."
        elif cp_room!="library":
            receipt30="Библиотека открыта с 08:00 в будни и с 09:00 в выходные. Вход с площади."

    def library_act37(k):
        global receipt30
        if open_date20() or cp_room!="library" or k not in cp_options(): return
        if k not in ("read","return","fine") and not k.startswith("loan:"): return
        cp_act(k)
        receipt30=cp_message

screen books37():
    vbox:
        spacing 7
        hbox:
            spacing 18
            text ("Прочитано книг · %d"%finished37) size 20 color "#91e3cc"
            text reading_status38() size 17
            if place==home25():
                textbutton "Свои книги" action [Function(open_books44),SetScreenVariable("section30","owned44")] text_size 16 padding (8,2)
            textbutton "Клиника" action [SetScreenVariable("section30","clinic"),SetScreenVariable("doc38",0)] text_size 16 padding (8,2)
        text "Одна книга на 14 дней. Дальше по 50 ₽ за каждый день до возврата." size 17
        if cp_debt():
            text ("Штраф · %d ₽"%cp_debt()) size 18 color "#efc388"
        if cp_book:
            text ("%s · осталось %d стр. · вернуть до %s включительно"%(cp_book,cp_pages,u_date(cp_due).strftime("%d.%m"))) size 19
            if total37:
                bar value StaticValue(total37-cp_pages,total37) xsize 575 ysize 12
            if place==home25() and cp_pages:
                textbutton "Читать час" sensitive (clock+60<1440 and not open_date20()) action Function(read37) text_size 18
        if place=="Кампус" and cp_room=="library":
            if not cp_open("library",clock):
                text "Библиотека закрыта." size 17
            for key37,row37 in cp_options().items():
                if key37 in ("read","return","fine") or key37.startswith("loan:"):
                    textbutton row37[0] action Function(library_act37,key37) sensitive (not open_date20() and row37[3]) text_size 17 padding (10,4)
        elif place!="Кампус" or cp_room=="square":
            $ trip37=trip24("Кампус") if place!="Кампус" else 0
            textbutton ("В библиотеку · дорога %d мин · от площади 7 мин"%trip37) action Function(library_trip37) sensitive (clock+trip37+7<1440 and not open_date20()) text_size 17
        else:
            text "Пройди к библиотеке через площадь кампуса." size 17
