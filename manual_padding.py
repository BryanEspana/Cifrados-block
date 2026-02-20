def pkcs7_pad(data: bytes, block_size: int = 8):
    """
    Implementa padding PKCS#7 según RFC 5652.
    
    Regla: Si faltan N bytes para completar el bloque,
    agregar N bytes, cada uno con el valor N.
    
    Importante: Si el mensaje es múltiplo exacto del tamaño
    de bloque, se agrega un bloque completo de padding.
    """
    # 1. Calcular cuántos bytes faltan para completar el bloque
    padding_len = block_size - (len(data) % block_size)
    
    # 2. Crear el padding: N bytes con el valor N
    padding = bytes([padding_len] * padding_len)
    
    # 3. Retornar los datos originales más el relleno
    return data + padding


def pkcs7_unpad(data: bytes) -> bytes:
    """
    Elimina padding PKCS#7 de los datos.
    """
    if not data:
        return b""
    
    # 1. Obtener la longitud del padding desde el último byte
    padding_len = data[-1]
    
    # 2. Retornar los datos sin el relleno
    # (En un entorno de producción validaríamos el padding aquí)
    return data[:-padding_len]