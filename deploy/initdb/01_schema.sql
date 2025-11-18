-- Database bootstrap for InsightED
CREATE TABLE IF NOT EXISTS dim_school(
  school_id text PRIMARY KEY,
  name text NOT NULL,
  isced_level text,
  municipality_id text,
  region text,
  urbanicity text,
  size_band text,
  tags text[]
);

CREATE TABLE IF NOT EXISTS fact_surveys(
  school_id text REFERENCES dim_school(school_id),
  date date NOT NULL,
  respondent_type text NOT NULL CHECK (respondent_type IN ('teacher','parent','student')),
  topic text NOT NULL,
  score numeric NOT NULL,
  n int DEFAULT 1,
  PRIMARY KEY (school_id, date, respondent_type, topic)
);

CREATE TABLE IF NOT EXISTS ml_segments(
  school_id text REFERENCES dim_school(school_id),
  snapshot_ts timestamptz NOT NULL DEFAULT now(),
  segment_label text NOT NULL,
  confidence numeric,
  PRIMARY KEY (school_id, snapshot_ts, segment_label)
);

CREATE TABLE IF NOT EXISTS ml_ewi(
  school_id text REFERENCES dim_school(school_id),
  snapshot_ts timestamptz NOT NULL DEFAULT now(),
  ewi_score numeric,
  reasons jsonb DEFAULT '[]'::jsonb
);

-- Seed minimal schools
INSERT INTO dim_school (school_id, name, isced_level, municipality_id, region, urbanicity, size_band, tags)
VALUES
  ('SCH-001','ZŠ Jana Nerudy','ISCED2','CZ-201','Central Bohemia','urban','M',ARRAY['pilot']),
  ('SCH-002','ZŠ Masarykova','ISCED2','CZ-202','Central Bohemia','suburban','S',ARRAY['pilot'])
ON CONFLICT (school_id) DO NOTHING;
