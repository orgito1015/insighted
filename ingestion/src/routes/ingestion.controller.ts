import { Body, Controller, Post } from '@nestjs/common';
import { IngestionService } from '../services/ingestion.service.js';

type SurveyRow = {
  school_id: string;
  date: string; // ISO date
  respondent_type: 'teacher'|'parent'|'student';
  topic: string;
  score: number;
  n?: number;
};

@Controller('ingest')
export class IngestionController {
  constructor(private readonly svc: IngestionService) {}

  @Post('survey')
  async upsertSurvey(@Body() rows: SurveyRow[]) {
    return this.svc.upsertSurveys(rows);
  }
}
