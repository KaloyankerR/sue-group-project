"""
Clean Data Processor - Well-written code for comparison
This file demonstrates good coding practices and should score highly
"""

from typing import List, Dict, Optional, Union
import logging
from dataclasses import dataclass
from abc import ABC, abstractmethod


@dataclass
class ProcessingResult:
    """Result of data processing operation."""
    success: bool
    processed_count: int
    errors: List[str]
    data: Optional[Dict] = None


class DataProcessor(ABC):
    """Abstract base class for data processors."""
    
    @abstractmethod
    def process(self, data: List[Dict]) -> ProcessingResult:
        """Process the input data and return results."""
        pass


class CSVDataProcessor(DataProcessor):
    """Processes CSV-like data structures."""
    
    def __init__(self, max_records: int = 1000):
        """
        Initialize the CSV data processor.
        
        Args:
            max_records: Maximum number of records to process
        """
        self.max_records = max_records
        self.logger = logging.getLogger(__name__)
        
    def process(self, data: List[Dict]) -> ProcessingResult:
        """
        Process CSV data with validation and error handling.
        
        Args:
            data: List of dictionaries representing CSV rows
            
        Returns:
            ProcessingResult with processing outcome
        """
        if not data:
            return ProcessingResult(
                success=False,
                processed_count=0,
                errors=["No data provided"]
            )
            
        if len(data) > self.max_records:
            return ProcessingResult(
                success=False,
                processed_count=0,
                errors=[f"Data exceeds maximum records: {len(data)} > {self.max_records}"]
            )
            
        try:
            processed_data = self._validate_and_clean(data)
            return ProcessingResult(
                success=True,
                processed_count=len(processed_data),
                errors=[],
                data={"records": processed_data}
            )
        except Exception as e:
            self.logger.error(f"Processing failed: {e}")
            return ProcessingResult(
                success=False,
                processed_count=0,
                errors=[str(e)]
            )
    
    def _validate_and_clean(self, data: List[Dict]) -> List[Dict]:
        """
        Validate and clean the input data.
        
        Args:
            data: Raw data to validate
            
        Returns:
            Cleaned and validated data
            
        Raises:
            ValueError: If data validation fails
        """
        cleaned_data = []
        
        for record in data:
            if not isinstance(record, dict):
                raise ValueError(f"Invalid record type: {type(record)}")
                
            cleaned_record = self._clean_record(record)
            if cleaned_record:
                cleaned_data.append(cleaned_record)
                
        return cleaned_data
    
    def _clean_record(self, record: Dict) -> Optional[Dict]:
        """
        Clean a single record.
        
        Args:
            record: Single record to clean
            
        Returns:
            Cleaned record or None if invalid
        """
        if not record:
            return None
            
        # Remove empty values
        cleaned = {k: v for k, v in record.items() if v is not None and v != ""}
        
        # Validate required fields
        required_fields = ["id", "name"]
        if not all(field in cleaned for field in required_fields):
            return None
            
        return cleaned


class DataProcessorFactory:
    """Factory for creating data processors."""
    
    @staticmethod
    def create_processor(processor_type: str, **kwargs) -> DataProcessor:
        """
        Create a data processor of the specified type.
        
        Args:
            processor_type: Type of processor to create
            **kwargs: Additional arguments for processor initialization
            
        Returns:
            Data processor instance
            
        Raises:
            ValueError: If processor type is not supported
        """
        processors = {
            "csv": CSVDataProcessor,
        }
        
        if processor_type not in processors:
            raise ValueError(f"Unsupported processor type: {processor_type}")
            
        return processors[processor_type](**kwargs)


def main() -> None:
    """Main function demonstrating the data processor."""
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Sample data
    sample_data = [
        {"id": "1", "name": "Alice", "age": "30"},
        {"id": "2", "name": "Bob", "age": "25"},
        {"id": "3", "name": "", "age": "35"},  # Invalid record
        {"id": "4", "name": "Charlie", "age": "40"},
    ]
    
    try:
        # Create processor
        processor = DataProcessorFactory.create_processor("csv", max_records=100)
        
        # Process data
        result = processor.process(sample_data)
        
        # Handle results
        if result.success:
            print(f"Successfully processed {result.processed_count} records")
        else:
            print(f"Processing failed: {', '.join(result.errors)}")
            
    except Exception as e:
        logging.error(f"Application error: {e}")


if __name__ == "__main__":
    main()
