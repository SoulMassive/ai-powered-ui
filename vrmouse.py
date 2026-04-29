import cv2
import numpy as np
import handtracker as htm
import time
import pyautogui

# Camera and screen settings
wCam, hCam = 640, 480
frameR = 100
smoothening = 7

pTime = 0
plocX, plocY = 0, 0
clocX, clocY = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector = htm.handDetector(maxHands=1)
wScr, hScr = pyautogui.size()

hover_pos = None
hover_start_time = None
right_click_performed = False
hover_threshold = 20
hover_delay = 1.0      # seconds to wait before right click
cooldown_time = 3.0    # minimum seconds between right-click+open repeats
last_click_time = 0

while True:
    success, img = cap.read()
    if not success:
        break

    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)

    if lmList:
        fingers = detector.fingersUp()
        current_mouse_pos = pyautogui.position()

        # Show hand tracking number (number of fingers up) on the top left
        num_show = sum(fingers) # or use len(lmList) if you prefer
        cv2.putText(img, str(num_show), (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.6, (255, 0, 255), 4)

        # Mouse movement: only index finger up
        if fingers[1] == 1 and sum(fingers) == 1:
            x1, y1 = lmList[8][1:]
            x3 = np.interp(x1, (frameR, wCam - frameR), (0, wScr))
            y3 = np.interp(y1, (frameR, hCam - frameR), (0, hScr))
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            pyautogui.moveTo(wScr - clocX, clocY)
            cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
            plocX, plocY = clocX, clocY
            hover_pos = current_mouse_pos
            hover_start_time = time.time()
            right_click_performed = False

        # Right click with hover: index + middle fingers up
        elif fingers[1] == 1 and fingers[2] == 1 and sum(fingers) == 2:
            current_time = time.time()
            if hover_pos is None:
                hover_pos = current_mouse_pos
                hover_start_time = time.time()
                right_click_performed = False
            elif (abs(current_mouse_pos[0] - hover_pos[0]) < hover_threshold and
                  abs(current_mouse_pos[1] - hover_pos[1]) < hover_threshold):
                elapsed_hover = current_time - hover_start_time
                time_since_last_click = current_time - last_click_time
                cv2.putText(img, f"Hold at point: {elapsed_hover:.1f}s", (10, 70),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

                if (elapsed_hover >= hover_delay and not right_click_performed and
                        time_since_last_click >= cooldown_time):
                    pyautogui.rightClick()
                    time.sleep(0.3)
                    pyautogui.press('enter')
                    right_click_performed = True
                    last_click_time = current_time
                    print("Right click and Open performed after hover")
            else:
                hover_pos = current_mouse_pos
                hover_start_time = time.time()
                right_click_performed = False

        else:
            hover_pos = None
            hover_start_time = None
            right_click_performed = False

    # FPS display
    cTime = time.time()
    fps = 1 / (cTime - pTime) if pTime != 0 else 0
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("Virtual Mouse", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()