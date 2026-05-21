import cv2
import numpy as np
from insightface.app import FaceAnalysis
from insightface.model_zoo import get_model

# Load face analysis model
app = FaceAnalysis(name='buffalo_l')
app.prepare(ctx_id=0)  # 0 = CPU

# Load face swap model
swapper = get_model('inswapper_128.onnx', download=True)

def swap_faces(source_img, target_img):
    source = cv2.cvtColor(np.array(source_img), cv2.COLOR_RGB2BGR)
    target = cv2.cvtColor(np.array(target_img), cv2.COLOR_RGB2BGR)

    source_faces = app.get(source)
    target_faces = app.get(target)

    if len(source_faces) == 0 or len(target_faces) == 0:
        return None

    result = target.copy()

    for face in target_faces:
        result = swapper.get(result, face, source_faces[0], paste_back=True)

    result = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)
    return result
