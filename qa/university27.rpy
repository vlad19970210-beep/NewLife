testcase university:
    if screen "main_menu":
        click "Начать игру"
    click "Начать игру в Москве"
    screenshot "preuni"
    $ assert "university27" in [r[0] for r in options_here()],options_here()
    click "Университет"
    click "Поехать в кампус"
    screenshot "admissions"
    click "Аттестат · средний балл от 70"
    click "Поступить · Педагогика"
    click "Выбрать · Информатика"
    $ assert "e1" not in dict(u_options()) and u_start==22
    screenshot "timetable"
    click "К игре"
    $ day=u_start
    $ clock=480
    click "Университет"
    click "Слушать и задать вопрос"
    $ assert clock==630 and u_visits==[1,0,0] and class_day==day
    click "Слушать внимательно"
    click "Посетить · Информатика"
    $ assert clock==885 and u_visits==[1,1,0]
    click "Библиотека · предмет 1"
    $ assert u_library[0]>0
    screenshot "lectures"
    click "К игре"
    click "Сохранить"
    click "Ячейка 3"
    $ u_term=0
    click "Загрузить"
    click "Ячейка 3"
    $ assert u_term==1 and u_library[0]>0 and u_choices[(0,0)]==0
    $ verify_uni27()
    screenshot "university_complete"

init python:
    def verify_uni27():
        global day,clock,u_status,u_term,u_major,u_school,u_paid,u_entry,u_prep,money,bank26,u_history,u_choices,gl_sleep,gl_will,gl_last,water,fullness
        day=u_start+7
        u_advance()
        assert u_grades[2]==30 and not any(u_library)
        for floor,miss,expected in [(40,False,"failed"),(41,True,"missed"),(41,False,"passed")]:
            u_status="active"
            u_history=[]
            u_grades[:]=[floor]*3
            u_exams[:]=[False]*3
            for i,offset in enumerate(u_exam_days):
                day,clock=u_start+offset,539
                if miss and i==1: continue
                u_act("exam")
                assert u_exams[i] and clock==725
                u_act("exam")
                assert clock==725
            day=u_start+119
            u_advance()
            assert u_status==expected and len(u_history)==1
        day,clock=1,480
        u_major,u_status,u_term,u_school,u_paid,u_entry,u_prep="","applicant",0,None,False,0,0
        money,bank26=10000,5000
        u_act("low")
        u_act("pay")
        assert u_paid and funds26()==0
        u_act("prep")
        assert u_prep==1
        u_prep=80-rating("intel")
        u_act("test")
        assert u_entry==1
        for major in ("med","edu"):
            u_term,u_history,u_status,u_choices=0,[],"applicant",{}
            day,clock=1,480
            for sem in range(1,5):
                u_act(major if sem==1 else "next")
                assert u_term==sem and len(u_courses())==3 and u_status=="active"
                assert u_start>=day and (u_start-1)%7==0
                for off in range(119):
                    day,clock=u_start+off,480
                    gl_sleep,gl_will,gl_last,water,fullness=100,100,500,100,100
                    if off: u_advance()
                    # A full set of attendance and library credits, settled on Monday.
                    if off<105 and u_weekday()==3:
                        u_work[:]=[90,90,90] if major=="edu" else [120,120,30]
                        u_library[:]=[120]*3
                    if off in u_exam_days: u_act("exam")
                day,clock=u_start+119,480
                u_advance()
                assert u_status==("passed" if sem<4 else "limit"),(major,sem,u_grades,u_exams)
            assert "next" not in dict(u_options())
