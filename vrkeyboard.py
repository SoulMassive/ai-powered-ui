import cv2
from cvzone.HandTrackingModule import HandDetector
from time import sleep
from pynput.keyboard import Controller
import time

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)
detector = HandDetector(detectionCon=0.5, maxHands=1)

keys = [
    ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
    ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
    ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "b"]
]

ClickedText = ""
keyboard = Controller()

class Button():
    def __init__(self, pos, text, size=[80, 80]):
        self.pos = pos
        self.text = text
        self.size = size

def drawALL(img, buttonList):
    for button in buttonList:
        x, y = button.pos
        w, h = button.size
        cv2.rectangle(img, button.pos, (x + w, y + h), (255, 0, 255), cv2.FILLED)
        cv2.putText(img, button.text, (x + 20, y + 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
    return img

buttonList = []
for i in range(len(keys)):
    for j, key in enumerate(keys[i]):
        buttonList.append(Button([100 * j + 50, 100 * i + 50], key))

hover_start = None
hover_button = None
hover_delay = 1  # seconds

while True:
    success, img = cap.read()
    if not success:
        break

    hands, img = detector.findHands(img)
    lmlist = []
    bboxInfo = None

    if hands:
        lmlist = hands[0]['lmList']
        bboxInfo = hands[0]['bbox']

    drawALL(img, buttonList)

    if lmlist and len(lmlist) > 8:
        hovered = False
        for button in buttonList:
            x, y = button.pos
            w, h = button.size
            fingertip_x, fingertip_y = lmlist[8][0], lmlist[8][1]

            if x < fingertip_x < x + w and y < fingertip_y < y + h:
                hovered = True

                # Draw yellow highlight continuously while hovering
                cv2.rectangle(img, button.pos, (x + w, y + h), (0, 255, 255), cv2.FILLED)
                cv2.putText(img, button.text, (x + 20, y + 65),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)

                if hover_button != button:
                    hover_button = button
                    hover_start = time.time()

                else:
                    # Check if hover delay completed to register click
                    if time.time() - hover_start >= hover_delay:
                        # Click effect: orange highlight
                        cv2.rectangle(img, button.pos, (x + w, y + h), (0, 165, 255), cv2.FILLED)
                        cv2.putText(img, button.text, (x + 20, y + 65),
                                    cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)
                        if button.text == "b":
                            ClickedText = ClickedText[:-1]
                        else:
                            keyboard.press(button.text)
                            clicked_char = button.text
                            # Release key immediately after press for typing effect
                            keyboard.release(button.text)
                            ClickedText += clicked_char
                        sleep(0.3)
                        hover_button = None
                        hover_start = None
                break

        if not hovered:
            hover_button = None
            hover_start = None
    else:
        hover_button = None
        hover_start = None

    # Draw a rectangle to display the typed text
    cv2.rectangle(img, (55, 345), (700, 450), (255, 0, 0), cv2.FILLED)
    cv2.putText(img, ClickedText, (60, 425),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (255, 255, 255), 3)

    cv2.imshow('Virtual Keyboard', img)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
