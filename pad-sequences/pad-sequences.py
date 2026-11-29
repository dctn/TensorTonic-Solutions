import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    # Your code here
    if len(seqs) == 0:
        return np.empty((0,0),dtype=int)
        
    if max_len is None:
        max_len = max([len(seq) for seq in seqs],default=0)

        
    for i in range(len(seqs)):
        seq = seqs[i]
        if len(seq) < max_len:
            pad_need = max_len - len(seq)
            seqs[i].extend([pad_value] * pad_need)
        elif len(seq) > max_len:
            seqs[i] = seq[:max_len]
        
    return np.array(seqs,dtype=int)
            