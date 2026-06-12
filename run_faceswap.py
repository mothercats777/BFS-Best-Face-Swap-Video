import requests

# رابط تشغيل نموذج تبديل الوجوه في الفيديو
API_URL = "https://api-inference.huggingface.co/models/SSBOfficial/BFS-Best-Face-Swap-Video"
HEADERS = {"Authorization": "Bearer YOUR_HF_TOKEN_HERE"}

def generate_video(payload):
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    return response.content

print("برنامج تشغيل BFS-Best-Face-Swap-Video جاهز!")
