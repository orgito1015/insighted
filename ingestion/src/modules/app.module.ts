import { Module } from '@nestjs/common';
import { IngestionController } from '../routes/ingestion.controller.js';
import { IngestionService } from '../services/ingestion.service.js';

@Module({
  controllers: [IngestionController],
  providers: [IngestionService],
})
export class AppModule {}
