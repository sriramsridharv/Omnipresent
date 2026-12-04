"""
File utility functions for JSON, CSV, and Excel operations
"""

import json
import csv
from pathlib import Path
from typing import Any, Dict, List
from loguru import logger


def load_json(file_path: str) -> Dict[str, Any]:
    """
    Load JSON file

    Args:
        file_path: Path to JSON file

    Returns:
        Parsed JSON data
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        logger.info(f"Loaded JSON from {file_path}")
        return data
    except Exception as e:
        logger.error(f"Error loading JSON from {file_path}: {e}")
        raise


def save_json(data: Dict[str, Any], file_path: str) -> None:
    """
    Save data to JSON file

    Args:
        data: Data to save
        file_path: Path to save JSON file
    """
    try:
        # Create directory if it doesn't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        logger.info(f"Saved JSON to {file_path}")
    except Exception as e:
        logger.error(f"Error saving JSON to {file_path}: {e}")
        raise


def load_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Load CSV file

    Args:
        file_path: Path to CSV file

    Returns:
        List of dictionaries (one per row)
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            data = list(reader)
        logger.info(f"Loaded CSV from {file_path} ({len(data)} rows)")
        return data
    except Exception as e:
        logger.error(f"Error loading CSV from {file_path}: {e}")
        raise


def save_csv(data: List[Dict[str, Any]], file_path: str) -> None:
    """
    Save data to CSV file

    Args:
        data: List of dictionaries to save
        file_path: Path to save CSV file
    """
    try:
        # Create directory if it doesn't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        if not data:
            logger.warning(f"No data to save to {file_path}")
            return

        with open(file_path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        logger.info(f"Saved CSV to {file_path} ({len(data)} rows)")
    except Exception as e:
        logger.error(f"Error saving CSV to {file_path}: {e}")
        raise


def load_excel(file_path: str, sheet_name: str = None) -> List[Dict[str, Any]]:
    """
    Load Excel file

    Args:
        file_path: Path to Excel file
        sheet_name: Sheet name (default: first sheet)

    Returns:
        List of dictionaries (one per row)
    """
    try:
        import openpyxl

        wb = openpyxl.load_workbook(file_path, data_only=True)
        sheet = wb[sheet_name] if sheet_name else wb.active

        data = []
        headers = None

        for row in sheet.iter_rows(values_only=True):
            if headers is None:
                headers = [str(cell) if cell is not None else "" for cell in row]
            else:
                row_dict = {}
                for i, cell in enumerate(row):
                    if i < len(headers):
                        row_dict[headers[i]] = cell
                data.append(row_dict)

        logger.info(f"Loaded Excel from {file_path} ({len(data)} rows)")
        return data
    except ImportError:
        logger.error("openpyxl not installed. Install with: pip install openpyxl")
        raise
    except Exception as e:
        logger.error(f"Error loading Excel from {file_path}: {e}")
        raise


def save_excel(data: List[Dict[str, Any]], file_path: str, sheet_name: str = "Sheet1") -> None:
    """
    Save data to Excel file

    Args:
        data: List of dictionaries to save
        file_path: Path to save Excel file
        sheet_name: Sheet name
    """
    try:
        import openpyxl

        # Create directory if it doesn't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        wb = openpyxl.Workbook()
        sheet = wb.active
        sheet.title = sheet_name

        if not data:
            logger.warning(f"No data to save to {file_path}")
            return

        # Write headers
        headers = list(data[0].keys())
        sheet.append(headers)

        # Write data
        for row in data:
            sheet.append([row.get(header, "") for header in headers])

        wb.save(file_path)
        logger.info(f"Saved Excel to {file_path} ({len(data)} rows)")
    except ImportError:
        logger.error("openpyxl not installed. Install with: pip install openpyxl")
        raise
    except Exception as e:
        logger.error(f"Error saving Excel to {file_path}: {e}")
        raise


def read_file(file_path: str) -> str:
    """
    Read text file

    Args:
        file_path: Path to text file

    Returns:
        File content as string
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        logger.info(f"Read file {file_path}")
        return content
    except Exception as e:
        logger.error(f"Error reading file {file_path}: {e}")
        raise


def write_file(content: str, file_path: str) -> None:
    """
    Write content to text file

    Args:
        content: Content to write
        file_path: Path to save file
    """
    try:
        # Create directory if it doesn't exist
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        logger.info(f"Wrote file {file_path}")
    except Exception as e:
        logger.error(f"Error writing file {file_path}: {e}")
        raise
