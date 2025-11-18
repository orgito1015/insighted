from typing import List, Tuple
import json

def compute_ewi(df) -> List[Tuple[str,float,str]]:
    # Simple early warning index from low avg_survey and low n_obs
    if len(df) == 0:
        return []
    out = []
    for _, row in df.iterrows():
        score = float(max(0.0, 5.0 - row['avg_survey']))  # lower survey -> higher risk
        reasons = []
        if row['avg_survey'] < 3.5:
            reasons.append('low_survey_score')
        if row['n_obs'] < 20:
            reasons.append('low_sample_size')
        out.append((row['school_id'], score, json.dumps(reasons)))
    return out
