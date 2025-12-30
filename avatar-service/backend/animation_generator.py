from typing import List, Dict

class AnimationGenerator:
    def __init__(self):
        self.viseme_to_blendshapes = {
            'A': {'mouthOpen': 0.8, 'mouthWide': 0.5, 'mouthRound': 0.0},
            'E': {'mouthOpen': 0.4, 'mouthWide': 0.8, 'mouthRound': 0.0},
            'I': {'mouthOpen': 0.2, 'mouthWide': 0.9, 'mouthRound': 0.0},
            'O': {'mouthOpen': 0.7, 'mouthWide': 0.0, 'mouthRound': 0.9},
            'U': {'mouthOpen': 0.3, 'mouthWide': 0.0, 'mouthRound': 1.0},
            'M': {'mouthOpen': 0.0, 'mouthWide': 0.0, 'mouthRound': 0.2},
            'F': {'mouthOpen': 0.3, 'mouthWide': 0.3, 'mouthRound': 0.0},
            'S': {'mouthOpen': 0.1, 'mouthWide': 0.6, 'mouthRound': 0.0},
            'SH': {'mouthOpen': 0.2, 'mouthWide': 0.4, 'mouthRound': 0.5},
            'T': {'mouthOpen': 0.3, 'mouthWide': 0.4, 'mouthRound': 0.0},
            'D': {'mouthOpen': 0.3, 'mouthWide': 0.4, 'mouthRound': 0.0},
            'G': {'mouthOpen': 0.4, 'mouthWide': 0.3, 'mouthRound': 0.0},
            'K': {'mouthOpen': 0.4, 'mouthWide': 0.3, 'mouthRound': 0.0},
            'R': {'mouthOpen': 0.2, 'mouthWide': 0.5, 'mouthRound': 0.3},
            'TH': {'mouthOpen': 0.2, 'mouthWide': 0.5, 'mouthRound': 0.0},
        }
        
        self.neutral_blendshapes = {'mouthOpen': 0.0, 'mouthWide': 0.0, 'mouthRound': 0.0}
        self.transition_duration = 0.05
    
    def generate_animation(self, phoneme_data: List[Dict]) -> Dict:
        if not phoneme_data:
            return {
                'duration': 0.0,
                'keyframes': [],
                'phonemes': []
            }
        
        keyframes = []
        
        keyframes.append({
            'time': 0.0,
            'viseme': 'neutral',
            'blendShapes': self.neutral_blendshapes.copy()
        })
        
        for phoneme in phoneme_data:
            viseme = phoneme['viseme']
            start_time = phoneme['start_time']
            duration = phoneme['duration']
            
            blend_shapes = self.viseme_to_blendshapes.get(
                viseme, 
                self.neutral_blendshapes.copy()
            )
            
            keyframes.append({
                'time': start_time,
                'viseme': viseme,
                'blendShapes': blend_shapes.copy()
            })
            
            if duration > self.transition_duration * 2:
                mid_time = start_time + duration * 0.6
                keyframes.append({
                    'time': mid_time,
                    'viseme': viseme,
                    'blendShapes': blend_shapes.copy()
                })
        
        total_duration = phoneme_data[-1]['start_time'] + phoneme_data[-1]['duration']
        
        keyframes.append({
            'time': total_duration,
            'viseme': 'neutral',
            'blendShapes': self.neutral_blendshapes.copy()
        })
        
        return {
            'duration': total_duration,
            'keyframes': keyframes,
            'phonemes': phoneme_data
        }
