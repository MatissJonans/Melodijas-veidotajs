import tkinter as tk

# ===== Notis stīgām un ladām (6 stīgas × 6 ladas: 0–5) 0. lada nozīme brīvu stīgu =====
 # Solfedžo (Do_Re_Mi)
notis1 = [
    ["Mi", "Fa", "Fa#", "Sol", "Sol#", "La"],    # 1. stīga 
    ["Si", "Do", "Do#", "Re", "Re#", "Mi"],     # 2. stīga
    ["Sol", "Sol#", "La", "La#", "Si", "Do"],   # 3. stīga
    ["Re", "Re#", "Mi", "Fa", "Fa#", "Sol"],    # 4. stīga
    ["La", "La#", "Si", "Do", "Do#", "Re"],     # 5. stīga
    ["Mi", "Fa", "Fa#", "Sol", "Sol#", "La"]   # 6. stīga 
]

# Burtu (A_B_C)
notis2 = [
    ["E", "F", "F#", "G", "G#", "A"],    # 1. stīga
    ["B", "C", "C#", "D", "D#", "E"],    # 2. stīga
    ["G", "G#", "A", "A#", "B", "C"],    # 3. stīga
    ["D", "D#", "E", "F", "F#", "G"],    # 4. stīga
    ["A", "A#", "B", "C", "C#", "D"],    # 5. stīga
    ["E", "F", "F#", "G", "G#", "A"]     # 6. stīga
]

ladu_koordinates = [60, 160, 260, 360, 460, 560]

# funkcija, lai parādītu melodijas veidošanas skatu
def funkc_JAUNA():
    sakuma_skats.pack_forget()                                  # aizver sākuma skatu
    melodijas_veidosanas__skats.pack(fill='both')               # atver melodijas veidošanas skatu

# funkcija, lai parādītu melodijas veidošanas skatu un ielādētu melodija.txt saglabātu melodiju
def funkc_IELADET():
    # nolasa no melodija.txt saglabāto melodiju
    f = open("melodija.txt", "r", encoding = "utf-8")   
    rinda = f.read()
    f.close()

    if rinda == "":         # melodija.txt ir tukšs fails
        return

    izvele.set(rinda[0:1])                 # uzstāda izvēli radio pogām
    melodija_label.config(text=rinda[2:])  # ieraksta melodiju labelī
    # parāda melodijas veidošanas skatu
    funkc_JAUNA()

# funkcija, lai saglabātu izveidoto melodiju melodija.txt
def funkc_SAGLABAT():
    f = open("melodija.txt", "w", encoding = "utf-8")           # atver datni rakstīšanai  
    f.write(izvele.get() + " " + melodija_label.cget("text"))
    f.close()  

# funkcija, lai nodzēstu izveidoto melodiju
def funkc_DZEST():
    melodija_label.config(text="")                  # nodzēš melodiju
    canvas.delete("punkts")                         # nodzēš punktu 

# funkcija, lai nodzēstu izveidoto melodiju
def funkc_KLIKSKIS(event,stiga_index):
    x = event.x                                                # x koordināte, kur veikts klikšķis
    y = event.y                                                # y koordināte, kur veikts klikšķis

    canvas.delete("punkts")                                    # nodzēš iepriekšējo punktu

    # nosaka ladu
    lada_index = funkc_LADA(x)  
        
    # Nosaka noti
    if izvele.get() == "1":
        nots = notis1[stiga_index][lada_index]   
    else:
        nots = notis2[stiga_index][lada_index]

    # papildina melodiju ar noti
    melodija = melodija_label.cget("text") + str(nots) + " "   # papildina melodiju ar noti
    melodija_label.config(text=melodija)

    # uzzīmē sarkanu punktu jaunā klikšķa vietā
    canvas.delete("punkts")
    canvas.create_oval(x-6, y-6, x+6, y+6, fill="red", tags="punkts")    

# funkcija nosaka, kura lada ir noklikšķināta
def funkc_LADA(x):
    for i in range(len(ladu_koordinates) - 1):
        if ladu_koordinates[i] <= x < ladu_koordinates[i + 1]:
            return i
    return 5                                                    # ja noklikšķināts aiz pēdējās ladas, tad tā ir 5. lada

# ===== Tkinter logs =====
logs = tk.Tk()
logs.title("Melodijas veidošana")
logs.geometry("1000x600")  
logs.configure(bg='#EEEEEE')

#--------------------------------- sākuma skats ---------------------------------#
sakuma_skats = tk.Frame(logs)

# izveido uzrakstu
uzraksts = tk.Label(sakuma_skats, text="Melodijas veidošana", font=('Verdana', 24, 'bold'), fg = '#800000')
uzraksts.pack(pady=200)

# izveido pogas
pogu_bloks = tk.Frame(sakuma_skats)
pogu_bloks.pack()   

pogaJauna = tk.Button(pogu_bloks, text="Jauna", command=funkc_JAUNA, width=20, height=2, bg = 'lightgrey', fg = '#800000', font = ('Verdana', 12, 'bold'))
pogaJauna.pack(side=tk.LEFT, padx=10)

pogaIeladet = tk.Button(pogu_bloks, text="Ielādēt", command=funkc_IELADET, width=20, height=2, bg = 'lightgrey', fg = '#800000', font = ('Verdana', 12, 'bold'))
pogaIeladet.pack(side=tk.LEFT, padx=10)

#------------------------------- melodijas veidošanas skats -------------------------------#
melodijas_veidosanas__skats = tk.Frame(logs)

 # Nošu pieraksta veids 
izvele_label = tk.Label(melodijas_veidosanas__skats, text="Nošu pieraksta veids", font=("Arial", 12))
izvele_label.pack(pady=10)

radio_pogu_bloks = tk.Frame(melodijas_veidosanas__skats)
radio_pogu_bloks.pack()

izvele = tk.StringVar(value="1")  # noklusējuma vērtība
radio1 = tk.Radiobutton(radio_pogu_bloks,text="Solfedžo (Do_Re_Mi)", font=("Arial", 12),variable=izvele,value="1", command=funkc_DZEST)
radio2 = tk.Radiobutton(radio_pogu_bloks,text="Burtu (A_B_C)", font=("Arial", 12),variable=izvele,value="2", command=funkc_DZEST)
radio1.pack(side="left", padx=10)
radio2.pack(side="left", padx=10)

# Zīmēšanas laukums 
canvas = tk.Canvas(melodijas_veidosanas__skats, width=720, height=320, bg="#f5deb3")
canvas.pack(pady=30)

# Zīmē stīgas (1-6) =====
y0 = 70                 # pirmās stīgas y koordināte
stigas_att = 30         # attālums starp stīgām

for i in range(6):
    y = y0 + i * stigas_att         
    stiga = canvas.create_line(60, y, 660, y, width=2 + i * 1)
    canvas.tag_bind(stiga, "<Button-1>", lambda event, nr = i: funkc_KLIKSKIS(event,nr))
    canvas.create_text(30, y, text=str(i + 1), font=("Arial", 10, "bold"))  # stīga numurs = i+1

# Zīmē ladas (0–5)
for i in range(0, 6):  # 5 ladām + 0.tā brīvā lada
    x = ladu_koordinates[i]
    if i == 0:
        canvas.create_line(x, 60, x, 230, width=8)   # brīvā lada biezāka līnija
    else:
        canvas.create_line(x, 60, x, 230, width=4)   # pārējās ladas

    canvas.create_text(x, 250, text=str(i))          # lada numurs   # 

# Melodijas teksts
melodija_label = tk.Label(melodijas_veidosanas__skats, text="", font=("Arial", 14))
melodija_label.pack(pady=10)

# Izveido pogas
pogu_bloks = tk.Frame(melodijas_veidosanas__skats)
pogu_bloks.pack()                                          

pogaDzest = tk.Button(pogu_bloks, text="Dzēst", command=funkc_DZEST, width=20, height=2, bg = 'lightgrey', fg = '#800000', font = ('Verdana', 12, 'bold'))
pogaDzest.pack(side=tk.LEFT, padx=10)

pogaSaglabat = tk.Button(pogu_bloks, text="Saglabāt", command=funkc_SAGLABAT, width=20, height=2, bg = 'lightgrey', fg = '#800000', font = ('Verdana', 12, 'bold'))
pogaSaglabat.pack(side=tk.LEFT, padx=10)

pogaIeladet = tk.Button(pogu_bloks, text="Ielādēt", command=funkc_IELADET, width=20, height=2, bg = 'lightgrey', fg = '#800000', font = ('Verdana', 12, 'bold'))
pogaIeladet.pack(side=tk.LEFT, padx=10)

# sākuma skata ielāde
sakuma_skats.pack(fill='both')

logs.mainloop()
