import pandas as pd
import uuid
import math
import logging
from pathlib import Path
from typing import Dict, Any, List, Union
from app.services.nlp_engine import analyze_text
from app.core.analysis_schema import build_standard_response

logger = logging.getLogger(__name__)

def clean_nan(obj: Any) -> Any:
    """
    Recursively replaces NaN values with None to ensure JSON compatibility with PostgreSQL.
    """
    if isinstance(obj, dict):
        return {k: clean_nan(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [clean_nan(x) for x in obj]
    elif isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            return None
    return obj

def analyze_file(path: str) -> Dict[str, Any]:
    """
    Analyzes a file (tabular or text) and returns results in Infera v1 format.
    """
    file_path = Path(path)
    
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {path}")
        
    ext = file_path.suffix.lower()
    
    # 1. Handle Pure Text Files
    if ext == '.txt':
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            nlp_results = analyze_text(content)
            
            return build_standard_response(
                analysis_id=str(uuid.uuid4()),
                data_type="text",
                text_analysis=nlp_results
            )
        except Exception as e:
            logger.error(f"Error analyzing text file: {str(e)}")
            raise ValueError(f"Error reading text file: {str(e)}")

    # 2. Handle Tabular Files
    try:
        if ext == '.csv':
            df = pd.read_csv(file_path)
        elif ext == '.json':
            df = pd.read_json(file_path)
        elif ext == '.xlsx':
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}")
    except Exception as e:
        logger.error(f"Error reading tabular file: {str(e)}")
        raise ValueError(f"Error reading file: {str(e)}")
        
    num_rows, num_cols = df.shape
    
    # Get descriptive stats
    stats = df.describe(include='all').to_dict()
    cleaned_stats = clean_nan(stats)
    
    # Simple check for mixed data: if any column is an object and has long strings
    # we could potentially run NLP on a sample, but for now we keep it simple tabular
    # unless the user specifically wants mixed analysis.
    
    return build_standard_response(
        analysis_id=str(uuid.uuid4()),
        data_type="tabular",
        rows=num_rows,
        columns=num_cols,
        raw_statistics=cleaned_stats
    )
