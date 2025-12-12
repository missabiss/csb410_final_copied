import tensorflow as tf

def build_autoencoder(input_shape=(256, 256, 1)):
    pass

def load_autoencoder(path="models/autoencoder/mask_ae.keras"):
    return tf.keras.models.load_model(path, compile=False)

def refine_mask(ae_model, rough_masks):
    """
    rough_masks: [B, H, W, 1]
    returns: refined masks [B, H, W, 1]
    """
    return ae_model.predict(rough_masks)
