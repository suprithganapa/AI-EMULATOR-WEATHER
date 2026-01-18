import torch
from models.cnn_lstm import CNNLSTMEmulator

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
MODEL_PATH = "cnn_lstm_emulator.pt"

NUM_FEATURES = 5
HIDDEN_SIZE = 64
NUM_REG_OUTPUTS = 3
NUM_CLS_OUTPUTS = 10

def load_model():
    model = CNNLSTMEmulator(
        NUM_FEATURES, HIDDEN_SIZE, NUM_REG_OUTPUTS, NUM_CLS_OUTPUTS
    )
    model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
    model.to(DEVICE)
    model.eval()
    return model

def predict(model, x_tensor):
    with torch.no_grad():
        reg_out, cls_out = model(x_tensor)
        cls_probs = torch.sigmoid(cls_out)
    return reg_out.cpu().numpy()[0], cls_probs.cpu().numpy()[0]
