#building color picker  using trackbar
import cv2
import numpy as np

def cross(x):  
    pass

#blank
img=np.zeros((300,512,3),np.uint8)
cv2.namedWindow("color picker")

#create switch
s1 = "0:off\n1:on"
cv2.createtrackbar(s1,"color picker", 0,1,cross)

#create rgb 
cv2.createtrackbar("r","color picker", 0,255,cross)
cv2.createtrackbar("g","color picker ",0,255,cross)
cv2.createtrackbar("b","color picker ",0,255,cross)

while True:
  cv2.imshow("color picker",img)
  k= cv2.waitKey(1) & 0xff
  if k==27: #if exit
    break
  # now get trackbar position
  s=cv2.getTrackbarPos(s1,"color picker")
  r=cv2.getTrackbarPos("r","color picker")
  g= cv2.getTrackbarPos("g","color picker")
  b= cv2.getTrackbarPos("b","color picker")

if s==0:
     img[:] = 0
else:     
    img[:] = [r,g,b]
cv2.destroyAllWindows()    
