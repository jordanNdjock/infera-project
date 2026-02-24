from datetime import datetime
from typing import Dict, Any, List, Literal, Optional

def build_standard_response(
    analysis_id: str,
    data_type: Literal["tabular", "text", "mixed"],
    rows: int = 0,
    columns: int = 0,
    missing_values: int = 0,
    text_analysis: Optional[Dict[str, Any]] = None,
    kpis: Optional[List[Any]] = None,
    distributions: Optional[List[Any]] = None,
    time_series: Optional[List[Any]] = None,
    correlations: Optional[List[Any]] = None,
    anomalies: Optional[List[Any]] = None,
    predictions: Optional[List[Any]] = None,
    raw_statistics: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """
    Builds the official Infera v1 standard analysis response format.
    
    Args:
        analysis_id (str): Unique identifier for the analysis.
        data_type (str): Type of data analyzed ("tabular", "text", or "mixed").
        rows (int): Number of rows in the dataset.
        columns (int): Number of columns in the dataset.
        missing_values (int): Total count of missing values.
        text_analysis (dict): NLP results if applicable.
        kpis (list): Key Performance Indicators.
        distributions (list): Data distribution objects.
        time_series (list): Time series data objects.
        correlations (list): Correlation matrices or lists.
        anomalies (list): Detected anomalies.
        predictions (list): Forecasts or model predictions.
        raw_statistics (dict): Detailed raw stats (e.g., from pandas describe).
        
    Returns:
        Dict[str, Any]: The complete standard analysis dictionary.
    """
    
    # Generated at in ISO format
    generated_at = datetime.utcnow().isoformat() + "Z"
    
    return {
        "meta": {
            "analysis_id": analysis_id,
            "version": "1.0",
            "generated_at": generated_at,
            "data_type": data_type
        },
        "summary": {
            "rows": rows,
            "columns": columns,
            "missing_values": missing_values
        },
        "kpis": kpis if kpis is not None else [],
        "distributions": distributions if distributions is not None else [],
        "time_series": time_series if time_series is not None else [],
        "correlations": correlations if correlations is not None else [],
        "anomalies": anomalies if anomalies is not None else [],
        "predictions": predictions if predictions is not None else [],
        "text_analysis": text_analysis if text_analysis is not None else {},
        "raw_statistics": raw_statistics if raw_statistics is not None else {}
    }
