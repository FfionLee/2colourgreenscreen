import cv2
import numpy as np

video=cv2.VideoCapture(0)
image=cv2.imread("images/rainbow.jpg")

while video.isOpened():
    ret,img=video.read()
    image=cv2.resize(image,(1280,720))
    img=cv2.resize(img,(1280,720))
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lower1=np.array([160,40,40])
    upper1=np.array([179,255,255])
    mask=cv2.inRange(hsv,lower1,upper1)
    

    lower2=np.array([60,30,50])
    upper2=np.array([95,255,255])
    mask2=cv2.inRange(hsv,lower2,upper2)

    mask1=cv2.bitwise_or(mask,mask2) 
    mask_inv=cv2.bitwise_not(mask1)

    result=cv2.bitwise_and(image,image,mask=mask1)
    result1=cv2.bitwise_and(img,img,mask=mask_inv)
    output=cv2.add(result,result1)
    cv2.imshow("mask",mask1)
    cv2.imshow("video",output)
    
    k=cv2.waitKey(10)
    if k == 27:
        break
cv2.destroyAllWindows()