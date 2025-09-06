import pyautogui
import time

#هscript dyal music
sequence = """
O p g p O p g p
O p g p O p g p
o O f O o O f O
o O f O o O f O
%O 6p qg 6p %O 6p qg 6p
%O 6p qg 6p %O 6p qg 6p
5o %O 0f %O 5o %O 0f %O
5o %O 0f %O 5o %O 0f %O
%O 6p qg 6p %O 6p qg 6p AGAIN
%O 6p qg 6p %O 6p qg 6p
5o %O 0f %O 5o %O 0f %O
5o %O 0f %O 5o %O 0f %O
%O 6p qg 6p %O 6p qg 6p
%O 6p qg 6p %O 6p qg 6p
5o %O 0f %O 5o %O 0f %O
5o %O 0f %O 5o %O 0f %O
%O 6p qg 6p %O 6p qg 6p
%O 6p qg 6p %O 6p qg 6p
5o %O 0f %O 5o %O 0f %O
5o %O 0f %O 5o %O 0f %O
%O qp 0g 9p %O qp 0g 9p
%O qp 0g 9p %O qp 0g 9p
5o 0O 9f 8O 5o 0O 9f 8O
5o 0O 9f 8O 5o 0O 9f 8O
% q 0 9 % q 0 9
% q 0 9 % q 0 9
O p g p
O p g p
O p g p
O p g p
o O f O
o O f O
o O f O
o O f O
O p g p O p g p
O p g p O p g p
o O f O o O f O
o O f O o O f O
%O %O %O %O %O %O %O %O %O %O %O %O %O %O %O %O



"""

# 3adi yb9a chwiya dyal wa9t 3ad ykhdam
time.sleep(5)

# tan9asmo 7orof lmafati7 fardiya
keys = sequence.split()

for key in keys:
    #اida kan mifta7 3ibara 3an ktar men 7arf
    if len(key) > 1:
        # اbrak 3la kol 7arf fel wwa9t nafso
        for char in key:
            pyautogui.keyDown(char)#badlna mne (char) l(*char) bax twali khfifa
            pyautogui.keyUp(char)
    else:
        # d3at 3la 7arf wa7ed
        pyautogui.press(key)

    # الانتظار بين النوتات
    time.sleep(0.214)
