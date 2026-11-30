import numpy as np
from gnuradio import gr

class blk(gr.sync_block):
    """Calcule OUT = 10*log10(((IN/512)**2)/100/1e-3) + 6"""
    
    def __init__(self):
        gr.sync_block.__init__(
            self,
            name='Formula Block',
            in_sig=[np.float32],
            out_sig=[np.float32]
        )
    
    def work(self, input_items, output_items):
        in0 = input_items[0]
        out = output_items[0]
        
        # Formule : OUT = 10*log10(((IN/512)**2)/0.1) + 6
        # Protection contre log10(0) ou valeurs negatives
        out[:] = 10 * np.log10(np.maximum(((in0/512)**2) / 0.1, 1e-10)) + 6
        
        return len(output_items[0])
