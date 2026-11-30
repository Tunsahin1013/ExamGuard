from fastapi import FastAPI,UploadFile,File,HTTPException
import cv2,numpy as np
app=FastAPI(title="ExamGuard Vision Service")
cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
@app.get("/health")
def health(): return {"status":"ok","capability":"face_detection_baseline"}
@app.post("/detect-face")
async def detect_face(file:UploadFile=File(...)):
    raw=await file.read()
    img=cv2.imdecode(np.frombuffer(raw,np.uint8),cv2.IMREAD_COLOR)
    if img is None: raise HTTPException(400,"Tệp ảnh không hợp lệ")
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    faces=cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=5,minSize=(40,40))
    return {"face_count":int(len(faces)),
            "faces":[{"x":int(x),"y":int(y),"width":int(w),"height":int(h)} for x,y,w,h in faces],
            "notice":"Face detection không xác minh danh tính và không chống giả mạo."}
