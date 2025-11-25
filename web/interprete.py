from django.shortcuts import render
from django.http import StreamingHttpResponse
import cv2
import mediapipe as mp
import numpy as np

# Funciones auxiliares
def distancia_euclidiana(p1, p2):
    return ((p2[0]-p1[0])**2 + (p2[1]-p1[1])**2)**0.5

def draw_bounding_box(image, hand_landmarks):
    image_height, image_width, _ = image.shape
    x_min, y_min = image_width, image_height
    x_max, y_max = 0, 0
    
    for landmark in hand_landmarks.landmark:
        x, y = int(landmark.x * image_width), int(landmark.y * image_height)
        if x < x_min: x_min = x
        if y < y_min: y_min = y
        if x > x_max: x_max = x
        if y > y_max: y_max = y
    
    cv2.rectangle(image, (x_min - 20, y_min - 20), (x_max + 20, y_max + 20), (0, 255, 0), 2)

# Inicializar MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

cap = cv2.VideoCapture(0)
cap.set(3, 1920)
cap.set(4, 1080)

# Generador de frames para streaming
def generate_frames():
    # Forzar formato correcto de la cámara (evita video verde)
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
    cap.set(3, 640)
    cap.set(4, 480)

    with mp_hands.Hands(
        model_complexity=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7,
        max_num_hands=1
    ) as hands:
        while True:
            success, image = cap.read()
            if not success:
                continue

            # Convertir correctamente (evita colores verdes)
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            results = hands.process(image)

            # Volver a BGR para dibujar (OpenCV usa BGR)
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

            sign_text = ''
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_drawing.draw_landmarks(
                        image,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                        mp_drawing_styles.get_default_hand_landmarks_style(),
                        mp_drawing_styles.get_default_hand_connections_style()
                    )
                    draw_bounding_box(image, hand_landmarks)

                    image_height, image_width, _ = image.shape
                    thumb_tip = (int(hand_landmarks.landmark[4].x * image_width),
                                 int(hand_landmarks.landmark[4].y * image_height))
                    index_finger_pip = (int(hand_landmarks.landmark[6].x * image_width),
                                        int(hand_landmarks.landmark[6].y * image_height))
                    middle_finger_pip = (int(hand_landmarks.landmark[10].x * image_width),
                                         int(hand_landmarks.landmark[10].y * image_height))
                    ring_finger_pip = (int(hand_landmarks.landmark[14].x * image_width),
                                       int(hand_landmarks.landmark[14].y * image_height))
                    pinky_pip = (int(hand_landmarks.landmark[18].x * image_width),
                                 int(hand_landmarks.landmark[18].y * image_height))

                    # (tu lógica de signos aquí)
                    if abs(thumb_tip[1] - index_finger_pip[1]) < 45:
                        sign_text = 'A'

            cv2.putText(image, sign_text, (50,50), cv2.FONT_HERSHEY_SIMPLEX, 2, (0,0,255), 3)

            # Codificar correctamente a JPEG (evita video corrompido)
            ret, jpeg = cv2.imencode('.jpg', image)

            frame_bytes = jpeg.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

