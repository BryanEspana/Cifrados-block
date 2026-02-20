def pkcs7_pad(data: bytes, block_size: int = 8):
    """
    Implementa padding PKCS#7 según RFC 5652.
    
    Regla: Si faltan N bytes para completar el bloque,
    agregar N bytes, cada uno con el valor N.
    """
    padding_len = block_size - (len(data) % block_size)
    padding = bytes([padding_len] * padding_len)
    return data + padding


def pkcs7_unpad(data: bytes) -> bytes:
    """
    Elimina padding PKCS#7 de los datos.
    """
    if not data:
        return b""
    
    # El último byte indica cuántos bytes de relleno se agregaron
    padding_len = data[-1]
    
    # Se extraen los datos originales quitando el número de bytes indicado
    return data[:-padding_len]