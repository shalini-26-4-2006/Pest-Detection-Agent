from gemini import analyze_image

def predict_disease(image):
    result = analyze_image(image)
    return result