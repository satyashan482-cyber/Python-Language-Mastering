import pyautogui
import time
import pyperclip


pyautogui.click(607 , 1054)
time.sleep(1)

pyautogui.moveTo( 1885 , 162)
pyautogui.dragTo (763 , 977, duration= 2.0, button='right')

pyautogui.moveTo(888 ,916 , duration= 3.0)
pyautogui.leftClick(888 ,916)

pyautogui.hotkey('ctrl', 'c')

time.sleep(1) 
text = pyperclip.paste()

print(text)