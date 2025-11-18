from fastapi import FastAPI
import psycopg2
from pipelines.clean import clean_frame
from pipelines.cluster import segment_schools
from pipelines.ewi import compute_ewi

app = FastAPI(title="InsightED ML API")

def conn():
    return psycopg2.connect(host="postgres", user="postgres", password="postgres", dbname="insighted")

@app.post("/ml/run")
def run_all():
    with conn() as c, c.cursor() as cur:
        cur.execute("""
          SELECT s.school_id, COALESCE(avg(fs.score),0) AS avg_survey, COUNT(*) AS n_obs
          FROM dim_school s
          LEFT JOIN fact_surveys fs ON fs.school_id = s.school_id
          GROUP BY s.school_id
        """)
        rows = cur.fetchall()

    df = clean_frame(rows)  # -> DataFrame columns: school_id, avg_survey, n_obs
    seg = segment_schools(df)  # -> list of (school_id, label, conf)
    ewi = compute_ewi(df)      # -> list of (school_id, score, reasons_json)

    with conn() as c, c.cursor() as cur:
        for sid, label, conf in seg:
            cur.execute("""
              INSERT INTO ml_segments(school_id, snapshot_ts, segment_label, confidence)
              VALUES(%s, NOW(), %s, %s)
            """, (sid, label, conf))
        for sid, score, reasons in ewi:
            cur.execute("""
              INSERT INTO ml_ewi(school_id, snapshot_ts, ewi_score, reasons)
              VALUES(%s, NOW(), %s, %s::jsonb)
            """, (sid, score, reasons))
    return {"segments": len(seg), "ewi": len(ewi)}
