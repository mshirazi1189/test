from g2p_en import G2p
from typing import List, Dict

class PhonemeMapper:
    def __init__(self):
        self.g2p = G2p()
        self.average_phoneme_duration = 0.12
        
        self.phoneme_to_viseme = {
            'AA': 'A', 'AA0': 'A', 'AA1': 'A', 'AA2': 'A',
            'AE': 'A', 'AE0': 'A', 'AE1': 'A', 'AE2': 'A',
            'AH': 'A', 'AH0': 'A', 'AH1': 'A', 'AH2': 'A',
            'AO': 'O', 'AO0': 'O', 'AO1': 'O', 'AO2': 'O',
            'AW': 'O', 'AW0': 'O', 'AW1': 'O', 'AW2': 'O',
            'AY': 'A', 'AY0': 'A', 'AY1': 'A', 'AY2': 'A',
            'B': 'M', 'CH': 'SH', 'D': 'D', 'DH': 'TH',
            'EH': 'E', 'EH0': 'E', 'EH1': 'E', 'EH2': 'E',
            'ER': 'R', 'ER0': 'R', 'ER1': 'R', 'ER2': 'R',
            'EY': 'E', 'EY0': 'E', 'EY1': 'E', 'EY2': 'E',
            'F': 'F', 'G': 'G', 'HH': 'K', 
            'IH': 'I', 'IH0': 'I', 'IH1': 'I', 'IH2': 'I',
            'IY': 'I', 'IY0': 'I', 'IY1': 'I', 'IY2': 'I',
            'JH': 'SH', 'K': 'K', 'L': 'T', 'M': 'M',
            'N': 'T', 'NG': 'K', 'OW': 'O', 'OW0': 'O', 'OW1': 'O', 'OW2': 'O',
            'OY': 'O', 'OY0': 'O', 'OY1': 'O', 'OY2': 'O',
            'P': 'M', 'R': 'R', 'S': 'S', 'SH': 'SH',
            'T': 'T', 'TH': 'TH', 'UH': 'U', 'UH0': 'U', 'UH1': 'U', 'UH2': 'U',
            'UW': 'U', 'UW0': 'U', 'UW1': 'U', 'UW2': 'U',
            'V': 'F', 'W': 'U', 'Y': 'I', 'Z': 'S', 'ZH': 'SH'
        }
    
    def text_to_phonemes(self, text: str) -> List[Dict]:
        if not text or not text.strip():
            return []
        
        phonemes = self.g2p(text)
        result = []
        current_time = 0.0
        
        for phoneme in phonemes:
            if phoneme in self.phoneme_to_viseme:
                viseme = self.phoneme_to_viseme[phoneme]
                result.append({
                    'phoneme': phoneme,
                    'viseme': viseme,
                    'start_time': current_time,
                    'duration': self.average_phoneme_duration
                })
                current_time += self.average_phoneme_duration
        
        return result
