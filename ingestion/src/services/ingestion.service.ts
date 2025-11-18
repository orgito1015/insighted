import { Injectable } from '@nestjs/common';
import pg from 'pg';
const pool = new pg.Pool({ connectionString: process.env.DATABASE_URL || 'postgresql://postgres:postgres@postgres:5432/insighted' });

@Injectable()
export class IngestionService {
  async upsertSurveys(rows: any[]) {
    const c = await pool.connect();
    try {
      await c.query('BEGIN');
      for (const r of rows) {
        await c.query(
          `INSERT INTO fact_surveys (school_id, date, respondent_type, topic, score, n)
           VALUES ($1,$2,$3,$4,$5,COALESCE($6,1))
           ON CONFLICT (school_id,date,respondent_type,topic)
           DO UPDATE SET score = EXCLUDED.score, n = EXCLUDED.n`,
          [r.school_id, r.date, r.respondent_type, r.topic, Number(r.score), Number(r.n||1)]
        );
      }
      await c.query('COMMIT');
      return { inserted: rows.length };
    } catch (e:any) {
      await c.query('ROLLBACK');
      throw e;
    } finally {
      c.release();
    }
  }
}
