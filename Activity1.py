import cv2

#Load the haar cascade cassifier for face detection
face_cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade.xml")

#Start video capture from default web cam
cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print("Could not open camera")
    exit()
while True:
    #Capture frame by frame
    ret, frame=cap.read()

    #If frame is read correctly ret is True
    if not ret:
        print("Failed to capture image")
        break

    #Cvt frame to grayscale
    gray=cv2.cvtColor(frame , cv2.COLOR_BGR2GRAY)

    #Detect faces in grayscale image
    faces=face_cascade.detectMultiScale(gray,scaleFactor=1.1 , minNeighbors=5 , minSize=(30,30))

    #Detect rectangles around the face
    for(x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y) , (x+w , y+h)  , (255,0,0) , 2)
    
    #Displayed resulting frame 
    cv2.imshow("face detection press q to quit" , frame)

    #breack the loop hen "q" key is pressed
    if cv2.waitKey(1) & 0xFF==ord("q"):
        break

#Release capture and close any open window
cap.release()
cv2.destroyAllWindows()
