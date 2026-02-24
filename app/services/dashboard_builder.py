from typing import Dict, Any, List
import uuid
from app.core.analysis_schema import build_standard_response

def build_dashboard(analysis_result: Dict[str, Any]) -> Dict[str, Any]:
    """
    Transforms raw analysis results into the official Infera v1 standard format.
    Handles both tabular results (from analyzer.py) and text results (from nlp_engine.py).
    
    Args:
        analysis_result (Dict[str, Any]): The raw result from an analysis service.
        
    Returns:
        Dict[str, Any]: A JSON serializable payload following the v1 standard schema.
    """
    
    # 1. Determine data type and analysis ID
    is_text = "language" in analysis_result
    data_type = "text" if is_text else "tabular"
    analysis_id = str(uuid.uuid4())
    
    # 2. Extract common summary data
    rows = analysis_result.get("num_rows", 0)
    columns = analysis_result.get("num_columns", 0)
    # Note: analyzer.py doesn't currently return missing_values, defaulting to 0
    missing_values = analysis_result.get("missing_values", 0)
    
    # 3. Extract text analysis
    text_analysis = {}
    if is_text:
        text_analysis = {
            "language": analysis_result.get("language"),
            "summary": analysis_result.get("summary"),
            "keywords": analysis_result.get("keywords", []),
            "entities": analysis_result.get("entities", [])
        }
    
    # 4. Extract KPIs for tabular data
    kpis = []
    if not is_text:
        kpis = [
            {"id": "total_rows", "title": "Total Rows", "value": rows},
            {"id": "total_columns", "title": "Total Columns", "value": columns},
            {"id": "numerical_columns", "title": "Numerical Columns", "value": len(analysis_result.get("numerical_columns", []))}
        ]
    
    # 5. Extract raw statistics
    raw_stats = analysis_result.get("descriptive_stats", {})
    
    # 6. Build the standard response
    return build_standard_response(
        analysis_id=analysis_id,
        data_type=data_type,
        rows=rows,
        columns=columns,
        missing_values=missing_values,
        text_analysis=text_analysis,
        kpis=kpis,
        raw_statistics=raw_stats
    )
