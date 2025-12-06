import cv2
import torch
import torch.nn as nn
import pyautogui

pyautogui.FAILSAFE = False

camera = cv2.VideoCapture(2)
pressed_for_first_time = False

while True:
 ret, frame = camera.read()
  
 cv2.imshow('camera', frame)

 if nn.MSELoss()(torch.tensor(frame), torch.zeros(frame.shape)) < 2000:
  if not pressed_for_first_time:
   pyautogui.click()

  pyautogui.scroll(-1)

  pressed_for_first_time = True

 elif nn.MSELoss()(torch.tensor(frame), torch.tensor(frame, dtype = torch.float32).masked_fill(torch.tensor([True, True, True]), 225)) < 8000:
  if not pressed_for_first_time:
   pyautogui.click()

  pyautogui.scroll(1)

  pressed_for_first_time = True

 if cv2.waitKey(1) & 0xFF == ord('q'):
  break